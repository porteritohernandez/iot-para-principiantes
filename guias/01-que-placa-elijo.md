# 01 · ¿Qué placa elijo?

Las tres placas son muy distintas. Esta tabla te ayuda a decidir.

| | Arduino UNO | ESP32 DevKit | Raspberry Pi 4/5 |
|---|---|---|---|
| **Qué es** | Microcontrolador | Microcontrolador con WiFi y Bluetooth | Ordenador completo con Linux |
| **Voltaje de los pines** | 5 V | **3,3 V** | **3,3 V** |
| **WiFi / Bluetooth** | No | Sí / Sí | Sí / Sí |
| **Entradas analógicas** | 6 (10 bits) | ~15 (12 bits) | **Ninguna** (necesita un conversor ADC) |
| **Lenguaje habitual** | C/C++ | C/C++ (también MicroPython) | Python (y casi cualquiera) |
| **Arranque** | Instantáneo | Instantáneo | 20-40 segundos (arranca Linux) |
| **Consumo** | Muy bajo | Bajo (tiene modo *deep sleep*) | Alto (necesita fuente de 3-5 A) |
| **Precio aproximado** | Bajo | Muy bajo | Medio |

## Recomendaciones

- **Nunca has tocado electrónica** → empieza con **Arduino UNO**. Es la placa más tolerante a errores (5 V), con más tutoriales y la más fácil de usar.
- **Quieres un proyecto conectado** (enviar datos a internet, controlar algo desde el móvil) → **ESP32**. Es barato y se programa igual que un Arduino, o en Python con [MicroPython](../esp32/micropython/README.md).
- **Necesitas una pantalla, cámara, base de datos o un servidor web completo** → **Raspberry Pi**.
- **Proyecto real a pilas** → ESP32 (por el modo de bajo consumo).

## Microcontrolador vs. ordenador

Un **microcontrolador** (Arduino, ESP32) ejecuta *un único programa* en bucle, desde que recibe corriente hasta que la pierde. Es muy fiable para leer sensores y controlar motores con precisión de tiempo.

Una **Raspberry Pi** ejecuta un sistema operativo completo. Puede hacer muchas cosas a la vez, pero hay que apagarla correctamente (`sudo shutdown now`) para no dañar la tarjeta SD.

> 💡 Muchos proyectos combinan ambas: un ESP32 lee los sensores y una Raspberry Pi guarda y muestra los datos.
