# 06 — DHCP AND DNS (Lab 2 §2, Lab 2 Task 4, Lab 4 DNS, Lab 4 Tasks 2 & 4)

---

# PART A — DHCP

## 1. THEORY

**DHCP = Dynamic Host Configuration Protocol.** Network-management protocol that **automatically gives IP addresses** (+ subnet mask, default gateway, DNS server) to devices from a **pool**. Saves IPs and effort: no manual config.

Port: server **UDP 67**, client **UDP 68**. Application layer (Layer 7).

### DORA — the 4 messages (memorize in this order)
```
Client                                       DHCP Server
  | ── 1. DHCP DISCOVER (broadcast) ───────────▶ |   "Is there a DHCP server? I need an IP!"
  | ◀── 2. DHCP OFFER  ───────────────────────── |   "Here, you can have 192.168.1.100"
  | ── 3. DHCP REQUEST (broadcast) ────────────▶ |   "I accept 192.168.1.100"
  | ◀── 4. DHCP ACKNOWLEDGE ─────────────────── |   "Confirmed. Lease = X days"
```
**D**iscover → **O**ffer → **R**equest → **A**cknowledge.

**Static vs DHCP:**
| Static | DHCP |
|---|---|
| Typed by hand | Automatic |
| Predictable — use for **servers, routers, instructor/admin PCs** | Use for **student/user PCs** |
| Needs manual care to avoid duplicates | Server prevents duplicates |

**Important rule:** the **static addresses must NOT fall inside the DHCP pool range** (or must be *excluded*) so DHCP never gives the same IP to someone else.

If a PC set to DHCP gets no answer it shows **`169.254.x.x` (APIPA)** → DHCP failure.

---

## 2. DHCP USING A **SERVER** (Lab 2 §2 and Lab 2 Task 4, Lab 4 Task 4)

### Build
1. Place: **1 Server** (End Devices → Server-PT), 3+ PCs, 1 switch (2960).
2. Connect **PCs → switch** and **Server → switch** with **straight-through (solid)** cables. Wait for green.

### Give the DHCP SERVER a STATIC IP (it can't get one from itself)
1. Click **Server** → **Desktop** tab → **IP Configuration** → **Static**.
2. IPv4 `192.168.1.1`, mask `255.255.255.0`. (Gateway/DNS optional.) Close window.
   *(Manual route: Config tab → Interface → FastEthernet0 → IP Address.)*

### Turn on the DHCP service
1. Click **Server** → **Services** tab → left list click **DHCP**.
2. Make sure **Service = On**.
3. In the pool fields (use the existing `serverPool` or make a new one):

| Field | Example (Lab 2) | Example (Lab 4 Task 4) |
|---|---|---|
| Pool Name | `serverPool` / `LAB_POOL` | `Student_Pool` |
| Default Gateway | `0.0.0.0` (no router) or router IP | `10.0.0.1` |
| DNS Server | `0.0.0.0` | `10.0.0.2` |
| **Start IP Address** | `192.168.1.100` | `10.0.0.4` |
| **Subnet Mask** | `255.255.255.0` | `255.255.255.0` |
| **Maximum Number of Users** | `100` | `10` |
| TFTP Server / WLC | leave `0.0.0.0` | leave |

4. Click **Save** (to modify the existing `serverPool`) or **Add** (to create a new pool). **The pool must show in the table below.** *If you don't click Save/Add, the change is lost* (common mistake).

### Make the PCs use DHCP
1. Click each PC → **Desktop** → **IP Configuration** → select **DHCP** (instead of Static).
2. After 1–2 seconds it shows **"DHCP request successful."** and fills **IP, mask, gateway, DNS** (greyed out).
3. If it says *"DHCP request failed"* → check the server's DHCP is **On**, the pool saved, the server's IP static, cables green.

### Verify
- On each PC: Command Prompt → `ipconfig` (or `ipconfig /all`) → note IP/mask/gateway/DNS.
- Hover on the PC to see tooltip.
- **Record each address** in a table, e.g.:

| PC | Assigned by DHCP |
|---|---|
| Lab 1 Student PC 1 | 192.168.1.100 / 255.255.255.0 |
| Lab 1 Student PC 2 | 192.168.1.101 / 255.255.255.0 |
| Lab 2 Student PC 1 | 192.168.1.102 / 255.255.255.0 |
| Lab 2 Student PC 2 | 192.168.1.103 / 255.255.255.0 |
| … | … |

