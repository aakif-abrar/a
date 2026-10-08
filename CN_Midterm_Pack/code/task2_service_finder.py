# Lab 3 Task 2: service name finder
import socket

port = int(input("Enter port number: "))
protocol = input("Enter protocol (tcp/udp): ").strip().lower()

try:
    service = socket.getservbyport(port, protocol)
    print(f"Port {port}/{protocol} => {service}")
except (OSError, OverflowError):   # OSError = no such service, OverflowError = port > 65535
    print("Service not found")
