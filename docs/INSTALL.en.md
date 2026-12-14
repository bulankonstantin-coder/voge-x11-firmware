# Installing the VOGE X11 r6g firmware — step by step

> **r6g only.** [M1](M1.md#english) includes a separate MCU image and two confirmations. Do not apply these installation, restart or rollback steps to M1.

[Русский](INSTALL.ru.md) · [Español](INSTALL.es.md) · [README](../README.md)

> ## ⛔ ONLY for the VOGE X11 with factory software 4.9. NOT for X15
> This is not firmware for the X15 or for any other dashboard. Flashing it onto the wrong dashboard can leave it unusable. If in doubt, stop and ask in [Issues](../../../issues).

Unofficial, experimental project; everything is at your own risk. Allow about 2 hours the first time; the flashing itself takes up to 15 minutes.

## 0. Read this before you start

- Do everything with the motorcycle **parked** and the battery charged (if it has not been started for a long time, connect a maintenance charger). Never test anything while riding. Do not rely on MOTO-HUB as your only navigation.
- You can go back to the factory firmware (section 10), but the **factory boot animation and logo are not restored**. Download the rollback file **before** you start.
- **The rollback has been checked only as a package and has not been verified on a real dashboard (there is no confirmation of it being run on hardware); the emergency exit with four quick ignition cycles is also not confirmed on hardware with this build.** Start only if you are prepared for the possibility that the dashboard may need to be recovered by flashing again or by an official service.
- If anything does not match this guide — **stop**: take a photo, do not repeat steps "to see if it works", and describe the situation in Issues (section 12).
- r6g has not been fully verified on a real dashboard — see "Known issues" in the [README](../README.md#known-issues-and-what-is-not-verified). This exact public build has not been run on a real dashboard: it differs from the r6g the author ran only in three key files and one comment in the `field/wifi-bb` script ([KEYS.md](KEYS.md)).

## 1. What you need

- An **X11 dashboard with factory software 4.9**.
- A phone running **Android 14 or newer** (required by MOTO-HUB 1.0.3) with 5 GHz Wi-Fi and Android Auto (built in from Android 10; update it from Google Play). Check the Android version in Settings → About phone. An iPhone will not work.
- Internet to download everything beforehand (about 220 MB): during flashing the phone's Wi-Fi is busy with the dashboard.
- The motorcycle parked, with access to the ignition and a charged battery. Keep a phone charger at hand: the phone screen must stay on during flashing.

## 2. Files

| File | What it is |
| --- | --- |
| `X11-16L-FINAL-r6g-public.apk` (75.8 MB) | the app that writes the r6g firmware to the dashboard (the "installer") |
| `X11-49-Stock-ROLLBACK.apk` (76.6 MB) | rollback to the factory firmware. Download it now, even if you never use it |
| `voge900-MOTOHUB-1.0.3.apk` (66.9 MB) | MOTO-HUB: connects the phone to the dashboard and shows Android Auto on its screen. [Release page on GitHub](https://github.com/vuzasyanin/voge900-MOTOHUB/releases/tag/1.0.3) (download the `.apk` under Assets, not the source code) |

The first two files are in this repository's [r6g](https://github.com/bulankonstantin-coder/voge-x11-firmware/releases/tag/r6g). Checksums are in section 13 and in `SHA256SUMS.txt`.

## 3. Check your dashboard (stop conditions)

1. Switch the ignition on and open the version screen on the dashboard ("My motorcycle" / "My vehicle"): the **HW, OS, HMI and MCU** lines and the mileage. If you cannot find this screen, stop and ask; do not guess.
2. Take a photo of it. An X11 with factory software 4.9 shows **X11** in the OS, HMI and MCU names and **V4.9** for the HMI. Example: HW `SS621-L8`, OS `SS621X11-OS-V2.3.2`, HMI `SS621X11-HMI-V4.9`.
3. If any line says **X15** (for example HMI `SS621X15-HMI-V1.8`), if the HMI is not `V4.9`, or you are not sure — **stop**: this firmware is not for your dashboard.
4. There is one more check in the app during flashing: the **SYSTEM** row must also show **4.9**.

## 4. Prepare the phone

1. Turn **VPN** off (Settings → Network & internet → VPN): it interferes with the connection to the dashboard.
2. If the factory app **"Sansan Dashboard Assistant"** is installed, uninstall it: our app has a different signature and cannot be installed over it.
3. When you open an APK, Android asks for the "Install unknown apps" permission for the app you opened it from (browser, Files, Drive) — allow it. If Play Protect warns you, choose "Install anyway".
4. Install the firmware APK and MOTO-HUB. (You can revoke the permission afterwards.)
5. Open the firmware app and **check its label** — this is part of the protection against mistakes:
   - the app name on the phone: "X11 16L · r6g Лампы и шкала" (the Russian words are normal: "lamps and scale");
   - at the top an orange plate with a big **"X11"** and a black bar **"ТОЛЬКО X11 · НЕ ДЛЯ X15"** (it means "X11 ONLY · NOT FOR X15");
   - at the bottom a black plate with yellow **"ПРОШИВКА r6g"** ("FIRMWARE r6g").

   If the colour, the text or the model do not match — **flash nothing**.
6. Disable battery saving for this app, set the screen timeout to 10 minutes or more, and put the phone on charge.

## 5. The phone's hotspot

For flashing, the dashboard connects to your phone, not the other way round: the phone creates a Wi-Fi network (hotspot / tethering) and the dashboard looks for it.

First read the name. With the ignition on, open the **Account** screen of the dashboard's factory menu (the same one the official app uses for updates; the name of the screen and of the menu items may depend on the dashboard language; if you cannot find it, stop and ask). It shows a name like `VOGE-ab12`: after the hyphen there are 4 characters, **lowercase** letters and digits.

Then on the phone (Settings → Connections / Network & internet → Hotspot; names depend on the brand):

| Setting | Value |
| --- | --- |
| Network name | `VOGE-xxxx` — **exactly as on the dashboard, letter for letter** (`Voge-AB12` will not work) |
| Password | `88888888` (eight eights) |
| Security | **WPA2** (WPA2-Personal / WPA2-PSK). Not WPA3, not "WPA2/WPA3", not an open network |
| Band | **2.4 GHz**, not 5 GHz (on a Pixel turn on "Maximize compatibility") |
| Auto turn-off | off (and the hotspot's power saving off) |
| Other | phone Wi-Fi as a client off · VPN off · MOTO-HUB closed |

Leave the hotspot on from now on.

## 6. Flash the firmware

> **While flashing:** do not switch the ignition off, do not close the app, do not disconnect the phone, do not use other apps. If the app shows an error or the dashboard does something odd — **do not repeat or switch anything off**: photograph both screens and describe it in Issues.

1. Motorcycle parked, ignition on, phone charging with the screen on, hotspot on.
2. On the dashboard, stay on the factory **Account** screen (if our r6f/r6g is already installed, see 6.1). Press nothing else on it.
3. Open the firmware app on the phone (Account screen). Within a few seconds (up to 3 minutes) a line **"IP … is connected"** and a **"SYSTEM"** row with the version appear.
   - **SYSTEM must say 4.9.** If not, do not continue.
   - Only **OS** should be selected in r6g. If you see an MCU row, stop and verify the APK before transfer.
   - If it does not connect within 3 minutes: do not reboot anything. Check the name (lowercase), the password, 2.4 GHz and that the hotspot is on. Photograph the dashboard screen and the hotspot screen on the phone (it shows how many devices are connected).
4. Tap the upload icon in the app and choose **`GEMINI_PACK_16L_FINAL_R6G.BIN`**. A prompt appears on the dashboard (for example "Please check the dashboard upgrade") — confirm with **"Ok"**.
5. Wait **up to 15 minutes**. The dashboard restarts by itself when it finishes.
6. The first boot after flashing can take longer than usual: the firmware contains a one-time Wi-Fi driver trial (a driver from another dashboard model is tried once, then the standard one is used). Wait up to 5 minutes.
7. When the normal screen appears, **switch the ignition off, wait a minute and switch it on**. That is the second, "real" boot: do your testing from this boot on.

**If something goes wrong.** If the app shows an error, leave the ignition and the connection as they are, photograph both screens and describe what happened. While the dashboard is writing or restarting, or if you do not know how the write ended, **starting the flashing again is dangerous**. After the normal screen is back and the cause is known, one more attempt at most is allowed. If there is no normal screen 5 minutes after the automatic restart, switch the ignition off and on once; if that does not help, flash nothing more, photograph the screen and describe it in Issues.

### 6.1. Updating from r6f to r6g or reinstalling r6g

If our firmware is already on the dashboard, it does not look for the phone's hotspot after switching on. Wait about 15 seconds after switching the ignition on, open the ↑ menu (section 9) → the **"Firmware"** tab (four ↑ presses from "Road") → wait 5 seconds without pressing anything (on a remote with ENT, press ENT) until "CLUSTER STATUS" shows **CONNECTED** (up to 3 minutes). Continue from step 3. If the ↑ menu does not open, do four quick ignition cycles (section 10): the factory screen opens and the dashboard finds your hotspot by itself.

## 7. After flashing

- The dashboard now **always** broadcasts its own network `VOGE-5G-xxxx` (password `88888888`) while the ignition is on. **Turn off the phone's hotspot** — it is no longer needed.
- Quick check: switch the ignition off for a minute, switch it on, touch nothing, and after 15–20 seconds (a guideline: the exact time has not been measured on a real dashboard) look for Wi-Fi networks on the phone: `VOGE-5G-xxxx` must appear.
- **Security.** The factory password is the same on every VOGE: while the ignition is on, anyone near the motorcycle who knows it can join the dashboard's network.
- **Diagnostics.** The diagnostics service (port 8877) is off in the public build: there is no key in the image. How to turn it on with your own key (optional) is in [KEYS.md](KEYS.md).
- **Language.** The new texts (↑ menu, side bands, ↓ page, range label) follow the language in the dashboard's own settings: Russian → Russian, Spanish → Spanish, anything else → English (language recognition has not been verified on a real dashboard yet). Change the language in the dashboard's original settings; nothing needs to be flashed again.

## 8. MOTO-HUB: Android Auto on the dashboard

1. Open MOTO-HUB and grant the permissions it asks for (Nearby devices, Location, Notifications). If the official CFMOTO MotoPlay / EasyConn apps are installed, force-stop them in Settings → Apps (they can hold the connection to the dashboard).
2. Garage → Add motorcycle → **"No QR? Connect manually"** (MANUAL SETUP):
   - Wi-Fi network name (SSID): `VOGE-5G-xxxx` (the same four characters as before);
   - Wi-Fi password: `88888888`;
   - MODE: **Access point** (not "Auto" and not "Wi-Fi Direct (P2P)");
   - "Finish & save".
3. Picture settings (once, with the motorcycle parked):
   - Garage → your motorcycle → **"TFT Safe Margins"**: Top 0, Bottom 0, **Left 100, Right 73**;
   - Settings → Android Auto → **"ANDROID AUTO CONTENT INSETS" → Manual**;
   - Garage → your motorcycle → **"Android Auto Display" → "Fill and crop" (CROP)** — not "Fit" and not "Stretch";
   - Settings → Android Auto → **"RESOLUTION" → Auto** (or "Landscape 800 x 480"), not "Landscape 1280 x 720";
   - for the first test, turn off auto-connect on app start ("Auto-connect on launch" / "Start on connect").

   Names may differ a little between versions. **Change the margins before connecting**: Android Auto learns them when the session starts.
4. Connect the phone to the network `VOGE-5G-xxxx` (Settings → Wi-Fi, or accept the Android prompt from MOTO-HUB). If the phone says "no internet", stay connected.
5. On the dashboard press **↓** (the Android Auto page). Until MOTO-HUB is connected you will see the hint with the network name and password instead of a black screen.
6. In MOTO-HUB start the connection (the "Connect" button or the equivalent on the main screen) and wait for "T-Box connected"; Android Auto starts by itself within a couple of seconds and the hint should disappear (if it stays over the picture, that is not dangerous: exit with the left button and press ↓ again).

**If Android Auto does not start.** Android Auto 17.4 closed the normal path. In the Android Auto app itself, scroll to the bottom and tap "Version" 10 times → the developer settings appear → turn on **"Add new cars to Android Auto"** (in older versions "Unknown sources") → the ⋮ menu at the top right → **"Start head unit server"** → go back to MOTO-HUB and start Android Auto. Repeat after every phone restart.

**If the picture is cut off at the edges, squashed or has black bars:** check "Android Auto Display = CROP", margins 0/0/100/73 and "Manual"; stop and start "Start head unit server" again and reconnect. If the interface still runs under the bands, increase Left/Right (for example 115/88): a black gap appears next to the bands.

## 9. Tests (always with the motorcycle PARKED)

Take photos in good light, the whole screen, no glare. Never test while riding. The expected results are guidelines: some items have not been verified on a real dashboard with this build (see the README).

| # | What you do | What should happen |
| --- | --- | --- |
| 1 | **Network always on.** Ignition off for a minute, on, touch nothing | after roughly 15–20 s the network `VOGE-5G-xxxx` is visible in the phone's Wi-Fi list |
| 2 | **↓ without a phone.** Close MOTO-HUB, disconnect the phone from the dashboard network, press ↓ | instead of a black screen: network name, password and state ("NETWORK IS ON"); the side bands show speed, RPM and lamps |
| 3 | **Connection.** Connect the phone to the network, open MOTO-HUB, connect | the hint disappears and Android Auto is shown; note how many seconds it took and whether any text stays over the picture |
| 4 | **Left button.** With Android Auto on screen, press the left button on the handlebar | the network does not disappear; ↓ brings the picture back (MOTO-HUB reconnects it — the stream stops when you switch back to the gauges — this is known behaviour) |
| 5 | **RPM scale (right band).** Engine running (outdoors only, in neutral), Android Auto on screen | the unlit part of each section is shaded up to the right edge of the strip, only the lit part is bright |
| 6 | **ABS and TCS (left band).** Motorcycle parked | the ABS and TCS icons blink together about once a second; the other icons and the lamp area do not jump |
| 7 | **Two rows of lamps.** Switch on the high beam (and the fog light if fitted), then a turn signal | up to four icons without "+N"; with a turn signal on, the upper row is given to the arrow and the icons sit in the lower row |
| 8 | **↑ menu.** On the main gauge page (not on the Android Auto page) press ↑ briefly | the menu opens (the "Road" tab); if it does not, note the situation and attach a photo (the menu may not open — a known issue) |
| 9 | **Language.** Change the language in the dashboard's own settings | the menu, bands, ↓ page and range label change language; check that no letters are cut off |

### How to use the ↑ menu

- The menu opens on the **main gauge page** (page 3 or 6) while the motorcycle is stationary and there is no phone call. Wait about 15 seconds after switching the ignition on: right after start-up the firmware is not ready yet. On the Android Auto page ↑ does nothing — exit it with the left button first.
- Each ↑ press inside the menu moves to the next tab in a loop: **Road → Engine → Faults → Trip → Firmware → Hotspot → Reset → Road…** (in Russian: Дорога, Двигатель, Ошибки, Поездка, Прошивка, Раздача, Сброс).
- **Be careful with the last three tabs.** Go through them by pressing ↑ without pausing: 5 seconds on "Firmware" — the dashboard switches its own network off and starts looking for your hotspot; 5 seconds on "Hotspot" — it switches its own network back on; 10 seconds on "Reset" — it closes our screen until the ignition is switched off. (On remotes with an ENT button, the choice is made with ENT, not by time.) The "Hotspot" tab means the dashboard's own network, not your phone's hotspot.
- **Do not press ↓ on the "Firmware" tab** (that is Android Auto and the dashboard's own network).
- To close the menu: wait (it closes by itself after 30 seconds; on "Firmware" and "Hotspot" after 10 minutes) or press ↓ on the "Road" tab. It also closes as soon as the motorcycle starts moving.
- The "Engine" and "Faults" tabs say "Needs 16L MCU firmware: the stock MCU cannot query the ECU". That is normal: MCU firmware is not part of this release.

## 10. Rollback and emergency exit

> **Neither the r6g rollback APK nor quick ignition cycles can restore the instrument cluster MCU.**

### Rollback to the factory firmware

1. Install `X11-49-Stock-ROLLBACK.apk`. It replaces the r6g app of the public build (same app, same signature). If you installed **your own** installer ([KEYS.md](KEYS.md)), its signature differs: uninstall it from the phone first. Its name is "X11 · ОТКАТ на заводскую" ("rollback to factory") with a red plate "ОТКАТ НА ЗАВОДСКУЮ" at the bottom.
2. Create the hotspot `VOGE-xxxx` again (section 5).
3. On the dashboard with our firmware: **↑** → the **"Firmware"** tab → wait 5 seconds without pressing anything (on a remote with ENT, press ENT) until the status is **CONNECTED**. Another way: the **"Reset"** tab (countdown "EXIT IN 10 s"; during the first minute after switching on it says "PLEASE WAIT") → the dashboard returns to the factory screen → "Account". If the ↑ menu does not open, use four quick ignition cycles (below).
4. Flash as in section 6 (SYSTEM → OS row → upload icon → "Ok" on the dashboard → up to 15 minutes). In the rollback app choose the file it offers (it is named `GEMINI_PACK.BIN` there).

The rollback restores the factory system and interface partitions. **It does not restore the boot animation and logo**: the factory animation will not come back; according to the code this does not affect operation (not verified on a motorcycle). **The rollback itself has been checked as a package but has not been verified on a real dashboard.**

### Emergency exit: the dashboard screen does not respond

**Four quick ignition cycles:** switch the ignition on and off four times in a row, letting the dashboard run for **less than 45 seconds** each time; on the fifth switch-on the factory screen opens (same hotspot). Use it only if our screen does not respond at all: afterwards the r6g screen **will not return until the next build** (each build has its own counter). To leave our screen without using up this option, use the "Reset" tab of the ↑ menu. Switch the ignition off right after the main screen appears: if any one of the cycles lasts longer than 45 seconds, the count starts again. **This procedure has not been confirmed on a real dashboard with our build** (in one early attempt on another build it did not work, probably for this reason).

## 11. Common problems

| Symptom | What to do |
| --- | --- |
| The app does not install ("app not installed") | almost certainly another app with the same package name is installed (for example "Sansan Dashboard Assistant"): uninstall it and install again |
| The dashboard does not connect to the hotspot | name (lowercase), password `88888888`, WPA2, 2.4 GHz, phone Wi-Fi off, VPN off, auto turn-off disabled. Wait up to 3 minutes. Photos of the dashboard screen and the hotspot screen → Issues |
| No `VOGE-5G-xxxx` network after flashing | wait a minute; open ↑ menu → "Hotspot" tab: the state shows whether the network is on, off, "Wi-Fi BLOCKED BY MCU" or "NO DATA". If you chose "Firmware", the network is off on purpose: go back to "Hotspot" or press ↓. Photo → Issues |
| The ↑ menu does not open | not dangerous. Note the situation (engine, gear, phone connected or not), attach a photo. Fallback: four quick ignition cycles (section 10): they open the factory screen, but our screen will not return until the next build |
| The hint stays over the Android Auto picture or the window flickers | not dangerous: exit with the left button and press ↓ again. Photo and time → Issues |
| Odd or empty screen | switch the ignition off, wait for the screen to go dark, switch it on: the next boot is usually normal |
| The Android Auto picture is cut off / squashed / has black bars | see the end of section 8 |
| Texts in the wrong language | they follow the dashboard's own language setting (Russian → Russian, Spanish → Spanish, others → English) |

## 12. How to report a problem

Open an [Issue](https://github.com/bulankonstantin-coder/voge-x11-firmware/issues/new/choose) with the template. Attach: a photo of the version screen **before** flashing (it shows the dashboard is an X11); the firmware version (`r6g`); the phone model, Android and Android Auto versions; the MOTO-HUB log (Settings → Diagnostics → Application logs → Share); photos or video of the screen, what you did and when. Blur MAC addresses, serial numbers and network names before posting if you do not want to show them. Reports without confirmation that the dashboard is an **X11**, not an X15, are not handled.

## 13. Checksums (SHA-256)

Compare your file with this table (an app such as "Hash Droid" on the phone, or `sha256sum` on a computer). The current list is `SHA256SUMS.txt` in the repository root.

| File | Size, bytes | SHA-256 |
| --- | ---: | --- |
| `X11-16L-FINAL-r6g-public.apk` | 75,751,458 | `f7fb198eb878d093541eaa3fb691a9c123835d4ed568fd1fa4a7c477ad57d6b4` |
| `X11-49-Stock-ROLLBACK.apk` | 76,570,644 | `a60d307dac6250d9bceb1bb928d16fcac0f8b108e5c01c3fa3aebebcb58e8b1d` |
| `voge900-MOTOHUB-1.0.3.apk` (someone else's project) | 66,869,596 | `f9cd6827bf17fe0b1f12a927e6b9da52076d3413777cea648237d530fb456db5` |

The image inside the firmware APK (`GEMINI_PACK_16L_FINAL_R6G.BIN`): 78,865,408 bytes, SHA-256 `884896900f761e5360f8a0d5726a23d28c8a4a4f42a3a1572ee5db9b7649d9b8`.
