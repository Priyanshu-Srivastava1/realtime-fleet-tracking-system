import socketio
import random
import time

sio = socketio.Client()

# 👉 If using ngrok — paste ngrok URL here
sio.connect("http://127.0.0.1:5000")

lat = 28.6139
lng = 77.2090

driver_id = "SIM_DRIVER_1"

while True:

    lat += random.uniform(-0.001, 0.001)
    lng += random.uniform(-0.001, 0.001)

    sio.emit("send_location", {
        "id": driver_id,
        "lat": lat,
        "lng": lng
    })

    time.sleep(2)
