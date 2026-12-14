# VOGE X11 · Android Auto · M1 / r6g

> ## ⛔ ТОЛЬКО ДЛЯ ПРИБОРКИ VOGE X11 · НЕ ДЛЯ X15
> ## ⛔ ONLY for the VOGE X11 dashboard · NOT for X15
> ## ⛔ SOLO para el cuadro VOGE X11 · NO para X15

| [M1 · MCU + OS · TEST](https://github.com/bulankonstantin-coder/voge-x11-firmware/releases/tag/m1) | [r6g · OS](https://github.com/bulankonstantin-coder/voge-x11-firmware/releases/tag/r6g) |
| --- | --- |
| **RU** · Только стенд. X11 с HMI 4.9 и MCU v16. Меню ↑ и шкала топлива. **Откат экрана не восстанавливает MCU.** [Проверка без записи](docs/M1.md#русский) | Только система экрана. [Инструкция r6g](docs/INSTALL.ru.md) |
| **EN** · Bench only. X11 with HMI 4.9 and MCU v16. ↑ menu and fuel gauge. **Display rollback cannot restore the MCU.** [Check without writing](docs/M1.md#english) | Display system only. [r6g guide](docs/INSTALL.en.md) |
| **ES** · Solo banco de pruebas. X11 con HMI 4.9 y MCU v16. Menú ↑ e indicador de combustible. **Restaurar la pantalla no recupera el MCU.** [Comprobar sin grabar](docs/M1.md#español) | Solo sistema de la pantalla. [Guía de r6g](docs/INSTALL.es.md) |

> **RU.** Прошивка сделана и проверялась **только для приборки VOGE X11 с заводской версией 4.9 (HMI V4.9)**. Это **не прошивка для X15** и не для любой другой приборки или модели. Запись её на X15 или на другую приборку может сделать приборку неработоспособной, восстановление не гарантируется. Если на экране версий («Мой мотоцикл» / «My vehicle») в строках OS, HMI или MCU есть `X15`, или HMI не `V4.9`, или вы просто не уверены — **не ставьте** и спросите в [Issues](../../issues).
>
> **EN.** This firmware was built and tested **only for the VOGE X11 dashboard with factory software 4.9 (HMI V4.9)**. It is **not firmware for the X15** and not for any other dashboard or model. Flashing it onto an X15 or any other unit can leave the dashboard unusable, and recovery is not guaranteed. If the version screen ("My motorcycle" / "My vehicle") shows `X15` in the OS, HMI or MCU line, or the HMI is not `V4.9`, or you are simply not sure — **do not install it** and ask in [Issues](../../issues).
>
> **ES.** Este firmware se ha hecho y probado **solo para el cuadro VOGE X11 con la versión de fábrica 4.9 (HMI V4.9)**. **No es un firmware para el X15** ni para ningún otro cuadro o modelo. Grabarlo en un X15 o en otro cuadro puede dejarlo inservible y la recuperación no está garantizada. Si en la pantalla de versiones («My motorcycle» / «My vehicle») las líneas OS, HMI o MCU ponen `X15`, o el HMI no es `V4.9`, o simplemente no estás seguro, **no lo instales** y pregunta en [Issues](../../issues).

Неофициальный экспериментальный проект: не связан с VOGE, Loncin и производителем приборки; использование на ваш риск, без гарантий. · Unofficial experimental project: not affiliated with VOGE, Loncin or the dashboard manufacturer; use at your own risk, no warranty. · Proyecto experimental no oficial: sin relación con VOGE, Loncin ni el fabricante del cuadro; úsalo bajo tu responsabilidad, sin garantía.

[Русский](#русский) · [English](#english) · [Español](#español) · [M1](docs/M1.md) · [r6g · RU](docs/INSTALL.ru.md) · [r6g · EN](docs/INSTALL.en.md) · [r6g · ES](docs/INSTALL.es.md) · [r6g · Keys](docs/KEYS.md) · [NOTICE](NOTICE.md)

---

## Русский

**Ниже описана r6g.** [Скачать r6g](https://github.com/bulankonstantin-coder/voge-x11-firmware/releases/tag/r6g) с пакетом отката экрана и контрольными суммами. Эта версия обновляет только систему экрана. Для стендовой M1 с записью MCU откройте [отдельное описание](docs/M1.md#русский).

### Что это

Неофициальная экспериментальная прошивка интерфейса приборки **VOGE X11** (TFT, заводская версия 4.9). Выводит на экран приборки Android Auto с телефона (через стороннее приложение MOTO-HUB) и добавляет по бокам две панели с данными мотоцикла.

```
┌────────┬──────────────────────────────┬────────┐
│ левый  │   окно Android Auto          │ правый │
│ борт   │   627 × 480 px               │ борт   │
│ 100 px │   (картинку рисует телефон,  │ 73 px  │
│        │    прошивка её не трогает)   │        │
└────────┴──────────────────────────────┴────────┘
             экран приборки 800 × 480 px
```

- **Левый борт** (сверху вниз): режим езды, часы, значки давления в шинах (TPMS) и записи (REC), скорость, передача, лампы в два ряда (поворотники на постоянных местах, ABS и TCS мигают, как на штатной приборке), запас хода («— км», пока модель не знает остаток), температура воздуха.
- **Правый борт:** шкала оборотов 0–12 (×1000) с зонами и температура охлаждающей жидкости.
- **Сеть приборки** `VOGE-5G-xxxx` раздаётся, пока включено зажигание (кроме режима «Прошивка», который вы выбираете сами, и случая, когда Wi-Fi запретил блок управления).
- **Меню по «вверх»:** Дорога, Двигатель, Ошибки, Поездка, Прошивка, Раздача, Сброс. С заводским блоком управления вкладки «Двигатель» и «Ошибки» пишут «Нужна прошивка MCU 16L: у штатной MCU нет опроса ЭБУ» — это нормально (прошивка MCU в этот выпуск не входит).
- **Страница «вниз» без телефона:** имя сети, пароль и состояние сети вместо чёрного экрана.
- **Тексты** на русском, английском и испанском — по языку, выбранному в настройках самой приборки.
- **Выход на заводской экран:** вкладка «Сброс» меню или четыре быстрых включения зажигания (каждое короче 45 секунд); кроме того, охранник запуска после четырёх неудачных запусков подряд показывает заводской экран. С этой сборкой на реальной приборке не проверялось.

### Чего здесь нет

- r6g **не меняет микроконтроллер приборки (MCU)** и заводские данные приборки (серийный номер и т. п.). Пишутся только небольшие служебные файлы (счётчики запуска, журнал Wi-Fi до 3 КБ). Загрузочная анимация в образе убрана, логотип заменён статичным кадром; при откате они **не** возвращаются.
- Приёмнику Android Auto на приборке нужен идентификатор устройства. На этих приборках заводской идентификатор пуст, поэтому прошивка подставляет приёмнику **общий встроенный тестовый идентификатор, только в оперативной памяти** (в заводские данные ничего не пишется). Это тестовый идентификатор: примет ли его сторона телефона и производителя, сейчас и в будущем, от нас не зависит и не гарантируется.
- Это не замена навигатору и не штатное приложение VOGE. Не пользуйтесь телефоном и приборкой на ходу.

### Что нужно

- Приборка **X11 с заводской версией 4.9**; мотоцикл на стоянке, аккумулятор заряжен; в первый раз около 2 часов (сама запись — до 15 минут).
- Телефон на Android **14 или новее** (этого требует MOTO-HUB 1.0.3) с поддержкой Wi-Fi 5 ГГц (сеть приборки `VOGE-5G-…`) и установленным Android Auto. iPhone не подходит.
- [MOTO-HUB 1.0.3](https://github.com/vuzasyanin/voge900-MOTOHUB/releases/tag/1.0.3) — чужой открытый проект (AGPL-3.0), в этот репозиторий не входит.

### Сначала проверьте приборку

1. Зажигание включено → экран с версиями («Мой мотоцикл» / «My vehicle»): строки HW, OS, HMI, MCU.
2. У X11 с заводской версией 4.9 в названиях стоит **X11**, а HMI — **V4.9** (например `SS621X11-HMI-V4.9`).
3. Если где-то стоит **X15** (например `SS621X15-HMI-V1.8`), HMI не `V4.9` или экрана версий нет — **остановитесь**.
4. В приложении для записи строка **SYSTEM** тоже должна показывать **4.9**.

### Скачать r6g

[r6g](https://github.com/bulankonstantin-coder/voge-x11-firmware/releases/tag/r6g): APK прошивки `X11-16L-FINAL-r6g-public.apk` (приложение «X11 16L · r6g Лампы и шкала», вверху оранжевая плашка «X11» и чёрная полоса «ТОЛЬКО X11 · НЕ ДЛЯ X15», внизу «ПРОШИВКА r6g») и файл отката на заводскую. Это **публичная сборка**: ключа диагностики автора в ней нет ([docs/KEYS.md](docs/KEYS.md)). Сверяйте SHA-256 с `SHA256SUMS.txt`. Если цвет, надпись или модель не совпадают — **ничего не записывайте**.

### Установка r6g

Полная пошаговая инструкция — [docs/INSTALL.ru.md](docs/INSTALL.ru.md). Читайте её целиком, прежде чем начать. Коротко:

1. Проверьте приборку (см. выше). Скачайте прошивку, файл отката и MOTO-HUB заранее.
2. На телефоне: VPN выключить, удалить заводское «Sansan Dashboard Assistant» (подпись другая), установить APK прошивки.
3. Создать на телефоне точку доступа с именем `VOGE-xxxx` (как на экране приборки), пароль `88888888`, WPA2, 2,4 ГГц.
4. Оставьте приборку на экране **Account**. Дождитесь «IP … is connected» и SYSTEM **4.9**. В r6g отмечена только OS. **Появилась строка MCU — остановитесь и проверьте файл до передачи.** В r6g используется `GEMINI_PACK_16L_FINAL_R6G.BIN`. Дальше следуйте [разделу 6](docs/INSTALL.ru.md).
5. После перезагрузки выключить зажигание на минуту и включить: первая загрузка может быть дольше обычной, проверять нужно на второй.
6. Выключить точку доступа: приборка сама раздаёт `VOGE-5G-xxxx` (пароль `88888888`). Настроить MOTO-HUB (поля Top 0 / Bottom 0 / Left 100 / Right 73, Manual, Fill and crop) и подключить Android Auto.

### Откат экрана r6g

Файл `X11-49-Stock-ROLLBACK.apk` возвращает заводские разделы системы и интерфейса (не возвращает заводскую анимацию и логотип загрузки). Порядок — в [docs/INSTALL.ru.md](docs/INSTALL.ru.md#10-откат-и-аварийный-выход). Скачайте его **до** начала. **Пакет отката проверен как пакет (состав, контрольные суммы), но на реальной приборке не проверялся: подтверждений его запуска на железе нет.**

### Известные проблемы и что не проверено

- Прошивка **экспериментальная**. По фото и журналам на двух приборках X11 (автора и друга; сборки r6c–r6f, а r6g запускалась на приборке автора 13.12) подтверждены: запись и запуск, борта вокруг Android Auto, сеть приборки, подсказка на странице «вниз», сеанс Android Auto через MOTO-HUB. Три последние правки r6g (шкала затенена на всю ширину, ABS/TCS мигают, лампы в два ряда) на железе отдельно не подтверждены — проверены на стенде.
- **Публичная сборка отличается от запускавшейся у автора ровно тремя файлами ключей и одним комментарием в скрипте `field/wifi-bb`** (вместо ключей — заглушки, см. [docs/KEYS.md](docs/KEYS.md); в комментарии пример имени сети). Именно эта сборка на реальной приборке не запускалась: проверена на сервере (загрузка образа под настоящим `init` в лаборатории и изолированный запуск настоящей программы диагностики: с заглушкой она завершается, с вашим ключом отвечает).
- **Не проверено на реальной приборке с этой сборкой:** откат на заводскую прошивку; вкладка «Сброс» и четыре быстрых включения (в одной из ранних попыток на другой сборке они не сработали — вероятно, из-за включения дольше 45 секунд); распознавание языка приборки и вид английских и испанских текстов; трёхзначная скорость, плашки ENDURO и DYNAMIC, поворотники и аварийка, запас хода на ходу; другие экземпляры и ревизии приборок.
- **Меню по «вверх» может не открываться.** На первом заезде r6f оно не открылось (причина уточняется). Запасной путь, если меню не открывается, — четыре быстрых включения зажигания (каждое короче 45 секунд).
- **При выходе левой кнопкой на приборы поток Android Auto останавливается**; «вниз» возвращает его, и MOTO-HUB переподключает картинку.
- Рельсу значков Android Auto рисует и размещает сам Android Auto: сейчас она внизу окна, а не сбоку.
- Часы в левом борту — часы мотоцикла: пока время не выставлено в настройках приборки, они покажут неверное время.
- Заданная скорость круиза на странице Android Auto не показывается.

### Безопасность и приватность

- **Сеть приборки раздаётся при включённом зажигании** с заводским паролем `88888888`, одинаковым у всех VOGE: любой, кто рядом с мотоциклом и знает пароль, может подключиться к сети приборки.
- Служба диагностики «только чтение» (порт 8877 в сети самой приборки) **в публичной сборке выключена**: ключа доступа в образе нет, служба при запуске завершается, порт не открывается. Включить её со своим ключом можно инструментом `tools/personalize.py` — читайте [docs/KEYS.md](docs/KEYS.md): после этого её сможет читать любой, кто знает ваш ключ и подключён к сети приборки.
- Журналы и фото для отчётов могут содержать MAC-адреса, имена сетей, серийные номера — перед публикацией в Issues замажьте лишнее.
- Не нажимайте ничего «наугад» во время записи; при ошибке не повторяйте запись вслепую (раздел «Если что-то пошло не так» в инструкции).

### Как сообщить о проблеме

[Issues](../../issues) → шаблон «Сообщить о проблеме»: модель (фото экрана версий), версия прошивки, телефон и версия Android/Android Auto, что делали, что произошло, фото экрана. Без подтверждения, что это **X11**, а не X15, отчёт не разбирается.

Правовые сведения и сторонние компоненты — [NOTICE.md](NOTICE.md).

---

## English

**The following guide covers r6g.** [Download r6g](https://github.com/bulankonstantin-coder/voge-x11-firmware/releases/tag/r6g) with the display rollback APK and checksums. This version updates the display system only. For M1 bench tests involving the MCU, read the [separate M1 notes](docs/M1.md#english).

### What it is

Unofficial, experimental interface firmware for the **VOGE X11** TFT dashboard (factory software 4.9). It shows Android Auto from your phone on the dashboard screen (through the third-party MOTO-HUB app) and adds two side bands with motorcycle data.

```
┌────────┬──────────────────────────────┬────────┐
│ left   │   Android Auto window        │ right  │
│ band   │   627 × 480 px               │ band   │
│ 100 px │   (drawn by the phone,       │ 73 px  │
│        │    untouched by the firmware)│        │
└────────┴──────────────────────────────┴────────┘
             dashboard screen 800 × 480 px
```

- **Left band** (top to bottom): ride mode, clock, tyre-pressure (TPMS) and recording (REC) icons, speed, gear, warning lamps in two rows (turn signals at fixed places; ABS and TCS blink like on the stock dashboard), range ("— km" while the model does not know the fuel level), outside temperature.
- **Right band:** RPM scale 0–12 (×1000) with zones, and coolant temperature.
- **The dashboard's own Wi-Fi network** `VOGE-5G-xxxx` is on whenever the ignition is on (except in the "Firmware" mode that you choose yourself, or when the control unit forbids Wi-Fi).
- **↑ menu:** Road, Engine, Faults, Trip, Firmware, Hotspot, Reset. With the factory MCU, the Engine and Faults tabs say "Needs 16L MCU firmware: the stock MCU cannot query the ECU" — that is normal (MCU firmware is not part of this release).
- **↓ page without a phone:** network name, password and network state instead of a black screen.
- **Texts** in Russian, English and Spanish, following the language set in the dashboard's own settings.
- **Exit to the factory screen:** the Reset tab of the menu or four quick ignition cycles (each shorter than 45 seconds); in addition, after four failed starts in a row a start-up guard shows the factory screen. Not verified on a real dashboard with this build.

### What this is not

- r6g **does not change the instrument cluster microcontroller (MCU)** or the dashboard's factory data (serial number etc.). It writes only a few small service files (start-up counters, a Wi-Fi log of up to 3 KB). The boot animation is removed from the image and the logo is replaced by a still frame; the rollback does **not** bring them back.
- The Android Auto receiver on the dashboard needs a device identifier. On these units the factory identifier is empty, so the firmware gives the receiver a **shared built-in test identifier, in RAM only** (nothing is written to the factory data). It is a test identifier: whether the phone or manufacturer side accepts it, now or later, is outside our control and not guaranteed.
- It is not a replacement for a GPS navigation device or for the official VOGE app. Do not use the phone or the dashboard while riding.

### Requirements

- An **X11 dashboard with factory software 4.9**; motorcycle parked, battery charged; allow about 2 hours the first time (the flashing itself takes up to 15 minutes).
- A phone running **Android 14 or newer** (required by MOTO-HUB 1.0.3) with 5 GHz Wi-Fi (the dashboard network is `VOGE-5G-…`) and Android Auto installed. An iPhone will not work.
- [MOTO-HUB 1.0.3](https://github.com/vuzasyanin/voge900-MOTOHUB/releases/tag/1.0.3) — someone else's open-source project (AGPL-3.0), not part of this repository.

### Check your dashboard first

1. Ignition on → version screen ("My motorcycle" / "My vehicle"): HW, OS, HMI and MCU lines.
2. An X11 with factory software 4.9 shows **X11** in the names and **V4.9** for HMI (for example `SS621X11-HMI-V4.9`).
3. If any line says **X15** (for example `SS621X15-HMI-V1.8`), the HMI is not `V4.9`, or you cannot find the version screen — **stop**.
4. In the flashing app, the **SYSTEM** row must also show **4.9**.

### Download r6g

[r6g](https://github.com/bulankonstantin-coder/voge-x11-firmware/releases/tag/r6g): the firmware APK `X11-16L-FINAL-r6g-public.apk` (app "X11 16L · r6g Лампы и шкала": orange "X11" plate and a black bar "ТОЛЬКО X11 · НЕ ДЛЯ X15" ("X11 ONLY · NOT FOR X15") at the top, "ПРОШИВКА r6g" ("FIRMWARE r6g") at the bottom) and the factory rollback file. This is the **public build**: it has no diagnostics key of the author ([docs/KEYS.md](docs/KEYS.md)). Compare the SHA-256 with `SHA256SUMS.txt`. If the colour, the text or the model do not match — **flash nothing**.

### Install r6g

Full step-by-step guide: [docs/INSTALL.en.md](docs/INSTALL.en.md). Read all of it before you start. In short:

1. Check your dashboard (above). Download the firmware, the rollback file and MOTO-HUB beforehand.
2. On the phone: VPN off, uninstall the factory "Sansan Dashboard Assistant" (different signature), install the firmware APK.
3. Create a hotspot on the phone named `VOGE-xxxx` (as shown on the dashboard), password `88888888`, WPA2, 2.4 GHz.
4. Keep the dashboard on the **Account** screen. Wait for “IP … is connected” and SYSTEM **4.9**. Only OS is selected in r6g. **If an MCU row appears, stop and check the package before transfer.** The r6g file is `GEMINI_PACK_16L_FINAL_R6G.BIN`. Continue with [section 6](docs/INSTALL.en.md).
5. After the reboot, switch the ignition off for a minute and on again: the first boot may take longer than usual, test on the second one.
6. Turn the hotspot off: the dashboard now broadcasts `VOGE-5G-xxxx` itself (password `88888888`). Set up MOTO-HUB (margins Top 0 / Bottom 0 / Left 100 / Right 73, Manual, Fill and crop) and connect Android Auto.

### Display rollback for r6g

`X11-49-Stock-ROLLBACK.apk` restores the factory system and interface partitions (it does not bring back the factory boot animation and logo). Steps: [docs/INSTALL.en.md](docs/INSTALL.en.md#10-rollback-and-emergency-exit). Download it **before** you start. **The rollback package has been checked as a package (contents, checksums) but has not been verified on a real dashboard: there is no confirmation of it being run on hardware.**

### Known issues and what is not verified

- The firmware is **experimental**. Confirmed from photos and logs on two real X11 dashboards (the author's and a friend's; builds r6c–r6f, and r6g was run on the author's dashboard on 13 Dec): flashing and start-up, the bands around Android Auto, the dashboard network, the ↓ page hint, and an Android Auto session through MOTO-HUB. The three latest r6g changes (scale shaded across the full width, blinking ABS/TCS, lamps in two rows) are not separately confirmed on hardware — they were verified on a test bench.
- **The public build differs from the one the author ran only in three key files and one comment in the `field/wifi-bb` script** (placeholders instead of the keys, see [docs/KEYS.md](docs/KEYS.md); the comment holds an example network name). This exact build has not been run on a real dashboard: it was checked on a server (the image booted under the real `init` in a lab, and the real diagnostics program ran in an isolated environment: with the placeholder it exits, with your key it answers).
- **Not verified on a real dashboard with this build:** the rollback to the factory firmware; the Reset tab and the four quick ignition cycles (in one early attempt on another build they did not work — probably because one ignition lasted longer than 45 seconds); recognition of the dashboard language and how the English and Spanish texts look; three-digit speed, the ENDURO and DYNAMIC plates, turn signals and hazards, range while riding; other units and hardware revisions.
- **The ↑ menu may not open.** It did not open on the first ride with r6f (the cause is being investigated). If the menu does not open, the fallback is four quick ignition cycles (each shorter than 45 seconds).
- **Leaving to the gauges with the left button stops the Android Auto stream**; ↓ brings it back and MOTO-HUB reconnects the picture.
- Android Auto itself draws and places its icon rail: for now it is at the bottom of the window, not at the side.
- The clock in the left band is the motorcycle's clock: until the time is set in the dashboard's settings it shows a wrong time.
- The cruise-control set speed is not shown on the Android Auto page.

### Security and privacy

- **The dashboard network is broadcast while the ignition is on**, with the factory password `88888888`, the same on every VOGE: anyone near the motorcycle who knows the password can join the dashboard's network.
- The read-only diagnostics service (port 8877 on the dashboard's own network) is **off in the public build**: there is no access key in the image, the service exits at start and the port is never opened. You can turn it on with your own key using `tools/personalize.py` — read [docs/KEYS.md](docs/KEYS.md): once on, anyone who knows your key and is connected to the dashboard's network can read it.
- Logs and photos for reports may contain MAC addresses, network names and serial numbers — blur them before posting to Issues.
- Do not press things "at random" during flashing; if an error appears, do not repeat the flashing blindly (see "If something goes wrong" in the guide).

### Report a problem

[Issues](../../issues) → "Report a problem" template: model (photo of the version screen), firmware version, phone and Android / Android Auto versions, what you did, what happened, a photo of the screen. Reports without confirmation that the dashboard is an **X11**, not an X15, are not handled.

Legal notes and third-party components: [NOTICE.md](NOTICE.md).

---

## Español

**Esta guía corresponde a r6g.** [Descarga r6g](https://github.com/bulankonstantin-coder/voge-x11-firmware/releases/tag/r6g) con el APK de restauración de la pantalla y las sumas de comprobación. Esta versión solo actualiza el sistema de la pantalla. Para las pruebas de banco con el MCU consulta las [notas de M1](docs/M1.md#español).

### Qué es

Un firmware de interfaz no oficial y experimental para el cuadro TFT **VOGE X11** (versión de fábrica 4.9). Muestra Android Auto del móvil en la pantalla del cuadro (con la app de terceros MOTO-HUB) y añade dos bandas laterales con datos de la moto.

```
┌────────┬──────────────────────────────┬────────┐
│ banda  │   ventana de Android Auto    │ banda  │
│ izq.   │   627 × 480 px               │ der.   │
│ 100 px │   (la dibuja el móvil, el    │ 73 px  │
│        │    firmware no la toca)      │        │
└────────┴──────────────────────────────┴────────┘
             pantalla del cuadro 800 × 480 px
```

- **Banda izquierda** (de arriba abajo): modo de conducción, reloj, iconos de presión de neumáticos (TPMS) y de grabación (REC), velocidad, marcha, testigos en dos filas (intermitentes en sitios fijos; ABS y TCS parpadean como en el cuadro original), autonomía («— km» mientras el modelo no conoce el nivel), temperatura exterior.
- **Banda derecha:** escala de revoluciones 0–12 (×1000) con zonas y temperatura del refrigerante.
- **La red Wi-Fi propia del cuadro** `VOGE-5G-xxxx` está activa mientras el contacto está puesto (salvo en el modo «Firmware», que eliges tú, o cuando la centralita prohíbe el Wi-Fi).
- **Menú ↑:** Carretera, Motor, Fallos, Viaje, Firmware, Zona Wi-Fi, Restablecer. Con la MCU de fábrica, las pestañas Motor y Fallos dicen «Requiere el firmware MCU 16L: la MCU de serie no consulta la ECU»: es normal (el firmware de la MCU no forma parte de esta versión).
- **Página ↓ sin móvil:** nombre de la red, contraseña y estado de la red en lugar de una pantalla negra.
- **Textos** en ruso, inglés y español, según el idioma elegido en los ajustes del propio cuadro.
- **Salida a la pantalla de fábrica:** pestaña Restablecer del menú o cuatro encendidos rápidos (cada uno de menos de 45 segundos); además, tras cuatro arranques fallidos seguidos un guardián de arranque muestra la pantalla de fábrica. No comprobado en un cuadro real con esta versión.

### Qué no es

- r6g **no modifica el microcontrolador del cuadro (MCU)** ni los datos de fábrica del cuadro (número de serie, etc.). Solo escribe unos pocos archivos de servicio pequeños (contadores de arranque, un registro Wi-Fi de hasta 3 KB). La animación de arranque se ha quitado de la imagen y el logo se ha sustituido por un fotograma fijo; la restauración **no** los devuelve.
- El receptor de Android Auto del cuadro necesita un identificador de dispositivo. En estos cuadros el identificador de fábrica está vacío, así que el firmware le da al receptor un **identificador de prueba compartido e integrado, solo en la memoria RAM** (no se escribe nada en los datos de fábrica). Es un identificador de prueba: que el móvil o el fabricante lo acepten, ahora o más adelante, no depende de nosotros y no está garantizado.
- No sustituye a un navegador GPS ni a la app oficial de VOGE. No uses el móvil ni el cuadro mientras conduces.

### Qué necesitas

- Un cuadro **X11 con la versión de fábrica 4.9**; moto parada y batería cargada; reserva unas 2 horas la primera vez (la grabación dura hasta 15 minutos).
- Un móvil Android **14 o superior** (lo exige MOTO-HUB 1.0.3) con Wi-Fi de 5 GHz (la red del cuadro es `VOGE-5G-…`) y Android Auto instalado. Un iPhone no sirve.
- [MOTO-HUB 1.0.3](https://github.com/vuzasyanin/voge900-MOTOHUB/releases/tag/1.0.3): proyecto de código abierto de otra persona (AGPL-3.0), no forma parte de este repositorio.

### Comprueba primero tu cuadro

1. Contacto puesto → pantalla de versiones («My motorcycle» / «My vehicle»): líneas HW, OS, HMI y MCU.
2. Un X11 con la versión de fábrica 4.9 muestra **X11** en los nombres y **V4.9** en el HMI (por ejemplo `SS621X11-HMI-V4.9`).
3. Si alguna línea pone **X15** (por ejemplo `SS621X15-HMI-V1.8`), si el HMI no es `V4.9` o no encuentras la pantalla de versiones: **para**.
4. En la app de grabación, la fila **SYSTEM** también debe poner **4.9**.

### Descargar r6g

[r6g](https://github.com/bulankonstantin-coder/voge-x11-firmware/releases/tag/r6g): el APK del firmware `X11-16L-FINAL-r6g-public.apk` (app «X11 16L · r6g Лампы и шкала»: arriba una placa naranja «X11» y una banda negra «ТОЛЬКО X11 · НЕ ДЛЯ X15» («solo X11, no para X15»); abajo «ПРОШИВКА r6g» («firmware r6g»)) y el archivo de restauración de fábrica. Es la **compilación pública**: no lleva la clave de diagnóstico del autor ([docs/KEYS.md](docs/KEYS.md)). Compara el SHA-256 con `SHA256SUMS.txt`. Si el color, el texto o el modelo no coinciden: **no grabes nada**.

### Instalación de r6g

Guía completa paso a paso: [docs/INSTALL.es.md](docs/INSTALL.es.md). Léela entera antes de empezar. En resumen:

1. Comprueba tu cuadro (arriba). Descarga antes el firmware, el archivo de restauración y MOTO-HUB.
2. En el móvil: VPN apagada, desinstala el «Sansan Dashboard Assistant» de fábrica (otra firma) e instala el APK del firmware.
3. Crea en el móvil un punto de acceso llamado `VOGE-xxxx` (como en el cuadro), contraseña `88888888`, WPA2, 2,4 GHz.
4. Deja el cuadro en la pantalla **Account**. Espera «IP … is connected» y SYSTEM **4.9**. En r6g solo aparece marcada OS. **Si aparece una fila MCU, detente y comprueba el paquete antes de transferirlo.** El archivo de r6g es `GEMINI_PACK_16L_FINAL_R6G.BIN`. Continúa con la [sección 6](docs/INSTALL.es.md).
5. Tras el reinicio, apaga el contacto un minuto y vuelve a encender: el primer arranque puede tardar más; prueba en el segundo.
6. Apaga el punto de acceso: el propio cuadro emite `VOGE-5G-xxxx` (contraseña `88888888`). Configura MOTO-HUB (márgenes Top 0 / Bottom 0 / Left 100 / Right 73, Manual, Fill and crop) y conecta Android Auto.

### Restauración de la pantalla de r6g

`X11-49-Stock-ROLLBACK.apk` devuelve las particiones de fábrica del sistema y de la interfaz (no devuelve la animación ni el logo de arranque de fábrica). Pasos: [docs/INSTALL.es.md](docs/INSTALL.es.md#10-restauración-y-salida-de-emergencia). Descárgalo **antes** de empezar. **El paquete de restauración se ha comprobado como paquete (contenido, sumas de comprobación), pero no se ha verificado en un cuadro real: no hay confirmación de que se haya ejecutado en el cuadro.**

### Problemas conocidos y qué no está comprobado

- El firmware es **experimental**. Confirmado con fotos y registros en dos cuadros X11 reales (el del autor y el de un amigo; versiones r6c–r6f, y r6g se ejecutó en el cuadro del autor el 13 de diciembre): grabación y arranque, las bandas alrededor de Android Auto, la red del cuadro, la ayuda de la página ↓ y una sesión de Android Auto con MOTO-HUB. Los tres últimos cambios de r6g (escala sombreada en todo el ancho, ABS/TCS parpadeando, testigos en dos filas) no están confirmados por separado en el cuadro real: se comprobaron en un banco de pruebas.
- **La compilación pública se diferencia de la que usó el autor solo en tres archivos de claves y un comentario en el script `field/wifi-bb`** (texto de sustitución en lugar de las claves, ver [docs/KEYS.md](docs/KEYS.md); el comentario contiene un ejemplo de nombre de red). Esta compilación concreta no se ha ejecutado en un cuadro real: se comprobó en un servidor (la imagen arrancó bajo el `init` real en un laboratorio y el programa de diagnóstico real se ejecutó en un entorno aislado: con el texto de sustitución termina, con tu clave responde).
- **Sin comprobar en un cuadro real con esta versión:** la restauración al firmware de fábrica; la pestaña Restablecer y los cuatro encendidos rápidos (en un intento temprano con otra versión no funcionaron, probablemente porque un encendido duró más de 45 segundos); el reconocimiento del idioma del cuadro y el aspecto de los textos en inglés y español; velocidad de tres cifras, las placas ENDURO y DYNAMIC, intermitentes y luces de emergencia, autonomía en marcha; otras unidades y revisiones de hardware.
- **El menú ↑ puede no abrirse.** En la primera salida con r6f no se abrió (se está investigando la causa). Si el menú no se abre, la alternativa son cuatro encendidos rápidos (cada uno de menos de 45 segundos).
- **Al salir a los relojes con el botón izquierdo se detiene la transmisión de Android Auto**; ↓ la recupera y MOTO-HUB reconecta la imagen.
- La barra de iconos de Android Auto la dibuja y coloca el propio Android Auto: ahora está abajo en la ventana, no a un lado.
- El reloj de la banda izquierda es el de la moto: hasta que se ajuste la hora en los ajustes del cuadro, mostrará una hora incorrecta.
- La velocidad fijada del control de crucero no se muestra en la página de Android Auto.

### Seguridad y privacidad

- **La red del cuadro se emite mientras el contacto está puesto**, con la contraseña de fábrica `88888888`, igual en todas las VOGE: cualquiera cerca de la moto que la conozca puede conectarse a la red del cuadro.
- El servicio de diagnóstico de solo lectura (puerto 8877 en la propia red del cuadro) está **apagado en la compilación pública**: no hay clave de acceso en la imagen, el servicio termina al arrancar y el puerto nunca se abre. Puedes activarlo con tu propia clave usando `tools/personalize.py` — lee [docs/KEYS.md](docs/KEYS.md): una vez activo, lo puede leer cualquiera que conozca tu clave y esté conectado a la red del cuadro.
- Los registros y fotos para informes pueden contener direcciones MAC, nombres de red y números de serie: tápalos antes de publicarlos en Issues.
- No pulses cosas «a ver qué pasa» durante la grabación; si aparece un error, no repitas la grabación a ciegas (ver «Si algo sale mal» en la guía).

### Informar de un problema

[Issues](../../issues) → plantilla «Informar de un problema»: modelo (foto de la pantalla de versiones), versión del firmware, móvil y versiones de Android / Android Auto, qué hiciste, qué pasó, foto de la pantalla. Los informes sin confirmación de que es un **X11**, no un X15, no se atienden.

Avisos legales y componentes de terceros: [NOTICE.md](NOTICE.md).
