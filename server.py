from flask import Flask
from flask_socketio import SocketIO, join_room, emit

app = Flask(__name__)

app.config["SECRET_KEY"] = "talky-development-key"

socketio = SocketIO(app, cors_allowed_origins="*")


@app.route("/")
def home():
    return "TALKY Server Running!"


@socketio.on("join")
def join_chat(data):
    username = data["username"]
    room = data["room"]

    join_room(room)

    print(username, "joined", room)


@socketio.on("send_message")
def send_message(data):
    room = data["room"]

    emit(
        "receive_message",
        {
            "sender": data["sender"],
            "message": data["message"]
        },
        to=room
    )


if __name__ == "__main__":
    socketio.run(
        app,
        host="0.0.0.0",
        port=5000,
        debug=False,
        allow_unsafe_werkzeug=True
    )
