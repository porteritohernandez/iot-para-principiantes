"""
ESP32 MicroPython - 05 - Sensor de temperatura y humedad DHT11 / DHT22
======================================================================
Lee temperatura y humedad cada 2 segundos.

Aprendes:
  - Usar el módulo dht (viene incluido en MicroPython para ESP32)
  - Gestionar errores con try / except

Conexiones (módulo DHT de 3 patas):
  VCC (+)  -> 3V3
  DATA (S) -> GPIO 4
  GND (-)  -> GND
"""

import time

import dht
from machine import Pin

# Cambia DHT11 por DHT22 si tienes ese modelo (el blanco, más preciso).
sensor = dht.DHT11(Pin(4))

print("Leyendo sensor DHT...")

while True:
    try:
        sensor.measure()               # hace la medición
        temperatura = sensor.temperature()   # en °C
        humedad = sensor.humidity()          # en %
        print("Temperatura: {} °C | Humedad: {} %".format(temperatura, humedad))
    except OSError:
        # Si el sensor no responde, MicroPython lanza OSError.
        print("Error al leer el sensor. ¿Está bien conectado?")

    # El DHT necesita al menos 1 s (DHT11) o 2 s (DHT22) entre lecturas.
    time.sleep(2)
