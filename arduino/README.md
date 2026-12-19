# Arduino

## Preparación (una sola vez)

1. Descarga e instala el [Arduino IDE 2](https://www.arduino.cc/en/software).
2. Conecta la placa por USB.
3. En **Herramientas → Placa**, elige tu modelo (por ejemplo *Arduino UNO*).
4. En **Herramientas → Puerto**, elige el puerto que aparece al conectar la placa (`COM3` en Windows, `/dev/ttyUSB0` o `/dev/ttyACM0` en Linux, `/dev/cu.usbmodem…` en Mac).

> 💡 ¿Prefieres un editor más potente? Consulta la guía [VS Code y PlatformIO](../guias/03-vscode-platformio.md).

## Cómo abrir un ejemplo

Cada ejemplo está en su propia carpeta, y el archivo `.ino` se llama igual que la carpeta (el IDE de Arduino lo exige).

1. **Archivo → Abrir…** y elige el `.ino`.
2. Pulsa **✔ Verificar** para compilar.
3. Pulsa **→ Subir** para cargarlo en la placa.
4. Si el ejemplo usa `Serial`, abre **Herramientas → Monitor Serie** y elige **115200 baudios**.

## Estructura de un programa (sketch)

```cpp
void setup() {
  // Se ejecuta UNA vez al encender o reiniciar la placa.
  // Aquí se configuran los pines y se inicia la comunicación.
}

void loop() {
  // Se repite SIN PARAR mientras la placa tenga corriente.
}
```

## Ejemplos

| # | Ejemplo | Materiales | Aprendes |
|---|---------|------------|----------|
| 01 | [Blink](01-blink) | Solo la placa | `pinMode`, `digitalWrite`, `delay` |
| 02 | [Botón](02-boton) | Pulsador, LED, 220 Ω | `digitalRead`, `INPUT_PULLUP` |
| 03 | [Potenciómetro + PWM](03-potenciometro-pwm) | Potenciómetro 10 kΩ, LED, 220 Ω | `analogRead`, `map`, `analogWrite` |
| 04 | [Sensor DHT11](04-sensor-dht11) | DHT11 o DHT22 | Librerías, Monitor Serie |
| 05 | [Servo](05-servo) | Servo SG90, potenciómetro | Librería `Servo` |

## Pines del Arduino UNO

| Pines | Tipo | Notas |
|-------|------|-------|
| D0, D1 | Digital | Se usan para la comunicación USB: evítalos |
| D2 – D13 | Digital | D13 tiene el LED integrado (`LED_BUILTIN`) |
| D3, D5, D6, D9, D10, D11 | Digital + PWM | Marcados con `~` en la placa |
| A0 – A5 | Analógico | Valores de 0 a 1023 |
| 5V, 3.3V, GND | Alimentación | |
