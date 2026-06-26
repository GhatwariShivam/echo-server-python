import socket

server_socket = socket.socket()
server_socket.bind(("localhost", 5000))
server_socket.listen()

print("Waiting for a client...")

client_socket, client_address = server_socket.accept()

print("Connected by:", client_address)

while True:
    message = client_socket.recv(1024)

    if not message:
        break

    print("Received:", message.decode())

    client_socket.send(message)

print("Client disconnected")
client_socket.close()
server_socket.close()