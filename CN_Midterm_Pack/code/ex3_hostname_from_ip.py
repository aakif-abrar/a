# Manual example 3: hostname from IP (reverse lookup; needs internet)
import socket
hname1 = socket.gethostbyaddr('8.8.8.8')
print(f"IP_ADDRESS: {hname1}")   # ('dns.google', [], ['8.8.8.8'])
