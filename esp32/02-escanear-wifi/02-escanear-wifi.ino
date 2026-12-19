/*
  ESP32 - 02 - Escanear redes WiFi
  ================================
  Busca las redes WiFi cercanas cada 10 segundos y las muestra
  en el Monitor Serie con su intensidad de señal.

  Aprendes:
    - Usar la librería WiFi (viene incluida con el ESP32)
    - Recorrer resultados con un bucle for
    - Interpretar la intensidad de señal (RSSI)

  No hace falta conectar nada.
*/

#include <WiFi.h>

void setup() {
  Serial.begin(115200);

  // Modo "estación" (como un móvil o un portátil) y nos aseguramos
  // de no estar conectados a ninguna red.
  WiFi.mode(WIFI_STA);
  WiFi.disconnect();
  delay(100);

  Serial.println("Escáner WiFi listo.");
}

// Convierte el RSSI (en dBm, siempre negativo) en una descripción sencilla.
String calidadSenal(int rssi) {
  if (rssi > -50) return "Excelente";
  if (rssi > -60) return "Buena";
  if (rssi > -70) return "Regular";
  return "Débil";
}

void loop() {
  Serial.println("\nBuscando redes...");

  // scanNetworks() tarda unos segundos y devuelve cuántas redes encontró.
  int numRedes = WiFi.scanNetworks();

  if (numRedes == 0) {
    Serial.println("No se encontró ninguna red.");
  } else {
    Serial.print(numRedes);
    Serial.println(" redes encontradas:");

    for (int i = 0; i < numRedes; i++) {
      // Formato: 1. MiCasa  (-45 dBm, Excelente) [protegida]
      Serial.print(i + 1);
      Serial.print(". ");
      Serial.print(WiFi.SSID(i));  // nombre de la red
      Serial.print("  (");
      Serial.print(WiFi.RSSI(i));  // intensidad de señal
      Serial.print(" dBm, ");
      Serial.print(calidadSenal(WiFi.RSSI(i)));
      Serial.print(") ");
      Serial.println(WiFi.encryptionType(i) == WIFI_AUTH_OPEN ? "[abierta]" : "[protegida]");
    }
  }

  // Liberamos la memoria usada por los resultados.
  WiFi.scanDelete();

  delay(10000);
}
