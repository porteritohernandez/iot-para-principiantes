# 05 · Servo

Controla el ángulo de un servomotor girando un potenciómetro.

## Materiales
- 1 microservo SG90
- 1 potenciómetro de 10 kΩ

## Conexiones

```
Servo SG90             Arduino
──────────             ───────
Marrón  (GND)   ─────── GND
Rojo    (+5V)   ─────── 5V
Naranja (señal) ─────── Pin 9

Potenciómetro: [5V]──(extremo)  (centro)──[A0]  (extremo)──[GND]
```

> ⚠️ Un SG90 puede alimentarse desde el Arduino. Para servos más grandes o varios servos, usa una **fuente externa de 5 V** y une su GND con el GND del Arduino.

## ¿Cómo funciona un servo?
Un servo recibe pulsos cada 20 ms. La **duración** del pulso indica el ángulo (≈1 ms = 0°, ≈2 ms = 180°). La librería `Servo` se encarga de todo: solo tienes que llamar a `write(angulo)`.

## Retos
- Haz un "barrido" automático de 0° a 180° y vuelta, sin potenciómetro.
- Combínalo con el sensor DHT11 para hacer un termómetro de aguja.
