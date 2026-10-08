# 10 — SOCKET PROGRAMMING IN PYTHON (Lab 3) — COMPLETE

All programs below are **tested and working** (Python 3). The same files are in the `code/` folder.

---

## 1. THEORY (simple words)

- A **socket** = one **endpoint of a two-way communication channel** between two programs (processes). Used to send messages across a network (or inside one computer). A form of **IPC** (inter-process communication).
- History: started on ARPANET (1971); became an API in BSD Unix (1983) = **Berkeley sockets**. Same low-level API still used today.
- **Internet sockets** (Berkeley/BSD) = between hosts over IP. **Unix domain sockets** = only between processes on the same host.
- Most common use: **client–server**. **Server** waits for connections; **client** starts the connection.
- Python gives (1) low-level socket access (connection-oriented **and** connectionless) and (2) high-level libraries for FTP, HTTP, etc.

| | TCP | UDP |
|---|---|---|
| Meaning | Transmission Control Protocol | User Datagram Protocol |
| Type | Connection-oriented, reliable | Connectionless, no guarantee |
| Socket type | `SOCK_STREAM` | `SOCK_DGRAM` |
| Send/receive | `send()` / `recv()` | `sendto()` / `recvfrom()` |

### Creating a socket
```python
s = socket.socket(socket_family, socket_type, protocol=0)
```
| Parameter | Meaning | Values |
|---|---|---|
| **Domain / family** | Protocol family used as transport | `AF_INET` (IPv4 internet), `AF_INET6`, `AF_UNIX`, `PF_X25`… |
| **Type** | Kind of communication | `SOCK_STREAM` (TCP, connection-oriented) · `SOCK_DGRAM` (UDP, connectionless) |
| **Protocol** | Usually **0** (default; may be left out) | |
| **Hostname** | Identifies a network interface: a host name, dotted-quad IP, IPv6 address, `"<broadcast>"` (INADDR_BROADCAST), or **empty string `""` = INADDR_ANY** (all interfaces), or an integer | |

`s = socket.socket()` with no arguments = **TCP over IPv4** (AF_INET, SOCK_STREAM).

### Socket methods (memorize this table)
| Method | Used by | Description |
|---|---|---|
| `s.bind((host, port))` | **Server** | Binds address (hostname, port number pair) to the socket |
| `s.listen(n)` | **Server** | Sets up and starts the **TCP listener** (n = queue length) |
| `s.accept()` | **Server** | **Passively accepts** a TCP client connection; **blocks** (waits) until one arrives. Returns `(new_socket, client_address)` |
| `s.connect((host, port))` | **Client** | **Actively initiates** the TCP connection to the server |
| `s.recv(bufsize)` | both | Receives a **TCP** message (returns **bytes**) |
| `s.send(bytes)` | both | Transmits a **TCP** message (needs **bytes**) |
| `s.recvfrom(bufsize)` | UDP | Receives a **UDP** message → `(data, address)` |
| `s.sendto(bytes, addr)` | UDP | Transmits a **UDP** message |
| `s.close()` | both | Closes the socket |
| `socket.gethostname()` | – | Returns the **hostname** |
| `socket.gethostbyname(name)` | – | Name → IP |
| `socket.gethostbyaddr(ip)` | – | IP → `(hostname, aliaslist, ipaddrlist)` |
| `socket.getservbyport(port, proto)` | – | Port → service name (raises `OSError` if none) |
| `socket.getfqdn()` | – | Fully qualified domain name of this host |
| `s.connect_ex(addr)` | client | Like connect but returns **0 on success** (error code otherwise) instead of raising an exception — used by the port scanner |
| `s.settimeout(sec)` | – | Max wait time |

**bytes vs str:** sockets send **bytes**. Convert: `text.encode()` → bytes; `data.decode()` → text. (Or `bytes("text", "utf-8")`.)

### TCP connection steps (from the manual)
1. **Server** creates a socket and **binds** it to a port.
2. Server calls **`listen()`**, then **`accept()`** → waits for a client.
3. **Client** creates a socket and calls **`connect()`** with server address + port.
4. If successful, the client socket can now talk to the server.
5. On the server `accept()` **returns a NEW socket** connected to that client.
6. Both sides **send/recv**, then **close**. Data flows both ways (full duplex).

