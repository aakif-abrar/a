# Manual example 6: simple TCP client  (run this SECOND, in another terminal)
import socket

s = socket.socket()
s.connect(('localhost', 9999))      # connect to server
print(s.recv(1024).decode())        # receive up to 1024 bytes, turn bytes into text
s.close()
