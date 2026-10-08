# 13 — ALL LAB TASKS, IN ORDER, WITH COMPLETE SOLUTIONS

Order: **Lab 1 (Tasks 1–11) → Lab 2 (Tasks 1–5) → Lab 3 (Tasks 1–5) → Lab 4 (manual activities + Tasks 1–5) → Lab 5 (activities) → Lab 6 (Tasks 1–6).**
Details/theory for each live in the topic file named in brackets. **If your exam IPs differ, keep the steps and change the numbers.**

---
---
# LAB 1 — Networking commands, topologies, IP addressing   [files 01, 02, 03]

## L1-T1 — Networking commands (8 commands: description + screenshot)
Open Command Prompt (Win+R → `cmd`). Run each, screenshot, label it.

| # | Command | One-line description |
|---|---|---|
| 1 | `ipconfig` | Displays basic IP configuration: IPv4 address, subnet mask, default gateway |
| 2 | `ipconfig /all` | Detailed config: MAC address, DHCP status, DNS servers, IPv4/IPv6, gateway |
| 3 | `ping www.google.com` | Tests connectivity to another host by sending packets and measuring round-trip time |
| 4 | `hostname` | Displays the name assigned to the computer on the network |
| 5 | `tracert www.wikipedia.org` | Traces the path packets take to a destination, listing intermediate routers (hops) |
| 6 | `nslookup www.google.com` | Queries the DNS server for a domain's IP address |
| 7 | `netstat` | Displays active connections, listening ports and network statistics |
| 8 | `route print` | Displays the IP routing table |

## L1-T2 — Topologies: identify, count cables and ports
- **(a) Ring, 6 PCs:** cables = **6** (N); ports = 2 × 6 = **12**.
- **(b) Star, 5 PCs + central device:** cables = **5**; ports = 5 (PCs) + 5 (central device) = **10**.
- Show the working: N, cables, ports per device. (Full mesh: cables N(N−1)/2.)

## L1-T3 — Network ID, limited broadcast, directed broadcast → table in **file 02 §4**
Rule: classful; network = host octets 0; directed broadcast = host octets 255; limited = `255.255.255.255`.

## L1-T4 — IP classes → file 02 §5
(1 C, 2 A, 3 D, 4 B, 5 E, 6 B, 7 C, 8 A, 9 B, 10 D, 11 E, 12 A, 13 C, 14 D, 15 B, 16 A, 17 B, 18 C, 19 E, 20 A)

## L1-T5 — Network bits (yellow) / host bits (green) → file 02 §6
A: 8/24 · B: 16/16 · C: 24/8 (e.g. `172.31.255.255` → **172.31** | 255.255).

## L1-T6 — Default masks → file 02 §7
A 255.0.0.0 · B 255.255.0.0 · C 255.255.255.0.

## L1-T7 — Network ID & Host ID from mask → file 02 §8

## L1-T8 — Number systems & IPv6
- (a) `11000000.10101000.00000001.01011100` = **192.168.1.92** = **C0.A8.01.5C**
- (b) `2001:0db8:0000:0000:0000:ff00:0042:8329` → **`2001:db8::ff00:42:8329`**
- (b) `2001:0db8:85a3:0000:0000:8a2e:0370:7334` → **`2001:db8:85a3::8a2e:370:7334`**

## L1-T9 — Second valid host & last valid host → file 02 §10
(10.0.0.2 / 10.255.255.254 · 172.30.0.2 / 172.30.255.254 · 192.168.5.2 / 192.168.5.254 · 8.0.0.2 / 8.255.255.254 · 192.0.2.2 / 192.0.2.254)

## L1-T10 — Hands-on investigation → file 03 §4
a) `ipconfig` b) `ping www.google.com` c) `hostname` d) `tracert www.wikipedia.org` (count hops/routers, list IPs).

## L1-T11 — Troubleshooting: ping IP works, ping `server01` fails
**DNS name-resolution failure.** IP works = connectivity fine. Name fails = no DNS record / wrong DNS server on the client / hosts-file entry missing. Fix with A record or correct DNS setting; verify with `nslookup server01`.

---
---
# LAB 2 — Packet Tracer, cables, topologies, DHCP   [files 01, 04, 06]

## L2-T1 — Two offices (Room 107-A and 107-B): direct connection
**Goal:** two computers talk directly. A = `192.168.1.10/24`, B = `192.168.2.100/24`.

