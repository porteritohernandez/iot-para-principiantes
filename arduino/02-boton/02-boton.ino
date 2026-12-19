/*
  02 - Botón
  ==========
  Enciende un LED mientras se mantiene pulsado un botón y, además,
  cuenta cuántas veces se ha pulsado.

  Aprendes:
    - Leer una entrada digital con digitalRead()
    - Usar la resistencia pull-up interna (INPUT_PULLUP)
    - Detectar el "flanco" (el momento justo en que se pulsa)
    - Enviar mensajes al ordenador con Serial

  Conexiones:
    - Pulsador: una pata al pin 2, la pata opuesta en diagonal a GND
    - LED: pin 8 -> resistencia 220 Ω -> pata larga del LED; pata corta -> GND
*/

const int PIN_BOTON = 2;
const int PIN_LED = 8;

// Guardamos el estado anterior del botón para saber cuándo CAMBIA.
int estadoAnterior = HIGH;
int contador = 0;

void setup() {
  // INPUT_PULLUP activa una resistencia interna que mantiene el pin en HIGH.
  // Por eso la lógica queda "al revés":
  //   botón SUELTO  -> HIGH
  //   botón PULSADO -> LOW (porque lo conecta a GND)
  pinMode(PIN_BOTON, INPUT_PULLUP);
  pinMode(PIN_LED, OUTPUT);

  // Inicia la comunicación con el ordenador a 115200 baudios.
  Serial.begin(115200);
  Serial.println("Pulsa el botón...");
}

void loop() {
  int estadoActual = digitalRead(PIN_BOTON);

  // 1) El LED sigue al botón: encendido mientras está pulsado.
  if (estadoActual == LOW) {
    digitalWrite(PIN_LED, HIGH);
  } else {
    digitalWrite(PIN_LED, LOW);
  }

  // 2) Contamos solo cuando el botón PASA de suelto a pulsado.
  //    Si no, contaríamos cientos de veces mientras lo mantenemos pulsado.
  if (estadoAnterior == HIGH && estadoActual == LOW) {
    contador++;
    Serial.print("Pulsaciones: ");
    Serial.println(contador);
  }

  estadoAnterior = estadoActual;

  // Pequeña pausa para evitar los "rebotes": al pulsar, el contacto
  // metálico vibra y genera varias señales en pocos milisegundos.
  delay(20);
}
