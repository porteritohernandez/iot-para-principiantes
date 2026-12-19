# ESP32 · 04 · Sensor en la web

Una mini estación meteorológica: consulta la temperatura y la humedad desde el móvil.

## Materiales
- 1 sensor DHT11 o DHT22 (módulo de 3 patas)
- Librería **DHT sensor library** de Adafruit (se instala igual que en el [ejemplo 04 de Arduino](../../arduino/04-sensor-dht11))

## Conexiones

```
Módulo DHT        ESP32
──────────        ─────
  + (VCC)  ─────── 3V3
  S (DATA) ─────── GPIO 4
  − (GND)  ─────── GND
```

## Pasos
1. Cambia `TU_WIFI` y `TU_CONTRASEÑA` en el código.
2. Sube el programa y abre el Monitor Serie para ver la IP.
3. Abre `http://<IP>` en el móvil → verás la página con los datos.
4. Abre `http://<IP>/datos` → verás los datos en JSON:
   ```json
   {"temperatura":23.0,"humedad":45.0}
   ```

## La idea clave: `millis()` en lugar de `delay()`
Si usáramos `delay(2000)` para esperar entre lecturas, el ESP32 estaría "dormido" 2 segundos y **no atendería** a los navegadores. Con `millis()` comprobamos si ya pasó el tiempo y, mientras tanto, el programa sigue funcionando.

```cpp
if (millis() - ultimaLectura >= INTERVALO_MS) {
  ultimaLectura = millis();
  leerSensor();
}
```

## Retos
- Muestra también la temperatura máxima y mínima.
- Lee `/datos` desde la Raspberry Pi con Python (`requests.get(...)`) y guarda un histórico en CSV.
