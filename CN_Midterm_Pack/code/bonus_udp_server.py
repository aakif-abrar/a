# BONUS: UDP server (connectionless: no listen/accept/connect)
import socket
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)   # SOCK_DGRAM = UDP
s.bind(("127.0.0.1", 8888))
print("UDP server waiting...")
data, addr = s.recvfrom(1024)                          # UDP receive
print("Got:", data.decode(), "from", addr)
s.sendto(b"Hello from UDP server", addr)               # UDP send
s.close()
