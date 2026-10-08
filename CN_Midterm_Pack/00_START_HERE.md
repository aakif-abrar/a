# 00 — START HERE (READ THIS FIRST, 5 MINUTES)

You have a Computer Networks **Lab** midterm (practical + theory), cheat sheet allowed.
This pack was built **only from your 6 lab manuals + your solved lab submissions**. Nothing here is outside your labs.

---

## 1. WHAT THE EXAM CAN ASK (inventory of everything in your labs)

| Lab | Topic | Tool used | File in this pack |
|---|---|---|---|
| Lab 1 | Intro, LAN/MAN/WAN, topologies, RJ45, cables, terminology, OSI, IP classes, network/broadcast IDs, masks, binary/hex, IPv6 shortening, host ranges, Windows/Linux commands | Command Prompt / terminal, paper | 01, 02, 03 |
| Lab 2 | Packet Tracer basics, hub vs switch, straight/crossover cable, static IP on PC, ping, PDU (Realtime/Simulation), DHCP server, bus/ring/star/mesh, STP (amber ports) | Cisco Packet Tracer | 04, 06 |
| Lab 3 | Socket programming (TCP/UDP), `socket()` `bind()` `listen()` `accept()` `connect()` `send()` `recv()`, get IP/hostname/service, port scanner, client-server, calculator | Python | 10 (+ `code/` folder) |
| Lab 4 | Router basics, router interfaces, routing between 2 networks, HTTP/HTTPS, status codes 4xx/5xx, DNS (A, CNAME, NS, SOA), DHCP on router | Packet Tracer (CLI + GUI) | 05, 06, 07 |
| Lab 5 | SMTP/POP3 email server, FTP server, protocol ports (25, 110, 21), Wireshark & HTTP packet analysis | Packet Tracer, Wireshark | 08, 09 |
| Lab 6 | Telnet, SSH, VTY lines, enable password, hostname, domain-name, RSA keys, login local | Packet Tracer CLI (switch) | 11 |

### Every command / protocol / tool found
- **Windows cmds:** `ipconfig`, `ipconfig /all`, `ping`, `hostname`, `tracert`, `nslookup`, `netstat`, `route print`
- **Linux cmds:** `ifconfig`, `hostname`, `nslookup`, `ping`, `traceroute`, `netstat`
- **Packet Tracer PC CLI:** `ping`, `ipconfig`, `telnet`, `ssh -l`, `ftp`, `tracert`
- **Cisco IOS CLI:** `enable`, `configure terminal`, `interface`, `ip address`, `no shutdown`, `hostname`, `ip domain name`, `crypto key generate rsa`, `ip ssh version 2`, `line vty 0 15`, `password`, `login`, `login local`, `transport input ssh/telnet`, `username … secret …`, `enable password`, `ip dhcp pool`, `network`, `default-router`, `dns-server`, `show …`
- **FTP client cmds:** `ftp`, `put`, `get`, `dir`, `quit`
- **Python socket API:** `socket()`, `bind()`, `listen()`, `accept()`, `connect()`, `send()`, `recv()`, `sendto()`, `recvfrom()`, `close()`, `gethostname()`, `gethostbyname()`, `gethostbyaddr()`, `getservbyport()`, `getfqdn()`, `connect_ex()`
- **Protocols:** IP, ICMP, ARP, TCP, UDP, DHCP, DNS, HTTP, HTTPS (SSL/TLS), SMTP, POP3, IMAP (mention), FTP, Telnet, SSH, STP
- **Ports:** HTTP 80, HTTPS 443, DNS 53, SMTP 25 (587 submission, 465 legacy), POP3 110, FTP 21 (data 20), Telnet 23, SSH 22
- **Devices:** PC, laptop, server, hub, switch (2950/2960), router (1841/2811), cables
- **Tools:** Cisco Packet Tracer, Wireshark, VS Code / Jupyter / any Python IDE, Command Prompt

---

## 2. HOW TO USE THIS PACK DURING THE EXAM

1. **Task says "build a network"?** → open `04_PACKET_TRACER_BASICS.md`.
2. **Task mentions a router / two labs / gateway?** → `05_ROUTER_BASICS_AND_CLI.md`.
3. **DHCP or DNS?** → `06_DHCP_AND_DNS.md`.
4. **HTTP, HTTPS, status codes?** → `07_HTTP_HTTPS_AND_STATUS_CODES.md`.
5. **Mail or FTP?** → `08_EMAIL_SMTP_POP3_AND_FTP.md`.
6. **Wireshark?** → `09_WIRESHARK.md`.
7. **Python / sockets?** → `10_SOCKET_PROGRAMMING_PYTHON.md` and the ready-made files in `code/`.
8. **Telnet / SSH / switch passwords?** → `11_TELNET_SSH_SWITCH_CLI.md`.
9. **Something doesn't work?** → `12_TROUBLESHOOTING.md`.
10. **Want the exact solution to a lab task?** → `13_ALL_LAB_TASKS_WALKTHROUGH.md` (every task of Labs 1–6, in order).
11. **Last 30 minutes before the exam?** → `14_LAST_MINUTE_REVIEW.md`, then `15_THEORY_QA_PRACTICE.md`.

