# Lab 3 Task 5: TCP calculator - SERVER (run first)
import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)   # avoids 'Address already in use' on re-run
server_socket.bind(("127.0.0.1", 12345))
server_socket.listen(1)
print("Server is waiting for connection...")

client_socket, client_address = server_socket.accept()
print("Connected from:", client_address)

data = client_socket.recv(1024).decode()           # e.g. "20 5 *"
try:
    num1, num2, operator = data.split()
    num1 = float(num1)
    num2 = float(num2)

    if operator == "+":
        result = num1 + num2
    elif operator == "-":
        result = num1 - num2
    elif operator == "*":
        result = num1 * num2
    elif operator == "/":
        if num2 == 0:
            result = "Error: Division by zero"     # handle divide by zero
        else:
            result = num1 / num2
    else:
        result = "Error: Invalid operator"
except ValueError:
    result = "Error: Invalid input"

client_socket.send(str(result).encode())
client_socket.close()
server_socket.close()
