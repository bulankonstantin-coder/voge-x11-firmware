# Instalación del firmware VOGE X11 r6g — paso a paso

> **Solo r6g.** [M1](M1.md#español) incluye una imagen del MCU y dos confirmaciones. No uses estos pasos de instalación, reinicio ni restauración para M1.

[Русский](INSTALL.ru.md) · [English](INSTALL.en.md) · [README](../README.md)

> ## ⛔ SOLO para el VOGE X11 con la versión de fábrica 4.9. NO para X15
> Este no es un firmware para el X15 ni para ningún otro cuadro. Grabarlo en un cuadro equivocado puede dejarlo inservible. Si dudas, para y pregunta en [Issues](../../../issues).

Proyecto experimental no oficial; todo bajo tu propia responsabilidad. La primera vez reserva unas 2 horas; la grabación en sí dura hasta 15 minutos.

## 0. Léelo antes de empezar

- Haz todo con la moto **parada** y la batería cargada (si lleva tiempo sin arrancar, conecta un cargador de mantenimiento). No pruebes nada circulando. No uses MOTO-HUB como tu única navegación.
- Se puede volver al firmware de fábrica (sección 10), pero **la animación y el logo de arranque de fábrica no se restauran**. Descarga el archivo de restauración **antes** de empezar.
- **La restauración se ha comprobado solo como paquete y no se ha verificado en un cuadro real (no hay confirmación de que se haya ejecutado en el cuadro); la salida de emergencia con cuatro encendidos rápidos tampoco está confirmada en el cuadro real con esta versión.** Empieza solo si estás preparado para tener que recuperar el cuadro grabando de nuevo o acudiendo a un servicio oficial.
- Si algo no coincide con esta guía, **para**: haz una foto, no repitas pasos «a ver si funciona» y describe la situación en Issues (sección 12).
- r6g no está comprobada del todo en un cuadro real: mira «Problemas conocidos» en el [README](../README.md#problemas-conocidos-y-qué-no-está-comprobado). Esta compilación pública concreta no se ha ejecutado en un cuadro real: se diferencia de la r6g que usó el autor solo en tres archivos de claves y un comentario en el script `field/wifi-bb` ([KEYS.md](KEYS.md)).

## 1. Qué necesitas

- Un cuadro **X11 con la versión de fábrica 4.9**.
- Un móvil Android **14 o superior** (lo exige MOTO-HUB 1.0.3) con Wi-Fi de 5 GHz y Android Auto (viene de serie desde Android 10; actualízalo desde Google Play). Mira la versión de Android en Ajustes → Acerca del teléfono. Un iPhone no sirve.
- Internet para descargar todo antes (unos 220 MB): durante la grabación el Wi-Fi del móvil estará ocupado con el cuadro.
- La moto parada, con el contacto accesible y la batería cargada. Ten a mano el cargador del móvil: la pantalla del móvil debe seguir encendida durante la grabación.

## 2. Archivos

| Archivo | Para qué sirve |
| --- | --- |
| `X11-16L-FINAL-r6g-public.apk` (75,8 MB) | la app que graba el firmware r6g en el cuadro (el «instalador») |
| `X11-49-Stock-ROLLBACK.apk` (76,6 MB) | restauración al firmware de fábrica. Descárgalo ya, aunque no lo uses |
| `voge900-MOTOHUB-1.0.3.apk` (66,9 MB) | MOTO-HUB: conecta el móvil al cuadro y muestra Android Auto en su pantalla. [Página de la versión en GitHub](https://github.com/vuzasyanin/voge900-MOTOHUB/releases/tag/1.0.3) (descarga el `.apk` de «Assets», no el código fuente) |

Los dos primeros archivos están en [r6g](https://github.com/bulankonstantin-coder/voge-x11-firmware/releases/tag/r6g) de este repositorio. Las sumas de comprobación están en la sección 13 y en `SHA256SUMS.txt`.

## 3. Comprueba tu cuadro (condiciones de parada)

1. Con el contacto puesto, abre en el cuadro la pantalla de versiones («My motorcycle» / «My vehicle»): líneas **HW, OS, HMI y MCU** y los kilómetros. Si no la encuentras, para y pregunta; no adivines.
2. Haz una foto. Un X11 con la versión de fábrica 4.9 muestra **X11** en los nombres de OS, HMI y MCU y **V4.9** en el HMI. Ejemplo: HW `SS621-L8`, OS `SS621X11-OS-V2.3.2`, HMI `SS621X11-HMI-V4.9`.
3. Si alguna línea pone **X15** (por ejemplo HMI `SS621X15-HMI-V1.8`), si el HMI no es `V4.9` o no estás seguro: **para**: este firmware no es para tu cuadro.
4. Habrá otra comprobación en la app al grabar: la fila **SYSTEM** también debe poner **4.9**.

## 4. Prepara el móvil

1. Apaga la **VPN** (Ajustes → Red e Internet → VPN): interfiere con la conexión con el cuadro.
2. Si tienes instalada la app de fábrica **«Sansan Dashboard Assistant»**, desinstálala: nuestra app usa otra firma digital y no se puede instalar encima.
3. Al abrir un APK, Android pide el permiso «Instalar apps desconocidas» a la app desde la que lo abres (navegador, Archivos, Drive): permítelo. Si Play Protect avisa, elige «Instalar de todos modos».
4. Instala el APK del firmware y MOTO-HUB. (Después puedes quitar el permiso.)
5. Abre la app del firmware y **comprueba su etiqueta** (es parte de la seguridad):
   - nombre de la app en el móvil: «X11 16L · r6g Лампы и шкала» (las palabras rusas son normales: significan «testigos y escala»);
   - arriba, una placa naranja con una **«X11»** grande y una banda negra **«ТОЛЬКО X11 · НЕ ДЛЯ X15»** (significa «solo X11, no para X15»);
   - abajo, una placa negra con **«ПРОШИВКА r6g»** en amarillo (significa «firmware r6g»).

   Si el color, el texto o el modelo no coinciden: **no grabes nada**.
6. Quita el ahorro de batería para esa app, pon el tiempo de espera de la pantalla en 10 minutos o más y deja el móvil enchufado.

## 5. El punto de acceso del móvil

Para grabar, el cuadro se conecta a tu móvil (no al revés): el móvil crea una red Wi-Fi (punto de acceso, «zona Wi-Fi» o «compartir conexión») y el cuadro la busca.

Primero lee el nombre. Con el contacto puesto, abre en el cuadro la pantalla **Account** del menú de fábrica (la misma que usa la app oficial para actualizar; el nombre de la pantalla y de las opciones del menú puede depender del idioma del cuadro; si no la encuentras, para y pregunta). Verás un nombre como `VOGE-ab12`: tras el guion hay 4 caracteres en **minúsculas**, letras y números.

Después, en el móvil (Ajustes → Conexiones o Red e Internet → Zona Wi-Fi / Punto de acceso; los nombres cambian según la marca):

| Ajuste | Valor exacto |
| --- | --- |
| Nombre de la red | `VOGE-xxxx` — **el mismo que muestra el cuadro, letra a letra** («Voge-AB12» NO vale) |
| Contraseña | `88888888` (ocho ochos) |
| Seguridad | **WPA2** (WPA2-Personal / WPA2-PSK). NO WPA3, ni «WPA2/WPA3», ni red abierta |
| Banda | **2,4 GHz**, NO 5 GHz (en Pixel activa «Maximizar compatibilidad») |
| Apagado automático | desactivado (y sin ahorro de energía del punto de acceso) |
| Otros | Wi-Fi del móvil como cliente: apagado · VPN: apagada · MOTO-HUB: cerrado |

Deja el punto de acceso encendido a partir de aquí.

## 6. Graba el firmware

> **Durante la grabación:** no apagues el contacto, no cierres la app, no desconectes el móvil y no uses otras apps. Si la app muestra un error o el cuadro hace algo raro, **no repitas ni apagues nada**: fotografía las dos pantallas y descríbelo en Issues.

1. Moto parada, contacto puesto, móvil enchufado y con la pantalla encendida, punto de acceso encendido.
2. En el cuadro, deja abierta la pantalla de fábrica **Account** (si ya tiene nuestro r6f/r6g, mira 6.1). No pulses nada más en él.
3. Abre en el móvil la app del firmware (pantalla Account). En unos segundos (hasta 3 minutos) aparecen una línea **«IP … is connected»** y una fila **«SYSTEM»** con la versión.
   - **SYSTEM tiene que poner 4.9.** Si pone otra cosa, no sigas.
   - En r6g solo debe estar marcada **OS**. Si aparece una fila MCU, detente y verifica el APK antes de transferirlo.
   - Si no conecta en 3 minutos: no reinicies nada. Revisa el nombre (minúsculas), la contraseña, 2,4 GHz y que el punto de acceso siga encendido. Haz una foto de la pantalla del cuadro y otra de la pantalla del punto de acceso del móvil (muestra cuántos dispositivos hay conectados).
4. Pulsa el icono de subida de la app y elige el archivo **`GEMINI_PACK_16L_FINAL_R6G.BIN`**. En el cuadro saldrá un aviso (por ejemplo «Please check the dashboard upgrade»): confirma con **«Ok»**.
5. Espera **hasta 15 minutos**. El cuadro se reiniciará por sí mismo cuando termine.
6. El primer arranque tras grabar puede tardar más de lo normal: el firmware incluye una prueba única de un controlador Wi-Fi (se prueba una vez el controlador de otro modelo de cuadro y luego se usa el normal). Espera hasta 5 minutos.
7. Cuando aparezca la pantalla normal, **apaga el contacto, espera 1 minuto y enciéndelo**. Ese es el segundo arranque, el «de verdad»: haz las pruebas a partir de él.

**Si algo sale mal.** Si la app muestra un error, deja contacto y conexión como están, fotografía las dos pantallas y describe lo ocurrido. Mientras el cuadro esté grabando o reiniciándose, o si no sabes en qué estado quedó la grabación, **volver a iniciarla es peligroso**. Cuando el cuadro vuelva a la pantalla normal y se conozca la causa, como máximo se permite un reintento. Si 5 minutos después del reinicio automático no hay pantalla normal, apaga y enciende el contacto una vez; si sigue igual, no grabes nada más, haz una foto y descríbelo en Issues.

### 6.1. Actualizar de r6f a r6g o reinstalar r6g

Si el cuadro ya tiene nuestro firmware, no busca por sí solo el punto de acceso del móvil tras encenderse. Espera unos 15 segundos tras dar contacto, abre el menú ↑ (sección 9) → pestaña **«Firmware»** (cuatro pulsaciones de ↑ desde «Carretera») → espera 5 segundos sin pulsar nada (en un mando con ENT, pulsa ENT) hasta que «ESTADO DEL CUADRO» ponga **CONECTADO** (hasta 3 minutos). Sigue desde el paso 3. Si el menú ↑ no se abre, haz cuatro encendidos rápidos (sección 10): se abre la pantalla de fábrica y el cuadro encuentra tu punto de acceso por sí solo.

## 7. Después de grabar

- El cuadro emite ahora **siempre**, con el contacto puesto, su propia red `VOGE-5G-xxxx` (contraseña `88888888`). **Apaga el punto de acceso del móvil**: ya no hace falta.
- Comprobación rápida: apaga el contacto 1 minuto, enciende y, sin pulsar nada, a los 15–20 segundos (es orientativo: el tiempo exacto no se ha medido en un cuadro real) busca redes Wi-Fi en el móvil: tiene que aparecer `VOGE-5G-xxxx`.
- **Seguridad.** La contraseña de fábrica es igual en todas las VOGE: con el contacto puesto, quien esté cerca de la moto y la conozca puede conectarse a la red del cuadro.
- **Diagnóstico.** El servicio de diagnóstico (puerto 8877) está apagado en la compilación pública: no hay clave en la imagen. Cómo activarlo con tu propia clave (opcional) está en [KEYS.md](KEYS.md).
- **Idioma.** Los textos nuevos (menú ↑, bandas laterales, página ↓ y etiqueta de autonomía) siguen el idioma de los ajustes del propio cuadro: ruso → ruso, español → español, cualquier otro → inglés (el reconocimiento del idioma aún no se ha comprobado en un cuadro real). El idioma se cambia en los ajustes originales del cuadro; no hay que grabar nada de nuevo.

## 8. MOTO-HUB: Android Auto en la pantalla del cuadro

1. Abre MOTO-HUB y concede los permisos que pida (Dispositivos cercanos, Ubicación, Notificaciones). Si tienes las apps oficiales CFMOTO MotoPlay / EasyConn, fuerza su detención en Ajustes → Aplicaciones (pueden ocupar la conexión con el cuadro).
2. Garage → Add motorcycle → **«No QR? Connect manually»** (MANUAL SETUP):
   - Wi-Fi network name (SSID): `VOGE-5G-xxxx` (los mismos cuatro caracteres de antes);
   - Wi-Fi password: `88888888`;
   - MODE: **Access point** (no «Auto» ni «Wi-Fi Direct (P2P)»);
   - «Finish & save».
3. Ajustes de imagen (una sola vez, con la moto parada):
   - Garage → tu moto → **«TFT Safe Margins»**: Top 0, Bottom 0, **Left 100, Right 73**;
   - Settings → Android Auto → **«ANDROID AUTO CONTENT INSETS» → Manual**;
   - Garage → tu moto → **«Android Auto Display» → «Fill and crop» (CROP)** — no «Fit» ni «Stretch»;
   - Settings → Android Auto → **«RESOLUTION» → Auto** (o «Landscape 800 x 480»), no «Landscape 1280 x 720»;
   - para la primera prueba, desactiva la conexión automática al abrir la app («Auto-connect on launch» / «Start on connect»).

   Los nombres pueden variar un poco según la versión. **Cambia los márgenes antes de conectar**: Android Auto los conoce al empezar la sesión.
4. Conecta el móvil a la red `VOGE-5G-xxxx` (Ajustes → Wi-Fi, o acepta el aviso de Android si MOTO-HUB lo pide). Si el móvil avisa de que «no hay Internet», mantén la conexión.
5. En el cuadro pulsa **↓** (página de Android Auto). Mientras MOTO-HUB no esté conectado verás una ayuda con el nombre de la red y la contraseña en lugar de una pantalla negra.
6. En MOTO-HUB inicia la conexión (botón «Connect» o equivalente de la pantalla principal) y espera «T-Box connected»; Android Auto arranca por sí mismo en un par de segundos y la ayuda debería desaparecer (si se queda encima de la imagen, no es peligroso: sal con el botón izquierdo y vuelve a pulsar ↓).

**Si Android Auto no arranca.** Android Auto 17.4 cerró el camino normal. En la propia app Android Auto baja hasta el final y toca 10 veces «Versión» → aparecen los ajustes de desarrollador → activa **«Add new cars to Android Auto»** (en versiones antiguas, «Unknown sources») → menú ⋮ (arriba a la derecha) → **«Start head unit server»** → vuelve a MOTO-HUB e inicia Android Auto. Hay que repetirlo cada vez que reinicies el móvil.

**Si la imagen sale cortada por los lados, aplastada o con franjas negras:** revisa «Android Auto Display = CROP», márgenes 0/0/100/73 y «Manual»; detén y vuelve a iniciar «Start head unit server» y conecta de nuevo. Si la interfaz sigue entrando bajo las bandas, aumenta Left/Right (por ejemplo 115/88): aparecerá un hueco negro junto a las bandas.

## 9. Pruebas (siempre con la moto PARADA)

Haz las fotos con buena luz, la pantalla entera y sin reflejos. Nunca pruebes circulando. Los resultados esperados son orientativos: algunos puntos no se han comprobado en un cuadro real con esta versión (mira el README).

| N.º | Qué haces | Qué debería pasar |
| --- | --- | --- |
| 1 | **Red siempre activa.** Apaga el contacto 1 minuto, enciende y no toques nada | aproximadamente a los 15–20 s la red `VOGE-5G-xxxx` aparece en la lista Wi-Fi del móvil |
| 2 | **↓ sin móvil.** Cierra MOTO-HUB, desconecta el móvil de la red del cuadro, pulsa ↓ | en lugar de pantalla negra: nombre de la red, contraseña y estado («RED ACTIVA»); a los lados, las bandas con velocidad, rpm y testigos |
| 3 | **Conexión.** Conecta el móvil a la red, abre MOTO-HUB y conecta | la ayuda desaparece y se ve Android Auto; anota cuántos segundos tarda y si queda texto encima de la imagen |
| 4 | **Botón izquierdo.** Con Android Auto en pantalla, pulsa el botón izquierdo del manillar | la red no desaparece; ↓ recupera la imagen (MOTO-HUB la reconecta; la transmisión se detiene al salir a los relojes, es un comportamiento conocido) |
| 5 | **Escala de rpm (banda derecha).** Motor en marcha (solo al aire libre, en punto muerto), Android Auto en pantalla | la parte apagada de cada sección está sombreada hasta el borde derecho de la franja; solo brilla la parte encendida |
| 6 | **ABS y TCS (banda izquierda).** Moto parada | los iconos ABS y TCS parpadean a la vez aproximadamente una vez por segundo; los demás iconos y la zona de testigos no saltan |
| 7 | **Dos filas de testigos.** Enciende las largas (y el antiniebla, si lo hay), luego un intermitente | hasta cuatro iconos sin «+N»; con un intermitente encendido, la fila superior se la queda la flecha y los iconos van en la fila inferior |
| 8 | **Menú ↑.** En la página principal de relojes (no en la de Android Auto) pulsa ↑ brevemente | se abre el menú (pestaña «Carretera»); si no, anota la situación y adjunta una foto (el menú puede no abrirse: problema conocido) |
| 9 | **Idioma.** Cambia el idioma en los ajustes originales del cuadro | cambian los textos del menú, bandas, página ↓ y etiqueta de autonomía; comprueba que no hay letras cortadas (ñ á é í ó ú) |

### Cómo usar el menú ↑

- El menú se abre en la **página principal de relojes** (página 3 o 6) mientras la moto está parada y no hay llamada. Espera unos 15 segundos tras dar contacto: justo después del arranque el firmware aún no está listo. En la página de Android Auto ↑ no hace nada: sal primero con el botón izquierdo.
- Cada pulsación de ↑ dentro del menú pasa a la pestaña siguiente en círculo: **Carretera → Motor → Fallos → Viaje → Firmware → Zona Wi-Fi → Restablecer → Carretera…** (en inglés: Road, Engine, Faults, Trip, Firmware, Hotspot, Reset; en ruso: Дорога, Двигатель, Ошибки, Поездка, Прошивка, Раздача, Сброс)
- **Cuidado con las tres últimas pestañas.** Pásalas pulsando ↑ sin detenerte: 5 segundos en «Firmware» — el cuadro apaga su red y se pone a buscar tu punto de acceso; 5 segundos en «Zona Wi-Fi» — vuelve a encender su red; 10 segundos en «Restablecer» — cierra nuestra pantalla hasta apagar el contacto. (En mandos con botón ENT, esos cambios se hacen con ENT y no por tiempo.)
- **No pulses ↓ estando en «Firmware»** (es Android Auto y la red propia).
- Para cerrar el menú: espera (se cierra por sí mismo a los 30 segundos; a los 10 minutos si estás en «Firmware» o «Zona Wi-Fi») o pulsa ↓ en la pestaña «Carretera». También se cierra en cuanto la moto se pone en marcha.
- Las pestañas «Motor» y «Fallos» dicen «Requiere el firmware MCU 16L: la MCU de serie no consulta la ECU». Es normal: el firmware de la MCU no forma parte de esta versión.

## 10. Restauración y salida de emergencia

> **Ni el APK de restauración de r6g ni los encendidos rápidos recuperan el MCU del cuadro.**

### Restauración al firmware de fábrica

1. Instala `X11-49-Stock-ROLLBACK.apk`. Sustituye a la app r6g de la compilación pública (es la misma app con la misma firma). Si instalaste **tu propio** instalador ([KEYS.md](KEYS.md)), su firma es distinta: desinstálalo primero del móvil. Nombre: «X11 · ОТКАТ на заводскую» («restauración de fábrica»), con una placa roja «ОТКАТ НА ЗАВОДСКУЮ» abajo.
2. Vuelve a crear el punto de acceso `VOGE-xxxx` (sección 5).
3. En el cuadro con nuestro firmware: **↑** → pestaña **«Firmware»**: espera 5 segundos sin pulsar nada (en un mando con ENT, pulsa ENT) hasta que el estado ponga **CONECTADO**. Otra vía: pestaña **«Restablecer»** (cuenta atrás «SALIDA EN 10 s»; durante el primer minuto tras dar contacto pone «ESPERA») → el cuadro vuelve a la pantalla de fábrica → «Account». Si el menú ↑ no se abre, usa los cuatro encendidos rápidos (abajo).
4. Graba igual que en la sección 6 (SYSTEM → fila OS → icono de subida → «Ok» en el cuadro → hasta 15 minutos). En la app de restauración elige el archivo que ofrece (allí se llama `GEMINI_PACK.BIN`).

La restauración devuelve las particiones de fábrica del sistema y de la interfaz. **No restaura la animación ni el logo de arranque**: la animación de fábrica no volverá; según el código esto no afecta al funcionamiento (no está comprobado en una moto). **La restauración en sí se ha comprobado como paquete, pero no se ha verificado en un cuadro real.**

### Salida de emergencia: la pantalla del cuadro no responde

**Cuatro encendidos rápidos:** pon y quita el contacto 4 veces seguidas, dejando funcionar el cuadro **menos de 45 segundos** cada vez; al quinto encendido se abre la pantalla de fábrica (el punto de acceso es el mismo). Úsalo solo si nuestra pantalla no responde en absoluto: después, la pantalla r6g **no vuelve hasta la siguiente versión** (cada versión tiene su propio contador). Para salir de nuestra pantalla sin gastar esa posibilidad, usa la pestaña «Restablecer» del menú ↑. Apaga el contacto justo después de que aparezca la pantalla principal: si algún encendido dura más de 45 segundos, la cuenta empieza de nuevo. **Este procedimiento no está confirmado en un cuadro real con nuestra versión** (en un intento temprano con otra versión no funcionó, probablemente por esta razón).

## 11. Problemas frecuentes

| Síntoma | Qué hacer |
| --- | --- |
| La app no se instala («app no instalada») | casi seguro que hay otra app con el mismo nombre de paquete (por ejemplo «Sansan Dashboard Assistant»): desinstálala y vuelve a instalar |
| El cuadro no conecta con el punto de acceso | nombre (minúsculas), contraseña `88888888`, WPA2, 2,4 GHz, Wi-Fi del móvil apagado, VPN apagada, apagado automático desactivado. Espera hasta 3 minutos. Fotos de la pantalla del cuadro y del punto de acceso → Issues |
| No aparece `VOGE-5G-xxxx` tras grabar | espera 1 minuto; abre el menú ↑ → pestaña «Zona Wi-Fi»: el estado dice si está activa, apagada, «Wi-Fi BLOQUEADO POR LA MCU» o «SIN DATOS». Si elegiste «Firmware», la red está apagada a propósito: vuelve a «Zona Wi-Fi» o pulsa ↓. Foto → Issues |
| El menú ↑ no se abre | no es peligroso. Anota la situación (motor, marcha, móvil conectado o no) y adjunta una foto. Alternativa: cuatro encendidos rápidos (sección 10): abren la pantalla de fábrica, pero nuestra pantalla no vuelve hasta la siguiente versión |
| La ayuda sigue encima de Android Auto o la ventana parpadea | no es peligroso: sal con el botón izquierdo y vuelve a entrar con ↓. Foto y hora → Issues |
| Pantalla rara o vacía | apaga el contacto, espera a que se apague la pantalla y enciende: el siguiente arranque suele ser normal |
| Imagen de Android Auto cortada / aplastada / con franjas negras | mira el final de la sección 8 |
| Textos en otro idioma | siguen el idioma de los ajustes del cuadro (ruso → ruso, español → español, los demás → inglés) |

## 12. Cómo informar de un problema

Abre un [Issue](https://github.com/bulankonstantin-coder/voge-x11-firmware/issues/new/choose) con la plantilla. Adjunta: una foto de la pantalla de versiones **antes** de grabar (demuestra que es un X11); la versión del firmware (`r6g`); el modelo del móvil y las versiones de Android y de Android Auto; el registro de MOTO-HUB (Settings → Diagnostics → Application logs → Share); fotos o vídeo de la pantalla, qué hiciste y cuándo. Tapa direcciones MAC, números de serie y nombres de red antes de publicar si no quieres mostrarlos. Los informes sin confirmación de que el cuadro es un **X11**, no un X15, no se atienden.

## 13. Sumas de comprobación (SHA-256)

Compara tu archivo con esta tabla (una app como «Hash Droid» en el móvil, o `sha256sum` en un ordenador). La lista actual es `SHA256SUMS.txt` en la raíz del repositorio.

| Archivo | Tamaño, bytes | SHA-256 |
| --- | ---: | --- |
| `X11-16L-FINAL-r6g-public.apk` | 75 751 458 | `f7fb198eb878d093541eaa3fb691a9c123835d4ed568fd1fa4a7c477ad57d6b4` |
| `X11-49-Stock-ROLLBACK.apk` | 76 570 644 | `a60d307dac6250d9bceb1bb928d16fcac0f8b108e5c01c3fa3aebebcb58e8b1d` |
| `voge900-MOTOHUB-1.0.3.apk` (proyecto de otra persona) | 66 869 596 | `f9cd6827bf17fe0b1f12a927e6b9da52076d3413777cea648237d530fb456db5` |

La imagen dentro del APK del firmware (`GEMINI_PACK_16L_FINAL_R6G.BIN`): 78 865 408 bytes, SHA-256 `884896900f761e5360f8a0d5726a23d28c8a4a4f42a3a1572ee5db9b7649d9b8`.
