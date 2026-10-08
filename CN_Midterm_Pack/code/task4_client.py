# Lab 3 Task 4: TCP message exchange - CLIENT (run second)
import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect(("127.0.0.1", 9999))         # 1) connect

name = input("Enter your name: ")
client_socket.send(name.encode())                  # 2) send name

response = client_socket.recv(1024).decode()
print("Server:", response)                         # 5) display response

client_socket.close()                              # 6) close