```
        SERVER                                   CLIENT
   socket()                                 socket()
      │                                         │
   bind((ip,port))                              │
      │                                         │
   listen()                                     │
      │                                         │
   accept()  ◄──── blocks until ──── connect((ip,port))
      │       3-way handshake                   │
   recv()  ◄───────── data ─────────── send()
   send()  ───────── reply ──────────►  recv()
      │                                         │
   close()                                   close()
```

### Order to RUN: **server first**, then client (two separate terminals).

---

## 2. HOW TO RUN PYTHON (step by step)

**VS Code:** File → Open Folder → create folder `lab3` → New File `lab.py` → paste code → press **▶ (Run Python File)** top-right, or in the terminal (Ctrl+`):
```
python lab.py
```
(If `python` isn't found try `py lab.py` on Windows, `python3 lab.py` on Linux/Mac.)

**Client-server needs TWO terminals:** In VS Code terminal click **+** (or the **Split Terminal** icon). Terminal 1: `python server.py`. Terminal 2: `python client.py`.

**Jupyter:** paste into a cell, **Shift+Enter**.

---

## 3. THE 6 MANUAL EXAMPLES (copy-paste)

### Example 1 — Get my hostname and IP
```python
# Manual example 1: my hostname + my IP
import socket
hostname = socket.gethostname()
ip_address = socket.gethostbyname(hostname)
print(f"Hostname: {hostname}")
print(f"IP_ADDRESS: {ip_address}")
```
Output: `Hostname: DESKTOP-7PC2P25`  `IP_ADDRESS: 172.18.224.1`

### Example 2 — IP of any host
```python
# Manual example 2: IP of other hosts (needs internet)
import socket
hostnames = ["www.google.com", "www.facebook.com"]
for i in hostnames:
    ip_address = socket.gethostbyname(i)
    print(f"Hostname: {i}")
    print(f"IP_ADDRESS: {ip_address}\n")
```
Output: `Hostname: www.google.com  IP_ADDRESS: 172.217.169.228` …  (needs Internet)

### Example 3 — Hostname from IP (reverse lookup)
```python
# Manual example 3: hostname from IP (reverse lookup; needs internet)
import socket
hname1 = socket.gethostbyaddr('8.8.8.8')
print(f"IP_ADDRESS: {hname1}")   # ('dns.google', [], ['8.8.8.8'])
```
Output: `IP_ADDRESS: ('dns.google', [], ['8.8.8.8'])`
(The manual also does `socket.gethostbyaddr('172.16.5.43')` for a campus server.)

### Example 4 — Service name from port + protocol
```python
# Manual example 4: service name from port + protocol
import socket

def find_service_name():
    protocol_name = 'tcp'
    for port in [80, 25]:
        print("Port %s => Service name: %s" % (port, socket.getservbyport(port, protocol_name)))
    print("Port %s => Service name: %s" % (53, socket.getservbyport(53, 'udp')))

if __name__ == '__main__':
    find_service_name()
```
Output:
```
Port 80 => Service name: http
Port 25 => Service name: smtp
Port 53 => Service name: domain
```

### Example 5 — Port scanner (manual version, with a timeout fix)
```python
# Manual example 5: simple port scanner (FIXED: timeout added so it does not take 15 minutes)
from socket import *
import time

startTime = time.time()

if __name__ == '__main__':
    target = input("Enter the hostname to be scanned: ")
    target_ip = gethostbyname(target)
    print("Starting scan on host: ", target_ip)

    for i in range(50, 500):
        s = socket(AF_INET, SOCK_STREAM)
        s.settimeout(0.5)                 # <-- added: give up on a closed port after 0.5 s
        conn = s.connect_ex((target_ip, i))   # 0 means connection succeeded = port OPEN
        if conn == 0:
            print("Port %d: OPEN" % (i,))
        s.close()

print("Time Taken in Seconds: ", time.time() - startTime)
print("Time in Minutes: ", (time.time() - startTime) / 60)
```
- `connect_ex()` returns **0 = port OPEN**.
- Range `50–500` checked; on `localhost` the manual found **135** and **445 OPEN**; the original takes ~15 min **without** `settimeout` → that's why the manual says "this might take a few minutes".

### Example 6 — Simple client–server (the manual's program)
**Server (`ex6_server.py`) — RUN FIRST:**
```python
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
```
**Client (`ex6_client.py`) — RUN SECOND:**
```python
# Manual example 6: simple TCP client  (run this SECOND, in another terminal)
import socket

s = socket.socket()
s.connect(('localhost', 9999))      # connect to server
print(s.recv(1024).decode())        # receive up to 1024 bytes, turn bytes into text
s.close()
```
Output — server window: `Socket Created` / `Waiting for connection` / `Got connection from ('127.0.0.1', 52184)`. Client window: `Thankyou for connecting`.

> ⚠️ **TRAP IN THE MANUAL:** it writes `c.send(bytes("Thankyou for connecting"))`. In **Python 3 that crashes** with `TypeError: string argument without an encoding`. Fix: `bytes("...", "utf-8")` or `"...".encode()`. (Verified.)
> The server uses `while True`, so it runs forever — stop it with **Ctrl+C**.

---

## 4. LAB 3 TASKS — FULL SOLUTIONS

### TASK 1 — Network identity (hostname, local IP, FQDN)
**Expected output:**
```
======= Network Identity ========
Hostname   : DESKTOP-ABC123
IP Address : 192.168.1.10
FQDN       : DESKTOP-ABC123
```
```python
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
```
Student output: `Hostname : LAB1-PC16  IP Address : 172.16.33.57  FQDN : LAB1-PC16.khifast.nu.edu.pk`.

### TASK 2 — Service name finder
Asks for port and protocol, prints the service name; if none → `Service not found`.
```python
# Lab 3 Task 2: service name finder
import socket

port = int(input("Enter port number: "))
protocol = input("Enter protocol (tcp/udp): ").strip().lower()

try:
    service = socket.getservbyport(port, protocol)
    print(f"Port {port}/{protocol} => {service}")
except (OSError, OverflowError):   # OSError = no such service, OverflowError = port > 65535
    print("Service not found")
```
Example: `Enter port number: 80` / `Enter protocol: tcp` → `Port 80/tcp => http`.
(`getservbyport` raises `OSError` when the port has no registered service; `OverflowError` if the number > 65535.)

### TASK 3 — TCP port scanner (IP, start, end → OPEN/CLOSED + service)
```python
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
```
Example:
```
Enter IP address: 127.0.0.1
Start port: 20
End port: 100

Port 22  OPEN   Service: ssh
Port 23  CLOSED
Port 80  OPEN   Service: http
```
Key idea: `connect_ex` returns **0** if the connection succeeded.

### TASK 4 — TCP message exchange (client sends name, server greets)
**Steps:** client connects → client sends name → server receives → server replies `Hello <name>, welcome to the server!` → client displays → both close.

**Server (run first):**
```python
# Lab 3 Task 4: TCP message exchange - SERVER (run first)
import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)   # avoids 'Address already in use' on re-run
server_socket.bind(("127.0.0.1", 9999))
server_socket.listen(1)
print("Server is waiting for connection...")

