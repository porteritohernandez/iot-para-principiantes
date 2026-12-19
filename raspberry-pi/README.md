# Raspberry Pi

La Raspberry Pi es un ordenador completo del tamaño de una tarjeta de crédito. Tiene pines **GPIO** para conectar LEDs, botones y sensores, y la programaremos con **Python**.

## Preparación (una sola vez)

1. Descarga [Raspberry Pi Imager](https://www.raspberrypi.com/software/) en tu ordenador.
2. Graba **Raspberry Pi OS** en una tarjeta microSD. En el Imager, pulsa *Editar ajustes* para configurar el WiFi, el usuario y activar **SSH**.
3. Mete la tarjeta en la Raspberry Pi y enciéndela.
4. Abre una terminal (en la propia Raspberry o por SSH: `ssh usuario@raspberrypi.local`) e instala las librerías:
   ```bash
   sudo apt update
   sudo apt install -y python3-gpiozero python3-flask
   ```
5. Descarga este repositorio:
   ```bash
   git clone https://github.com/porteritohernandez/iot-para-principiantes.git
   cd iot-para-principiantes/raspberry-pi/ejemplos
   ```

## Ejecutar un ejemplo

```bash
python3 01_blink.py
```

Para detenerlo pulsa **Ctrl + C**.

## ⚠️ Antes de conectar nada

- Los GPIO trabajan a **3,3 V**. **Nunca** conectes 5 V a un pin GPIO.
- Usamos la numeración **BCM** (`GPIO17`), no el número físico del pin. Escribe `pinout` en la terminal para ver un mapa de tu placa.
- Apaga siempre con `sudo shutdown now` antes de desenchufar.

## Mapa de pines (los que usan los ejemplos)

```
               3V3  (1) (2)  5V
             GPIO2  (3) (4)  5V
             GPIO3  (5) (6)  GND  ◀── GND
             GPIO4  (7) (8)  GPIO14
               GND  (9) (10) GPIO15
  LED ──▶   GPIO17 (11) (12) GPIO18  ◀── LED PWM (ejemplo 03)
  Botón ──▶ GPIO27 (13) (14) GND
            GPIO22 (15) (16) GPIO23
               3V3 (17) (18) GPIO24
                         ...
```

## Ejemplos

| # | Archivo | Materiales | Aprendes |
|---|---------|------------|----------|
| 01 | [01_blink.py](ejemplos/01_blink.py) | LED + 220 Ω | Controlar un GPIO con `gpiozero` |
| 02 | [02_boton.py](ejemplos/02_boton.py) | LED, 220 Ω, pulsador | Eventos (`when_pressed`) |
| 03 | [03_led_pwm.py](ejemplos/03_led_pwm.py) | LED + 220 Ω | Brillo variable con `PWMLED` |
| 04 | [04_temperatura_cpu.py](ejemplos/04_temperatura_cpu.py) | Nada | Leer datos del sistema y guardarlos en CSV |
| 05 | [05_servidor_web_led.py](ejemplos/05_servidor_web_led.py) | LED + 220 Ω | Controlar el GPIO desde el navegador con Flask |

## Conexiones comunes

**LED** (ejemplos 01, 02 y 05):
```
GPIO17 (pin 11) ──── [220 Ω] ──── (+) LED (−) ──── GND (pin 6)
```

**Pulsador** (ejemplo 02):
```
GPIO27 (pin 13) ──── pulsador ──── GND (pin 14)
```
(`gpiozero` activa la resistencia pull-up interna automáticamente.)

**LED PWM** (ejemplo 03):
```
GPIO18 (pin 12) ──── [220 Ω] ──── (+) LED (−) ──── GND
```

## ¿Sin Raspberry a mano?

`gpiozero` permite simular los pines para probar el código en cualquier ordenador:
```bash
pip install gpiozero        # en tu ordenador, no en la Raspberry
GPIOZERO_PIN_FACTORY=mock python3 01_blink.py
```
La simulación sirve para los ejemplos 01 y 02. El 03 (PWM) y los que leen la temperatura de la CPU (04 y 05) necesitan una Raspberry Pi de verdad.
