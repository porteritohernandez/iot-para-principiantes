# IoT para principiantes 🔌

Códigos de ejemplo y guías paso a paso para dar los primeros pasos con **Arduino**, **ESP32** y **Raspberry Pi**.
Todo está escrito en español, con comentarios línea por línea, para que entiendas *qué* hace cada parte y *por qué*.

## ¿Por dónde empiezo?

1. Lee la guía general: [Primeros pasos en electrónica](guias/00-primeros-pasos.md) (componentes, ley de Ohm, protoboard, seguridad).
2. Elige tu placa:

| Placa | Ideal para | Lenguaje | Guía |
|-------|------------|----------|------|
| **Arduino UNO / Nano** | Aprender electrónica básica, sensores y motores | C/C++ (Arduino) | [arduino/](arduino/README.md) |
| **ESP32** | Proyectos con WiFi y Bluetooth (IoT de verdad) | C/C++ (Arduino) o MicroPython | [esp32/](esp32/README.md) · [MicroPython](esp32/micropython/README.md) |
| **Raspberry Pi** | Un mini-ordenador con Linux: servidores, cámaras, Python | Python | [raspberry-pi/](raspberry-pi/README.md) |

3. Sigue los ejemplos **en orden**: cada uno introduce una idea nueva sobre el anterior.

## Contenido

### Guías
- [00 · Primeros pasos en electrónica](guias/00-primeros-pasos.md)
- [01 · ¿Qué placa elijo?](guias/01-que-placa-elijo.md)
- [02 · Solución de problemas comunes](guias/02-solucion-de-problemas.md)
- [03 · Programar con VS Code y PlatformIO](guias/03-vscode-platformio.md)

### Arduino
| # | Ejemplo | Aprendes |
|---|---------|----------|
| 01 | [Blink](arduino/01-blink) | Estructura `setup()`/`loop()`, salidas digitales |
| 02 | [Botón](arduino/02-boton) | Entradas digitales, resistencia pull-up |
| 03 | [Potenciómetro + PWM](arduino/03-potenciometro-pwm) | Entradas analógicas, `map()`, brillo con PWM |
| 04 | [Sensor DHT11](arduino/04-sensor-dht11) | Librerías, temperatura y humedad, Monitor Serie |
| 05 | [Servo](arduino/05-servo) | Controlar un servomotor |

### ESP32
| # | Ejemplo | Aprendes |
|---|---------|----------|
| 01 | [Blink](esp32/01-blink) | Configurar el ESP32 en el IDE de Arduino |
| 02 | [Escanear WiFi](esp32/02-escanear-wifi) | Usar la radio WiFi |
| 03 | [Servidor web con LED](esp32/03-servidor-web-led) | Controlar un LED desde el móvil |
| 04 | [Sensor en la web](esp32/04-sensor-web) | Mostrar temperatura en una página web |

### ESP32 con MicroPython
| # | Ejemplo | Aprendes |
|---|---------|----------|
| 01 | [Blink](esp32/micropython/01_blink.py) | Instalar MicroPython con Thonny, `machine.Pin` |
| 02 | [Botón](esp32/micropython/02_boton.py) | Entradas e interrupciones con el botón BOOT |
| 03 | [Potenciómetro + PWM](esp32/micropython/03_potenciometro_pwm.py) | `ADC` y `PWM` |
| 04 | [Escanear WiFi](esp32/micropython/04_escanear_wifi.py) | Módulo `network` |
| 05 | [Sensor DHT](esp32/micropython/05_sensor_dht.py) | Módulo `dht` y gestión de errores |
| 06 | [Servidor web con LED](esp32/micropython/06_servidor_web_led.py) | Servidor web con `socket` |
| 07 | [Sensor en la web](esp32/micropython/07_sensor_web.py) | Página web y JSON con datos del sensor |

### Raspberry Pi
| # | Ejemplo | Aprendes |
|---|---------|----------|
| 01 | [Blink](raspberry-pi/ejemplos/01_blink.py) | GPIO con `gpiozero` |
| 02 | [Botón](raspberry-pi/ejemplos/02_boton.py) | Eventos al pulsar |
| 03 | [LED con PWM](raspberry-pi/ejemplos/03_led_pwm.py) | Brillo variable |
| 04 | [Temperatura de la CPU](raspberry-pi/ejemplos/04_temperatura_cpu.py) | Leer datos del sistema y guardarlos en CSV |
| 05 | [Servidor web con LED](raspberry-pi/ejemplos/05_servidor_web_led.py) | Controlar el GPIO desde el navegador con Flask |

## Kit de materiales recomendado

Para seguir todos los ejemplos te basta con:

- 1 placa (Arduino UNO, ESP32 DevKit o Raspberry Pi 3/4/5)
- 1 protoboard y cables dupont (macho-macho y macho-hembra)
- LEDs de colores y resistencias de 220 Ω
- 2 pulsadores
- 1 potenciómetro de 10 kΩ
- 1 sensor DHT11 o DHT22
- 1 microservo SG90
- Cable USB adecuado a tu placa (¡que sirva para **datos**, no solo para cargar!)

## Apoya el proyecto ❤️

Este repositorio es gratuito. Si te ha ayudado, puedes apoyarlo con el botón **Sponsor** de arriba, o dándole una ⭐ para que llegue a más gente.

## Contribuir

¿Encontraste un error o quieres añadir un ejemplo? ¡Abre un *issue* o un *pull request*!
Mantén el estilo: comentarios en español, un concepto nuevo por ejemplo y un README con el esquema de conexión.

## Licencia

[MIT](LICENSE): úsalo, cópialo y modifícalo libremente.
