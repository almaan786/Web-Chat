
from flask import Flask, render_template
from flask_socketio import SocketIO

app = Flask(__name__)

socketio = SocketIO(app)


@app.route("/")
def home():
    return render_template("index.html")


@socketio.on("connect")
def handle_connect():
    print("A browser connected!")


@socketio.on("disconnect")
def handle_disconnect():
    print("A browser disconnected!")

@socketio.on("send_message")
def handle_message(message):

    print("Received message:", message)

    socketio.emit("receive_message", "Message received!")


if __name__ == "__main__":
    socketio.run(app, debug=True)
