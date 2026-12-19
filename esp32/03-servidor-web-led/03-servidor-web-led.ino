/*
  ESP32 - 03 - Servidor web para controlar un LED
  ===============================================
  El ESP32 se conecta a tu WiFi y crea una página web con dos botones
  para encender y apagar un LED desde el móvil o el ordenador.

  Aprendes:
    - Conectarte a una red WiFi
    - Crear un servidor web con la librería WebServer
    - Responder a distintas direcciones (rutas): "/", "/on", "/off"

  Conexiones:
    - Usa el LED integrado (GPIO 2) o uno externo:
      GPIO 2 -> 220 Ω -> pata larga del LED; pata corta -> GND

  Uso:
    1. Escribe el nombre y la contraseña de tu WiFi abajo.
    2. Sube el programa y abre el Monitor Serie (115200).
    3. Copia la dirección IP que aparece (p. ej. 192.168.1.50) en el
       navegador de un móvil conectado a la MISMA red WiFi.
*/

#include <WiFi.h>
#include <WebServer.h>

// ⚠️ Cambia estos valores por los de tu red (y no los subas a GitHub).
const char* NOMBRE_WIFI = "TU_WIFI";
const char* CLAVE_WIFI = "TU_CONTRASEÑA";

const int PIN_LED = 2;
bool ledEncendido = false;

// Servidor web en el puerto 80 (el puerto por defecto de HTTP).
WebServer servidor(80);

// Genera la página HTML. Es un texto normal con las etiquetas de la web.
String paginaHTML() {
  String estado = ledEncendido ? "ENCENDIDO" : "APAGADO";
  String color = ledEncendido ? "#2ecc71" : "#7f8c8d";

  String html = "<!DOCTYPE html><html lang='es'><head>";
  html += "<meta charset='utf-8'>";
  html += "<meta name='viewport' content='width=device-width, initial-scale=1'>";
  html += "<title>LED ESP32</title>";
  html += "<style>";
  html += "body{font-family:sans-serif;text-align:center;margin-top:40px;}";
  html += ".estado{font-size:1.5em;color:" + color + ";}";
  html += "a{display:inline-block;margin:10px;padding:15px 30px;font-size:1.2em;";
  html += "color:white;text-decoration:none;border-radius:8px;}";
  html += ".on{background:#2ecc71;} .off{background:#e74c3c;}";
  html += "</style></head><body>";
  html += "<h1>Control del LED</h1>";
  html += "<p class='estado'>El LED está <b>" + estado + "</b></p>";
  html += "<a class='on' href='/on'>Encender</a>";
  html += "<a class='off' href='/off'>Apagar</a>";
  html += "</body></html>";
  return html;
}

// Funciones que se ejecutan al visitar cada dirección.
void manejarInicio() {
  servidor.send(200, "text/html", paginaHTML());
}

void manejarOn() {
  ledEncendido = true;
  digitalWrite(PIN_LED, HIGH);
  // Redirigimos a la página principal para que la URL vuelva a ser "/".
  servidor.sendHeader("Location", "/");
  servidor.send(303);
}

void manejarOff() {
  ledEncendido = false;
  digitalWrite(PIN_LED, LOW);
  servidor.sendHeader("Location", "/");
  servidor.send(303);
}

void manejarNoEncontrado() {
  servidor.send(404, "text/plain", "Página no encontrada");
}

void setup() {
  Serial.begin(115200);
  pinMode(PIN_LED, OUTPUT);
  digitalWrite(PIN_LED, LOW);

  // 1) Conectar a la WiFi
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

  // 2) Decir qué función atiende cada dirección
  servidor.on("/", manejarInicio);
  servidor.on("/on", manejarOn);
  servidor.on("/off", manejarOff);
  servidor.onNotFound(manejarNoEncontrado);

  // 3) Arrancar el servidor
  servidor.begin();
  Serial.println("Servidor web iniciado.");
}

void loop() {
  // Atiende las peticiones de los navegadores. Debe llamarse muy a menudo,
  // por eso NO usamos delay() largos en este programa.
  servidor.handleClient();
}
