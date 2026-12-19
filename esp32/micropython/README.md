# ESP32 con MicroPython 🐍

**MicroPython** es una versión de Python pensada para microcontroladores. En lugar de compilar y subir un programa en C++, escribes Python y el ESP32 lo ejecuta directamente. Es ideal si ya conoces Python o si vienes de la [Raspberry Pi](../../raspberry-pi/README.md).

| | Arduino (C++) | MicroPython |
|---|---|---|
| Lenguaje | C/C++ | Python |
| Probar un cambio | Compilar y subir (≈30 s) | Guardar y ejecutar (≈2 s) |
| Consola interactiva | No | Sí (REPL): escribes una orden y se ejecuta al momento |
| Velocidad | Muy rápido | Más lento (suficiente para casi todo) |
| Librerías | Muchísimas | Menos, pero las básicas vienen incluidas |

## Preparación (una sola vez)

La forma más sencilla es usar **[Thonny](https://thonny.org)**, un editor de Python gratuito para principiantes.

### 1. Instala Thonny
Descárgalo desde [thonny.org](https://thonny.org) (Windows, Mac y Linux). En Raspberry Pi OS ya viene instalado.

### 2. Instala MicroPython en el ESP32
> ⚠️ Esto **borra** el programa que tenga la placa (por ejemplo, uno de Arduino). Siempre puedes volver a subir un sketch de Arduino más tarde.

1. Conecta el ESP32 por USB.
2. En Thonny: **Herramientas → Opciones → Intérprete**.
3. Elige **MicroPython (ESP32)** y el puerto de tu placa.
4. Pulsa **Instalar o actualizar MicroPython (esptool)**.
5. Elige la variante **Espressif • ESP32 / WROOM** y pulsa **Instalar**.
   (Si se queda en `Connecting...`, mantén pulsado el botón **BOOT**.)
6. Cierra la ventana. En la consola de abajo (*Shell*) debe aparecer:
   ```
   MicroPython v1.xx on ...; Generic ESP32 module with ESP32
   >>>
   ```

### 3. Prueba la consola (REPL)
Escribe en la *Shell* de Thonny y pulsa Enter después de cada línea:
```python
>>> from machine import Pin
>>> led = Pin(2, Pin.OUT)
>>> led.on()     # ¡se enciende el LED azul!
>>> led.off()
```

## Cómo ejecutar los ejemplos

- **Para probar:** abre el archivo `.py` en Thonny y pulsa **▶ Ejecutar** (F5). Se detiene con **■ Stop** (Ctrl + F2).
- **Para que se ejecute solo al encender la placa:** **Archivo → Guardar como… → Dispositivo MicroPython** y guárdalo con el nombre **`main.py`**.

> 💡 ¿Prefieres la terminal? Usa [`mpremote`](https://docs.micropython.org/en/latest/reference/mpremote.html):
> ```bash
> pip install mpremote
> mpremote run 01_blink.py          # ejecutar sin guardar
> mpremote cp 01_blink.py :main.py  # guardar como main.py en la placa
> ```

## Ejemplos

| # | Archivo | Materiales | Aprendes |
|---|---------|------------|----------|
| 01 | [01_blink.py](01_blink.py) | Solo la placa | `machine.Pin`, salidas |
| 02 | [02_boton.py](02_boton.py) | Solo la placa (botón BOOT) | Entradas, pull-up, interrupciones |
| 03 | [03_potenciometro_pwm.py](03_potenciometro_pwm.py) | Potenciómetro 10 kΩ | `ADC` y `PWM` |
| 04 | [04_escanear_wifi.py](04_escanear_wifi.py) | Solo la placa | Módulo `network` |
| 05 | [05_sensor_dht.py](05_sensor_dht.py) | DHT11/DHT22 | Módulo `dht` (incluido) |
| 06 | [06_servidor_web_led.py](06_servidor_web_led.py) | Solo la placa | Conectarse a la WiFi y crear un servidor web con `socket` |
| 07 | [07_sensor_web.py](07_sensor_web.py) | DHT11/DHT22 | Página web y JSON con datos del sensor |

## Conexiones

**Potenciómetro** (ejemplo 03):
```
Potenciómetro: [3V3]──(extremo)   (centro)──[GPIO 34]   (extremo)──[GND]
```

**Sensor DHT** (ejemplos 05 y 07):
```
Módulo DHT        ESP32
  + (VCC)  ─────── 3V3
  S (DATA) ─────── GPIO 4
  − (GND)  ─────── GND
```

Los ejemplos 01, 02, 04 y 06 no necesitan cables: usan el LED azul (GPIO 2) y el botón **BOOT** (GPIO 0) de la placa.

## Chuleta: de Arduino a MicroPython

| Arduino (C++) | MicroPython |
|---|---|
| `pinMode(2, OUTPUT);` | `led = Pin(2, Pin.OUT)` |
| `digitalWrite(2, HIGH);` | `led.value(1)` o `led.on()` |
| `pinMode(0, INPUT_PULLUP);` | `boton = Pin(0, Pin.IN, Pin.PULL_UP)` |
| `digitalRead(0)` | `boton.value()` |
| `analogRead(34)` (0-4095) | `ADC(Pin(34)).read_u16()` (0-65535) |
| `analogWrite(2, 128)` | `PWM(Pin(2)).duty_u16(32768)` |
| `delay(500);` | `time.sleep_ms(500)` |
| `millis()` | `time.ticks_ms()` |
| `Serial.println("hola");` | `print("hola")` |

## Problemas frecuentes

- **Thonny dice `Device is busy or does not respond`**: pulsa **■ Stop** o el botón **EN/RST** de la placa. Si hay un `main.py` con un bucle infinito, Stop lo interrumpe.
- **`ImportError: no module named 'dht'`**: estás usando una variante de MicroPython que no es la de ESP32. Reinstala la variante **ESP32 / WROOM**.
- **`OSError: [Errno 116] ETIMEDOUT` al leer el DHT**: revisa el cableado y espera 2 segundos entre lecturas.
- **`OSError: [Errno 112] EADDRINUSE` en el servidor web**: el servidor anterior sigue abierto. Pulsa el botón **EN/RST** de la placa y vuelve a ejecutar.
- **No se conecta a la WiFi**: el ESP32 solo funciona con redes de **2,4 GHz**, y el nombre y la contraseña distinguen mayúsculas.

> ⚠️ No subas tu contraseña WiFi real a GitHub: antes de hacer un commit, vuelve a dejar `"TU_WIFI"` / `"TU_CONTRASEÑA"`.
