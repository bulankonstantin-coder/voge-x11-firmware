#!/usr/bin/env python3
"""Personalize the public VOGE X11 r6g firmware APK: put YOUR OWN diagnostics key into it.

ONLY FOR THE VOGE X11 DASHBOARD (factory software 4.9). NOT FOR X15.

The public build ships WITHOUT a diagnostics key: the read-only diagnostics service
(voge-live, TCP port 8877 in the dashboard's own Wi-Fi network) exits at start and nothing listens.
This tool builds your own installer APK from the public one:

  * the key file /application/diag/key inside the firmware image is replaced by the key you choose
    (64 lowercase hex characters, or `auto` to generate a random one);
  * nothing else in the image changes (the tool checks that after the build);
  * the image's checksums and the update script's CRC are recomputed, the APK is rebuilt and signed
    with YOUR signing key (the original signature cannot survive any change).

Your APK has a different signature than the public one: uninstall the public installer from the phone
before installing yours. Read docs/KEYS.md first (all three languages).

Usage:
  python3 personalize.py X11-16L-FINAL-r6g-public.apk -o my-X11-r6g.apk --diag-key auto \
      --keystore my.jks --create-keystore --ks-pass pass:CHOOSE_A_PASSWORD
  python3 personalize.py ... --diag-key 0123...(64 hex)... --keystore my.jks --ks-pass file:pw.txt

Needs: Python 3.8+, squashfs-tools (unsquashfs, mksquashfs with LZO), zipalign, apksigner,
and keytool (JDK) only for --create-keystore. On Debian/Ubuntu:
  sudo apt install squashfs-tools zipalign apksigner default-jdk-headless
Linux (or WSL) is the tested environment.

This is an unofficial experimental tool, provided as is, without any warranty. The result has NOT been
tested on a real dashboard. It does not touch any device and sends nothing anywhere.
"""
import argparse
import hashlib
import os
import re
import secrets
import shutil
import signal
import struct
import subprocess
import sys
import tempfile
import zipfile
import zlib
from pathlib import Path

sys.dont_write_bytecode = True

# ---- facts about the public build (it is checked on input; anything else is refused) ----
PUBLIC_APK_SHA256 = 'f7fb198eb878d093541eaa3fb691a9c123835d4ed568fd1fa4a7c477ad57d6b4'        # the whole public installer APK (a modified dex would be re-signed otherwise)
PUBLIC_IMAGE_SHA256 = '884896900f761e5360f8a0d5726a23d28c8a4a4f42a3a1572ee5db9b7649d9b8'
IMAGE_SIZE = 78865408
ASSET = 'assets/GEMINI_PACK_16L_FINAL_R6G.BIN'
KEY_REL = 'diag/key'
KEY_STUB = b'NO KEY IN THE PUBLIC BUILD - see docs/KEYS.md\n'
SPAPP_NAME = 'spapp.'
SPAPP_OFFSET = 41066496          # start of the application partition (squashfs, LZO) inside the image
TABLE0, TABLE_STEP, TABLE_ROWS = 0xC80, 128, 24
MAIN_OFF = 0x4B26C00             # uImage with the update script
MKFS_TIME = '1730442408'         # same fixed timestamp as the original build


def sha256(b):
    return hashlib.sha256(b).hexdigest()


def md5(b):
    return hashlib.md5(b).hexdigest()


def die(msg):
    print('ERROR: ' + msg, file=sys.stderr)
    sys.exit(1)


def redact(cmd):
    """the command line for error messages, with password arguments hidden"""
    out, hide = [], False
    for c in map(str, cmd):
        out.append('***' if hide else c)
        hide = c in ('--ks-pass', '--key-pass', '-storepass', '-keypass', '-storepass:env', '-storepass:file')
    return ' '.join(out)


def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode != 0:
        die('command failed: %s\n%s\n%s' % (redact(cmd), r.stdout[-1500:], r.stderr[-1500:]))
    return r.stdout + r.stderr


