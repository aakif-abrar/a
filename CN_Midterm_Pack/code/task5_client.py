# Lab 3 Task 5: TCP calculator - CLIENT (run second)
import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect(("127.0.0.1", 12345))

num1 = input("Enter first number: ")
num2 = input("Enter second number: ")
operator = input("Enter operator (+ - * /): ")

request = f"{num1} {num2} {operator}"              # one string: "20 5 *"
client_socket.send(request.encode())

result = client_socket.recv(1024).decode()
print("Server Result:", result)

client_socket.close()
