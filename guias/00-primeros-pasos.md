# 00 · Primeros pasos en electrónica

Antes de programar una placa conviene entender cuatro ideas básicas. No hace falta saber física: con esto tienes suficiente para todos los ejemplos del repositorio.

## 1. Voltaje, corriente y resistencia

| Magnitud | Unidad | Analogía con agua |
|----------|--------|-------------------|
| **Voltaje (V)** | voltios (V) | La *presión* del agua |
| **Corriente (I)** | amperios (A), normalmente miliamperios (mA) | La *cantidad* de agua que pasa |
| **Resistencia (R)** | ohmios (Ω) | Lo *estrecho* de la tubería |

Se relacionan con la **ley de Ohm**:

```
V = I × R      →      R = V / I
```

### Ejemplo: ¿qué resistencia necesita un LED?

Un LED rojo consume unos 2 V y aguanta unos 20 mA (0,02 A). Si la placa da 5 V:

```
R = (5 V − 2 V) / 0,02 A = 150 Ω
```

En la práctica usamos **220 Ω** (un valor comercial un poco mayor, más seguro). Con placas de 3,3 V (ESP32, Raspberry Pi) también funciona: el LED brilla algo menos.

> ⚠️ **Nunca conectes un LED sin resistencia.** Se quemará el LED o, peor, el pin de la placa.

## 2. La protoboard

La protoboard permite montar circuitos sin soldar.

```
   +  −          a b c d e   f g h i j          +  −
  ┌──┬──┐       ┌─────────┐ ┌─────────┐       ┌──┬──┐
  │● │● │   1   │● ● ● ● ●│ │● ● ● ● ●│       │● │● │
  │● │● │   2   │● ● ● ● ●│ │● ● ● ● ●│       │● │● │
  │● │● │   3   │● ● ● ● ●│ │● ● ● ● ●│       │● │● │
  │  ⋮  │       │    ⋮    │ │    ⋮    │       │  ⋮  │
  └──┴──┘       └─────────┘ └─────────┘       └──┴──┘
  columnas      filas: a-e conectadas        columnas
  verticales    entre sí (igual f-j)         verticales
  conectadas    El canal central las separa  conectadas
```

- Los **raíles laterales** (+ y −) recorren toda la placa en vertical: úsalos para la alimentación y GND.
- Cada **fila de 5 agujeros** (a-e o f-j) está conectada por dentro.
- El **canal central** separa los dos lados: ahí se colocan los chips y los pulsadores.

## 3. Componentes que vas a usar

| Componente | Para qué sirve | Detalle importante |
|------------|----------------|--------------------|
| **LED** | Emitir luz | Tiene polaridad: pata **larga = ánodo (+)**, pata corta = cátodo (−) |
| **Resistencia** | Limitar la corriente | No tiene polaridad. Se identifica por bandas de colores (220 Ω = rojo-rojo-marrón) |
| **Pulsador** | Entrada del usuario | Las patas enfrentadas *en diagonal* son las que se conectan al pulsar |
| **Potenciómetro** | Resistencia variable (una rueda) | 3 patas: extremos a VCC y GND, la del centro da el valor |
| **DHT11 / DHT22** | Medir temperatura y humedad | El DHT22 es más preciso; ambos se usan igual |
| **Servo SG90** | Girar a un ángulo concreto (0°-180°) | Cables: marrón = GND, rojo = 5 V, naranja = señal |

## 4. Digital vs. analógico

- **Digital**: solo dos estados, `HIGH` (encendido, 1) o `LOW` (apagado, 0). Ejemplo: un botón.
- **Analógico**: cualquier valor dentro de un rango. Ejemplo: un potenciómetro o un sensor de luz.
- **PWM**: un truco para *simular* una salida analógica encendiendo y apagando muy rápido. Sirve para regular el brillo de un LED o la velocidad de un motor.

## 5. Normas de seguridad

1. **Desconecta la placa** del USB antes de cambiar cables.
2. **Comprueba el voltaje**: ESP32 y Raspberry Pi trabajan a **3,3 V** en sus pines. Meterles 5 V en un GPIO puede romperlos.
3. **Revisa que no haya cortocircuitos**: nunca unas directamente 5 V (o 3,3 V) con GND.
4. Los motores consumen mucha corriente: para más de un servo, usa una **fuente externa** (con GND común con la placa).
5. Si algo se calienta o huele a quemado, **desconecta de inmediato**.

## 6. Instalar el software

| Placa | Software |
|-------|----------|
| Arduino y ESP32 | [Arduino IDE 2](https://www.arduino.cc/en/software) (gratuito) |
| Raspberry Pi | [Raspberry Pi Imager](https://www.raspberrypi.com/software/) para instalar Raspberry Pi OS; Python ya viene incluido |

Cuando lo tengas, ve a la guía de tu placa: [Arduino](../arduino/README.md) · [ESP32](../esp32/README.md) · [Raspberry Pi](../raspberry-pi/README.md).