**Step by step**
1. PT → End Devices → drag **2 PCs** (name them *PC-A*, *PC-B* via the label).
2. Connections → **Copper Cross-over** (dashed) → click PC-A → **FastEthernet0** → click PC-B → **FastEthernet0**. *(Same device type ⇒ crossover. Justification to write.)* Both ends show green.
3. PC-A → Desktop → IP Configuration → Static → `192.168.1.10`, mask `255.255.255.0`. PC-B → `192.168.2.100`, mask `255.255.255.0`.
4. PC-A → Command Prompt: `ping 192.168.2.100`.
5. **Add Simple PDU** (envelope) A→B in **Realtime** and in **Simulation** → status.

**Components required:** 2 end devices (PCs), 2 NICs (built in), 1 copper crossover cable.

**Result: FAILS** — `Request timed out` / PDU **Failed**. In Simulation, A notices `192.168.2.100` is **not in its own network** (`192.168.1.0/24`) and no default gateway/router exists, so it can't send the packet directly.

**Investigate & fix:** compare network IDs → `192.168.1.0` vs `192.168.2.0`. Change B to the same network, e.g. **`192.168.1.11`** / `255.255.255.0` (or keep different networks and add a router with gateways).

**Verify after fix:** `ping 192.168.1.11` → 4 replies (first may time out due to ARP); **PDU = Successful** in Realtime **and** Simulation. Document: "Changed PC-B IP to 192.168.1.11 so both are in 192.168.1.0/24."

## L2-T2 — Bus, Ring, Star for Ahmed (5 interns + Ahmed = 6 PCs)
Build each in PT with PCs + switches (all PCs in `192.168.1.0/24`, e.g. `.1–.6`), test pings between different PCs, then break one cable/PC.

| Topology | Build in PT | Cables | Ports |
|---|---|---|---|
| **Bus** | 6 switches in a line (crossover between switches), 1 PC per switch | **11** | **22** |
| **Ring** | Same line + join last switch to first | **12** | **24** |
| **Star** | **1 switch**, 6 PCs straight-through | **6** | **12** |

**Failure behaviour:**
- **Bus:** a break between two intermediate switches splits the network into two segments — cross-segment pings fail.
- **Ring:** one link fails → **STP** unblocks the redundant link, still connected; two links fail → network splits.
- **Star:** a broken PC cable only isolates that PC; the other 5 keep working.

**Recommendation: STAR** — one central switch + 6 straight-through cables = lowest equipment cost and cabling complexity, easiest troubleshooting, best fault isolation.

## L2-T3 — CS building: 4 labs × 2 PCs
**Design:** each lab gets 1 switch (Switch1–Switch4) with its 2 PCs; connect the 4 switches (to a central switch or in a chain; crossover between switches). One subnet `192.168.1.0/24`, mask `255.255.255.0`.

| Lab | Computer | IP | Lab | Computer | IP |
|---|---|---|---|---|---|
| Lab 1 | PC 1 | 192.168.1.1 | Lab 3 | PC 1 | 192.168.1.5 |
| Lab 1 | PC 2 | 192.168.1.2 | Lab 3 | PC 2 | 192.168.1.6 |
| Lab 2 | PC 1 | 192.168.1.3 | Lab 4 | PC 1 | 192.168.1.7 |
| Lab 2 | PC 2 | 192.168.1.4 | Lab 4 | PC 2 | 192.168.1.8 |

**Verify:** same-lab (`ping 192.168.1.2` from .1), cross-lab (`ping 192.168.1.6` from .1), plus Simple PDUs → all **Successful**.
**Simulation description (Lab 1 PC1 → Lab 3 PC2):**
1. **ARP Request** broadcast (`FF:FF:FF:FF:FF:FF`): "Who has 192.168.1.6?"
2. **Switches flood** it out of all ports except the incoming one.
3. Lab 3 PC2 sends a **unicast ARP Reply** with its MAC; switches learn MACs.
4. Lab 1 PC1 sends **ICMP Echo Request**; switches forward using MAC tables.
5. **ICMP Echo Reply** returns → PDU **Successful**.

## L2-T4 — DHCP network (4 labs; instructor + assistant static, students DHCP)   [file 06 §2]
**Build:** DHCP server + 4 lab switches + ≥4 PCs per lab (Instructor, Assistant, 2 Students). All switches interconnected.
1. **DHCP server:** static `192.168.1.1/24`. Services → DHCP → **On**; pool: gateway `0.0.0.0`, DNS `0.0.0.0`, **start IP `192.168.1.100`**, mask `255.255.255.0`, max users `100` → **Save**.
2. **Instructor/Assistant PCs (static):** Lab 1 `192.168.1.10` & `.11`, Lab 2 `.12` & `.13`, Lab 3 `.14` & `.15`, Lab 4 `.16` & `.17`; mask `255.255.255.0`.
3. **Student PCs:** Desktop → IP Configuration → **DHCP** → note assigned address: `192.168.1.100 … .107`.
4. **Record assigned addresses** (table, 8 students).
5. **Verify ≥ 8 pings** (record Source, Destination, Status) e.g. Instructor→DHCP server; Instructor→Student; Student→Student other lab; Instructor Lab2→Instructor Lab3; Student→DHCP server; Student→Instructor; Student→Assistant; Student→Student. Expect **Successful**.
6. **Try `8.8.8.8` and `google.com` → both FAIL** (no router/gateway to leave the LAN; no DNS server).
7. **Record ≥10 attempts** (source IP, destination IP, status).

