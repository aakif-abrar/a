# Lab 3 Task 1: hostname, local IP, FQDN
import socket

hostname = socket.gethostname()
ip_address = socket.gethostbyname(hostname)
fqdn = socket.getfqdn()

print("======= Network Identity ========")
print("Hostname   :", hostname)
print("IP Address :", ip_address)
print("FQDN       :", fqdn)
print("=================================")
