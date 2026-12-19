"""
ESP32 MicroPython - 06 - Servidor web para controlar un LED
===========================================================
El ESP32 se conecta a tu WiFi y crea una página web con dos botones
para encender y apagar el LED azul desde el móvil.

Aprendes:
  - Conectarte a una red WiFi
  - Crear un servidor web sencillo con socket
  - Leer la petición del navegador para saber qué botón se pulsó

Uso:
  1. Escribe el nombre y la contraseña de tu WiFi abajo.
  2. Ejecuta el programa y mira la IP que aparece en la Shell de Thonny.
  3. Ábrela en un móvil conectado a la MISMA red WiFi.
"""

import socket
import time

import network
from machine import Pin

# ⚠️ Cambia estos valores por los de tu red (y no los subas a GitHub).
NOMBRE_WIFI = "TU_WIFI"
CLAVE_WIFI = "TU_CONTRASEÑA"

led = Pin(2, Pin.OUT)
led.off()


def conectar_wifi():
    """Conecta a la WiFi y devuelve la dirección IP obtenida."""
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    if not wlan.isconnected():
        print("Conectando a", NOMBRE_WIFI, end="")
        wlan.connect(NOMBRE_WIFI, CLAVE_WIFI)
        for _ in range(20):           # esperamos hasta 10 segundos
            if wlan.isconnected():
                break
            print(".", end="")
            time.sleep(0.5)
        print()
    if not wlan.isconnected():
        raise RuntimeError("No se pudo conectar. Revisa el nombre y la contraseña.")
    return wlan.ifconfig()[0]         # ifconfig() = (ip, máscara, puerta, dns)


def pagina_html():
    """Genera la página web según el estado actual del LED."""
    estado = "ENCENDIDO" if led.value() else "APAGADO"
    color = "#2ecc71" if led.value() else "#7f8c8d"
    return """<!DOCTYPE html>
<html lang="es"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>LED ESP32</title>
<style>
  body {{ font-family: sans-serif; text-align: center; margin-top: 40px; }}
  .estado {{ font-size: 1.5em; color: {color}; }}
  a {{ display: inline-block; margin: 10px; padding: 15px 30px; font-size: 1.2em;
       color: white; text-decoration: none; border-radius: 8px; }}
  .on {{ background: #2ecc71; }} .off {{ background: #e74c3c; }}
</style></head><body>
<h1>Control del LED</h1>
<p class="estado">El LED está <b>{estado}</b></p>
<a class="on" href="/on">Encender</a>
<a class="off" href="/off">Apagar</a>
</body></html>""".format(estado=estado, color=color)


ip = conectar_wifi()
print("¡Conectado! Abre en el navegador: http://" + ip)

# Creamos el servidor: escucha en el puerto 80 (HTTP) de cualquier dirección.
direccion = socket.getaddrinfo("0.0.0.0", 80)[0][-1]
servidor = socket.socket()
servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
servidor.bind(direccion)
servidor.listen(1)

while True:
    cliente, origen = servidor.accept()      # espera a que llegue un navegador
    try:
        peticion = cliente.recv(1024).decode()
        # La primera línea es algo como: "GET /on HTTP/1.1"
        primera_linea = peticion.split("\r\n")[0]
        partes = primera_linea.split(" ")
        ruta = partes[1] if len(partes) > 1 else "/"
        print(origen[0], "pidió", ruta)

        if ruta in ("/on", "/off"):
            if ruta == "/on":
                led.on()
            else:
                led.off()
            # Redirigimos a "/" para que recargar la página no repita la acción.
            cliente.send("HTTP/1.1 303 See Other\r\nLocation: /\r\n\r\n")
        elif ruta == "/":
            cliente.send("HTTP/1.1 200 OK\r\nContent-Type: text/html; charset=utf-8\r\n\r\n")
            cliente.send(pagina_html())
        else:
            cliente.send("HTTP/1.1 404 Not Found\r\n\r\nPágina no encontrada")
    except OSError as error:
        print("Error con el cliente:", error)
    finally:
        cliente.close()   # cerramos siempre la conexión
