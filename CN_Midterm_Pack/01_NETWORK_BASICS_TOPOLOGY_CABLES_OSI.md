# 01 — NETWORK BASICS, TOPOLOGIES, CABLES, TERMINOLOGY, OSI (Lab 1 + Lab 2 theory)

---

## 1. WHAT IS A NETWORK?

- **Network** = group of interconnected people or things.
- **Computer network (data network)** = nodes (computers, servers, printers) connected by a **data link** so they can **share resources** and exchange data.
- Connection media: **cable (wired)** or **wireless**.

### Types by SIZE

| Type | Full name | Area | Example |
|---|---|---|---|
| **LAN** | Local Area Network | One room / building / campus lab | Your computer lab |
| **MAN** | Metropolitan Area Network | A city; connects several LANs through an ISP | City-wide ISP network, university campuses in one city |
| **WAN** | Wide Area Network | Countries / world | The Internet |

```
LAN  <  MAN  <  WAN      (small → large)
```

**Host** = any device (computer, server) that connects to and communicates in a network. Every host has a **unique identifier: an IP address**.

---

## 2. TOPOLOGY (how devices are arranged)

**Topology** = arrangement of links and nodes. Can be **physical** (real cables) or **logical** (how data flows).

```
BUS                       RING                      STAR
 PC1  PC2  PC3  PC4         PC1──PC2                  PC1   PC2
  |    |    |    |         /       \                    \  /
 ─┴────┴────┴────┴─       PC6      PC3                 [SWITCH]
   one backbone cable      \       /                    /  \
                            PC5──PC4                  PC3   PC4

MESH (full)               TREE
 every device connects     star networks connected
 to every other device     together in a hierarchy
```

| Topology | How it works | Pros | Cons |
|---|---|---|---|
| **Bus** | All devices share ONE backbone cable | Cheap, little cable | Backbone breaks → whole network dies; collisions; hard to troubleshoot |
| **Ring** | Each device connects to exactly 2 neighbours in a closed loop | Orderly traffic | One break can stop everything (unless redundancy/STP) |
| **Star** | All devices connect to ONE central hub/switch | Easy to add/remove; one bad cable only hurts that PC; easy to troubleshoot | Central device = single point of failure; needs a switch |
| **Mesh** | Every device linked to every other | Very reliable | Very expensive, many cables/ports |
| **Tree** | Hierarchy of stars | Scalable | Backbone failure splits it |

### Cable and port FORMULAS (Lab 1 Task 2 – memorize)

Let **N = number of PCs**.

| Topology | Cables | Ports | Reason |
|---|---|---|---|
| **Ring** (PCs directly connected) | **N** | **2N** | Each PC has 2 ports (one to each neighbour) |
| **Star** (N PCs + 1 central device) | **N** | **2N** (N on PCs + N on central device) | One cable per PC; each cable has 2 ends |
| **Full Mesh** | **N(N−1)/2** | **N(N−1)** | Every pair linked; each PC needs N−1 ports |
| **Bus** (PCs on one backbone) | 1 backbone + N drop cables | N (+ taps) | |

**Your Lab 1 Task 2 answers:**
- Ring, 6 PCs → **6 cables, 12 ports** (6 × 2).
- Star, 5 PCs + 1 central device → **5 cables, 10 ports** (5 on PCs + 5 on the central device).

**Packet Tracer version (Lab 2 Task 2: 6 PCs = 5 interns + Ahmed)** — Packet Tracer has no coax bus, so bus & ring are built with one switch per PC:

| Topology | Switches | Cables | Ports used | How |
|---|---|---|---|---|
| Bus | 6 | 6 (PC–switch) + 5 (switch–switch in a line) = **11** | 22 | Switches chained in a straight line |
| Ring | 6 | 6 + 6 (line closed into a loop) = **12** | 24 | Same chain, last switch joined to first |
| Star | 1 | **6** | 12 | All PCs to one switch |

Always show: `cables × 2 = ports` (each cable has two ends).

### What happens when something fails

| Topology | One cable/PC fails |
|---|---|
| Bus | A backbone break splits the network in two; PCs on the other side of the break lose each other |
| Ring | One link down: **STP** unblocks the redundant link, still works. Two links down: network splits |
| Star | Only that PC loses connectivity; everyone else is fine. If the **switch** dies, everyone dies |

### Recommendation answer (Lab 2 Task 2f)
**Star** — needs only **1 central switch + 6 straight-through cables**, cheapest in equipment overall, easy to troubleshoot, one broken cable only isolates one PC. (Real bus uses the least *cable*, but it is obsolete and one fault kills the whole network.)

---

## 3. RJ45 CONNECTOR & WIRING (Lab 1)

**RJ45** = 8-pin / 8-position plug used to connect computers to Ethernet LANs. Two wiring standards:

