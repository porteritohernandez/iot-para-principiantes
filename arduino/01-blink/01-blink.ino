/*
  01 - Blink (parpadeo)
  =====================
  El "Hola mundo" de la electrónica: hace parpadear el LED que trae
  la propia placa, sin conectar nada.

  Aprendes:
    - La estructura setup() / loop()
    - Configurar un pin como salida con pinMode()
    - Encender y apagar con digitalWrite()
    - Esperar con delay()
*/

// LED_BUILTIN es una constante que ya trae Arduino con el número de pin
// del LED integrado (en el Arduino UNO es el pin 13).
const int PIN_LED = LED_BUILTIN;

// Tiempo que el LED pasa encendido y apagado, en milisegundos.
// 1000 ms = 1 segundo. ¡Prueba a cambiarlo!
const int TIEMPO_MS = 1000;

void setup() {
  // Le decimos a la placa que este pin va a ENVIAR señal (salida).
  pinMode(PIN_LED, OUTPUT);
}

void loop() {
  digitalWrite(PIN_LED, HIGH);  // HIGH = 5 V -> LED encendido
  delay(TIEMPO_MS);             // esperamos

  digitalWrite(PIN_LED, LOW);   // LOW = 0 V -> LED apagado
  delay(TIEMPO_MS);             // esperamos y loop() vuelve a empezar
}
