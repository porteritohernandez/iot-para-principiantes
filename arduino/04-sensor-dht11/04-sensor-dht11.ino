/*
  04 - Sensor de temperatura y humedad DHT11 / DHT22
  ==================================================
  Lee temperatura y humedad cada 2 segundos y las muestra en el Monitor Serie.

  Aprendes:
    - Instalar y usar una librería
    - Trabajar con números decimales (float)
    - Comprobar si una lectura es válida

  Librería necesaria (Programa -> Incluir librería -> Administrar bibliotecas):
    - "DHT sensor library" de Adafruit
      (acepta instalar también "Adafruit Unified Sensor" cuando lo pregunte)

  Conexiones (módulo DHT de 3 patas):
    - VCC (+)  -> 5V
    - DATA (S) -> pin 4
    - GND (-)  -> GND
*/

#include <DHT.h>

const int PIN_DHT = 4;

// Cambia DHT11 por DHT22 si tienes ese modelo (el blanco, más preciso).
#define TIPO_DHT DHT11

DHT sensor(PIN_DHT, TIPO_DHT);

void setup() {
  Serial.begin(115200);
  sensor.begin();
  Serial.println("Leyendo sensor DHT...");
}

void loop() {
  // El DHT11 solo puede leerse una vez por segundo como máximo;
  // esperamos 2 s para ir sobre seguro.
  delay(2000);

  float humedad = sensor.readHumidity();
  float temperatura = sensor.readTemperature();  // en °C

  // isnan() = "is not a number". Si falla la lectura, la librería
  // devuelve NAN en lugar de un número.
  if (isnan(humedad) || isnan(temperatura)) {
    Serial.println("Error al leer el sensor. ¿Está bien conectado?");
    return;  // salimos de loop() y volvemos a intentarlo
  }

  // Sensación térmica: tiene en cuenta temperatura y humedad.
  // El último parámetro "false" indica que la temperatura está en °C.
  float sensacion = sensor.computeHeatIndex(temperatura, humedad, false);

  Serial.print("Temperatura: ");
  Serial.print(temperatura, 1);  // 1 decimal
  Serial.print(" °C | Humedad: ");
  Serial.print(humedad, 0);
  Serial.print(" % | Sensación térmica: ");
  Serial.print(sensacion, 1);
  Serial.println(" °C");
}