```
Pin   T568A            T568B
 1    White/Green      White/Orange
 2    Green            Orange
 3    White/Orange     White/Green
 4    Blue             Blue
 5    White/Blue       White/Blue
 6    Orange           Green
 7    White/Brown      White/Brown
 8    Brown            Brown
```

- **Straight-through cable:** **same standard at both ends** (A–A or B–B).
- **Crossover cable:** **T568A at one end, T568B at the other.**
- Pins used for data in 10/100 Mbps Ethernet: **1, 2 (transmit TX) and 3, 6 (receive RX)**.

```
STRAIGHT-THROUGH             CROSSOVER
PC pin1 TX+ ───── 1 RX+ HUB   PC pin1 TX+ ╲╱ 3 RX+ PC
PC pin2 TX- ───── 2 RX- HUB   PC pin2 TX- ╱╲ 6 RX- PC
PC pin3 RX+ ───── 3 TX+ HUB   PC pin3 RX+ ╲╱ 1 TX+ PC
PC pin6 RX- ───── 6 TX- HUB   PC pin6 RX- ╱╲ 2 TX- PC
(pins 1,2,3,6 swap in a crossover: 1↔3, 2↔6)
```

### Which cable? (EXAM FAVOURITE)

**Rule: DIFFERENT device types → straight-through. SAME device type → crossover.**

| Connection | Cable |
|---|---|
| PC ↔ Switch / Hub | **Straight-through** |
| PC ↔ Cable/DSL modem | Straight-through |
| Router (WAN port) ↔ modem | Straight-through |
| Router LAN port ↔ **uplink** port of switch/hub | Straight-through |
| 2 switches/hubs (one uplink port + one normal port) | Straight-through |
| **PC ↔ PC** | **Crossover** |
| **Router LAN port ↔ Switch/Hub *normal* port** | Manual (theory answer): **Crossover**. **In Packet Tracer use Straight-through** (router→switch with straight works and is what the lab topologies use) |
| **Switch ↔ Switch** (normal ports on both) | **Crossover** |
| **Hub ↔ Switch** | **Crossover** |
| **Router ↔ PC** | **Crossover** |
| **Router ↔ Server** | **Crossover** (dashed line in Packet Tracer) |

> **Auto MDI/MDI-X note (from the manual):** modern switches/NICs that support auto MDI/MDI-X detect the cable and **don't need a crossover** — it "crosses" automatically.
>
> **In Packet Tracer:** Straight-through = **solid black line**. Crossover = **dashed black line**. Router→switch with straight-through works. If a link light stays **red** after connecting, you chose the wrong cable — delete it and use the other type.

---

## 4. NETWORK TERMINOLOGIES (Lab 1 table – learn all 11)

| # | Term | Definition |
|---|---|---|
| 1 | **NIC** | Network Interface Card. Hardware interface from a host to the network |
| 2 | **MAC** | Medium Access Control address = **physical address**, 48-bit, written in hex, e.g. `00:C0:9F:9B:D5:46`. Burned into the NIC |
| 3 | **Hub** | Most basic device; connects many devices; **no intelligence**, no tables; sends every incoming signal out of **all ports** (Layer 1) |
| 4 | **Switch** | Connects devices using **packet switching**; learns MAC addresses; forwards only to the **destination port** (Layer 2) |
| 5 | **Router** | Decides where a packet goes to get **outside a network**; connects different networks (Layer 3) |
| 6 | **IP address** | Four decimal numbers, e.g. `192.168.0.1`, `131.170.40.33` — identifies host and router interfaces (logical address) |
| 7 | **Port address** | Every host has **65,535 ports**; each port connects to a specific application (HTTP 80 etc.) |
| 8 | **Gateway address** | Address of the router that connects your network to other networks / the Internet |
| 9 | **Domain name** | Human-friendly name mapped to an IP, e.g. `www.google.com` → `66.102.7.104` |
| 10 | **DNS server** | Domain Name System server; converts domain name ↔ IP address |
| 11 | **DHCP** | Dynamic Host Configuration Protocol; gives a host an IP automatically each time it starts (also gives gateway and DNS) |

### HUB vs SWITCH vs ROUTER

| | Hub | Switch | Router |
|---|---|---|---|
| OSI layer | 1 (Physical) | 2 (Data Link) | 3 (Network) |
| Address used | none | MAC | IP |
| Sends data to | **all** ports (broadcast) | **only** the destination port (after learning) | next-hop network by routing table |
| Collision domain | one big one | one per port | one per interface |
| Table | none | MAC address table | Routing table |
| Duplex | **Half** | Full | Full |

**What happens on a HUB:** a PC sends → hub copies the signal out of **every** port except the incoming one → all PCs receive; non-destination PCs drop it. Hubs can't run loop prevention, so loops cause collisions/broadcast storms.

**What happens on a SWITCH:** First frame (ARP / unknown destination) is **flooded** to all ports; switch **learns the source MAC** and port in its **MAC address table**; later frames go **only** to the right port (unicast). Switches run **STP (Spanning Tree Protocol)** to block redundant links and avoid loops.

