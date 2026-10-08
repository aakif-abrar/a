# Lab 3 Task 4: TCP message exchange - SERVER (run first)
import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)   # avoids 'Address already in use' on re-run
server_socket.bind(("127.0.0.1", 9999))
server_socket.listen(1)
print("Server is waiting for connection...")

client_socket, client_address = server_socket.accept()
print("Connected from:", client_address)

name = client_socket.recv(1024).decode()          # 3) server receives the name
print("Client name:", name)

message = f"Hello {name}, welcome to the server!"  # 4) server responds
client_socket.send(message.encode())

client_socket.close()                              # 6) close both
server_socket.close()
