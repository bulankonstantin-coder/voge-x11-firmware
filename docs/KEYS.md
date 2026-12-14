# Ключи и диагностика · Keys and diagnostics · Claves y diagnóstico (r6g, public build)

> **r6g** · `personalize.py` принимает только APK r6g. В [M1](M1.md) личных ключей нет. Изменение образа нарушит проверку контрольной суммы.
>
> `personalize.py` accepts only r6g. [M1](M1.md) omits personal keys. Changing its image invalidates the package checksum.
>
> `personalize.py` solo acepta r6g. [M1](M1.md) no incluye claves personales. Modificar la imagen invalida la suma de comprobación.

> ## ⛔ ТОЛЬКО для VOGE X11 · НЕ для X15 · ONLY for the VOGE X11 · NOT for X15 · SOLO para el VOGE X11 · NO para X15

[Русский](#русский) · [English](#english) · [Español](#español) · [README](../README.md)

---

## Русский

### Коротко

- В **публичной сборке r6g нет ключей автора.** В образе прошивки ключи в трёх файлах заменены короткими текстами-заглушками: `diag/key` (ключ доступа к диагностике), `diag/apps-auth.key` и `diag/apps-sign.key` (служебные ключи менеджера приложений, который в r6g не запускается).
- Без ключа **служба диагностики на приборке не запускается**: она сразу завершается, порт 8877 не открывается. Остальное (меню, борта, сеть приборки, Android Auto) от неё не зависит.
- Нужна диагностика — подставьте **свой** ключ: инструмент [`tools/personalize.py`](../tools/personalize.py) собирает ваш собственный установщик из публичного APK. Это необязательно: для обычной работы прошивки диагностика не нужна.

### Что проверено, а что нет

- **Проверено на сервере автора:** (1) в публичном APK, в образе внутри него и в его файловой системе старых ключей нет (искали и текстом, и половинами, и в двоичном виде); (2) публичный образ отличается от сборки автора ровно этими тремя файлами и одним комментарием в скрипте `field/wifi-bb` (в нём был пример имени сети с суффиксом приборки автора, теперь `VOGE-xxxx`), контрольные суммы и CRC скрипта обновления пересчитаны и сходятся; (3) образ загружается под настоящим `init` приборки в лаборатории на сервере (35 проверок), охранник запуска и службы приложения стартуют как раньше, службы диагностики нет (сами экраны в лаборатории — заглушки); (4) настоящая программа диагностики в изолированной среде с заглушкой завершается (код 12), порт закрыт, а с ключом из 64 шестнадцатеричных знаков отвечает 401 без токена и с чужим токеном и 200 с верным.
- **Не проверено:** запись именно этой сборки в реальную приборку и её работа на мотоцикле. Инструмент подстановки ключа тоже на реальной приборке не проверялся.

### Что осталось в сборке и почему

- **Пароль сети приборки `88888888`** — заводской: он прописан в штатной прошивке и одинаков у всех VOGE. Эта сборка его не меняет (он нужен приборке и MOTO-HUB, вслепую менять его в образе нельзя). Считайте сеть приборки открытой для всех, кто рядом с мотоциклом при включённом зажигании.
- **Общий тестовый идентификатор** для приёмника Android Auto встроен в библиотеку меню и одинаков у всех копий этой сборки (используется только в оперативной памяти). Это не ключ доступа и не секрет; заводской идентификатор на этих приборках пуст (см. README), поэтому прошивка подставляет этот, и он не заменяется.
- **Подпись установщика** — публичный сертификат автора (`CN=VOGE Strelki, O=Bulan`); закрытая часть ключа подписи в репозиторий не входит.

### Включить диагностику со своим ключом (необязательно)

Нужно: Linux (или WSL), Python 3.8+, пакеты `squashfs-tools` (с поддержкой LZO), `zipalign`, `apksigner`, для создания ключа подписи — JDK (`keytool`). На Debian/Ubuntu: `sudo apt install squashfs-tools zipalign apksigner default-jdk-headless`.

1. Скачайте публичный `X11-16L-FINAL-r6g-public.apk` из [r6g](https://github.com/bulankonstantin-coder/voge-x11-firmware/releases/tag/r6g) и [`tools/personalize.py`](../tools/personalize.py).
2. Соберите свой установщик (лучше `auto` — ключ создаётся случайно; заданный вручную ключ — 64 строчных шестнадцатеричных знака — виден в списке процессов):

   ```
   python3 personalize.py X11-16L-FINAL-r6g-public.apk -o my-X11-r6g.apk --diag-key auto \
       --keystore my.jks --create-keystore --ks-pass pass:ВАШ_ПАРОЛЬ
   ```

   Пароль хранилища ключей — не короче 6 знаков; лучше `--ks-pass env:ИМЯ_ПЕРЕМЕННОЙ` или `file:путь`: `pass:` виден в списке процессов. Инструмент принимает только публичный APK (проверяет SHA-256 APK и образа в нём), меняет в образе один файл `diag/key`, пересчитывает контрольные суммы, проверяет, что больше ничего не изменилось, собирает APK и подписывает его **вашим** ключом. Рядом появится `my-X11-r6g.apk.diag-key.txt` с ключом (права 0600).
3. С телефона **удалите публичный установщик** (подпись другая, поверх не встанет) и установите `my-X11-r6g.apk`. Метка на экране та же: «X11 16L · r6g Лампы и шкала», внизу «ПРОШИВКА r6g». Дальше всё как в [инструкции](INSTALL.ru.md) (раздел 6).
4. После записи подключите телефон или компьютер к сети приборки `VOGE-5G-xxxx` (пароль `88888888`). Приборка в своей сети обычно `192.168.0.1` (смотрите «шлюз» в свойствах Wi-Fi); диагностика отвечает только клиентам из сети приборки (`192.168.0.x`, а также `192.168.137.1`):

   ```
   curl -H "Authorization: Bearer ВАШ_КЛЮЧ" http://192.168.0.1:8877/v1/status
   ```

   Доступны только запросы на чтение: `status`, `logs`, `network`, `ports`, `processes`, `config`, `vendor`, `raw`, `keys` (`keys` — журнал нажатий кнопок, не ключи). Без верного ключа ответ — 401.

### Важно про ключ

- Ключ — как пароль: не публикуйте его, не присылайте в Issues. Он идёт по HTTP открытым текстом в сети с общеизвестным паролем: его может перехватить любой, кто рядом. Собранный `my-X11-r6g.apk` тоже содержит ваш ключ — не выкладывайте и его. В журналах приборки бывают MAC-адреса и имена сетей: перед публикацией замажьте лишнее.
- Сменить ключ без новой записи прошивки нельзя. Потеряли ключ — соберите установщик заново с новым.
- Откат `X11-49-Stock-ROLLBACK.apk` подписан ключом автора: если на телефоне стоит ваш установщик, сначала удалите его.
- Сохраните `my.jks` и пароль: без них вы не сможете собрать обновление, которое встанет поверх вашего установщика.
- Инструмент **не** меняет пароль сети приборки и идентификатор Android Auto, ничего не отправляет и не прошивает: запись делаете вы сами, как обычно.
- Всё — экспериментальное и без гарантий; на ваш риск. **Только X11.**

---

## English

### In short

- The **public r6g build contains none of the author's keys.** In the firmware image the keys in three files were replaced by short placeholder texts: `diag/key` (the diagnostics access key), `diag/apps-auth.key` and `diag/apps-sign.key` (service keys of an app manager that does not run in r6g).
- Without a key **the diagnostics service on the dashboard does not start**: it exits at once and port 8877 is never opened. Nothing else (menu, side bands, the dashboard network, Android Auto) depends on it.
- If you want diagnostics, put in **your own** key: [`tools/personalize.py`](../tools/personalize.py) builds your own installer from the public APK. It is optional: the firmware works without diagnostics.

### What was checked and what was not

- **Checked on the author's server:** (1) the old keys are not in the public APK, in the image inside it, or in its file system (searched as text, as halves and as raw bytes); (2) the public image differs from the author's build in exactly these three files and one comment in the `field/wifi-bb` script (it held an example network name with the author's dashboard suffix, now `VOGE-xxxx`), and the checksums and the update script's CRC are recomputed and consistent; (3) the image boots under the dashboard's real `init` in a lab on the server (35 checks), the start-up guard and the application services start as before, the diagnostics service does not (the screens in the lab are stand-ins); (4) the real diagnostics program in an isolated environment exits (code 12) with the placeholder and the port stays closed; with a 64-hex-character key it answers 401 without a token and for a wrong token, and 200 for the right one.
- **Not checked:** flashing this build into a real dashboard and running it on a motorcycle. The key tool has not been tried on a real dashboard either.

### What is still in the build, and why

- **The dashboard network password `88888888`** is the factory one: it is in the stock firmware and is the same on every VOGE. This build does not change it (the dashboard and MOTO-HUB need it; changing it blindly inside the image is not safe). Treat the dashboard network as open to anyone near the motorcycle while the ignition is on.
- **A shared test identifier** for the Android Auto receiver is built into the menu library and is the same in every copy of this build (used in RAM only). It is not an access key and not a secret; the factory identifier on these dashboards is empty (see the README), so the firmware supplies this one, and it is not replaced.
- **The installer's signature** is the author's public certificate (`CN=VOGE Strelki, O=Bulan`); the private signing key is not in the repository.

### Turn diagnostics on with your own key (optional)

You need: Linux (or WSL), Python 3.8+, the packages `squashfs-tools` (with LZO), `zipalign`, `apksigner`, and a JDK (`keytool`) to create a signing key. On Debian/Ubuntu: `sudo apt install squashfs-tools zipalign apksigner default-jdk-headless`.

1. Download the public `X11-16L-FINAL-r6g-public.apk` from [r6g](https://github.com/bulankonstantin-coder/voge-x11-firmware/releases/tag/r6g) and [`tools/personalize.py`](../tools/personalize.py).
2. Build your own installer (better `auto`, a random key; a key you type yourself — 64 lowercase hex characters — is visible in the process list):

   ```
   python3 personalize.py X11-16L-FINAL-r6g-public.apk -o my-X11-r6g.apk --diag-key auto \
       --keystore my.jks --create-keystore --ks-pass pass:YOUR_PASSWORD
   ```

   The keystore password must be at least 6 characters; prefer `--ks-pass env:VARIABLE` or `file:PATH`: `pass:` is visible in the process list. The tool accepts only the public APK (it checks the SHA-256 of the APK and of the image inside), changes one file in the image (`diag/key`), recomputes the checksums, verifies that nothing else changed, builds the APK and signs it with **your** key. Next to it you get `my-X11-r6g.apk.diag-key.txt` with the key (mode 0600).
3. **Uninstall the public installer** from the phone (the signature differs, it cannot be updated in place) and install `my-X11-r6g.apk`. The on-screen label is the same: "X11 16L · r6g Лампы и шкала", "ПРОШИВКА r6g" at the bottom. Then follow the [guide](INSTALL.en.md) (section 6).
4. After flashing, connect a phone or computer to the dashboard network `VOGE-5G-xxxx` (password `88888888`). The dashboard is usually `192.168.0.1` in its own network (see the "gateway" in the Wi-Fi details); diagnostics answers only clients in the dashboard network (`192.168.0.x`, and also `192.168.137.1`):

   ```
   curl -H "Authorization: Bearer YOUR_KEY" http://192.168.0.1:8877/v1/status
   ```

   Read-only requests only: `status`, `logs`, `network`, `ports`, `processes`, `config`, `vendor`, `raw`, `keys` (`keys` is the button-press log, not keys). Without the right key the answer is 401.

### About the key

- Treat the key like a password: do not publish it or send it in Issues. It travels over plain HTTP in a network whose password is public: anyone nearby can capture it. The `my-X11-r6g.apk` you build also contains your key — do not publish it either. Dashboard logs can contain MAC addresses and network names — blur them before posting.
- The key cannot be changed without flashing a new firmware. If you lose it, build the installer again with a new one.
- The rollback `X11-49-Stock-ROLLBACK.apk` is signed with the author's key: if your own installer is on the phone, uninstall it first.
- Keep `my.jks` and its password: without them you cannot build an update that installs over your installer.
- The tool does **not** change the dashboard network password or the Android Auto identifier, sends nothing and flashes nothing: you do the flashing yourself, as usual.
- Everything is experimental and without warranty; at your own risk. **X11 only.**

---

## Español

### En breve

- La **compilación pública r6g no lleva ninguna clave del autor.** En la imagen del firmware las claves de tres archivos se han sustituido por textos cortos: `diag/key` (la clave de acceso al diagnóstico), `diag/apps-auth.key` y `diag/apps-sign.key` (claves de servicio de un gestor de aplicaciones que en r6g no se ejecuta).
- Sin clave, **el servicio de diagnóstico del cuadro no arranca**: termina enseguida y el puerto 8877 no se abre. Nada más (menú, bandas laterales, la red del cuadro, Android Auto) depende de él.
- Si quieres diagnóstico, pon **tu propia** clave: [`tools/personalize.py`](../tools/personalize.py) construye tu propio instalador a partir del APK público. Es opcional: el firmware funciona sin diagnóstico.

### Qué se ha comprobado y qué no

- **Comprobado en el servidor del autor:** (1) las claves antiguas no están en el APK público, en la imagen que lleva dentro ni en su sistema de archivos (buscadas como texto, por mitades y en bytes crudos); (2) la imagen pública se diferencia de la compilación del autor exactamente en esos tres archivos y un comentario del script `field/wifi-bb` (contenía un ejemplo de nombre de red con el sufijo del cuadro del autor, ahora `VOGE-xxxx`), y las sumas de comprobación y el CRC del script de actualización están recalculados y son coherentes; (3) la imagen arranca bajo el `init` real del cuadro en un laboratorio del servidor (35 comprobaciones), el guardián de arranque y los servicios de la aplicación arrancan como antes y el servicio de diagnóstico no (las pantallas en el laboratorio son sustitutos); (4) el programa de diagnóstico real, en un entorno aislado, termina (código 12) con el texto de sustitución y el puerto sigue cerrado; con una clave de 64 caracteres hexadecimales responde 401 sin token y con un token erróneo, y 200 con el correcto.
- **Sin comprobar:** grabar esta compilación en un cuadro real y su funcionamiento en la moto. La herramienta de la clave tampoco se ha probado en un cuadro real.

### Qué sigue en la compilación y por qué

- **La contraseña de la red del cuadro `88888888`** es la de fábrica: está en el firmware original y es igual en todas las VOGE. Esta compilación no la cambia (la necesitan el cuadro y MOTO-HUB; cambiarla a ciegas dentro de la imagen no es seguro). Considera la red del cuadro abierta a cualquiera cerca de la moto con el contacto puesto.
- **Un identificador de prueba compartido** para el receptor de Android Auto está integrado en la biblioteca del menú y es el mismo en todas las copias de esta compilación (solo se usa en la RAM). No es una clave de acceso ni un secreto; el identificador de fábrica en estos cuadros está vacío (ver el README), por eso el firmware aporta este, y no se sustituye.
- **La firma del instalador** es el certificado público del autor (`CN=VOGE Strelki, O=Bulan`); la clave privada de firma no está en el repositorio.

### Activar el diagnóstico con tu propia clave (opcional)

Necesitas: Linux (o WSL), Python 3.8+, los paquetes `squashfs-tools` (con LZO), `zipalign`, `apksigner` y un JDK (`keytool`) para crear una clave de firma. En Debian/Ubuntu: `sudo apt install squashfs-tools zipalign apksigner default-jdk-headless`.

1. Descarga el `X11-16L-FINAL-r6g-public.apk` público de [r6g](https://github.com/bulankonstantin-coder/voge-x11-firmware/releases/tag/r6g) y [`tools/personalize.py`](../tools/personalize.py).
2. Construye tu propio instalador (mejor `auto`, una clave aleatoria; una clave escrita a mano —64 caracteres hexadecimales en minúsculas— se ve en la lista de procesos):

   ```
   python3 personalize.py X11-16L-FINAL-r6g-public.apk -o my-X11-r6g.apk --diag-key auto \
       --keystore my.jks --create-keystore --ks-pass pass:TU_CONTRASEÑA
   ```

   La contraseña del almacén de claves debe tener al menos 6 caracteres; mejor `--ks-pass env:VARIABLE` o `file:RUTA`: `pass:` se ve en la lista de procesos. La herramienta solo acepta el APK público (comprueba el SHA-256 del APK y de la imagen que lleva dentro), cambia un archivo de la imagen (`diag/key`), recalcula las sumas de comprobación, verifica que nada más ha cambiado, construye el APK y lo firma con **tu** clave. Al lado aparece `my-X11-r6g.apk.diag-key.txt` con la clave (permisos 0600).
3. **Desinstala el instalador público** del móvil (la firma es distinta y no se puede actualizar encima) e instala `my-X11-r6g.apk`. La etiqueta en pantalla es la misma: «X11 16L · r6g Лампы и шкала», abajo «ПРОШИВКА r6g». Después sigue la [guía](INSTALL.es.md) (sección 6).
4. Tras grabar, conecta un móvil u ordenador a la red del cuadro `VOGE-5G-xxxx` (contraseña `88888888`). El cuadro suele ser `192.168.0.1` en su red (mira la «puerta de enlace» en los detalles del Wi-Fi); el diagnóstico solo responde a clientes de la red del cuadro (`192.168.0.x`, y también `192.168.137.1`):

   ```
   curl -H "Authorization: Bearer TU_CLAVE" http://192.168.0.1:8877/v1/status
   ```

   Solo peticiones de lectura: `status`, `logs`, `network`, `ports`, `processes`, `config`, `vendor`, `raw`, `keys` (`keys` es el registro de pulsaciones de botones, no claves). Sin la clave correcta la respuesta es 401.

### Sobre la clave

- Trata la clave como una contraseña: no la publiques ni la envíes en Issues. Viaja por HTTP en texto claro en una red cuya contraseña es pública: cualquiera cerca puede capturarla. El `my-X11-r6g.apk` que construyes también contiene tu clave: tampoco lo publiques. Los registros del cuadro pueden contener direcciones MAC y nombres de red: tápalos antes de publicarlos.
- La clave no se puede cambiar sin grabar un firmware nuevo. Si la pierdes, construye el instalador otra vez con una nueva.
- La restauración `X11-49-Stock-ROLLBACK.apk` está firmada con la clave del autor: si tienes tu propio instalador en el móvil, desinstálalo primero.
- Guarda `my.jks` y su contraseña: sin ellos no podrás construir una actualización que se instale encima de tu instalador.
- La herramienta **no** cambia la contraseña de la red del cuadro ni el identificador de Android Auto, no envía nada y no graba nada: la grabación la haces tú, como siempre.
- Todo es experimental y sin garantía; bajo tu responsabilidad. **Solo X11.**