# ---- uImage helpers (the update script is a U-Boot uImage with CRC32 over header and data) ----
def verify_uimage(raw, off):
    h = bytearray(raw[off:off + 64])
    crc = struct.unpack_from('>I', h, 4)[0]
    struct.pack_into('>I', h, 4, 0)
    if zlib.crc32(h) != crc or struct.unpack_from('>I', h, 0)[0] != 0x27051956:
        die('uImage header CRC/magic mismatch at 0x%x' % off)
    size = struct.unpack_from('>I', h, 12)[0]
    d = raw[off + 64:off + 64 + size]
    if zlib.crc32(d) != struct.unpack_from('>I', h, 24)[0]:
        die('uImage data CRC mismatch at 0x%x' % off)
    return d[8:].decode()


def make_uimage(raw, off, text):
    h = bytearray(raw[off:off + 64])
    size = struct.unpack_from('>I', h, 12)[0]
    data = raw[off + 64:off + 64 + size]
    oldlen = struct.unpack_from('>I', data, 0)[0]
    assert size == oldlen + 8 and data[4:8] == bytes(4)
    value = text.encode()
    assert len(value) <= oldlen
    d = struct.pack('>II', oldlen, 0) + value + b'\n' * (oldlen - len(value))
    struct.pack_into('>I', h, 24, zlib.crc32(d))
    struct.pack_into('>I', h, 4, 0)
    struct.pack_into('>I', h, 4, zlib.crc32(h))
    return bytes(h) + d


def partition_table(raw):
    rows = {}
    for k in range(TABLE_ROWS):
        t = TABLE0 + TABLE_STEP * k
        name = raw[t:t + 32].split(b'\0')[0].decode('ascii', 'replace')
        if name:
            off, size = struct.unpack_from('<II', raw, t + 68)
            rows[name] = {'entry': t, 'md5': raw[t + 32:t + 64].decode(), 'off': off + 0x400, 'size': size}
    return rows


def spapp_blocks(raw, script, spapp):
    """(offset, length) of every chunk of the application partition and its md5 in the update script"""
    start = script.index('echo Updating ' + SPAPP_NAME + ' ...')
    nxt = script.find('echo Updating ', start + 20)
    block = script[start:nxt if nxt > 0 else len(script)]
    loads = [(int(o, 16) + 0x400, int(n, 16)) for o, n in re.findall(
        r'setexpr isp_update_file_offset \$isp_image_header_offset \+ (0x[0-9a-f]+)[^\n]*\nfatload[^\n]+? (0x[0-9a-f]+) \$isp_update_file_offset', block)]
    expected = re.findall(r'if test "\$md5sum_value" = ([0-9a-f]{32})', block)
    if not (len(loads) == len(expected) == 17 and loads[0][0] == spapp['off'] and sum(n for _, n in loads) == spapp['size']):
        die('unexpected update script layout')
    if expected != [md5(raw[o:o + n]) for o, n in loads]:
        die('update script checksums do not match the image')
    return start, block, loads, expected


def repack_image(raw, new_spapp):
    tab = partition_table(raw)
    sp = tab[SPAPP_NAME]
    if len(new_spapp) > sp['size']:
        die('the rebuilt application partition does not fit (%d > %d bytes)' % (len(new_spapp), sp['size']))
    script = verify_uimage(raw, MAIN_OFF)
    start, block, loads, expected = spapp_blocks(raw, script, sp)
    image = bytearray(raw)
    image[sp['off']:sp['off'] + sp['size']] = new_spapp.ljust(sp['size'], b'\0')
    image[sp['entry'] + 32:sp['entry'] + 64] = md5(image[sp['off']:sp['off'] + sp['size']]).encode()
    new_block = block
    for (o, n), old in zip(loads, expected):
        new = md5(image[o:o + n])
        assert new_block.count(old) == 1
        new_block = new_block.replace(old, new)
    new_script = script.replace(block, new_block)
    assert len(new_script) == len(script)
    blob = make_uimage(raw, MAIN_OFF, new_script)
    image[MAIN_OFF:MAIN_OFF + len(blob)] = blob
    return bytes(image)


