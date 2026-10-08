# 14 — LAST-MINUTE REVIEW (30-MINUTE CRAM SHEET)

Read top to bottom once. This is the whole course on one page.

---

## 1. THE 12 NUMBERS
| | |
|---|---|
| HTTP **80** · HTTPS **443** · DNS **53** (UDP) · DHCP **67/68** (UDP) | SMTP **25** (587 submit) · POP3 **110** · IMAP 143 |
| FTP **21** control / **20** data · Telnet **23** · SSH **22** | Ports: **0–65535** |

## 2. OSI (top→bottom): **A**ll **P**eople **S**eem **T**o **N**eed **D**ata **P**rocessing
`7 Application · 6 Presentation · 5 Session · 4 Transport · 3 Network · 2 Data Link · 1 Physical`
PDUs: Data → **Segment** (L4) → **Packet** (L3) → **Frame** (L2) → **Bits** (L1)
Hub = L1 · Switch = L2 (MAC) · Router = L3 (IP) · TCP/UDP = L4 · HTTP/DNS/DHCP/FTP/SMTP/POP3/SSH/Telnet = L7

## 3. CABLES
**Different devices → STRAIGHT** (PC–switch, PC–hub, router–switch in PT). **Same devices → CROSSOVER** (PC–PC, switch–switch, hub–switch, PC–router, router–server).
PT: solid = straight, **dashed = crossover**. Straight = same standard both ends (A–A / B–B). Crossover = **T568A one end, T568B other**. Data pins 1,2 (TX) & 3,6 (RX).
Link lights: 🟢 up · 🟠 STP wait/blocked · 🔴 down/wrong cable.

## 4. TOPOLOGY COUNTS (N PCs)
Ring: **N cables, 2N ports** · Star: **N cables, 2N ports** (N PC + N switch) · Mesh: **N(N−1)/2 cables**. Bus/Ring in PT with 6 PCs: 11 / 12 cables, 22 / 24 ports; Star: 6 cables, 12 ports. **Recommend Star.**

## 5. IP IN 30 SECONDS
```
A 1–126 /8 255.0.0.0     B 128–191 /16 255.255.0.0     C 192–223 /24 255.255.255.0
127 = loopback   D 224–239 multicast   E 240–255 experimental
Private: 10/8 · 172.16–172.31/16 · 192.168/16
Network ID = host bits 0      Broadcast = host bits 1      Limited broadcast = 255.255.255.255
First host = net+1   Second = net+2   Last = broadcast−1   Hosts = 2^h − 2
Same network? AND both IPs with the mask; equal results ⇒ same network.
```
Binary: 128 64 32 16 8 4 2 1 · Hex: A=10 B=11 C=12 D=13 E=14 F=15 · `192.168.1.92` = `C0.A8.01.5C`
IPv6: 128 bits, 8 groups of 4 hex; drop leading zeros; one `::` for zeros → `2001:db8::ff00:42:8329`

## 6. WINDOWS ↔ LINUX COMMANDS
`ipconfig / ifconfig` (IP, mask, gw) · `ipconfig /all` (MAC, DHCP, DNS) · `ping` (ICMP RTT) · `hostname` · `tracert / traceroute` (hops) · `nslookup` (DNS) · `netstat` (connections/ports) · `route print` (routing table) · `arp -a`
Ping ladder: `127.0.0.1 → own IP → gateway → remote IP → remote name`. **IP works, name fails ⇒ DNS.** TTL 128 same LAN, **127 = crossed 1 router**.

## 7. PACKET TRACER 10-STEP
1. End Devices → drop PCs. 2. Switch (2960). 3. Connections → right cable → click device → port → click other device → port. 4. Wait for **green**. 5. PC → Desktop → IP Configuration → **Static** → IP/mask/**gateway**/DNS. 6. `ping`. 7. **Envelope** (Add Simple PDU) → source → destination. 8. Simulation → Edit Filters (ICMP/HTTP/DNS…) → Capture/Forward → click packet → **OSI Model** / PDU Details. 9. Reset: **Delete** PDUs + **Power Cycle Devices** + wait for STP. 10. **File → Save** `.pkt`.

