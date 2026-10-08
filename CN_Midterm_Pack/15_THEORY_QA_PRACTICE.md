# 15 — THEORY QUESTIONS WITH MODEL ANSWERS (exam style)

Short, direct answers. Learn the **bold** words — examiners mark on keywords.

---

## LAB 1 — Basics

**Q1. Define computer network.** A system of interconnected computing devices (nodes) that exchange data and share resources over a **data link** using **cable or wireless** media.

**Q2. Differentiate LAN, MAN, WAN.** LAN = small area (room/building/campus). MAN = a city (ISP network linking LANs). WAN = very large area / countries (the Internet).

**Q3. What is a host?** Any computer or server connected to a network and communicating on it; it has a unique **IP address**.

**Q4. What is network topology? Name 5.** The arrangement of links and nodes. **Bus, ring, star, tree, mesh.**

**Q5. Compare bus, ring, star.** Bus: one shared backbone, cheap, a break kills the network. Ring: each node has two neighbours, one break can stop the network (unless STP/redundancy). Star: all nodes to a central switch; easy to manage; one bad cable only isolates one node; central device is single point of failure.

**Q6. Straight-through vs crossover.** Straight: same wire order both ends (T568A–A or B–B) → connects **different** devices (PC–switch). Crossover: T568A one end, T568B the other (pins 1↔3, 2↔6) → connects **same** devices (PC–PC, switch–switch). Auto MDI/MDI-X makes crossover unnecessary on modern devices.

**Q7. What is RJ45?** An 8-pin/8-position connector for Ethernet LAN cables, wired using T568A or T568B.

**Q8. Hub vs switch vs router.** Hub: Layer 1, repeats to all ports. Switch: Layer 2, MAC table, sends to destination port only. Router: Layer 3, IP, connects different networks.

**Q9. MAC vs IP vs port address.** MAC = physical 48-bit hardware address of NIC (Layer 2). IP = logical address (Layer 3). Port = identifies the application/process (Layer 4), 0–65535.

**Q10. What is a default gateway?** The router interface IP a host sends traffic to when the destination is in another network.

**Q11. What are DNS and DHCP?** DNS translates domain names ↔ IP addresses. DHCP automatically assigns IP address, mask, gateway and DNS to hosts.

**Q12. State the OSI layers and one protocol/device each.** 7 Application (HTTP), 6 Presentation (TLS/encryption), 5 Session, 4 Transport (TCP/UDP), 3 Network (IP, router), 2 Data Link (Ethernet, switch), 1 Physical (cable, hub).

**Q13. What is the goal of OSI?** **Interoperability** through standards among diverse communication systems.

**Q14. Explain IP address classes.** A 1–127 (/8, host-rich; 127 loopback), B 128–191 (/16), C 192–223 (/24), D 224–239 multicast, E 240–255 experimental.

**Q15. Network ID / directed broadcast / limited broadcast?** Network ID = all host bits 0 (identifies the network). Directed broadcast = all host bits 1 (to one specific network). Limited broadcast = 255.255.255.255 (local network, never routed).

**Q16. Number of usable hosts?** 2^(host bits) − 2 (minus network and broadcast).

**Q17. Why can't `192.168.1.10/24` ping `192.168.2.100/24` directly?** Different networks; a router with default gateways is required.

**Q18. Ping by IP works, by name fails — why?** DNS resolution failure (no DNS record / wrong DNS server / no hosts entry).

**Q19. What does `tracert` do?** Shows each router (hop) on the path to a destination using TTL-limited packets.

**Q20. IPv4 vs IPv6.** IPv4 32-bit dotted decimal (`192.168.1.1`). IPv6 128-bit hexadecimal, 8 groups separated by colons, with `::` shortening.

---

## LAB 2 — Packet Tracer / DHCP

**Q21. What is Packet Tracer?** Cisco network simulator that shows protocols (Ethernet, PPP, IP, ICMP, ARP, TCP, UDP, routing) in **Realtime** or **Simulation** mode.

**Q22. Realtime vs Simulation mode.** Realtime: network runs at normal speed; PDU result shown as Successful/Failed. Simulation: packets move step-by-step; you can inspect each layer/header and filter protocols.

**Q23. What does an amber switch port light mean?** STP is in listening/learning state or has **blocked** the port to prevent a loop. Green = forwarding.

