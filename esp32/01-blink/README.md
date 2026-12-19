# ESP32 · 01 · Blink

Hace parpadear el LED integrado (GPIO 2) y escribe mensajes en el Monitor Serie.

## Pasos
1. Configura el IDE siguiendo la [guía del ESP32](../README.md#preparación-una-sola-vez).
2. Abre `01-blink.ino` y pulsa **Subir** (si se queda en `Connecting...`, mantén pulsado **BOOT**).
3. Abre el **Monitor Serie** a **115200** baudios.

Si ves el LED parpadeando y los mensajes `LED encendido` / `LED apagado`, ¡todo está listo!

## ¿Mi placa no tiene LED?
Algunas placas no traen LED en el GPIO 2. Conecta uno externo:

```
GPIO 2 ──── [220 Ω] ──── (+) LED (−) ──── GND
```
