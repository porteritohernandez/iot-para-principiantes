"""
01 - Blink (parpadeo) con Raspberry Pi
======================================
Hace parpadear un LED conectado al GPIO17.

Aprendes:
  - Importar la librería gpiozero
  - Crear un objeto LED y encenderlo/apagarlo
  - Hacer un bucle infinito y salir con Ctrl + C

Conexiones:
  GPIO17 (pin 11) -> resistencia 220 Ω -> pata larga del LED
  pata corta del LED -> GND (pin 6)

Ejecutar:
  python3 01_blink.py
"""

from time import sleep

from gpiozero import LED

# Creamos un LED en el GPIO17 (numeración BCM).
led = LED(17)

print("Parpadeando... pulsa Ctrl + C para salir.")

try:
    while True:          # bucle infinito
        led.on()         # encender
        print("Encendido")
        sleep(1)         # esperar 1 segundo

        led.off()        # apagar
        print("Apagado")
        sleep(1)
except KeyboardInterrupt:
    # Ctrl + C lanza KeyboardInterrupt: lo capturamos para salir con elegancia.
    print("\n¡Hasta luego!")

# Atajo: gpiozero también puede parpadear solo, en segundo plano:
#   led.blink(on_time=1, off_time=1)
