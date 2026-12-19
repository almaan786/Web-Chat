
from flask import Flask, render_template, request
from flask_socketio import SocketIO, emit

app = Flask(__name__)

socketio = SocketIO(app)


@app.route("/")
def home():
    return render_template("index.html")


@socketio.on("connect")
def handle_connect():
    print("A browser connected!")
    print("Session ID:", request.sid)


@socketio.on("disconnect")
def handle_disconnect():
    print("A browser disconnected!")
    print("Session ID:", request.sid)

@socketio.on("send_message")
def handle_message(message):

    print("Sender ID:", request.sid)
    print("Received message:", message)

    emit("receive_message", message)


if __name__ == "__main__":
    socketio.run(app, host="0.0.0.0", port=3000, debug=True)
