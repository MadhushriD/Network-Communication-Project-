# NetTalk — Real-Time Chat Application
VTU Computer Networks Mini Project | Python + Flask-SocketIO + SQLite

## Features
- Multiple users join a room using a display name and room code.
- Real-time text messaging using Socket.IO.
- Online member list, join/leave notices and typing indicator.
- Recent messages saved in SQLite.
- Responsive web interface.

## Requirements
Python 3.9+ (Python 3.10–3.12 recommended), VS Code, and a modern browser.

## Run on Windows
1. Extract ZIP and open the folder in VS Code.
2. Open Terminal and run:
   ```powershell
   py -m venv venv
   .\venv\Scripts\Activate.ps1
   python -m pip install -r requirements.txt
   python app.py
   ```
3. Open `http://127.0.0.1:5000`.

If PowerShell blocks activation, use Command Prompt:
`venv\Scripts\activate.bat`

## Test on one computer
Open the URL in two different browser tabs. Join as `Madhu` and `Friend`, using the same room code `VTU-CN-101`. Send a message in one tab; it should appear in both.

## Test on two devices on the same Wi-Fi
1. Start the server on the laptop using `python app.py`.
2. Run `ipconfig` on Windows and find the laptop Wi-Fi IPv4 address, e.g. `192.168.1.5`.
3. On the second device, open `http://192.168.1.5:5000` (replace with the actual IP).
4. Allow Python through Windows Defender Firewall on private networks if prompted.
5. Both devices join the same room code.

The server binds to `0.0.0.0` to accept LAN connections. Do not expose this development server directly to the public internet.

## Project structure
```text
VTU_Real_Time_Chat_Application/
├── app.py
├── requirements.txt
├── README.md
├── PROJECT_REPORT.md
├── templates/index.html
└── static/
    ├── style.css
    └── chat.js
```

## How it works
Browser -> Socket.IO connection -> Flask-SocketIO server -> room broadcast -> all browsers in that room.
Messages are also inserted into the SQLite `messages` table. The browser uses `textContent` to show messages safely as text.

## Networking concepts
Client-server architecture, LAN, IPv4 addressing, TCP, port numbers, HTTP handshake, WebSocket and application-layer messaging.
Socket.IO is an event-based library; it can use WebSocket transport and may use fallback transports. It is not the same thing as the raw WebSocket protocol.

## Troubleshooting
- Flask-SocketIO missing: activate venv and run `python -m pip install -r requirements.txt`.
- Port 5000 busy: stop the other server or change port in `app.py`.
- Second device cannot connect: check same Wi-Fi, laptop IP, firewall and router client isolation.
- Users cannot see each other: ensure room codes match exactly.
- Chat history is saved in `chat_history.db`, created automatically beside `app.py`.

## Limitations and safety
This is an educational prototype. It has no verified accounts, end-to-end encryption, file attachments or production-grade moderation. Room codes are not passwords. Use on a trusted private LAN and do not send sensitive data.
