# 03 · Potenciómetro + PWM

Gira el potenciómetro para cambiar el brillo del LED.

## Materiales
- 1 potenciómetro de 10 kΩ
- 1 LED
- 1 resistencia de 220 Ω

## Conexiones

```
Potenciómetro:   [5V]──(extremo)   (centro)──[A0]   (extremo)──[GND]

Pin 9 ─── [220 Ω] ─── (+) LED (−) ─── GND
```

## ¿Qué es el PWM?
Un pin digital solo puede dar 0 V o 5 V. El **PWM** (modulación por ancho de pulso) lo enciende y apaga cientos de veces por segundo. Si está encendido el 50 % del tiempo, el LED parece brillar a la mitad. `analogWrite(pin, 128)` ≈ 50 %.

```
analogWrite(9, 64)   ▁▁▁█▁▁▁█▁▁▁█   25 % → brillo bajo
analogWrite(9, 191)  ▁███▁███▁███   75 % → brillo alto
```

## Pruébalo
Abre **Herramientas → Plotter Serie** para ver una gráfica en tiempo real de los valores mientras giras el potenciómetro.

## Retos
- Usa el potenciómetro para cambiar la **velocidad** de parpadeo del ejemplo 01.
- Sustituye el potenciómetro por una fotorresistencia (LDR) y una resistencia de 10 kΩ para crear una luz nocturna automática.
