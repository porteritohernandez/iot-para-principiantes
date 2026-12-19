"""
ESP32 MicroPython - 02 - Botón
==============================
Usa el botón BOOT de la placa (GPIO 0): cada pulsación enciende o apaga
el LED azul (GPIO 2) y suma una al contador.

Aprendes:
  - Configurar un pin como entrada con pull-up interna
  - Interrupciones (IRQ): una función que se ejecuta SOLA al pulsar
  - Evitar los "rebotes" del botón con time.ticks_ms()

No hace falta conectar nada. Con un pulsador externo:
  GPIO 4 -> pulsador -> GND, y cambia PIN_BOTON a 4.
"""

import time

from machine import Pin

PIN_BOTON = 0   # botón BOOT
PIN_LED = 2     # LED azul

led = Pin(PIN_LED, Pin.OUT)

# PULL_UP: el pin lee 1 en reposo y 0 al pulsar (el botón lo une a GND).
boton = Pin(PIN_BOTON, Pin.IN, Pin.PULL_UP)

contador = 0
pulsado = False          # lo activa la interrupción; lo atiende el bucle
ultima_pulsacion = 0     # para ignorar rebotes
ANTIRREBOTE_MS = 200


def al_pulsar(pin):
    """Se ejecuta automáticamente al pulsar el botón (interrupción).

    Las interrupciones deben ser MUY cortas: aquí solo apuntamos que se
    pulsó y dejamos el trabajo (print, etc.) para el bucle principal.
    """
    global pulsado, ultima_pulsacion
    ahora = time.ticks_ms()
    # ticks_diff calcula la diferencia de tiempo de forma segura.
    if time.ticks_diff(ahora, ultima_pulsacion) > ANTIRREBOTE_MS:
        ultima_pulsacion = ahora
        pulsado = True


# IRQ_FALLING = "flanco de bajada": cuando el pin pasa de 1 a 0 (al pulsar).
boton.irq(trigger=Pin.IRQ_FALLING, handler=al_pulsar)

print("Pulsa el botón BOOT...")

while True:
    if pulsado:
        pulsado = False
        contador += 1
        led.value(not led.value())   # invertir el LED
        print("Pulsaciones:", contador, "| LED:", "encendido" if led.value() else "apagado")
    time.sleep_ms(10)
