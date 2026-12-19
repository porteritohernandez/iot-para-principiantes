/*
  05 - Servo controlado con un potenciómetro
  ==========================================
  El servo gira de 0° a 180° siguiendo la posición del potenciómetro.

  Aprendes:
    - Usar la librería Servo (ya viene con el IDE de Arduino)
    - Reutilizar lo aprendido en el ejemplo 03 (analogRead + map)

  Conexiones:
    - Servo marrón  -> GND
    - Servo rojo    -> 5V
    - Servo naranja -> pin 9 (señal)
    - Potenciómetro: extremos a 5V y GND, centro a A0
*/

#include <Servo.h>

const int PIN_SERVO = 9;
const int PIN_POT = A0;

Servo miServo;  // creamos un objeto para controlar el servo

void setup() {
  miServo.attach(PIN_SERVO);  // indicamos a qué pin está conectado
  Serial.begin(115200);
}

void loop() {
  int lectura = analogRead(PIN_POT);           // 0 - 1023
  int angulo = map(lectura, 0, 1023, 0, 180);  // 0° - 180°

  miServo.write(angulo);  // el servo se mueve a ese ángulo

  Serial.print("Ángulo: ");
  Serial.println(angulo);

  delay(15);  // damos tiempo al servo para llegar a la posición
}
