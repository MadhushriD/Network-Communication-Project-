# VTU Computer Networks Mini Project Report
## NetTalk: Real-Time Chat Application Using Python and WebSockets

### Cover page (fill in)
Project Title: NetTalk – Real-Time Chat Application Using Computer Networks  
Subject: Computer Networks  
Submitted by: [Student Name]  
USN: [USN]  
Department: [Department]  
College: [College]  
Academic Year: [Year]  
Guided by: [Guide Name]

## Abstract
NetTalk is a browser-based real-time chat application built with Python Flask, Flask-SocketIO, HTML, CSS, JavaScript and SQLite. Multiple users join a room using a common room code and exchange messages instantly. Each browser connects to the server using Socket.IO. When a message is sent, the server validates and stores it in SQLite, then broadcasts it to all connected users in that room. The system also displays online users, join/leave notices and typing status. The project demonstrates client-server architecture, TCP/IP, HTTP, WebSocket-based communication, IP addresses and port numbers.

## 1. Introduction
Computer networks allow devices to exchange information. Chat applications are a familiar example: a message typed on one device is sent through a network to a server and delivered to other users. NetTalk demonstrates this process in a small web application that can run on one computer or across devices on the same LAN.

## 2. Problem Statement
Provide a simple browser-based application through which multiple users on a network can join a common room and exchange messages instantly without refreshing the page.

## 3. Objectives
1. Build a real-time chat application using Python.
2. Demonstrate client-server communication.
3. Support multiple users in a common chat room.
4. Send and receive messages instantly.
5. Display online users and typing status.
6. Store recent messages in a database.
7. Demonstrate Computer Networks concepts practically.

## 4. Scope
This educational mini project supports text messages, room-based communication, online-user display and recent message history. It is intended for a classroom or trusted LAN demonstration. It is not a commercial messaging service and does not provide end-to-end encryption or verified user identity.

## 5. Requirements
Software: Windows/Linux/macOS, Python 3.9+, Flask, Flask-SocketIO, SQLite, HTML, CSS, JavaScript, VS Code and a modern browser.  
Hardware: laptop/desktop; a second laptop or phone and Wi-Fi/LAN for multi-device demonstration.

## 6. Architecture
```text
+--------------------+       +--------------------+
| Client 1: Browser  |       | Client 2: Browser  |
| HTML/CSS/JavaScript|       | HTML/CSS/JavaScript|
+---------+----------+       +----------+---------+
          |                             |
          +------- Socket.IO / --------+
                  WebSocket
                      |
                      v
             +-------------------+
             | Flask-SocketIO    |
             | Chat Server       |
             +---------+---------+
                       |
              +--------+--------+
              |                 |
              v                 v
        +-----------+     +-------------+
        | Room/User |     | SQLite DB   |
        | Manager   |     | Chat history|
        +-----------+     +-------------+
```

## 7. Modules
### 7.1 Join Room
The user enters a display name and room code. The server validates them and adds the browser connection to the requested room.

### 7.2 Room Management
Socket.IO rooms are logical groups of connected clients. A broadcast to a room is delivered to its connected members.

### 7.3 Real-Time Messaging
The browser emits a `send_message` event. The server checks the message, saves it to SQLite and broadcasts a `new_message` event to the room.

### 7.4 Online Users
The server tracks active browser sessions and updates the member list when a user joins or disconnects.

### 7.5 Typing Indicator
The browser emits a `typing` event while the user types. The server informs other members in the room.

### 7.6 Chat History
SQLite stores message ID, room, username, message text and timestamp. When a user joins, the latest 50 messages are loaded.

## 8. Computer Networks Concepts
- **Client-server architecture:** browser is the client; Flask is the server.
- **IP address:** identifies a network interface. A second LAN device uses the server computer's private IPv4 address.
- **Port:** the server listens on TCP port 5000.
- **TCP:** provides reliable, ordered byte-stream delivery.
- **HTTP:** used to request the website and begin the Socket.IO connection.
- **WebSocket:** supports persistent two-way communication over TCP.
- **Socket.IO:** event-based communication library that can use WebSocket and fallback transports; it is not identical to the raw WebSocket protocol.
- **LAN:** a local network connecting devices in a limited area.

