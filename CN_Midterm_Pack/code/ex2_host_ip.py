# Manual example 2: IP of other hosts (needs internet)
import socket
hostnames = ["www.google.com", "www.facebook.com"]
for i in hostnames:
    ip_address = socket.gethostbyname(i)
    print(f"Hostname: {i}")
    print(f"IP_ADDRESS: {ip_address}\n")
