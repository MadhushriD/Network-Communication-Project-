import os, re, sqlite3
from datetime import datetime
from flask import Flask, render_template, jsonify, request
from flask_socketio import SocketIO, emit, join_room, leave_room
from flask import request as flask_request

ROOT = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(ROOT, "chat_history.db")
app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("CHAT_SECRET", "change-this-secret")
socketio = SocketIO(app, async_mode="threading")
active = {}  # socket session id -> username and room

def connect_db():
    db = sqlite3.connect(DB, timeout=10)
    db.row_factory = sqlite3.Row
    return db

def init_db():
    with connect_db() as db:
        db.execute("""CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            room TEXT NOT NULL, username TEXT NOT NULL,
            message TEXT NOT NULL, created_at TEXT NOT NULL)""")
        db.execute("CREATE INDEX IF NOT EXISTS idx_room_id ON messages(room, id)")

def clean(value, limit):
    return value.strip()[:limit] if isinstance(value, str) else ""

def timestamp():
    return datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S")

def users_in(room):
    return sorted([u["username"] for u in active.values() if u["room"] == room], key=str.lower)

def history(room):
    with connect_db() as db:
        rows = db.execute("SELECT id, username, message, created_at FROM messages WHERE room=? ORDER BY id DESC LIMIT 50", (room,)).fetchall()
    return [dict(row) for row in reversed(rows)]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/health")
def health():
    return jsonify(status="ok", service="NetTalk")

@socketio.on("join_chat")
def join_chat(data):
    data = data or {}
    name, room = clean(data.get("username"), 20), clean(data.get("room"), 24)
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9 _.-]{1,19}", name):
        return {"ok": False, "error": "Name must be 2–20 characters (letters, numbers, spaces, dot, dash or underscore)."}
    if not re.fullmatch(r"[A-Za-z0-9_-]{3,24}", room):
        return {"ok": False, "error": "Room code must be 3–24 characters (letters, numbers, _ or -)."}

    sid = flask_request.sid
    old = active.pop(sid, None)
    if old:
        leave_room(old["room"])
        socketio.emit("user_list", {"users": users_in(old["room"])}, to=old["room"])
    active[sid] = {"username": name, "room": room}
    join_room(room)
    emit("chat_history", {"messages": history(room)})
    socketio.emit("user_list", {"users": users_in(room)}, to=room)
    socketio.emit("system_message", {"text": f"{name} joined the room.", "created_at": timestamp()}, to=room)
    return {"ok": True, "username": name, "room": room}

@socketio.on("send_message")
def send_message(data):
    user = active.get(flask_request.sid)
    if not user:
        return {"ok": False, "error": "Join a room first."}
    message = clean((data or {}).get("message"), 1000)
    if not message:
        return {"ok": False, "error": "Message cannot be empty."}
    created = timestamp()
    with connect_db() as db:
        cur = db.execute("INSERT INTO messages(room,username,message,created_at) VALUES(?,?,?,?)",
                         (user["room"], user["username"], message, created))
        message_id = cur.lastrowid
    socketio.emit("new_message", {"id": message_id, "username": user["username"],
                    "message": message, "created_at": created}, to=user["room"])
    return {"ok": True}

@socketio.on("typing")
def typing(data):
    user = active.get(flask_request.sid)
    if user:
        socketio.emit("user_typing", {"username": user["username"],
            "is_typing": bool((data or {}).get("is_typing"))},
            to=user["room"], include_self=False)

@socketio.on("disconnect")
def disconnect(reason=None):
    user = active.pop(flask_request.sid, None)
    if user:
        socketio.emit("system_message", {"text": f"{user['username']} left the room.",
            "created_at": timestamp()}, to=user["room"])
        socketio.emit("user_list", {"users": users_in(user["room"])}, to=user["room"])

init_db()
if __name__ == "__main__":
    socketio.run(app, host="0.0.0.0", port=5000, debug=True, allow_unsafe_werkzeug=True)
