# Manual example 6: simple TCP server  (run this FIRST)
import socket

s = socket.socket()                 # TCP socket (AF_INET, SOCK_STREAM by default)
print("Socket Created")

s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)   # avoids 'Address already in use' on re-run
s.bind(('localhost', 9999))         # attach to IP + port
s.listen(5)                         # start listening, queue of up to 5
print("Waiting for connection")

while True:
    c, addr = s.accept()            # blocks until a client connects
    print("Got connection from", addr)
    c.send(bytes("Thankyou for connecting", "utf-8"))   # FIXED: Python 3 needs an encoding
    c.close()                       # close this client's connection
