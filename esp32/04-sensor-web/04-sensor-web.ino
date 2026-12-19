/*
  ESP32 - 04 - Temperatura y humedad en una página web
  ====================================================
  Lee un sensor DHT11/DHT22 y muestra los datos en una página web que
  se actualiza sola. También ofrece los datos en formato JSON en "/datos",
  útil para que otros programas los lean.

  Aprendes:
    - Combinar un sensor con un servidor web
    - Leer el sensor cada cierto tiempo SIN usar delay() (con millis())
    - Ofrecer datos en formato JSON

  Librería necesaria: "DHT sensor library" de Adafruit (ver ejemplo Arduino 04).

  Conexiones (módulo DHT de 3 patas):
    - VCC (+)  -> 3V3
    - DATA (S) -> GPIO 4
    - GND (-)  -> GND
*/

#include <WiFi.h>
#include <WebServer.h>
#include <DHT.h>

// ⚠️ Cambia estos valores por los de tu red (y no los subas a GitHub).
const char* NOMBRE_WIFI = "TU_WIFI";
const char* CLAVE_WIFI = "TU_CONTRASEÑA";

const int PIN_DHT = 4;
#define TIPO_DHT DHT11  // cambia a DHT22 si tienes ese modelo

DHT sensor(PIN_DHT, TIPO_DHT);
WebServer servidor(80);

// Últimos valores leídos. Empiezan como NAN ("sin datos").
float temperatura = NAN;
float humedad = NAN;

// Para leer el sensor cada 2 segundos sin bloquear el servidor.
unsigned long ultimaLectura = 0;
const unsigned long INTERVALO_MS = 2000;

void leerSensor() {
  float t = sensor.readTemperature();
  float h = sensor.readHumidity();
  // Solo guardamos la lectura si es válida.
  if (!isnan(t) && !isnan(h)) {
    temperatura = t;
    humedad = h;
  } else {
    Serial.println("Error al leer el sensor DHT");
  }
}

// Devuelve el número con 1 decimal, o "--" si aún no hay datos.
String formatear(float valor) {
  return isnan(valor) ? "--" : String(valor, 1);
}

void manejarInicio() {
  String html = "<!DOCTYPE html><html lang='es'><head>";
  html += "<meta charset='utf-8'>";
  html += "<meta name='viewport' content='width=device-width, initial-scale=1'>";
  // La página se recarga sola cada 5 segundos.
  html += "<meta http-equiv='refresh' content='5'>";
  html += "<title>Estación ESP32</title>";
  html += "<style>";
  html += "body{font-family:sans-serif;text-align:center;background:#f4f6f8;}";
  html += ".tarjeta{display:inline-block;background:white;margin:15px;padding:20px 40px;";
  html += "border-radius:12px;box-shadow:0 2px 6px rgba(0,0,0,.15);}";
  html += ".valor{font-size:2.5em;font-weight:bold;}";
  html += "</style></head><body>";
  html += "<h1>Mi estación meteorológica</h1>";
  html += "<div class='tarjeta'><p>🌡️ Temperatura</p><p class='valor'>";
  html += formatear(temperatura) + " °C</p></div>";
  html += "<div class='tarjeta'><p>💧 Humedad</p><p class='valor'>";
  html += formatear(humedad) + " %</p></div>";
  html += "<p><small>Se actualiza cada 5 segundos</small></p>";
  html += "</body></html>";

  servidor.send(200, "text/html", html);
}

void manejarDatos() {
  // JSON: un formato de texto que cualquier lenguaje sabe leer.
  // Ejemplo: {"temperatura":23.0,"humedad":45.0}
  // JSON no admite NAN, así que si no hay datos enviamos null.
  String t = isnan(temperatura) ? "null" : String(temperatura, 1);
  String h = isnan(humedad) ? "null" : String(humedad, 1);
  String json = "{\"temperatura\":" + t + ",\"humedad\":" + h + "}";
  servidor.send(200, "application/json", json);
}

void setup() {
  Serial.begin(115200);
  sensor.begin();

  Serial.print("Conectando a ");
  Serial.println(NOMBRE_WIFI);
  WiFi.mode(WIFI_STA);
  WiFi.begin(NOMBRE_WIFI, CLAVE_WIFI);
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  Serial.println("\n¡Conectado!");
  Serial.print("Abre en el navegador: http://");
  Serial.println(WiFi.localIP());

  servidor.on("/", manejarInicio);
  servidor.on("/datos", manejarDatos);
  servidor.begin();

  leerSensor();  // primera lectura
}

void loop() {
  servidor.handleClient();

  // millis() = milisegundos desde que arrancó la placa.
  // Así comprobamos si han pasado 2 s SIN detener el programa,
  // y el servidor sigue respondiendo mientras tanto.
  if (millis() - ultimaLectura >= INTERVALO_MS) {
    ultimaLectura = millis();
    leerSensor();
  }
}
