"""
ESP32 MicroPython - 04 - Escanear redes WiFi
============================================
Muestra las redes WiFi cercanas, ordenadas de mejor a peor señal.

Aprendes:
  - El módulo network y la interfaz WLAN
  - Trabajar con tuplas y ordenar listas

No hace falta conectar nada.
"""

import time

import network

# STA_IF = modo "estación": el ESP32 se comporta como un móvil o un portátil.
wlan = network.WLAN(network.STA_IF)
wlan.active(True)


def calidad(rssi):
    """Traduce la intensidad de señal (en dBm, negativa) a palabras."""
    if rssi > -50:
        return "Excelente"
    if rssi > -60:
        return "Buena"
    if rssi > -70:
        return "Regular"
    return "Débil"


while True:
    print("\nBuscando redes...")

    # scan() devuelve una lista de tuplas:
    # (nombre, bssid, canal, rssi, seguridad, oculta)
    redes = wlan.scan()

    # Ordenamos por RSSI (posición 3), de mayor a menor.
    redes.sort(key=lambda red: red[3], reverse=True)

    print(len(redes), "redes encontradas:")
    for i, red in enumerate(redes, start=1):
        nombre = red[0].decode("utf-8") or "(red oculta)"   # el nombre viene en bytes
        rssi = red[3]
        protegida = "abierta" if red[4] == 0 else "protegida"
        print("{}. {}  ({} dBm, {}) [{}]".format(i, nombre, rssi, calidad(rssi), protegida))

    time.sleep(10)
