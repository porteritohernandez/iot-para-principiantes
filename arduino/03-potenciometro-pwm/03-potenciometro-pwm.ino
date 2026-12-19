/*
  03 - Potenciómetro + PWM
  ========================
  Al girar un potenciómetro, cambia el brillo de un LED.

  Aprendes:
    - Leer una entrada analógica con analogRead()   -> valor de 0 a 1023
    - Convertir rangos con map()
    - Regular el brillo con PWM usando analogWrite() -> valor de 0 a 255

  Conexiones:
    - Potenciómetro: patas de los extremos a 5V y GND, pata central a A0
    - LED: pin 9 (tiene "~", admite PWM) -> 220 Ω -> pata larga; pata corta -> GND
*/

const int PIN_POT = A0;
const int PIN_LED = 9;  // Debe ser un pin PWM: 3, 5, 6, 9, 10 u 11 en el UNO

void setup() {
  pinMode(PIN_LED, OUTPUT);
  // Los pines analógicos ya son entradas por defecto: no hace falta pinMode.
  Serial.begin(115200);
}

void loop() {
  // analogRead convierte un voltaje de 0-5 V en un número de 0 a 1023.
  int lectura = analogRead(PIN_POT);

  // analogWrite acepta valores de 0 a 255, así que convertimos el rango.
  // map(valor, desdeMin, desdeMax, hastaMin, hastaMax)
  int brillo = map(lectura, 0, 1023, 0, 255);

  analogWrite(PIN_LED, brillo);

  // Mostramos los valores. Abre también Herramientas -> Plotter Serie
  // para verlos en una gráfica.
  Serial.print("lectura:");
  Serial.print(lectura);
  Serial.print(" brillo:");
  Serial.println(brillo);

  delay(50);
}
