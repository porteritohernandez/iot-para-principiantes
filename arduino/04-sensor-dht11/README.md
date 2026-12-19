# 04 · Sensor DHT11 / DHT22

Mide temperatura y humedad y las muestra en el Monitor Serie.

## Materiales
- 1 sensor DHT11 (azul) o DHT22 (blanco), mejor en módulo de 3 patas

## Instalar la librería
1. **Programa → Incluir librería → Administrar bibliotecas…**
2. Busca **DHT sensor library** (de Adafruit) e instálala.
3. Cuando pregunte, pulsa **Instalar todo** para añadir también *Adafruit Unified Sensor*.

## Conexiones

```
Módulo DHT        Arduino
──────────        ───────
  + (VCC)  ─────── 5V
  S (DATA) ─────── Pin 4
  − (GND)  ─────── GND
```

> Si tu sensor tiene **4 patas** (sin placa), pon una resistencia de 10 kΩ entre DATA y VCC. La tercera pata no se usa.

## Resultado esperado (Monitor Serie a 115200)

```
Temperatura: 23.0 °C | Humedad: 45 % | Sensación térmica: 22.7 °C
```

## Retos
- Enciende un LED rojo si la temperatura supera los 28 °C.
- Calcula la temperatura máxima y mínima desde que se encendió la placa.
- Continúa en el [ejemplo 04 del ESP32](../../esp32/04-sensor-web) para ver estos datos en el móvil.