## L2-T5 — 10 end devices + 5 networking devices in a ring (hub vs switch)
1. Build ring of **5 devices** (5 dashed crossover links between them), **2 PCs per device**, all in one subnet `192.168.1.0/24`.
2. **Hubs:** Layer-1 repeaters, no MAC awareness → each frame goes out **every** port except incoming; non-destination PCs drop it; loops cause collisions & broadcast storms that stall the network.
3. **Switches:** Layer-2 devices with **MAC address tables**; unknown/broadcast frames flooded **once**; learned frames forwarded **only** to the destination port; **STP** prevents loops.
4. **Amber (blocked) link:** 5 switches form a loop → STP elects a **Root Bridge** and puts one redundant link into **Blocking** (amber) to prevent broadcast storms and MAC-table corruption. A PDU between two neighbouring PCs across the blocked link takes the **longer way around** the ring through forwarding links. If an active link fails, STP turns the blocked link **green** and restores the shorter path.

---
---
# LAB 3 — Socket programming (Python)   [file 10, folder `code/`]
**Run order for every client/server task: server first, client second, in two terminals.**

## L3-T1 — Hostname, local IP, FQDN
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
## L3-T2 — Service name finder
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
## L3-T3 — TCP port scanner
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
## L3-T4 — TCP message exchange
`task4_server.py`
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
`task4_client.py`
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
## L3-T5 — TCP calculator
`task5_server.py`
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
`task5_client.py`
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

---
---
# LAB 4 — Router, HTTP/HTTPS, DNS   [files 05, 06, 07]

## L4-A — Router basics (manual): `10.10.10.0/8` and `172.16.0.0/16` LANs
Steps in **file 05 §4**. Key commands:
```
enable
configure terminal
interface FastEthernet0/0
 ip address 10.10.10.1 255.0.0.0
 no shutdown
 exit
interface FastEthernet0/1
 ip address 172.16.10.1 255.255.0.0
 no shutdown
 end
show ip interface brief
show ip route
```
PCs: `10.10.10.5/.6` (mask 255.0.0.0, gw 10.10.10.1) · `172.16.10.20/.21` (mask 255.255.0.0, gw 172.16.10.1).

## L4-B — HTTP then HTTPS (manual): file 07 §3
Server `192.168.2.2` (gw 192.168.2.1) — HTTP & HTTPS **On**; PCs `192.168.1.2/.3` (gw 192.168.1.1); Router Fa0/0 `192.168.1.1`, Fa0/1 `192.168.2.1`. Browser: `192.168.2.2`. Simulation: HTTP filter → **dest port 80**; HTTPS filter → **dest port 443**.

## L4-C — DNS (manual): file 06 §5
Server `35.0.0.1` (DNS), PCs `35.0.0.2/.3/.4`, mask `255.0.0.0`, DNS `35.0.0.1`. A record `fast-ai` → `35.0.0.1`; CNAME `fast` → `fast-ai`. Browser: `fast-ai`.

## L4-T1 — Two labs via a router (Lab 1 `192.168.1.0`, Lab 2 `192.168.2.0`)
Router0: Fa0/0 `192.168.1.1`, Fa0/1 `192.168.2.1`. PCs: PC0 `.1.2`, PC1 `.1.3`, PC2 `.2.2`, PC3 `.2.3` with gateways. Test: `ping 192.168.1.3` (same lab, TTL 128); `ping 192.168.2.2` (other lab, TTL **127**). PDU PC0 → PC3 = Successful. Full steps **file 05 §5**.

## L4-T2 — Two labs + DHCP on the router (7 PCs per lab)
Router interfaces as T1 + DHCP pools `LAB1_POOL` (`192.168.1.0/24`, gw `192.168.1.1`, dns `8.8.8.8`) and `LAB2_POOL` (`192.168.2.0/24`, gw `192.168.2.1`, dns `8.8.8.8`); all 14 PCs set to **DHCP**. Test: ping within Lab 1, within Lab 2, across (Lab 2 → Lab 1). Full steps **file 06 §3**.