## 9. Algorithm
1. Start the Flask-SocketIO server.
2. Browser requests the home page.
3. Browser establishes a Socket.IO connection.
4. User enters a name and room code.
5. Server validates and joins the client to the room.
6. Server sends recent room history.
7. User sends a message.
8. Server validates and stores the message.
9. Server broadcasts it to all room members.
10. Browsers display it immediately.
11. When a client disconnects, the server updates the member list.

## 10. Database Design
Table: `messages`
| Field | Type | Description |
|---|---|---|
| id | INTEGER | Primary key |
| room | TEXT | Room code |
| username | TEXT | Display name |
| message | TEXT | Message body |
| created_at | TEXT | Date and time |

## 11. Test Cases
| Test | Action | Expected result |
|---|---|---|
| Load app | Open localhost URL | Home page appears |
| Join room | Enter valid name/code | User joins |
| Same room | Join from two tabs | Both appear in member list |
| Send message | Send from first tab | Appears in both tabs |
| Different room | Join another room code | Other room does not receive it |
| History | Refresh and rejoin | Recent messages load |
| Typing | Type in one tab | Other tab sees typing status |
| Disconnect | Close one tab | Member list updates |

## 12. Advantages
- Simple browser interface.
- Instant messaging.
- Supports multiple rooms and users.
- Demonstrates practical networking.
- Saves message history.
- Can be demonstrated across two devices on a LAN.

## 13. Limitations
- No account authentication or verified identity.
- Room code is not a password.
- No end-to-end encryption or file sharing.
- Online-user tracking is held in server memory and is intended for a single server process.
- Public deployment needs HTTPS, stronger security and production hosting.

## 14. Future Enhancements
Login with password hashing, private messaging, file/image sharing, message search, end-to-end encryption, read receipts, moderation and secure deployment.

## 15. Conclusion
NetTalk demonstrates how multiple devices exchange information through a central server. Room-based messaging, live updates and stored history connect Computer Networks theory with a working application. It provides practical exposure to client-server architecture, TCP, HTTP, WebSocket communication, IP addresses, ports and LAN networking.

## 16. References
1. Python documentation: https://docs.python.org/3/
2. Flask documentation: https://flask.palletsprojects.com/
3. Flask-SocketIO documentation: https://flask-socketio.readthedocs.io/
4. Socket.IO documentation: https://socket.io/docs/v4/
5. RFC 9293 — TCP: https://www.rfc-editor.org/rfc/rfc9293
6. RFC 6455 — WebSocket: https://www.rfc-editor.org/rfc/rfc6455

# Viva Questions and Answers
1. **What is a computer network?** Connected devices that exchange data and share resources.
2. **What is a chat application?** Software that lets users exchange messages over a network.
3. **What is client-server architecture?** Clients request services; a server processes and provides them.
4. **What is an IP address?** A logical address identifying a device/interface in an IP network.
5. **What is a port?** A number identifying an application endpoint on a device.
6. **What is TCP?** A connection-oriented transport protocol providing reliable, ordered delivery.
7. **What is WebSocket?** A protocol for persistent two-way client-server communication.
8. **What is Socket.IO?** An event-based real-time communication library.
9. **What is Flask?** A lightweight Python web framework.
10. **Why SQLite?** It stores chat messages in a local database file.
11. **What is LAN?** Local Area Network, connecting devices in a limited area.
12. **What happens when a message is sent?** Browser sends an event; server stores and broadcasts it to room members.
13. **HTTP vs WebSocket?** HTTP is request-response; WebSocket provides persistent two-way communication.
14. **What is a Socket.IO room?** A group of connected clients receiving the same room broadcast.
15. **Why port 5000?** It is the configured listening port of this development server.