**Q24. What is STP?** Spanning Tree Protocol — prevents Layer-2 loops by electing a **root bridge** and blocking redundant links; unblocks them if an active link fails.

**Q25. Why do hubs fail in a ring?** No loop prevention → collisions and broadcast storms.

**Q26. How does a switch learn?** Records the **source MAC** and incoming port in its MAC address table; unknown/broadcast frames are flooded; known frames go only to the right port.

**Q27. What is ARP?** Resolves an IP address to a MAC address (broadcast request, unicast reply).

**Q28. DHCP: DORA.** Discover (client broadcast) → Offer (server) → Request (client accepts) → Acknowledge (server confirms).

**Q29. Why keep staff PCs static and students DHCP?** Servers/staff systems need predictable addresses; DHCP eases management of many user PCs. Static addresses are kept outside the DHCP pool.

**Q30. Why does `ping 8.8.8.8` fail in a LAN with only switches?** No router/default gateway to leave the network; and no DNS server to resolve `google.com`.

**Q31. Cable cost/complexity comparison.** Star 6 cables for 6 PCs (1 switch); ring 12 cables with 6 switches; bus 11 cables with 6 switches. Star is cheapest overall and easiest to troubleshoot.

---

## LAB 3 — Sockets

**Q32. What is a socket?** An endpoint of a bidirectional communication channel between processes (same host or across a network).

**Q33. TCP vs UDP.** TCP: connection-oriented, reliable, ordered, 3-way handshake, `SOCK_STREAM`. UDP: connectionless, unreliable, faster, `SOCK_DGRAM`.

**Q34. Server steps for TCP.** `socket()` → `bind()` → `listen()` → `accept()` → `recv()/send()` → `close()`.

**Q35. Client steps for TCP.** `socket()` → `connect()` → `send()/recv()` → `close()`.

**Q36. What does `accept()` return?** A **new socket** for that client and the client's address `(ip, port)`; it blocks until a client connects.

**Q37. Explain `bind()`, `listen()`.** `bind` attaches the socket to an (IP, port); `listen` puts it in listening state with a connection queue.

**Q38. `AF_INET` vs `SOCK_STREAM`?** `AF_INET` = IPv4 address family; `SOCK_STREAM` = TCP stream socket.

**Q39. Why `encode()/decode()`?** Sockets transmit bytes, not strings.

**Q40. What does `connect_ex()` do?** Tries to connect and returns an error code instead of raising an exception; **0 = success (port open)**.

**Q41. `gethostbyname` vs `gethostbyaddr`?** Name → IP vs IP → (hostname, aliases, IPs).

**Q42. `getservbyport(80,"tcp")`?** Returns `"http"`.

**Q43. How does a port scanner work?** Tries to connect to every port in a range; ports that accept the connection are **open**.

**Q44. Why must the server be started first?** The client's `connect()` fails with *Connection refused* if no one is listening.

---

## LAB 4 — Router / HTTP / DNS

**Q45. How does a router forward a packet?** Reads destination IP → looks up routing table → forwards to next hop/exit interface.

**Q46. Functions of a router.** Path determination, packet forwarding, traffic filtering (ACL), network segmentation.

**Q47. Routing protocols?** RIP, OSPF, EIGRP.

**Q48. Why use `no shutdown` on a router interface?** Router interfaces are administratively down by default.

**Q49. Difference between `show ip route` codes `C` and `S`.** C = directly connected network; S = static route.

**Q50. HTTP vs HTTPS.** (80 vs 443, plaintext vs SSL/TLS encrypted, certificate needed for HTTPS.)

**Q51. 401 vs 403.** 401 = authentication required/failed (providing credentials may work). 403 = request understood but refused; authenticating won't help.

**Q52. 404? 500? 503? 502?** Not Found · Internal Server Error (generic) · Service Unavailable (overloaded/maintenance) · Bad Gateway (invalid upstream response).

**Q53. DNS record types.** A (name→IPv4), CNAME (alias→canonical name), NS (authoritative name server), SOA (start of authority/zone info).

**Q54. What is DNS?** A hierarchical, distributed naming system translating domain names into IP addresses.

**Q55. Where is DNS in OSI?** Application layer (7); uses UDP port 53.