### Lab 2 Task 4 — complete design
- **4 labs**, each ≥ 4 PCs: **Instructor** + **Lab Assistant** = **static**; **students (2+)** = **DHCP**.
- One **DHCP server** `192.168.1.1/24` on the central switch; each lab has a switch; all switches linked.
- **Static addresses (outside the pool):** Instructor/Assistants e.g. `192.168.1.10 – 192.168.1.17`, mask `255.255.255.0`.
- **DHCP pool:** start `192.168.1.100`, max users `100` → students get `.100, .101, .102, …`
- **Verify 8 pings** (examples from the student answer): Instructor→DHCP server `192.168.1.1`; Instructor→Student `192.168.1.100`; Student→Student in another lab `192.168.1.102`; Instructor Lab2→Instructor Lab3 `192.168.1.14`; Student→server; Student Lab 4 → Instructor Lab 1 `192.168.1.10`; Student→Assistant `192.168.1.17`; Student→Student `192.168.1.102`. All **Successful** (same subnet).
- **Access `8.8.8.8` and `google.com`: BOTH FAIL**
  - `ping 8.8.8.8` → `Request timed out` / `Destination host unreachable`
  - `ping google.com` → `Ping request could not find host` (cannot resolve)
  - **Reason:** the LAN has **no router / default gateway** to leave the network (no path to the Internet) and **no DNS server** to resolve names.
- **Record ≥10 communication attempts** in a table: Source IP | Destination IP | Status (e.g. `192.168.1.10 → 192.168.1.9 Success`, `192.168.1.10 → 8.8.8.8 Failed (timeout)`, `192.168.1.5 → google.com Unknown host`).

---

## 3. DHCP ON A **ROUTER** (Lab 4 Task 2 — two labs, 7 PCs each, CLI)

**Why:** the router sits between both LANs, so it can serve both with **one pool per LAN** (router also acts as gateway).

