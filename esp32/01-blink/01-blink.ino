/*
  ESP32 - 01 - Blink
  ==================
  Parpadeo del LED integrado. Sirve para comprobar que el IDE,
  el driver USB y la placa están bien configurados.

  En la mayoría de placas ESP32 DevKit el LED azul está en el GPIO 2.
  Si tu placa no tiene LED integrado, conecta uno externo:
    GPIO 2 -> resistencia 220 Ω -> pata larga del LED; pata corta -> GND
*/

const int PIN_LED = 2;

void setup() {
  pinMode(PIN_LED, OUTPUT);

  Serial.begin(115200);
  Serial.println("¡Hola desde el ESP32!");
}

void loop() {
  digitalWrite(PIN_LED, HIGH);
  Serial.println("LED encendido");
  delay(500);

  digitalWrite(PIN_LED, LOW);
  Serial.println("LED apagado");
  delay(500);
}
