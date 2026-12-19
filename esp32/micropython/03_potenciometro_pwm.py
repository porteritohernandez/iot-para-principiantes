"""
ESP32 MicroPython - 03 - Potenciómetro + PWM
============================================
Al girar el potenciómetro cambia el brillo del LED azul de la placa.

Aprendes:
  - Leer una entrada analógica con ADC
  - Regular el brillo con PWM
  - Convertir un rango de valores en otro

Conexiones:
  Potenciómetro: extremos a 3V3 y GND, pata central al GPIO 34
  (el LED es el integrado en el GPIO 2; no hay que conectarlo)
"""

import time

from machine import ADC, PWM, Pin

# GPIO 34 pertenece al ADC1, que funciona aunque el WiFi esté activo.
pot = ADC(Pin(34))
# ATTN_11DB permite medir todo el rango de 0 a ~3,3 V.
pot.atten(ADC.ATTN_11DB)

# PWM a 1000 Hz: el LED se enciende y apaga 1000 veces por segundo.
led = PWM(Pin(2), freq=1000)


def convertir(valor, desde_min, desde_max, hasta_min, hasta_max):
    """Igual que map() de Arduino: pasa un valor de un rango a otro."""
    return (valor - desde_min) * (hasta_max - hasta_min) // (desde_max - desde_min) + hasta_min


print("Gira el potenciómetro...")

while True:
    # read_u16() devuelve siempre un valor de 0 a 65535,
    # y duty_u16() acepta ese mismo rango: ¡no hace falta convertir!
    lectura = pot.read_u16()
    led.duty_u16(lectura)

    porcentaje = convertir(lectura, 0, 65535, 0, 100)
    print("Lectura:", lectura, "| Brillo:", porcentaje, "%")

    time.sleep_ms(100)