## L4-T3 — HTTP & HTTPS with router + DHCP + server
Router Fa0/0 `10.0.0.1/24` (LAN: PC0 `10.0.0.2`, PC1 `10.0.0.3` static; PC2, PC3 DHCP e.g. `10.0.0.4`, `10.0.0.5`), Fa0/1 `192.168.1.1/24` to **Server `192.168.1.2`** (gw 192.168.1.1, HTTP+HTTPS On). Browse `http://192.168.1.2` and `https://192.168.1.2`. Simulation OSI differences: HTTP → port 80, no encryption; HTTPS → TLS handshake first, port 443, encrypted. **Full text + table in file 07 §4.**

## L4-T4 — DNS + DHCP + HTTP network
DHCP server `10.0.0.1`, DNS server `10.0.0.2`, HTTP server `10.0.0.3`; pool `Student_Pool` (gw 10.0.0.1, dns 10.0.0.2, start 10.0.0.4, 10 users); DNS: `ctrib` A → 10.0.0.3, CNAMEs `computer-networks` and `computer-networks-lab` → `ctrib`. PCs on DHCP; browse `http://ctrib`; ping names. **DNS is at the Application layer (Layer 7).** Full steps **file 06 §6**.

## L4-T5 — Five error types
Server Unreachable · DNS Resolution Error · HTTP Service Unavailable · DHCP Failure · Incorrect IP Configuration → description, example, identification, fix: **file 12 §E**.

---
---
# LAB 5 — SMTP, POP3, FTP, Wireshark   [files 08, 09]

## L5-A — Email
Mail server `10.0.0.2`; Services → EMAIL: SMTP **ON**, POP3 **ON**, domain `fast.com` → **Set**; users `cs/123`, `ee/456`, `bba/789`. Each PC → Desktop → Email: name, `user@fast.com`, incoming/outgoing `10.0.0.2`, username/password → **Save**. BBA **Compose** → To `cs@fast.com`, subject `test mail`, **Send** → "Send Success". CS → **Receive** → mail from `bba@fast.com`. Simulation: filters **SMTP, POP3** → dest ports **25** and **110**.

## L5-B — FTP
Server Services → FTP **On**; user `Fast` / `1234` with **Write, Read, List**. PC: `ftp 10.0.0.2` → `Fast` → `1234` → `Logged in`. Create `test.bin` in Text Editor; `put test.bin` → "Transfer complete - 17 bytes". Other PC: `ftp 10.0.0.2` → login → `dir` → `test.bin` listed. Simulation: FTP filter → dest port **21**.

## L5-C — Wireshark
Open Wireshark → choose interface (Wi-Fi/Ethernet) → Start → filter `tcp` → browse `http://testphp.vulnweb.com/login.php` login `test`/`test` → stop → filter `http` / `http.request.method == "POST"` → open the POST → expand **HTML Form URL Encoded** → see `uname=test`, `pass=test` in plain text. Conclusion: HTTP is unencrypted. **File 09 §5.**

---
---
# LAB 6 — Telnet & SSH   [file 11]

## L6-T1 — Basic switch management
PC `192.168.1.2/24`; switch `interface vlan 1` → `ip address 192.168.1.1 255.255.255.0` → `no shutdown`; PC `ping 192.168.1.1`.

## L6-T2 — Telnet access
```
line vty 0 15
 password cisco
 login
```
PC: `telnet 192.168.1.1` → `cisco` → `Switch>` (user EXEC); `en` → `% No password set.`

## L6-T3 — Telnet with privileged access
`enable password cs` (or `enable secret cs`). PC: telnet → `cisco` → `en` → `cs` → `Switch#` → `config t`.
**Why two steps?** Line password controls *remote access* (user EXEC); enable password controls *privileged/configuration mode* → layered security, least privilege.

## L6-T4 — SSH (replace Telnet)
```
hostname SW
ip domain name cnlab.com
username admin secret admin123
crypto key generate rsa          (1024)
ip ssh version 2
line vty 0 15
 login local
 transport input ssh
```
PC: `ssh -l admin 192.168.1.1`.

## L6-T5 — Both Telnet and SSH, compare
`transport input telnet ssh`; PC1 `telnet 192.168.1.1`; PC2 `ssh -l admin 192.168.1.1`. SSH is encrypted and preferred; table in **file 11 §1**.

## L6-T6 — Secure remote admin (SSH only, Telnet blocked)
Management IP + local admin + SSH keys + `login local` + **`transport input ssh`**. Test `ssh -l admin 192.168.1.1` ✔ and `telnet 192.168.1.1` ✘ (refused / closed, no login prompt).

---
**END OF WALKTHROUGH.**
