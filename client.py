import socket

client_socket = socket.socket()

client_socket.connect(("localhost", 5000))

while True:
    message = input("You: ")

    if message.lower() == "quit":
        break

    client_socket.send(message.encode())

    reply = client_socket.recv(1024)

    print("Server:", reply.decode())

client_socket.close()