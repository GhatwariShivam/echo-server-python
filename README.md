# Echo Server in Python

A simple TCP Echo Server built using Python sockets.

## Overview

This project demonstrates basic client-server communication using TCP sockets.

The client sends a message to the server, and the server immediately sends the same message back.

## Features

* TCP socket communication
* Client-server architecture
* Multiple message exchange
* Echo response from server

## Project Structure

```
echo-server/
│
├── server.py
├── client.py
└── README.md
```

## How It Works

1. The server creates a socket and listens on port 5000.
2. The client connects to the server.
3. The client sends a message.
4. The server receives the message.
5. The server sends the same message back.
6. The client displays the echoed message.

## Running the Project

### Start the Server

```bash
python server.py
```

### Start the Client

```bash
python client.py
```

### Example

Client:

```
You: Hello
Server: Hello

You: How are you?
Server: How are you?
```

## Concepts Learned

* IP Address
* Port Number
* Socket Programming
* TCP Connections
* Client-Server Communication
* send() and recv()
* bind(), listen(), accept(), and connect()

## Future Improvements

* Multi-client support
* Threading
* Chat application
* File transfer
* Simple HTTP server