client_socket, client_address = server_socket.accept()
print("Connected from:", client_address)

name = client_socket.recv(1024).decode()          # 3) server receives the name
print("Client name:", name)

message = f"Hello {name}, welcome to the server!"  # 4) server responds
client_socket.send(message.encode())

client_socket.close()                              # 6) close both
server_socket.close()
```
**Client (run second):**
```python
# Lab 3 Task 4: TCP message exchange - CLIENT (run second)
import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect(("127.0.0.1", 9999))         # 1) connect

name = input("Enter your name: ")
client_socket.send(name.encode())                  # 2) send name

response = client_socket.recv(1024).decode()
print("Server:", response)                         # 5) display response

client_socket.close()                              # 6) close
```
Expected:
```
CLIENT:  Enter your name: Atif
         Server: Hello Atif, welcome to the server!
SERVER:  Server is waiting for connection...
         Connected from: ('127.0.0.1', 59191)
         Client name: Atif
```

### TASK 5 — TCP calculator (client asks 2 numbers + operator, server computes, handles divide-by-zero)
**Server (run first):**
```python
# Lab 3 Task 5: TCP calculator - SERVER (run first)
import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)   # avoids 'Address already in use' on re-run
server_socket.bind(("127.0.0.1", 12345))
server_socket.listen(1)
print("Server is waiting for connection...")

client_socket, client_address = server_socket.accept()
print("Connected from:", client_address)

