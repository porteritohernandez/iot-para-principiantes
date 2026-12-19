# 02 · Solución de problemas comunes

## Arduino / ESP32

### El ordenador no detecta la placa (no aparece ningún puerto)
- Prueba **otro cable USB**: muchos cables solo sirven para cargar y no transmiten datos.
- Instala el driver del chip USB de tu placa:
  - Placas clónicas con chip **CH340** → driver CH340.
  - Muchas ESP32 usan **CP2102** → driver CP210x de Silicon Labs.
- Prueba otro puerto USB del ordenador (mejor si no es de un hub).

### Error al subir: `avrdude: stk500_recv(): programmer is not responding`
- Comprueba en **Herramientas → Placa** que esté elegida la placa correcta.
- Comprueba en **Herramientas → Puerto** que el puerto sea el correcto.
- Desconecta cualquier cosa conectada a los pines **0 y 1** (RX/TX) durante la subida.

### ESP32: `Failed to connect to ESP32: Timed out waiting for packet header`
- Mantén pulsado el botón **BOOT** de la placa cuando aparezca `Connecting....` y suéltalo cuando empiece a subir.

### El Monitor Serie muestra símbolos raros (`⸮⸮⸮`)
- La velocidad del Monitor Serie (abajo a la derecha) debe coincidir con la de `Serial.begin(...)` del código. En este repositorio usamos siempre **115200**.

### El botón da lecturas aleatorias
- Al pin le falta una resistencia *pull-up* o *pull-down*: un pin "al aire" capta ruido. Usa `pinMode(pin, INPUT_PULLUP)` (ver ejemplo [02-boton](../arduino/02-boton)).

### El sensor DHT devuelve `nan`
- Revisa el cableado y que el pin del código coincida con el real.
- El DHT necesita unos 2 segundos entre lecturas.
- Si usas el sensor "suelto" (4 patas, sin placa), añade una resistencia de 10 kΩ entre DATA y VCC.

### El ESP32 se reinicia solo al encender el WiFi (`Brownout detector was triggered`)
- La placa no recibe suficiente corriente. Usa un cable USB más corto o de mejor calidad, o un puerto USB con más potencia.

## Raspberry Pi

### `ModuleNotFoundError: No module named 'gpiozero'`
```bash
sudo apt update
sudo apt install python3-gpiozero
```

### `error: externally-managed-environment` al usar `pip install`
Las versiones recientes de Raspberry Pi OS no permiten instalar con `pip` de forma global. Usa `apt` (por ejemplo `sudo apt install python3-flask`) o crea un entorno virtual:
```bash
python3 -m venv --system-site-packages ~/venv-iot
source ~/venv-iot/bin/activate
pip install flask
```

### El LED no enciende
- Comprueba que usas la numeración **BCM** (GPIO17), no el número físico del pin (pin 11). `gpiozero` usa BCM por defecto.
- Comprueba la polaridad del LED (pata larga hacia el GPIO).

### No puedo acceder al servidor web desde el móvil
- El móvil y la Raspberry deben estar en la **misma red WiFi**.
- Averigua la IP de la Raspberry con `hostname -I`.
- El servidor debe escuchar en `0.0.0.0`, no en `127.0.0.1`.

## Regla de oro

Cuando algo no funciona, **simplifica**: vuelve al ejemplo más sencillo (Blink) para comprobar que la placa y el ordenador funcionan, y luego añade una cosa cada vez.