def check_image(old, new):
    """everything outside the application partition, its md5 field and the update script is byte-identical; checksums are valid"""
    to, tn = partition_table(old), partition_table(new)
    assert {k: (v['off'], v['size']) for k, v in to.items()} == {k: (v['off'], v['size']) for k, v in tn.items()}
    sp = tn[SPAPP_NAME]
    verify_uimage(new, 0x420)
    script = verify_uimage(new, MAIN_OFF)
    assert all(md5(new[v['off']:v['off'] + v['size']]) == v['md5'] for v in tn.values()), 'partition md5'
    spapp_blocks(new, script, sp)
    m_len = struct.unpack('>I', new[MAIN_OFF + 12:MAIN_OFF + 16])[0] + 64
    windows = sorted([(sp['off'], sp['off'] + sp['size']), (sp['entry'] + 32, sp['entry'] + 64), (MAIN_OFF, MAIN_OFF + m_len)])
    prev = 0
    for a, b in windows:
        assert old[prev:a] == new[prev:a], 'unexpected change outside the application partition'
        prev = max(prev, b)
    assert old[prev:] == new[prev:]


def extract_tree(image_path, target):
    old = os.umask(0o022)
    try:
        run(['unsquashfs', '-no-progress', '-processors', '2', '-offset', str(SPAPP_OFFSET), '-d', str(target), str(image_path)])
    finally:
        os.umask(old)


def inventory(root):
    rows = {}
    for p in sorted(Path(root).rglob('*')):
        st = p.lstat()
        if p.is_symlink():
            rows[str(p.relative_to(root))] = (st.st_mode & 0o7777, int(st.st_mtime), 'link', os.readlink(p))
        elif p.is_dir():
            rows[str(p.relative_to(root))] = (st.st_mode & 0o7777, int(st.st_mtime), 'dir')
        else:
            rows[str(p.relative_to(root))] = (st.st_mode & 0o7777, int(st.st_mtime), 'file', sha256(p.read_bytes()))
    return rows


def read_asset_image(zin):
    names = [i.filename for i in zin.infolist() if i.filename == ASSET]
    if names != [ASSET]:
        die('this does not look like the public r6g installer: %s not found' % ASSET)
    return zin.read(ASSET)


def build_apk(src_apk, new_image, out_unsigned):
    with zipfile.ZipFile(src_apk) as zin, zipfile.ZipFile(out_unsigned, 'w') as zout:
        for info in zin.infolist():
            n = info.filename
            if n == 'META-INF/MANIFEST.MF' or (n.startswith('META-INF/') and n.rsplit('.', 1)[-1] in ('SF', 'RSA', 'DSA', 'EC')):
                continue                                  # the old signature goes away
            if n in (ASSET, 'assets/MD5.txt'):
                continue
            zi = zipfile.ZipInfo(n, date_time=info.date_time)
            zi.compress_type = info.compress_type
            zi.external_attr = info.external_attr
            zout.writestr(zi, zin.read(n))
        name = ASSET.split('/', 1)[1]
        for n, data in (('assets/MD5.txt', ('%s  %s\n' % (md5(new_image), name)).encode()), (ASSET, new_image)):
            zi = zipfile.ZipInfo(n, date_time=(2026, 12, 14, 0, 0, 0))
            zi.compress_type = zipfile.ZIP_DEFLATED
            zout.writestr(zi, data)


def need_tools(create_keystore):
    missing = [t for t in ('unsquashfs', 'mksquashfs', 'zipalign', 'apksigner') + (('keytool',) if create_keystore else ()) if shutil.which(t) is None]
    if missing:
        die('missing tools: %s (see the header of this file for the install command)' % ', '.join(missing))


