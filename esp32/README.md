# ESP32

El ESP32 es un microcontrolador barato con **WiFi y Bluetooth**. Puedes programarlo de dos formas:

- **Con el IDE de Arduino (C++)**: todo lo que aprendiste en la sección de [Arduino](../arduino/README.md) te sirve aquí. Es lo que explica esta página.
- **Con MicroPython (Python)**: ideal si ya sabes Python o vienes de la Raspberry Pi. 👉 Consulta [ESP32 con MicroPython](micropython/README.md).

## Preparación (una sola vez)

1. Abre el Arduino IDE 2 y ve a **Archivo → Preferencias**.
2. En *URLs adicionales de gestor de placas* pega:
   ```
   https://espressif.github.io/arduino-esp32/package_esp32_index.json
   ```
3. Ve a **Herramientas → Placa → Gestor de placas**, busca **esp32** (de Espressif Systems) e instálalo.
4. Elige **Herramientas → Placa → esp32 → ESP32 Dev Module** (sirve para la mayoría de placas *DevKit*).
5. Elige el puerto. Si no aparece, instala el driver **CP210x** o **CH340** (mira la [guía de problemas](../guias/02-solucion-de-problemas.md)).

> 💡 Si la subida se queda en `Connecting.....`, mantén pulsado el botón **BOOT** de la placa hasta que empiece.

> 💡 ¿Prefieres VS Code? Consulta la guía [VS Code y PlatformIO](../guias/03-vscode-platformio.md).

## ⚠️ Diferencias importantes con Arduino UNO

| | Arduino UNO | ESP32 |
|---|---|---|
| Voltaje de los pines | 5 V | **3,3 V** (¡no les metas 5 V!) |
| Lectura analógica | 0 – 1023 | **0 – 4095** |
| LED integrado | Pin 13 | Normalmente **GPIO 2** (depende de la placa) |
| PWM | Solo algunos pines | Casi todos los pines |

### Pines que conviene evitar
- **GPIO 6 – 11**: los usa la memoria interna. No los toques.
- **GPIO 34, 35, 36, 39**: solo sirven como **entrada** (no tienen pull-up interna).
- **GPIO 0, 2, 12, 15**: influyen en el arranque. Úsalos con cuidado.
- **Pines seguros para empezar**: 4, 5, 13, 14, 16, 17, 18, 19, 21, 22, 23, 25, 26, 27, 32, 33.
- Con el WiFi activo, las entradas analógicas del **ADC2** (GPIO 0, 2, 4, 12-15, 25-27) no funcionan: usa las del ADC1 (32-39).

## Ejemplos

| # | Ejemplo | Materiales | Aprendes |
|---|---------|------------|----------|
| 01 | [Blink](01-blink) | Solo la placa | Comprobar que todo está bien instalado |
| 02 | [Escanear WiFi](02-escanear-wifi) | Solo la placa | Usar la librería `WiFi` |
| 03 | [Servidor web con LED](03-servidor-web-led) | LED + 220 Ω (opcional) | Conectarse a tu WiFi y crear una página web |
| 04 | [Sensor en la web](04-sensor-web) | DHT11/DHT22 | Mostrar datos de un sensor en el móvil |

¿Prefieres Python? Los mismos proyectos (y alguno más) están en [MicroPython](micropython/README.md).

## Sobre las contraseñas WiFi

Los ejemplos 03 y 04 tienen el nombre y la contraseña de tu WiFi escritos en el código. **No subas tu contraseña real a GitHub.** Antes de hacer un commit, vuelve a dejar los valores de ejemplo (`"TU_WIFI"` / `"TU_CONTRASEÑA"`).
