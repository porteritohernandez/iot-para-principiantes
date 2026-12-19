"""
ESP32 MicroPython - 01 - Blink
==============================
Hace parpadear el LED azul de la placa (GPIO 2).

Aprendes:
  - El módulo machine, que da acceso al hardware
  - Configurar un pin como salida y encenderlo/apagarlo
  - Esperar con time.sleep()

No hace falta conectar nada. Si tu placa no tiene LED en el GPIO 2:
  GPIO 2 -> resistencia 220 Ω -> pata larga del LED; pata corta -> GND
"""

import time

from machine import Pin

# Pin.OUT = salida: el pin ENVÍA señal.
led = Pin(2, Pin.OUT)

print("Parpadeando... (pulsa Stop en Thonny para detener)")

while True:
    led.on()           # equivale a led.value(1)
    time.sleep(0.5)    # medio segundo
    led.off()          # equivale a led.value(0)
    time.sleep(0.5)

# Otra forma: led.value(not led.value()) invierte el estado actual.