## 8. CISCO CLI (copy/paste ready)
```
Router>enable → Router#configure terminal → Router(config)#
interface FastEthernet0/0      ip address 192.168.1.1 255.255.255.0      no shutdown      (router ports are OFF by default!)
show ip interface brief        show ip route (C = connected)        show running-config
copy running-config startup-config           ? = help   Tab = complete   no = undo   end = back to #
```
**DHCP on router:**
```
ip dhcp excluded-address 192.168.1.1 192.168.1.10
ip dhcp pool LAB1_POOL
 network 192.168.1.0 255.255.255.0
 default-router 192.168.1.1
 dns-server 8.8.8.8
```
**DHCP on server (GUI):** Server → Services → DHCP → On → gateway, DNS, **start IP**, mask, max users → **Add/Save**. PCs → **DHCP**. Static IPs **outside** the pool. **DORA:** Discover, Offer, Request, Acknowledge. `169.254.x.x` = DHCP failed.
**DNS (GUI):** Server → Services → DNS → On → **A** record (name → IP) + **CNAME** (alias → name). PCs need **DNS server IP**. DNS = Layer 7, UDP 53.
Record types: **A** name→IPv4 · **CNAME** alias→canonical name · **NS** authoritative server for zone · **SOA** start of authority (zone info).

## 9. SERVICES IN PT (Server → Services tab)
HTTP/HTTPS **On** · DHCP **On** · DNS **On** · EMAIL (SMTP+POP3 **On**, domain → **Set**, users `cs/123 ee/456 bba/789`) · FTP **On** (user `Fast`/`1234`, RWL).
Mail client: Desktop → Email → name, `user@fast.com`, in/out server IP, user, pass → Save → Compose → Send → Receive.
FTP: `ftp 10.0.0.2` → user → pass → `put test.bin` · `dir` · `get` · `quit`.

## 10. HTTP / STATUS CODES
**HTTP** port 80, plain, no certificate · **HTTPS** port 443, SSL/TLS, certificate, handshake first.
**4xx client:** 400 Bad Request · 401 Unauthorized (auth needed) · 403 Forbidden (refused, auth won't help) · 404 Not Found · 408 Request Timeout.
**5xx server:** 500 Internal Server Error · 501 Not Implemented · 502 Bad Gateway · 503 Service Unavailable.

## 11. TELNET / SSH SWITCH (Lab 6)
```
interface vlan 1 → ip address 192.168.1.1 255.255.255.0 → no shutdown        (management IP)
TELNET: line vty 0 15 → password cisco → login            enable secret cs
SSH:    hostname SW → ip domain name cnlab.com → username admin secret admin123
        crypto key generate rsa (1024) → ip ssh version 2
        line vty 0 15 → login local → transport input ssh
PC:     telnet 192.168.1.1        ssh -l admin 192.168.1.1
show ip ssh · show ssh · show running-config · show ip interface brief
```
Telnet **plain, port 23**. SSH **encrypted, port 22**. `% No password set.` = no enable password. **Two passwords** = line (remote access) + enable (privileged mode).

## 12. PYTHON SOCKETS
```python
# SERVER                                           # CLIENT
s = socket.socket(AF_INET, SOCK_STREAM)            s = socket.socket(AF_INET, SOCK_STREAM)
s.bind(("127.0.0.1", 9999))                        s.connect(("127.0.0.1", 9999))
s.listen(1)                                        s.send("hi".encode())
c, addr = s.accept()                               print(s.recv(1024).decode())
data = c.recv(1024).decode()                       s.close()
c.send("hello".encode()); c.close()
```
**Server first.** TCP = SOCK_STREAM + send/recv · UDP = SOCK_DGRAM + sendto/recvfrom (no listen/accept/connect). Strings → bytes with `.encode()`. `connect_ex()==0` ⇒ port OPEN. `getservbyport(80,'tcp')`→http. `gethostname()`, `gethostbyname()`, `gethostbyaddr()`, `getfqdn()`.
Errors: *Connection refused* = no server · *Address already in use* = old run / `SO_REUSEADDR`.

## 13. WIRESHARK
Select interface → Start → filter `tcp` / `http` / `http.request.method == "POST"` → expand HTTP → **HTML Form URL Encoded** shows `uname`/`pass` in **plain text** (HTTP not encrypted). Filters: `ip.addr==x`, `tcp.port==80`, `dns`, `icmp`, `tls`. Stop = red ■.

## 14. HUB vs SWITCH vs ROUTER
Hub: L1, broadcasts to all ports, half duplex, collisions. Switch: L2, MAC table, forwards to one port, **STP** blocks loops (amber = blocked). Router: L3, routing table, connects networks, needs **gateway** on PCs.

## 15. TOP FAILURES → INSTANT FIX
| Symptom | Fix |
|---|---|
| Ping fails, same LAN | Same subnet? mask? cable? |
| Other LAN fails | **Default gateway** + router `no shutdown` |
| Name fails, IP works | DNS record/DNS server |
| DHCP gives 169.254 | DHCP On + pool Saved + server static IP |
| Page won't open | HTTP **On**, DNS, gateway on server |
| Telnet closes at once | vty `password` + `login` |
| SSH refused | domain, RSA keys, `transport input ssh`, `login local` + username |
| Python refused | start server first |
| First ping times out | ARP — normal |