data = client_socket.recv(1024).decode()           # e.g. "20 5 *"
try:
    num1, num2, operator = data.split()
    num1 = float(num1)
    num2 = float(num2)

    if operator == "+":
        result = num1 + num2
    elif operator == "-":
        result = num1 - num2
    elif operator == "*":
        result = num1 * num2
    elif operator == "/":
        if num2 == 0:
            result = "Error: Division by zero"     # handle divide by zero
        else:
            result = num1 / num2
    else:
        result = "Error: Invalid operator"
except ValueError:
    result = "Error: Invalid input"

client_socket.send(str(result).encode())
client_socket.close()
server_socket.close()
```
**Client (run second):**
```python
# Lab 3 Task 5: TCP calculator - CLIENT (run second)
import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect(("127.0.0.1", 12345))

num1 = input("Enter first number: ")
num2 = input("Enter second number: ")
operator = input("Enter operator (+ - * /): ")

request = f"{num1} {num2} {operator}"              # one string: "20 5 *"
client_socket.send(request.encode())

result = client_socket.recv(1024).decode()
print("Server Result:", result)

client_socket.close()
```
Example: first number `20`, second `5`, operator `*` → `Server Result: 100.0`. Divide `7 / 0` → `Server Result: Error: Division by zero`.

---

## 5. BONUS — UDP (in case "TCP vs UDP code" is asked)
**UDP server:**
```python
# BONUS: UDP server (connectionless: no listen/accept/connect)
import socket
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)   # SOCK_DGRAM = UDP
s.bind(("127.0.0.1", 8888))
print("UDP server waiting...")
data, addr = s.recvfrom(1024)                          # UDP receive
print("Got:", data.decode(), "from", addr)
s.sendto(b"Hello from UDP server", addr)               # UDP send
s.close()
```
**UDP client:**
```python
# BONUS: UDP client
import socket
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.sendto(b"Hi server", ("127.0.0.1", 8888))
data, addr = s.recvfrom(1024)
print(data.decode())
s.close()
```
UDP differences: **`SOCK_DGRAM`**, **no `listen()`, no `accept()`, no `connect()`**, uses **`sendto()` / `recvfrom()`**.

---

## 6. LINE-BY-LINE MEANING (if the examiner asks "explain your code")
| Line | Meaning |
|---|---|
| `import socket` | Load the socket library |
| `socket.socket(AF_INET, SOCK_STREAM)` | Create an IPv4 TCP socket |
| `bind(("127.0.0.1", 9999))` | Attach the socket to this IP and port. `127.0.0.1`/`localhost` = this computer only; `""` or `0.0.0.0` = all interfaces |
| `listen(1)` | Start listening; 1 = backlog queue size |
| `accept()` | Wait for a client; returns `(client_socket, client_address)` |
| `recv(1024).decode()` | Read up to 1024 bytes and convert to text |
| `send(msg.encode())` | Convert text to bytes and send |
| `close()` | Release the socket/port |
| `setsockopt(SOL_SOCKET, SO_REUSEADDR, 1)` | Lets you re-run the server immediately without "Address already in use" |
| `127.0.0.1` | **Loopback** — client and server on the same PC |

---

## 7. COMMON PYTHON/SOCKET ERRORS
| Error | Meaning | Fix |
|---|---|---|
| `ConnectionRefusedError: [Errno 61 / WinError 10061]` | Client ran but **no server is listening** | Start the **server first**; same IP **and port** on both sides |
| `OSError: [Errno 98/48/WinError 10048] Address already in use` | Port still used by an old run | Stop old server (Ctrl+C), wait ~30 s, change port, or add `SO_REUSEADDR` |
| `TypeError: a bytes-like object is required, not 'str'` | Sent a string | `.encode()` it |
| `TypeError: string argument without an encoding` | `bytes("text")` | `bytes("text","utf-8")` or `.encode()` |
| `ValueError: invalid literal for int()` | Typed text where a number is needed | Enter digits only (use `try/except`) |
| `socket.gaierror: [Errno 11001] getaddrinfo failed` | Hostname can't be resolved / no Internet | Check name & DNS/Internet |
| `OSError` from `getservbyport` | No service for that port | Catch it → "Service not found" |
| Program "hangs" | `accept()`/`recv()` are **blocking** (waiting) | Start the other side; or `settimeout()` |
| Port scanner very slow | Closed ports wait for timeout | `sock.settimeout(0.5)` |
| `python` not recognised | PATH issue | Use `py` / `python3` |