**Q56. Name five network errors and fixes.** Server unreachable (check IP/cable), DNS resolution error (fix record/DNS server), HTTP service unavailable (enable service), DHCP failure (enable DHCP/pool), incorrect IP configuration (fix IP/mask).

**Q57. What do you observe in Simulation for HTTP vs HTTPS?** HTTP: Layer 7 HTTP → TCP port 80, readable. HTTPS: TLS handshake first, port 443, encrypted.

---

## LAB 5 — Mail / FTP / Wireshark

**Q58. SMTP.** Simple Mail Transfer Protocol — sends email; TCP **25** (servers), **587** (client submission), 465 legacy.

**Q59. POP3 vs SMTP vs IMAP.** SMTP sends; POP3 (110) and IMAP (143) retrieve mail.

**Q60. Steps to configure a mail server in PT.** Services → EMAIL → SMTP & POP3 On → set domain → add users; then configure each PC's Email (name, address, incoming/outgoing server IP, user, password).

**Q61. FTP.** File Transfer Protocol, client-server, TCP, **control port 21**, **data port 20** (active), clear-text login; secure forms FTPS/SFTP.

**Q62. Active vs passive FTP.** Active: server connects back to the client's data port from port 20 (`PORT` command). Passive: client opens the data connection to a server port given in the `PASV` reply — used behind firewalls.

**Q63. FTP commands?** `ftp`, `put`, `get`, `dir`, `quit`.

**Q64. What is Wireshark & why use it?** Free, open-source packet analyzer for troubleshooting, analysing traffic, protocol development and security.

**Q65. How did Wireshark expose the login password?** HTTP sends form data unencrypted; the POST packet shows `uname` and `pass` in plain text under "HTML Form URL Encoded".

**Q66. How would HTTPS differ in Wireshark?** Payload is TLS-encrypted — only handshake/“Application Data”, no readable credentials.

---

## LAB 6 — Telnet / SSH

**Q67. Telnet.** Remote terminal protocol, port 23, plain text.

**Q68. SSH.** Secure Shell, port 22, encrypted, password or key-based authentication, application layer.

**Q69. Telnet vs SSH table.** Remote access: both. Authentication: user/pass vs user/pass or keys. Encryption: no vs yes. Complexity: simple vs more config. Security: weak vs strong.

**Q70. What is a VTY line?** A virtual line for remote Telnet/SSH access; each session uses one.

**Q71. Commands to enable Telnet on a switch.** `interface vlan 1` + IP + `no shutdown`; `line vty 0 15`, `password …`, `login`; optionally `enable secret …`.

**Q72. Commands to enable SSH.** `hostname`, `ip domain name`, `username … secret …`, `crypto key generate rsa`, `ip ssh version 2`, `line vty 0 15`, `login local`, `transport input ssh`.

**Q73. Why two passwords for Telnet configuration?** One authenticates remote access (user EXEC), the other protects privileged EXEC — layered security.

**Q74. How to block Telnet?** `transport input ssh` on the VTY lines.

**Q75. Why is the switch given an IP on VLAN 1?** A Layer-2 switch has no IP on physical ports; the SVI (VLAN 1) is the management address used to reach it remotely.

**Q76. Difference between `enable password` and `enable secret`.** `secret` is stored encrypted (hashed); `password` in clear text in the config; `secret` takes precedence.

**Q77. Why RSA keys for SSH?** To establish encrypted sessions and authenticate the server (public-key cryptography).

---

## CALCULATION PRACTICE (with answers)

1. Class and network ID of `172.20.5.9`? → **B**, `172.20.0.0`.
2. Broadcast of `192.168.7.33` (classful)? → `192.168.7.255`.
3. Last usable host of `10.4.4.4`? → `10.255.255.254`.
4. Hosts in a class C network? → **254**.
5. Ring of 8 PCs: cables / ports? → **8 / 16**.
6. Star of 8 PCs: cables / ports? → **8 / 16**.
7. Full mesh of 5 PCs: cables? → 5×4/2 = **10**.
8. Binary of `10.0.0.1`? → `00001010.00000000.00000000.00000001`.
9. `255.255.255.0` in CIDR? → **/24**.
10. `192.168.1.100/26` network & broadcast? → `192.168.1.64` / `192.168.1.127`.
