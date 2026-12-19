# 02 · Botón

Enciende un LED mientras pulsas un botón y cuenta las pulsaciones en el Monitor Serie.

## Materiales
- 1 pulsador
- 1 LED
- 1 resistencia de 220 Ω

## Conexiones

```
Arduino            Protoboard
───────            ──────────
Pin 2  ─────────── pata del pulsador
GND    ─────────── pata opuesta (en diagonal) del pulsador

Pin 8  ─── [220 Ω] ─── (+) LED (−) ─── GND
```

> No hace falta resistencia para el botón: usamos la **pull-up interna** con `INPUT_PULLUP`.

## ¿Qué es una resistencia pull-up?
Un pin de entrada sin conectar a nada "flota" y lee valores aleatorios. La pull-up lo conecta suavemente a 5 V para que, en reposo, lea siempre `HIGH`. Al pulsar el botón, el pin se conecta a GND y lee `LOW`.

## Retos
- Haz que cada pulsación **alterne** el LED (una pulsación enciende, la siguiente apaga).
- Añade un segundo botón que ponga el contador a cero.
