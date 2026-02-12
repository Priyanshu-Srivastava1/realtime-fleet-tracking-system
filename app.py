from flask import Flask, render_template
from flask_socketio import SocketIO, emit
import time

app = Flask(__name__)

socketio = SocketIO(app, cors_allowed_origins="*")

drivers = {}   # store last active time
destinations = {}


@app.route("/")
def admin():
    return render_template("admin.html")


@app.route("/driver")
def driver():
    return render_template("driver.html")


# DESTINATION
@socketio.on("destination")
def dest(data):
    destinations[data["id"]] = data
    emit("destination_update", data, broadcast=True)


# LOCATION
@socketio.on("send_location")
def location(data):

    drivers[data["id"]] = time.time()

    emit("receive_location", data, broadcast=True)


# DASHBOARD STATS
@socketio.on("get_stats")
def stats():

    now = time.time()

    moving = sum(1 for t in drivers.values() if now - t < 10)
    total = len(drivers)
    available = total - moving

    emit("stats_update",{
        "total": total,
        "moving": moving,
        "available": available
    })


if __name__ == "__main__":
    socketio.run(app, host="0.0.0.0", port=5000)
