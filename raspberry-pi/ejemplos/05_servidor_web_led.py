"""
05 - Servidor web para controlar un LED (Flask)
===============================================
Crea una página web con botones para encender y apagar un LED.
Ábrela desde el móvil conectado a la misma red WiFi.

Aprendes:
  - Crear un servidor web con Flask
  - Rutas: qué función responde a cada dirección
  - Unir el mundo web con el GPIO

Instalar Flask (si no lo tienes):
  sudo apt install -y python3-flask

Conexiones:
  GPIO17 (pin 11) -> 220 Ω -> pata larga del LED; pata corta -> GND

Ejecutar:
  python3 05_servidor_web_led.py
  Luego abre http://<IP-de-tu-raspberry>:5000  (la IP se ve con: hostname -I)
"""

from flask import Flask, redirect, render_template_string, url_for
from gpiozero import LED, CPUTemperature

app = Flask(__name__)
led = LED(17)
cpu = CPUTemperature()

# Plantilla HTML. Lo que va entre {{ }} lo rellena Flask con datos reales.
PAGINA = """
<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>LED Raspberry Pi</title>
  <style>
    body { font-family: sans-serif; text-align: center; margin-top: 40px; }
    .estado { font-size: 1.5em; }
    .boton { display: inline-block; margin: 10px; padding: 15px 30px;
             font-size: 1.2em; color: white; border: none; border-radius: 8px;
             cursor: pointer; }
    .on  { background: #2ecc71; }
    .off { background: #e74c3c; }
  </style>
</head>
<body>
  <h1>Control del LED</h1>
  <p class="estado">El LED está <b>{{ "ENCENDIDO" if encendido else "APAGADO" }}</b></p>
  <!-- Usamos formularios POST: cambiar el estado no debe hacerse con un simple enlace -->
  <form method="post" action="{{ url_for('encender') }}" style="display:inline">
    <button class="boton on">Encender</button>
  </form>
  <form method="post" action="{{ url_for('apagar') }}" style="display:inline">
    <button class="boton off">Apagar</button>
  </form>
  <p><small>Temperatura de la CPU: {{ temperatura }} °C</small></p>
</body>
</html>
"""


@app.route("/")
def inicio():
    """Página principal: muestra el estado del LED."""
    return render_template_string(
        PAGINA,
        encendido=led.is_lit,
        temperatura=round(cpu.temperature, 1),
    )


@app.route("/on", methods=["POST"])
def encender():
    led.on()
    return redirect(url_for("inicio"))


@app.route("/off", methods=["POST"])
def apagar():
    led.off()
    return redirect(url_for("inicio"))


if __name__ == "__main__":
    # host="0.0.0.0" permite conectarse desde otros dispositivos de la red.
    # ⚠️ Es solo para tu red de casa: no lo expongas a internet.
    app.run(host="0.0.0.0", port=5000)
