"""
04 - Registrar la temperatura de la CPU en un archivo CSV
=========================================================
Lee la temperatura del procesador cada 5 segundos, la muestra en
pantalla y la guarda en "temperaturas.csv" (se abre con Excel o
LibreOffice Calc).

No necesitas conectar nada: el sensor está dentro del procesador.

Aprendes:
  - Leer datos del sistema con gpiozero (CPUTemperature)
  - Trabajar con fechas (datetime)
  - Guardar datos en un archivo CSV

Ejecutar:
  python3 04_temperatura_cpu.py
"""

import csv
from datetime import datetime
from pathlib import Path
from time import sleep

from gpiozero import CPUTemperature

ARCHIVO = Path("temperaturas.csv")
INTERVALO_SEGUNDOS = 5
ALERTA_GRADOS = 70  # por encima de esta temperatura avisamos

cpu = CPUTemperature()

# Si el archivo no existe, escribimos primero la fila de encabezados.
archivo_nuevo = not ARCHIVO.exists()

print(f"Guardando datos en {ARCHIVO.resolve()} (Ctrl + C para salir)")

try:
    # "a" = append: añade al final sin borrar lo que ya había.
    with ARCHIVO.open("a", newline="", encoding="utf-8") as f:
        escritor = csv.writer(f)
        if archivo_nuevo:
            escritor.writerow(["fecha_hora", "temperatura_c"])

        while True:
            ahora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            temperatura = round(cpu.temperature, 1)

            escritor.writerow([ahora, temperatura])
            f.flush()  # escribe en el disco ya, por si se va la luz

            aviso = "  ⚠️ ¡CPU caliente!" if temperatura > ALERTA_GRADOS else ""
            print(f"{ahora}  {temperatura} °C{aviso}")

            sleep(INTERVALO_SEGUNDOS)
except KeyboardInterrupt:
    print("\nDatos guardados. ¡Ábrelos con una hoja de cálculo!")