Topology (from the student's Task 4 submission): Router0 (1841) ── Switch0 (Lab 1: PC0, PC1, S1–S5) and Switch1 (Lab 2: PC2, PC3, SU1–SU5). **Lab 1 = 192.168.1.0/24 (Fa0/0 = 192.168.1.1), Lab 2 = 192.168.2.0/24 (Fa0/1 = 192.168.2.1).**

### Step 1 — interface IPs (see file 05)
```
Router# configure terminal
Router(config)# interface FastEthernet0/0
Router(config-if)# ip address 192.168.1.1 255.255.255.0
Router(config-if)# no shutdown
Router(config-if)# exit
Router(config)# interface FastEthernet0/1
Router(config-if)# ip address 192.168.2.1 255.255.255.0
Router(config-if)# no shutdown
Router(config-if)# exit
```

### Step 2 — DHCP pools (copy-paste, exactly from the manual/solution)
```
Router(config)# ip dhcp excluded-address 192.168.1.1 192.168.1.1
Router(config)# ip dhcp excluded-address 192.168.2.1 192.168.2.1

Router(config)# ip dhcp pool LAB1_POOL
Router(dhcp-config)# network 192.168.1.0 255.255.255.0
Router(dhcp-config)# default-router 192.168.1.1
Router(dhcp-config)# dns-server 8.8.8.8
Router(dhcp-config)# exit

Router(config)# ip dhcp pool LAB2_POOL
Router(dhcp-config)# network 192.168.2.0 255.255.255.0
Router(dhcp-config)# default-router 192.168.2.1
Router(dhcp-config)# dns-server 8.8.8.8
Router(dhcp-config)# end
Router# copy running-config startup-config
```
| Command | Meaning |
|---|---|
| `ip dhcp excluded-address A B` | Don't hand out addresses A–B (reserve router/static IPs). **Do this BEFORE creating the pool.** |
| `ip dhcp pool NAME` | Create the pool; enters `(dhcp-config)#` |
| `network N MASK` | The range of addresses to give out |
| `default-router IP` | Gateway given to clients (= router's LAN interface) |
| `dns-server IP` | DNS given to clients |

### Step 3 — PCs
Each PC → Desktop → IP Configuration → **DHCP**. Result seen: Lab 1 PCs `192.168.1.x`, gateway `192.168.1.1`, DNS `8.8.8.8`; Lab 2 PCs `192.168.2.x`, gateway `192.168.2.1`.

### Verify
```
Router# show ip dhcp binding         ← lists IP ↔ MAC leases
Router# show ip dhcp pool            ← pool usage
Router# show running-config
```
From a PC: `ipconfig`, then `ping` **inside the lab**, **to the other lab**, **to the router**.

Student results to describe: ping within Lab 1 (PC0 → S2) ✔; within Lab 2 ✔; **across the network** Lab 2 PC → Lab 1 PC ✔ with `TTL=127` and 1 lost packet first (ARP).

---

# PART B — DNS

## 4. THEORY

**DNS = Domain Name System.** Hierarchical, distributed naming system that **translates domain names (human-readable) into IP addresses**. Application layer protocol, **UDP port 53** (TCP 53 for large replies/zone transfers).

**Hierarchy:** `Root (.)` → `TLD (.com, .pk, .edu)` → `Domain (google.com)` → `Host (www.google.com)`.

### Record types (Lab 4 — all 4 must be known)
| Record | Name | Function | Example |
|---|---|---|---|
| **A** | Address record | Maps a **domain name (FQDN) → IPv4 address** | `google.com → 74.125.224.147` |
| **CNAME** | Canonical name = **alias** | Maps an **alias → another (canonical) name** | `www → google.com` |
| **NS** | Name Server | Identifies which DNS server is **authoritative** for a zone | `example.com NS ns1.example.com` |
| **SOA** | Start of Authority | Info about the zone's primary server/admin, serial, refresh times | |
(AAAA = IPv6 address, MX = mail server — extra.)

**Resolution steps:** PC → local DNS server → (cache / recursion to root → TLD → authoritative) → IP answer returned → PC connects to that IP.

**DNS in OSI:** **Layer 7 (Application)**. Uses UDP/53 at Layer 4. (Asked in Lab 4 Task 4.)

---

## 5. DNS IN PACKET TRACER — MANUAL EXAMPLE (35.0.0.0)

**Topology:** 1 switch (center) + **Server0 (DNS)** + **PC0, PC1, PC2**; straight-through cables.

**IPs (Desktop → IP Configuration, Static):**
| Device | IP | Mask | DNS Server |
|---|---|---|---|
| Server0 | 35.0.0.1 | 255.0.0.0 | 35.0.0.1 |
| PC0 | 35.0.0.2 | 255.0.0.0 | 35.0.0.1 |
| PC1 | 35.0.0.3 | 255.0.0.0 | 35.0.0.1 |
| PC2 | 35.0.0.4 | 255.0.0.0 | 35.0.0.1 |

**Configure DNS records:**
1. Click **Server0** → **Services** → **DNS**. Set **DNS Service = On**.
2. **A record:** Name = `fast-ai`, Type = **A Record**, Address = `35.0.0.1` → **Add**.
3. **CNAME record:** Name = `fast`, Type = **CNAME**, **Host Name** = `fast-ai` → **Add**.
   (For CNAME the 2nd box is the **target name**, not an IP.)
4. Table must show:  `fast  CNAME  fast-ai`   and   `fast-ai  A Record  35.0.0.1`.

**Test:** PC → Desktop → **Web Browser** → URL `fast-ai` (or `fast`) → **Go** → the web page appears (Server must have HTTP on). Or Command Prompt: `ping fast-ai` → `Pinging 35.0.0.1`.

**Simulation (see how DNS works):**
1. Simulation mode → Edit Filters → tick **DNS** (and HTTP, TCP, UDP).
2. In the browser type the name → **Go** → Capture/Forward.
3. First you see a **DNS query** from PC → DNS server (UDP, **dest port 53**), then the **DNS reply** carrying the IP, **then** the **HTTP request** goes to that IP.
4. Click the DNS packet → **OSI Model** tab: shows **Layer 7 DNS**, Layer 4 UDP, Layer 3 IP, Layer 2 Ethernet.

---

## 6. LAB 4 TASK 4 — DNS + DHCP + HTTP NETWORK (from the student solution)

**Topology:** three switches in a line (Switch0 — Switch1 — Switch2, crossover/dashed between them)
- Switch0: **HTTP server**, **DNS server**, PC3
- Switch1: **DHCP server**
- Switch2: PC1, PC2

| Device | IP | Notes |
|---|---|---|
| DHCP server | **10.0.0.1 /24** (static) | Gateway/DNS left 0.0.0.0 on the server itself |
| DNS server | **10.0.0.2 /24** (static) | |
| HTTP server | **10.0.0.3 /24** (static) | HTTP + HTTPS On |
| PC1, PC2, PC3 | **DHCP** | e.g. got `10.0.0.4`, `10.0.0.5` |

**DHCP service (on DHCP server → Services → DHCP):**
```
Pool Name:        Student_Pool
Default Gateway:  10.0.0.1
DNS Server:       10.0.0.2
Start IP:         10.0.0.4
Subnet Mask:      255.255.255.0
Max Users:        10
→ click Add (then the pool appears in the table)
```
**DNS service (on DNS server → Services → DNS → On):**
| No | Name | Type | Detail |
|---|---|---|---|
| 0 | `ctrib` | **A Record** | `10.0.0.3` |
| 1 | `computer-networks` | **CNAME** | `ctrib` |
| 2 | `computer-networks-lab` | **CNAME** | `ctrib` |

(Add the A record first, then the CNAMEs pointing to it.)

**Test (PC → Desktop):**
1. IP Configuration → DHCP → shows `DHCP request successful` with Gateway `10.0.0.1`, DNS `10.0.0.2`.
2. Command Prompt:
```
C:\> ping 10.0.0.3
C:\> ping 10.0.0.2
C:\> ping 10.0.0.1
C:\> ping ctrib
C:\> ping computer-networks
C:\> ping computer-networks-lab        → all reply from 10.0.0.3
```
3. **Web Browser:** `http://ctrib`, `http://computer-networks` → shows "Welcome to Cisco Packet Tracer. Opening doors to new opportunities. Mind Wide Open." with links *A small page / Copyrights / Image page / Image*.
4. Simulation (filters: DNS, HTTP, TCP, UDP, ARP): note the **IP addresses** in each PDU, and **where DNS is in OSI → Layer 7 (Application)**.

**Answer — "Where is DNS in the OSI model?"**
*DNS is an Application Layer (Layer 7) protocol. The PC uses DNS to resolve the configured hostname to the HTTP server's IP address `10.0.0.3` before sending the HTTP request. At the transport layer it uses UDP port 53.*
