# BONUS: UDP client
import socket
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.sendto(b"Hi server", ("127.0.0.1", 8888))
data, addr = s.recvfrom(1024)
print(data.decode())
s.close()