def main():
    ap = argparse.ArgumentParser(description='Put your own diagnostics key into the public VOGE X11 r6g installer APK (X11 ONLY, NOT FOR X15).')
    ap.add_argument('apk', help='the public installer APK (X11-16L-FINAL-r6g-public.apk)')
    ap.add_argument('-o', '--out', required=True, help='output APK (your own build)')
    ap.add_argument('--diag-key', required=True, help='64 lowercase hex characters, or "auto" to generate a random key')
    ap.add_argument('--keystore', required=True, help='your signing keystore (see --create-keystore)')
    ap.add_argument('--ks-pass', required=True, help='keystore password in apksigner syntax: pass:TEXT | env:VAR | file:PATH')
    ap.add_argument('--create-keystore', action='store_true', help='create the keystore (RSA 2048, valid ~25 years) if the file does not exist')
    a = ap.parse_args()
    os.umask(0o077)                                   # everything this tool creates is private (the output APK contains your key)
    for sig in ('SIGTERM', 'SIGHUP'):
        if hasattr(signal, sig):
            signal.signal(getattr(signal, sig), lambda n, f: sys.exit(128 + n))      # clean up the temporary directory on kill

    src, out = Path(a.apk), Path(a.out)
    if not src.is_file():
        die('no such file: %s' % src)
    keyfile = out.with_name(out.name + '.diag-key.txt')
    if out.exists() or keyfile.exists():
        die('output or key file exists, refusing to overwrite: %s / %s' % (out, keyfile))
    key = secrets.token_hex(32) if a.diag_key == 'auto' else a.diag_key
    if not re.fullmatch(r'[0-9a-f]{64}', key):
        die('--diag-key must be exactly 64 lowercase hex characters (0-9, a-f) or "auto"')
    ks = Path(a.keystore)
    if len({os.path.realpath(x) for x in (a.apk, a.out, a.keystore)}) != 3:
        die('the input APK, the output APK and the keystore must be three different files')
    if not ks.exists() and not a.create_keystore:
        die('keystore %s does not exist (add --create-keystore to create it)' % ks)
    scheme, _, val = a.ks_pass.partition(':')
    if scheme not in ('pass', 'env', 'file'):
        die('--ks-pass must be pass:TEXT, env:VAR or file:PATH')
    try:
        pw = val if scheme == 'pass' else os.environ.get(val, '') if scheme == 'env' else Path(val).read_text().splitlines()[0]
    except (OSError, IndexError):
        pw = ''
    if not ks.exists() and len(pw) < 6:
        die('the keystore password must be at least 6 characters (keytool requirement); with env: the variable must be set, with file: the file must exist')
    need_tools(a.create_keystore and not ks.exists())

    if sha256(src.read_bytes()) != PUBLIC_APK_SHA256:
        die('this is not the public r6g installer APK (expected SHA-256 %s). Download it from the Releases page.' % PUBLIC_APK_SHA256)
    with zipfile.ZipFile(src) as z:
        image = read_asset_image(z)
    if len(image) != IMAGE_SIZE or sha256(image) != PUBLIC_IMAGE_SHA256:
        die('the firmware image inside this APK is not the public r6g build (SHA-256 %s). Use the public APK from the Releases page.' % sha256(image))

    with tempfile.TemporaryDirectory(prefix='x11-personalize-') as td:
        td = Path(td)
        (td / 'public.bin').write_bytes(image)
        print('extracting the application partition ...', flush=True)
        extract_tree(td / 'public.bin', td / 'tree')
        tree = td / 'tree'
        kp = tree / KEY_REL
        if not kp.is_file() or kp.is_symlink() or kp.read_bytes() != KEY_STUB:
            die('%s in the image is not the public placeholder' % KEY_REL)
        dir_times = {}
        for d in ['.'] + sorted(str(p.relative_to(tree)) for p in tree.rglob('*') if p.is_dir() and not p.is_symlink()):
            st = os.stat(tree / d)
            dir_times[d] = (st.st_atime_ns, st.st_mtime_ns)
        before = inventory(tree)
        st = kp.stat()
        kp.write_bytes((key + '\n').encode())
        kp.chmod(st.st_mode & 0o7777)
        os.utime(kp, ns=(st.st_atime_ns, st.st_mtime_ns))
        for d, t in dir_times.items():
            os.utime(tree / d, ns=t)
        print('building the new application partition ...', flush=True)
        run(['mksquashfs', str(tree), str(td / 'app.sqfs'), '-noappend', '-no-progress', '-all-root', '-comp', 'lzo', '-Xalgorithm', 'lzo1x_999',
             '-Xcompression-level', '9', '-b', '65536', '-mkfs-time', MKFS_TIME, '-processors', '2'])
        new_image = repack_image(image, (td / 'app.sqfs').read_bytes())
        try:
            check_image(image, new_image)
        except AssertionError as e:
            die('internal check failed: %s' % (e or 'image layout'))
        (td / 'new.bin').write_bytes(new_image)
        # the new image must differ from the public one in the key file ONLY
        extract_tree(td / 'new.bin', td / 'tree2')
        after = inventory(td / 'tree2')
        changed = sorted(k for k in set(before) | set(after) if before.get(k) != after.get(k))
        if changed != [KEY_REL]:
            die('internal check failed: unexpected differences in the application partition: %s' % changed[:5])
        if (td / 'tree2' / KEY_REL).read_bytes() != (key + '\n').encode():
            die('internal check failed: key file content')
        print('image checks passed (only %s differs; checksums and CRC are valid)' % KEY_REL, flush=True)

        if not ks.exists():
            sp = {'pass': ['-storepass', val], 'env': ['-storepass:env', val], 'file': ['-storepass:file', val]}.get(scheme)
            if sp is None:
                die('--ks-pass must be pass:TEXT, env:VAR or file:PATH')
            run(['keytool', '-genkeypair', '-keystore', str(ks), '-storetype', 'PKCS12', *sp, '-alias', 'x11-personal', '-keyalg', 'RSA', '-keysize', '2048',
                 '-validity', '9000', '-dname', 'CN=My VOGE X11 build'])
            os.chmod(ks, 0o600)
            print('created keystore %s (keep it and its password: only this key can sign updates of your build)' % ks)
        print('building and signing the APK ...', flush=True)
        build_apk(src, new_image, td / 'unsigned.apk')
        run(['zipalign', '-f', '-p', '4', str(td / 'unsigned.apk'), str(td / 'aligned.apk')])
        run(['apksigner', 'sign', '--ks', str(ks), '--ks-pass', a.ks_pass, '--out', str(td / 'signed.apk'), str(td / 'aligned.apk')])
        ver = run(['apksigner', 'verify', '--print-certs', str(td / 'signed.apk')])
        run(['zipalign', '-c', '-p', '4', str(td / 'signed.apk')])
        with zipfile.ZipFile(td / 'signed.apk') as z:
            assert z.testzip() is None
            assert z.read(ASSET) == new_image and z.read('assets/MD5.txt').decode().startswith(md5(new_image))
        fd = os.open(out, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)      # O_EXCL: never overwrite or follow a link
        with os.fdopen(fd, 'wb') as f, open(td / 'signed.apk', 'rb') as g:
            shutil.copyfileobj(g, f, 1 << 20)
    fd = os.open(keyfile, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, 'w') as f:
        f.write(key + '\n')
    print()
    print('OK: %s (%d bytes)\n    SHA-256 %s\n    image SHA-256 %s' % (out, out.stat().st_size, sha256(out.read_bytes()), sha256(new_image)))
    print('Your diagnostics key is saved in %s (mode 0600). Keep it private. The output APK contains the key too (mode 0600): do not publish it.' % keyfile)
    print('Signer: ' + next((l.strip() for l in ver.splitlines() if 'certificate DN' in l), '?'))
    print('Next: uninstall the PUBLIC installer from the phone (different signature), install this APK, check the on-screen label as described in docs/INSTALL.*.md.')
    print('X11 ONLY - NOT FOR X15. Not tested on a real dashboard.')


if __name__ == '__main__':
    main()
