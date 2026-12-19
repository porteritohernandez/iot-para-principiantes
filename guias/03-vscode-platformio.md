# 03 · Programar con VS Code y PlatformIO

El IDE de Arduino es perfecto para empezar. Cuando tus proyectos crecen, muchas personas se pasan a **Visual Studio Code (VS Code)** con la extensión **PlatformIO**, que ofrece:

| | Arduino IDE | VS Code + PlatformIO |
|---|---|---|
| Autocompletado y errores mientras escribes | Básico | ✅ Avanzado |
| Librerías | Se instalan para *todos* los proyectos | ✅ Cada proyecto declara las suyas (y su versión) |
| Configuración de la placa | Menús que hay que recordar | ✅ Guardada en un archivo (`platformio.ini`) |
| Varios archivos y carpetas | Incómodo | ✅ Cómodo |
| Git integrado | No | ✅ Sí |
| Dificultad para empezar | ✅ Muy fácil | Un poco más difícil |

> 💡 **Consejo:** si es tu primera semana con Arduino, sigue con el IDE de Arduino. Vuelve a esta guía cuando ya hayas hecho algunos ejemplos.

---

## 1. Instalación

### 1.1 Instala VS Code
Descárgalo gratis desde [code.visualstudio.com](https://code.visualstudio.com) (Windows, Mac y Linux).

> Opcional: para tener los menús en español, abre la paleta de comandos (`Ctrl + Shift + P`, o `Cmd + Shift + P` en Mac), escribe **Configure Display Language** y elige **Español**.

### 1.2 Instala la extensión PlatformIO
1. Pulsa el icono de **Extensiones** en la barra lateral izquierda (o `Ctrl + Shift + X`).
2. Busca **PlatformIO IDE**.
3. Pulsa **Instalar** y espera: la primera vez tarda unos minutos porque descarga sus herramientas.
4. Reinicia VS Code si te lo pide.

Verás un nuevo icono con forma de **cabeza de hormiga 🐜** en la barra lateral: es PlatformIO.

### 1.3 Drivers USB
Son los mismos que para el IDE de Arduino (**CH340** o **CP210x**). Mira la [guía de problemas](02-solucion-de-problemas.md).

> En **Linux** necesitas además las reglas *udev* de PlatformIO para tener permiso de usar el puerto USB. Sigue las [instrucciones oficiales](https://docs.platformio.org/en/latest/core/installation/udev-rules.html) y añade tu usuario al grupo `dialout`: `sudo usermod -aG dialout $USER` (después cierra la sesión y vuelve a entrar).

---

## 2. Crear tu primer proyecto

1. Pulsa el icono 🐜 → **PIO Home → Open** → **+ New Project**.
2. Rellena:
   - **Name:** `blink`
   - **Board:** escribe `uno` y elige *Arduino Uno*, o escribe `esp32dev` y elige *Espressif ESP32 Dev Module*.
   - **Framework:** `Arduino`
3. Pulsa **Finish** y espera (la primera vez descarga las herramientas de esa placa).

### Estructura del proyecto

```
blink/
├── platformio.ini   ← configuración: placa, velocidad del monitor, librerías
├── src/
│   └── main.cpp     ← ¡tu programa va aquí!
├── include/         ← tus archivos .h (cabeceras)
├── lib/             ← tus propias librerías
├── test/            ← pruebas automáticas (avanzado)
└── .pio/            ← archivos generados (no lo toques ni lo subas a Git)
```

---

## 3. El archivo `platformio.ini`

Es el corazón del proyecto. Sustituye a los menús *Herramientas → Placa* y *Herramientas → Puerto* del IDE de Arduino, y a la instalación manual de librerías.

### Para Arduino UNO
```ini
[env:uno]
platform = atmelavr
board = uno
framework = arduino
monitor_speed = 115200
```

### Para ESP32
```ini
[env:esp32dev]
platform = espressif32
board = esp32dev
framework = arduino
monitor_speed = 115200
```

| Opción | Qué significa |
|--------|---------------|
| `[env:nombre]` | Un "entorno": una combinación de placa + configuración. Puedes tener varios |
| `platform` | La familia de chips (`atmelavr` = Arduino UNO/Nano/Mega, `espressif32` = ESP32) |
| `board` | El modelo exacto de placa |
| `framework` | `arduino` = programas con las mismas funciones que en el IDE de Arduino |
| `monitor_speed` | Velocidad del Monitor Serie. **Debe coincidir con `Serial.begin()`**: en este repositorio siempre es `115200` |

> Otras placas habituales: `nanoatmega328` (Arduino Nano), `megaatmega2560` (Arduino Mega), `esp32-s3-devkitc-1` (ESP32-S3). Puedes buscar cualquier placa en **PIO Home → Boards**.

---

## 4. Compilar, subir y abrir el Monitor Serie

En la **barra azul inferior** de VS Code aparecen estos botones:

| Botón | Acción | Equivale en el IDE de Arduino a… |
|-------|--------|----------------------------------|
| ✔ | **Build**: compilar | Verificar |
| → | **Upload**: compilar y subir a la placa | Subir |
| 🗑 | **Clean**: borrar lo compilado | — |
| 🔌 | **Serial Monitor**: abrir el Monitor Serie | Monitor Serie |
| ⌨ | Abrir una terminal de PlatformIO | — |

Para salir del Monitor Serie pulsa `Ctrl + C` en la terminal.

> 💡 PlatformIO detecta el puerto USB automáticamente. Si tienes varias placas conectadas y elige la incorrecta, indícalo en `platformio.ini`:
> ```ini
> upload_port = COM5            ; Windows
> ; upload_port = /dev/ttyUSB0  ; Linux
> monitor_port = COM5
> ```

### Desde la terminal (opcional)
```bash
pio run                   # compilar
pio run -t upload         # compilar y subir
pio device monitor        # abrir el Monitor Serie
pio run -t upload -t monitor   # subir y abrir el monitor seguidos
```

---

## 5. Diferencias entre un `.ino` y `main.cpp`

El IDE de Arduino añade cosas "a escondidas" antes de compilar. En PlatformIO tienes que hacerlas tú:

### 5.1 Incluir `Arduino.h`
La primera línea de `main.cpp` siempre debe ser:
```cpp
#include <Arduino.h>
```

### 5.2 Declarar las funciones antes de usarlas
En C++ una función tiene que estar **definida o declarada antes** del sitio donde la usas. El IDE de Arduino lo arregla por ti; PlatformIO no.

```cpp
#include <Arduino.h>

void parpadear(int veces);   // ← declaración ("prototipo"): avisa de que existe

void setup() {
  pinMode(LED_BUILTIN, OUTPUT);
}

void loop() {
  parpadear(3);              // ✅ funciona gracias al prototipo
  delay(2000);
}

void parpadear(int veces) {  // ← definición: aquí está el código de verdad
  for (int i = 0; i < veces; i++) {
    digitalWrite(LED_BUILTIN, HIGH);
    delay(200);
    digitalWrite(LED_BUILTIN, LOW);
    delay(200);
  }
}
```

Sin el prototipo verías el error `'parpadear' was not declared in this scope`.

> ✅ Todos los ejemplos de este repositorio definen sus funciones antes de usarlas, así que solo tienes que añadir `#include <Arduino.h>`.

---

## 6. Librerías

En lugar de instalarlas a mano, se **declaran** en `platformio.ini` con `lib_deps`. PlatformIO las descarga solo al compilar.

```ini
[env:esp32dev]
platform = espressif32
board = esp32dev
framework = arduino
monitor_speed = 115200
lib_deps =
    adafruit/DHT sensor library@^1.4.6
    adafruit/Adafruit Unified Sensor@^1.1.14
```

- El formato es `autor/nombre@versión`. `^1.4.6` significa "la 1.4.6 o una más nueva compatible".
- Para encontrar el nombre exacto: **PIO Home → Libraries**, busca la librería, pulsa **Add to Project** y elige tu proyecto. Se añade sola al `platformio.ini`.
- Las librerías que vienen con la placa (como `WiFi.h` y `WebServer.h` en el ESP32) **no** hace falta declararlas.

### Librerías que necesitan los ejemplos de este repositorio

| Ejemplo | Añade en `lib_deps` |
|---------|---------------------|
| Arduino 04 · DHT11 y ESP32 04 · Sensor web | `adafruit/DHT sensor library@^1.4.6`<br>`adafruit/Adafruit Unified Sensor@^1.1.14` |
| Arduino 05 · Servo | `arduino-libraries/Servo@^1.2.2` (en el IDE de Arduino viene incluida; en PlatformIO no) |
| Resto de ejemplos | Ninguna |

---

## 7. Paso a paso: pasar un ejemplo del repositorio a PlatformIO

Vamos a convertir [ESP32 · 04 · Sensor en la web](../esp32/04-sensor-web):

1. Crea un proyecto nuevo llamado `estacion-esp32` con la placa **Espressif ESP32 Dev Module** y el framework **Arduino**.
2. Sustituye el contenido de `platformio.ini` por:
   ```ini
   [env:esp32dev]
   platform = espressif32
   board = esp32dev
   framework = arduino
   monitor_speed = 115200
   lib_deps =
       adafruit/DHT sensor library@^1.4.6
       adafruit/Adafruit Unified Sensor@^1.1.14
   ```
3. Abre `src/main.cpp`, borra su contenido y pega el de `04-sensor-web.ino`.
4. Añade `#include <Arduino.h>` como **primera línea**.
5. Cambia `TU_WIFI` y `TU_CONTRASEÑA` (o mejor, usa un archivo de secretos: mira el apartado 8).
6. Pulsa **→ Upload** y después **🔌 Serial Monitor** para ver la IP.

---

## 8. Guardar la contraseña WiFi fuera del código

Así puedes subir tu proyecto a GitHub sin publicar tu contraseña.

1. Crea el archivo `include/secretos.h`:
   ```cpp
   #pragma once
   #define NOMBRE_WIFI "MiCasa"
   #define CLAVE_WIFI  "mi-contraseña-real"
   ```
2. En `src/main.cpp`, borra las dos líneas `const char* NOMBRE_WIFI = ...` y `const char* CLAVE_WIFI = ...`, y añade arriba:
   ```cpp
   #include "secretos.h"
   ```
3. Añade `secretos.h` a tu archivo **`.gitignore`** para que Git no lo suba nunca.
4. Para que otras personas sepan qué tienen que rellenar, sube una copia sin datos reales llamada `include/secretos.ejemplo.h`.

---

## 9. Varias placas en el mismo proyecto

Puedes tener un entorno por placa en el mismo `platformio.ini`:

```ini
[platformio]
default_envs = esp32dev      ; el que se usa al pulsar los botones

[env]                        ; opciones comunes a todos los entornos
framework = arduino
monitor_speed = 115200

[env:uno]
platform = atmelavr
board = uno

[env:esp32dev]
platform = espressif32
board = esp32dev
```

Para cambiar de entorno, pulsa el nombre del entorno en la **barra inferior** (por ejemplo `Default (blink)`) y elige otro, o usa la terminal:
```bash
pio run -e uno -t upload
```

---

## 10. VS Code también para Raspberry Pi y MicroPython

### Raspberry Pi: programar a distancia con Remote - SSH
Puedes escribir el código en tu ordenador y que se ejecute en la Raspberry Pi:

1. Instala la extensión **Remote - SSH** (de Microsoft).
2. Pulsa el icono verde `><` de la esquina inferior izquierda → **Connect to Host…** → escribe `usuario@raspberrypi.local`.
3. Abre la carpeta `iot-para-principiantes/raspberry-pi/ejemplos` y ejecuta los scripts desde la terminal integrada (`python3 01_blink.py`): ¡estarás en la terminal de la Raspberry!

> Remote - SSH funciona en la Raspberry Pi 3, 4, 5 y Zero 2 W. En la Raspberry Pi 1 y en la Pi Zero original no funciona: usa `ssh` y `nano` directamente.

### ESP32 con MicroPython
PlatformIO no es para MicroPython. Para los [ejemplos de MicroPython](../esp32/micropython/README.md) usa la **terminal integrada** de VS Code (`` Ctrl + ` ``) con `mpremote`:
```bash
pip install mpremote
mpremote run 01_blink.py           # ejecutar
mpremote cp 01_blink.py :main.py   # guardar en la placa
mpremote repl                      # abrir la consola interactiva (salir: Ctrl + ])
```

---

## 11. Problemas frecuentes

| Problema | Solución |
|----------|----------|
| La primera compilación tarda muchísimo | Es normal: PlatformIO descarga el compilador y las herramientas de la placa. Las siguientes compilaciones son rápidas |
| `'xxx' was not declared in this scope` | Falta `#include <Arduino.h>` o el prototipo de una función (apartado 5) |
| `fatal error: DHT.h: No such file or directory` | Falta la librería en `lib_deps` (apartado 6) |
| `Error: Please specify upload_port` o `could not open port` | Cierra el Monitor Serie (u otro programa que use el puerto, como el IDE de Arduino) y vuelve a intentarlo. Si sigue fallando, indica `upload_port` (apartado 4) |
| Linux: `Permission denied: '/dev/ttyUSB0'` | Instala las reglas *udev* y añade tu usuario al grupo `dialout` (apartado 1.3) |
| Símbolos raros en el Monitor Serie | Añade `monitor_speed = 115200` al `platformio.ini` |
| ESP32 se queda en `Connecting....` | Mantén pulsado el botón **BOOT** hasta que empiece a subir |
| VS Code subraya en rojo todo el código aunque compila | Pulsa ✔ Build una vez: PlatformIO regenera el autocompletado. Si persiste, ejecuta `PlatformIO: Rebuild IntelliSense Index` desde la paleta de comandos |
| Un ejemplo para ESP32 funciona en el IDE de Arduino pero no compila en PlatformIO | PlatformIO puede usar una versión distinta del soporte del ESP32 (*core*). Busca el mensaje de error: suele ser una función que ha cambiado de nombre entre versiones |

## Para saber más
- [Documentación oficial de PlatformIO](https://docs.platformio.org) (en inglés)
- [Referencia de opciones de `platformio.ini`](https://docs.platformio.org/en/latest/projectconf/index.html)
- [Registro de librerías de PlatformIO](https://registry.platformio.org)
