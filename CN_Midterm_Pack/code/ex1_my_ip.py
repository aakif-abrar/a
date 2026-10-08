# Manual example 1: my hostname + my IP
import socket
hostname = socket.gethostname()
ip_address = socket.gethostbyname(hostname)
print(f"Hostname: {hostname}")
print(f"IP_ADDRESS: {ip_address}")
