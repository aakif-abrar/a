# Lab 3 Task 3: TCP port scanner with OPEN/CLOSED + service name
import socket

ip = input("Enter IP address: ")
start_port = int(input("Start port: "))
end_port = int(input("End port: "))

print("\nScanning ports...\n")

for port in range(start_port, end_port + 1):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(0.5)                      # do not wait forever
    result = sock.connect_ex((ip, port))      # 0 = open

    if result == 0:
        try:
            service = socket.getservbyport(port, "tcp")
        except OSError:
            service = "Unknown"
        print(f"Port {port} OPEN   Service: {service}")
    else:
        print(f"Port {port} CLOSED")

    sock.close()
