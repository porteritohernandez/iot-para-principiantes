# ESP32 · 03 · Servidor web con LED

Controla un LED desde el navegador de tu móvil. ¡Tu primer proyecto IoT!

## Materiales
- Solo la placa (usa el LED integrado en el GPIO 2)
- Opcional: 1 LED + 1 resistencia de 220 Ω

## Pasos
1. Abre `03-servidor-web-led.ino`.
2. Cambia `TU_WIFI` y `TU_CONTRASEÑA` por los datos de tu red.
   > El ESP32 solo funciona con WiFi de **2,4 GHz** (no con redes de 5 GHz).
3. Sube el programa y abre el **Monitor Serie** a 115200.
4. Verás algo como:
   ```
   Conectando a MiCasa
   .....
   ¡Conectado!
   Abre en el navegador: http://192.168.1.50
   ```
5. Escribe esa dirección en el navegador de un móvil conectado a la **misma red**.

## ¿Cómo funciona?

```
 Móvil                         ESP32
 ─────                         ─────
 GET /      ───────────────▶   manejarInicio() → envía la página
 GET /on    ───────────────▶   manejarOn()     → enciende el LED
                               y redirige a "/"
```

Cada botón de la página es un enlace a una dirección (`/on` o `/off`). El ESP32 ejecuta una función distinta según la dirección que visitas.

## Retos
- Añade un tercer botón "Parpadear".
- Controla dos LEDs de colores distintos.
- Cambia el LED por un relé para encender una lámpara (⚠️ **solo con supervisión de un adulto si trabajas con 230 V**; mejor empieza con una tira LED de 12 V).
