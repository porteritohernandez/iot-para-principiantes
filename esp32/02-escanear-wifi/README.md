# ESP32 · 02 · Escanear WiFi

Muestra las redes WiFi cercanas y su intensidad de señal. **No necesitas conectar nada.**

## Resultado esperado (Monitor Serie a 115200)

```
Buscando redes...
3 redes encontradas:
1. MiCasa  (-42 dBm, Excelente) [protegida]
2. Vecino_5G  (-68 dBm, Regular) [protegida]
3. Cafeteria  (-81 dBm, Débil) [abierta]
```

## ¿Qué es el RSSI?
Es la intensidad de la señal en **dBm**. Siempre es negativo: cuanto **más cerca de 0**, mejor.

| RSSI | Calidad |
|------|---------|
| > −50 dBm | Excelente |
| −50 a −60 | Buena |
| −60 a −70 | Regular |
| < −70 | Débil (puede haber cortes) |

## Retos
- Enciende el LED (GPIO 2) solo si detecta una red concreta (tu WiFi).
- Recorre tu casa con la placa conectada a un portátil para encontrar el punto con mejor cobertura.
