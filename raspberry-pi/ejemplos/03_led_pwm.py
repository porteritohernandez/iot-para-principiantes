"""
03 - LED con brillo variable (PWM)
==================================
El LED se enciende y se apaga poco a poco, como si "respirara".

Aprendes:
  - Usar PWMLED para controlar el brillo (valor de 0.0 a 1.0)
  - Bucles for con range()

Conexiones:
  GPIO18 (pin 12) -> 220 Ω -> pata larga del LED; pata corta -> GND

Ejecutar:
  python3 03_led_pwm.py
"""

from time import sleep

from gpiozero import PWMLED

led = PWMLED(18)

PASOS = 50          # cuántos niveles de brillo usamos
PAUSA = 0.02        # segundos entre un nivel y el siguiente

print("Efecto respiración... (Ctrl + C para salir)")

try:
    while True:
        # Subir el brillo: 0.0, 0.02, 0.04 ... 1.0
        for i in range(PASOS + 1):
            led.value = i / PASOS
            sleep(PAUSA)

        # Bajar el brillo: 1.0 ... 0.0
        for i in range(PASOS, -1, -1):
            led.value = i / PASOS
            sleep(PAUSA)
except KeyboardInterrupt:
    led.off()
    print("\nFin.")

# Atajo: gpiozero tiene esto ya hecho:
#   led.pulse(fade_in_time=1, fade_out_time=1)