---

## 5. OSI MODEL (7 layers) — MEMORIZE

Mnemonic (top→bottom): **A**ll **P**eople **S**eem **T**o **N**eed **D**ata **P**rocessing
Mnemonic (bottom→top): **P**lease **D**o **N**ot **T**hrow **S**ausage **P**izza **A**way

```
Layer  Name           PDU        Devices / Protocols                        Job
 7     Application    Data       HTTP, HTTPS, FTP, SMTP, POP3, DNS, DHCP,   User's network services
                                 Telnet, SSH
 6     Presentation   Data       SSL/TLS (encryption), JPEG, ASCII          Format, encrypt, compress
 5     Session        Data       Sessions, NetBIOS, RPC                     Open / manage / close sessions
 4     Transport      Segment    TCP, UDP  (PORT numbers)                   End-to-end delivery, reliability
 3     Network        Packet     IP, ICMP, ARP*, Router                     Logical addressing (IP), routing
 2     Data Link      Frame      Ethernet, MAC, Switch, NIC                 Physical addressing (MAC), frames
 1     Physical       Bits       Cables, Hub, RJ45, signals                 Transmit raw bits
```
(*ARP is often placed between Layer 2 and 3.)

```
Sender                                         Receiver
Application  ───────── peer-to-peer ──────────  Application   (7)
Presentation ───────── peer-to-peer ──────────  Presentation  (6)
Session      ───────── peer-to-peer ──────────  Session       (5)
Transport    ───────── peer-to-peer ──────────  Transport     (4)
Network      ── Router ── Router ──────────────  Network       (3)
Data link    ── Switch ── ... ─────────────────  Data link     (2)
Physical     ═════════ cable / air ════════════  Physical      (1)
```

**Encapsulation (going DOWN at sender):** Data → +TCP/UDP header = **Segment** → +IP header = **Packet** → +MAC header/trailer = **Frame** → **Bits**.
**De-encapsulation (going UP at receiver):** reverse.

**Goal of OSI:** *interoperability* through standards among diverse systems.

### TCP/IP model (4 layers) ↔ OSI

| TCP/IP | OSI |
|---|---|
| Application | 7, 6, 5 |
| Transport | 4 |
| Internet | 3 |
| Network Access | 2, 1 |

### Where things live in OSI (asked in labs)
- **HTTP** → Layer 7. **HTTPS** = HTTP + SSL/TLS (TLS is presentation/transport-ish; the manual's table says HTTPS "operates at Transport Layer" while HTTP is "Application Layer").
- **DNS** → **Layer 7 (Application)**; uses **UDP port 53** at Layer 4.
- **SSH, Telnet, FTP, SMTP, POP3, DHCP** → Layer 7.
- **TCP/UDP** → Layer 4. **IP / router** → Layer 3. **Switch / MAC** → Layer 2. **Hub / cable** → Layer 1.

---

## 6. TCP vs UDP (needed for Lab 3)

| | **TCP** | **UDP** |
|---|---|---|
| Full name | Transmission Control Protocol | User Datagram Protocol |
| Connection | **Connection-oriented** (3-way handshake) | **Connectionless** |
| Reliable | Yes (ACKs, retransmission, ordering) | No |
| Speed | Slower | Faster |
| Socket type | `SOCK_STREAM` | `SOCK_DGRAM` |
| Python send/recv | `send()` / `recv()` | `sendto()` / `recvfrom()` |
| Used by | HTTP, HTTPS, FTP, SMTP, POP3, SSH, Telnet | DNS, DHCP, streaming, VoIP |

```
TCP 3-WAY HANDSHAKE
Client                  Server
  | ──── SYN ──────────▶ |
  | ◀─── SYN + ACK ───── |
  | ──── ACK ──────────▶ |   → connection established
```

---

## 7. PORT NUMBER TABLE (memorize — appears in 4 labs)

| Service | Port | Protocol | Transport |
|---|---|---|---|
| **HTTP** | **80** | web | TCP |
| **HTTPS** | **443** | secure web | TCP |
| **DNS** | **53** | name resolution | UDP (TCP for large) |
| **DHCP** | 67 (server) / 68 (client) | auto IP | UDP |
| **SMTP** | **25** (server-to-server), **587** (client submission), 465 (old/deprecated but allowed) | send mail | TCP |
| **POP3** | **110** | receive mail | TCP |
| **IMAP** | 143 | receive mail | TCP |
| **FTP** | **21** (control), **20** (data, active mode) | file transfer | TCP |
| **Telnet** | **23** | remote login (plain text) | TCP |
| **SSH** | **22** | remote login (encrypted) | TCP |

- Valid port range: **0 – 65535** (65,536 values; manual says "65,535 ports").
- Well-known ports: **0–1023**.
