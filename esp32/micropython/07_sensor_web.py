"""
ESP32 MicroPython - 07 - Temperatura y humedad en una página web
================================================================
Muestra los datos de un sensor DHT en una página web que se actualiza
sola, y también en formato JSON en la dirección "/datos".

Aprendes:
  - Combinar un sensor con un servidor web
  - Respetar el tiempo mínimo entre lecturas del sensor
  - Generar JSON con el módulo json

Conexiones (módulo DHT de 3 patas):
  VCC (+)  -> 3V3
  DATA (S) -> GPIO 4
  GND (-)  -> GND
"""

import json
import socket
import time

import dht
import network
from machine import Pin

# ⚠️ Cambia estos valores por los de tu red (y no los subas a GitHub).
NOMBRE_WIFI = "TU_WIFI"
CLAVE_WIFI = "TU_CONTRASEÑA"

sensor = dht.DHT11(Pin(4))   # cambia a dht.DHT22 si tienes ese modelo

# Últimos valores válidos (None = todavía no hay datos).
datos = {"temperatura": None, "humedad": None}
ultima_lectura = None
INTERVALO_MS = 2000


def leer_sensor():
    """Lee el sensor, pero como mucho una vez cada 2 segundos."""
    global ultima_lectura
    ahora = time.ticks_ms()
    if ultima_lectura is not None and time.ticks_diff(ahora, ultima_lectura) < INTERVALO_MS:
        return   # aún es pronto: usamos los últimos datos guardados
    ultima_lectura = ahora
    try:
        sensor.measure()
        datos["temperatura"] = sensor.temperature()
        datos["humedad"] = sensor.humidity()
    except OSError:
        print("Error al leer el sensor DHT")


def conectar_wifi():
    """Conecta a la WiFi y devuelve la dirección IP obtenida."""
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    if not wlan.isconnected():
        print("Conectando a", NOMBRE_WIFI, end="")
        wlan.connect(NOMBRE_WIFI, CLAVE_WIFI)
        for _ in range(20):
            if wlan.isconnected():
                break
            print(".", end="")
            time.sleep(0.5)
        print()
    if not wlan.isconnected():
        raise RuntimeError("No se pudo conectar. Revisa el nombre y la contraseña.")
    return wlan.ifconfig()[0]


def formatear(valor):
    return "--" if valor is None else str(valor)


def pagina_html():
    return """<!DOCTYPE html>
<html lang="es"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="refresh" content="5">
<title>Estación ESP32</title>
<style>
  body {{ font-family: sans-serif; text-align: center; background: #f4f6f8; }}
  .tarjeta {{ display: inline-block; background: white; margin: 15px; padding: 20px 40px;
              border-radius: 12px; box-shadow: 0 2px 6px rgba(0,0,0,.15); }}
  .valor {{ font-size: 2.5em; font-weight: bold; }}
</style></head><body>
<h1>Mi estación meteorológica</h1>
<div class="tarjeta"><p>🌡️ Temperatura</p><p class="valor">{t} °C</p></div>
<div class="tarjeta"><p>💧 Humedad</p><p class="valor">{h} %</p></div>
<p><small>Se actualiza cada 5 segundos · <a href="/datos">ver JSON</a></small></p>
</body></html>""".format(t=formatear(datos["temperatura"]), h=formatear(datos["humedad"]))


ip = conectar_wifi()
print("¡Conectado! Abre en el navegador: http://" + ip)

direccion = socket.getaddrinfo("0.0.0.0", 80)[0][-1]
servidor = socket.socket()
servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
servidor.bind(direccion)
servidor.listen(1)

while True:
    cliente, origen = servidor.accept()
    try:
        peticion = cliente.recv(1024).decode()
        partes = peticion.split("\r\n")[0].split(" ")
        ruta = partes[1] if len(partes) > 1 else "/"

        leer_sensor()

        if ruta == "/datos":
            # json.dumps convierte el diccionario en texto JSON.
            # None se convierte en null: {"temperatura": 23, "humedad": 45}
            cliente.send("HTTP/1.1 200 OK\r\nContent-Type: application/json\r\n\r\n")
            cliente.send(json.dumps(datos))
        elif ruta == "/":
            cliente.send("HTTP/1.1 200 OK\r\nContent-Type: text/html; charset=utf-8\r\n\r\n")
            cliente.send(pagina_html())
        else:
            cliente.send("HTTP/1.1 404 Not Found\r\n\r\nPágina no encontrada")
    except OSError as error:
        print("Error con el cliente:", error)
    finally:
        cliente.close()