### What to print / put on your cheat sheet (priority order)
1. `14_LAST_MINUTE_REVIEW.md` (whole thing)
2. The **Cisco CLI blocks** from 05, 06, 11
3. The **Python programs** from 10
4. The **IP/subnet rules** from 02
5. The **troubleshooting table** from 12

---

## 3. FILE LIST

| File | What's inside |
|---|---|
| `00_START_HERE.md` | This file |
| `01_NETWORK_BASICS_TOPOLOGY_CABLES_OSI.md` | LAN/MAN/WAN, topologies + cable/port formulas, RJ45 T568A/B, straight vs crossover, terminology, OSI, TCP/IP, ports |
| `02_IP_ADDRESSING_AND_SUBNETTING.md` | Classes, masks, network ID, host ID, broadcast, host range, binary/hex, IPv6, ALL Lab 1 answers, bonus subnetting |
| `03_WINDOWS_LINUX_NETWORK_COMMANDS.md` | Every command, what it prints, how to read it, Lab 1 Task 1/10/11 |
| `04_PACKET_TRACER_BASICS.md` | Lab 2 full: devices, cables, IP, ping, PDU, simulation, reset, save, hub/switch, STP |
| `05_ROUTER_BASICS_AND_CLI.md` | Lab 4 router: CLI modes, interface config, gateways, routing table, 2-network lab |
| `06_DHCP_AND_DNS.md` | DHCP (server GUI + router CLI), DNS (A, CNAME, NS, SOA) |
| `07_HTTP_HTTPS_AND_STATUS_CODES.md` | HTTP/HTTPS theory, status codes, PT web server, simulation headers |
| `08_EMAIL_SMTP_POP3_AND_FTP.md` | Mail server, FTP server, step-by-step |
| `09_WIRESHARK.md` | Capture, filters, HTTP password sniffing demo |
| `10_SOCKET_PROGRAMMING_PYTHON.md` | Theory + all code + all Lab 3 tasks |
| `11_TELNET_SSH_SWITCH_CLI.md` | Lab 6 full |
| `12_TROUBLESHOOTING.md` | Symptom → cause → check → fix |
| `13_ALL_LAB_TASKS_WALKTHROUGH.md` | Every lab task, solved |
| `14_LAST_MINUTE_REVIEW.md` | 30-minute cram sheet |
| `15_THEORY_QA_PRACTICE.md` | Exam-style theory questions with model answers |
| `code/` | Every Python file, tested and ready to run |

---

## 4. ASSUMPTIONS I MADE (so you know where I guessed)

1. **Lab 4 router port IPs.** The manual shows Fa0/0 = `10.10.10.1 /255.0.0.0` and PCs `10.10.10.5`, `10.10.10.6`, `172.16.10.20`, `172.16.10.21`. It does not show the Fa0/1 command, so I used `172.16.10.1 255.255.0.0` (same pattern, Class B mask).
2. **Lab 5 PC IPs.** The manual shows only the mail server `10.0.0.2`. I used `10.0.0.3`, `.4`, `.5`, mask `255.255.255.0`. Any free address in the same subnet works.
3. **Lab 4 Task 4 / Lab 2 Task 3-5 topologies.** The exact picture may differ in your exam. The method stays the same: the file explains the *rule*, not just the one picture.
4. **Task 4 "Lab Task" Q-prompts** (Lab 4 HTTP/DNS tasks) were reconstructed from your solved submission, because the original question pages were embedded as screenshots in your answers.
5. **Packet Tracer version.** Menus can look slightly different (Cisco Packet Tracer 8.x). Names (Config, Desktop, Services) are the same in all versions.
6. In the exam, if the question gives **different IPs than mine, use theirs**. Only the *steps* matter.

---

## 5. THE 7 THINGS THAT FAIL MOST STUDENTS (fix these and you pass)

1. **Wrong subnet.** `192.168.1.10` and `192.168.2.100` with mask `255.255.255.0` are on **different networks** → ping fails. (Your own Lab 2 Task 1.)
2. **No default gateway** on PCs when a router is in the path → can ping own LAN, can't ping other LAN.
3. **Router interface is shut down.** Router ports are OFF by default. Type `no shutdown`.
4. **Wrong cable type.** Same device ↔ same device = **crossover**. Different devices = **straight-through**. (Router↔PC, router↔server, switch↔switch, hub↔switch, PC↔PC are the "same type" cases → crossover.)
5. **Service not switched ON** on the server (HTTP, DNS, DHCP, Email, FTP). Server config is under **Services** tab.
6. **Forgot to wait for STP.** Switch ports are amber for ~30 s. Wait for green.
7. **Python:** start the **server first**, then the client. `bytes("text")` without encoding fails in Python 3.

Take a breath. Open file 04. Go.
