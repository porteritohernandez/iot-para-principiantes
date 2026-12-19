"""
02 - Botón con Raspberry Pi
===========================
Enciende el LED mientras se mantiene pulsado el botón y cuenta las pulsaciones.

Aprendes:
  - Leer un pulsador con gpiozero
  - Usar eventos: funciones que se ejecutan solas al pulsar o soltar
  - Mantener el programa vivo con pause()

Conexiones:
  LED:      GPIO17 (pin 11) -> 220 Ω -> pata larga del LED; pata corta -> GND
  Pulsador: GPIO27 (pin 13) -> pulsador -> GND (pin 14)
            (no hace falta resistencia: gpiozero activa la pull-up interna)

Ejecutar:
  python3 02_boton.py
"""

from signal import pause

from gpiozero import LED, Button

led = LED(17)
# bounce_time evita los "rebotes" del contacto metálico (en segundos).
boton = Button(27, bounce_time=0.05)

contador = 0


def al_pulsar():
    """Se ejecuta automáticamente cada vez que se pulsa el botón."""
    global contador
    contador += 1
    led.on()
    print(f"Pulsaciones: {contador}")


def al_soltar():
    """Se ejecuta automáticamente al soltar el botón."""
    led.off()


# Conectamos los eventos con nuestras funciones (¡sin paréntesis!).
boton.when_pressed = al_pulsar
boton.when_released = al_soltar

print("Pulsa el botón... (Ctrl + C para salir)")

try:
    pause()  # espera para siempre mientras los eventos hacen el trabajo
except KeyboardInterrupt:
    print(f"\nTotal de pulsaciones: {contador}")
