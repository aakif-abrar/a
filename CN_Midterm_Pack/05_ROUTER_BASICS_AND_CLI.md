# 05 — ROUTERS + THE CISCO CLI (Lab 4 router part, Lab 4 Task 1)

---

## 1. THEORY (exam answers)

**Router** = device that connects **two or more different networks** and forwards packets between them. "Traffic policeman" of the network.

**How a router works (5 steps, Lab 4):**
1. Operates at **Layer 3 (Network layer)**.
2. A packet arrives → router reads the **destination IP address**.
3. Looks it up in its **routing table** for the best path.
4. Forwards it to the **next hop** router or straight to the destination network.
5. Repeats until the packet reaches its destination.

A router has its own **CPU, RAM, operating system (Cisco IOS)** and **interfaces (ports)**.

**Key functions:**
- **Path determination** – best path using routing protocols (**RIP, OSPF, EIGRP**).
- **Packet forwarding** – from one interface to another.
- **Traffic filtering** – allow/block with rules (**ACL**).
- **Network segmentation** – divide a big network into smaller sub-networks.

**Router vs switch:** switch = Layer 2, MAC addresses, same network. Router = Layer 3, IP addresses, **between** networks. **A PC needs a router (default gateway) to talk to a PC in a different network.**

**Default gateway** = the router interface IP that a PC uses for all non-local destinations. Must be in the **same subnet as the PC**.

**Routing table components:** destination network, mask, next hop / exit interface, metric, route source code (`C` = connected, `S` = static, `R` = RIP, `O` = OSPF).

---

## 2. CISCO CLI — THE MODES (LEARN THIS TABLE)

You get to the CLI by clicking the router → **CLI** tab (bottom of the window). Press **Enter** once if blank. If asked "Continue with configuration dialog? [yes/no]" type **`no`** and Enter.

| Prompt | Mode | How to enter | How to leave |
|---|---|---|---|
| `Router>` | **User EXEC** (limited, just viewing) | default | `exit` |
| `Router#` | **Privileged EXEC** (all show commands) | type `enable` (short: `en`) | `disable` |
| `Router(config)#` | **Global configuration** | in privileged mode type `configure terminal` (short: `conf t`) | `exit` (one level up) or `end` / **Ctrl+Z** (straight to `#`) |
| `Router(config-if)#` | **Interface configuration** | `interface FastEthernet0/0` (short: `int fa0/0`) | `exit` |
| `Router(config-line)#` | **Line configuration** (console/vty) | `line vty 0 15` | `exit` |
| `Router(dhcp-config)#` | **DHCP pool config** | `ip dhcp pool NAME` | `exit` |

### Survival keys
| Key | Does |
|---|---|
| **Tab** | Auto-completes a command |
| **?** | Shows available commands (type `?` alone, or `int ?`) |
| **↑ / ↓** | Previous / next command |
| **Ctrl+Z** or `end` | Leave config mode to `#` |
| `no <command>` | **Removes/undoes** a command (e.g. `no shutdown` brings an interface UP) |
| `do show …` | Run a `show` command while still in config mode |
| Commands can be **abbreviated** while unambiguous (`conf t`, `int fa0/0`, `sh ip int br`) |

### Saving and resetting
```
Router# copy running-config startup-config     (or:  write memory   /   wr)
```
- **running-config** = RAM (lost on reboot). **startup-config** = NVRAM (kept).
- **Reset in Packet Tracer:** bottom-left **Power Cycle Devices** (reloads everything; unsaved config is lost), or on the CLI: `erase startup-config` then `reload`.
- Hostname: `hostname R1` (changes the prompt).

---

## 3. CONFIGURING A ROUTER INTERFACE (THE KEY COMMAND BLOCK)

**Router interfaces are SHUT DOWN by default. `no shutdown` is mandatory.**

```
Router> enable
Router# configure terminal
Router(config)# interface FastEthernet0/0
Router(config-if)# ip address 192.168.1.1 255.255.255.0
Router(config-if)# no shutdown
Router(config-if)# exit
Router(config)# interface FastEthernet0/1
Router(config-if)# ip address 192.168.2.1 255.255.255.0
Router(config-if)# no shutdown
Router(config-if)# end
Router# copy running-config startup-config
```
Expected output after `no shutdown` (only appears when the cable is connected & other end up):
```
%LINK-5-CHANGED: Interface FastEthernet0/0, changed state to up
%LINEPROTO-5-UPDOWN: Line protocol on Interface FastEthernet0/0, changed state to up
```
If it says only `changed state to up` for LINK but not LINEPROTO — the other end isn't ready (wait for the switch STP to finish).

Add a description (optional): `description Link-to-Lab1`.

### GUI alternative (if the question says "using GUI")
Click router → **Config** tab → left panel **INTERFACE → FastEthernet0/0** → tick **Port Status: On** → type **IP Address** + **Subnet Mask** → next interface.

### VERIFY (always do this!)
```
Router# show ip interface brief
Interface              IP-Address      OK? Method Status                Protocol
FastEthernet0/0        192.168.1.1     YES manual up                    up
FastEthernet0/1        192.168.2.1     YES manual up                    up
```
**Both `Status` and `Protocol` must say `up`.** `administratively down` = you forgot `no shutdown`. `down/down` = cable/other-end problem.

```
Router# show ip route
Codes: C - connected, S - static, R - RIP, O - OSPF ...
C    192.168.1.0/24 is directly connected, FastEthernet0/0
C    192.168.2.0/24 is directly connected, FastEthernet0/1
```
- You should see one **`C`** line per configured interface. **That is the routing table the manual asks about.** A router automatically knows directly connected networks; it needs **static routes or RIP/OSPF** for networks farther away.

Other checks: `show running-config` (full config), `show interfaces fa0/0`, `show arp`.

---

## 4. LAB 4 MANUAL — ROUTER IMPLEMENTATION (Router2 topology)

```
        FastEthernet0/0 ┌──────────┐ FastEthernet0/1
     ┌──────────────────│ Router2  │──────────────────┐
     │   (10.10.10.1)   │  (1841)  │  (172.16.10.1)   │
  ┌──┴────┐             └──────────┘             ┌─────┴──┐
  │Switch0│                                      │Switch1 │
  └─┬───┬─┘                                      └─┬────┬─┘
 PC0     PC1                                      PC2   PC3
10.10.10.5 10.10.10.6                       172.16.10.20 172.16.10.21
```
**PC settings (Desktop → IP Configuration → Static):**

| PC | IP | Mask | Gateway |
|---|---|---|---|
| PC0 | 10.10.10.5 | 255.0.0.0 | 10.10.10.1 |
| PC1 | 10.10.10.6 | 255.0.0.0 | 10.10.10.1 |
| PC2 | 172.16.10.20 | 255.255.0.0 | 172.16.10.1 |
| PC3 | 172.16.10.21 | 255.255.0.0 | 172.16.10.1 |

**Router CLI (exactly as in the manual, plus the 2nd interface):**
```
Router> en
Router# config t
Router(config)# interface FastEthernet0/0
Router(config-if)# ip address 10.10.10.1 255.0.0.0
Router(config-if)# no shut
Router(config-if)# exit
Router(config)# interface FastEthernet0/1
Router(config-if)# ip address 172.16.10.1 255.255.0.0
Router(config-if)# no shut
Router(config-if)# end
```
*(Class A mask for `10.x`, Class B mask for `172.16.x`.)*

**Verify:** From PC0: `ping 10.10.10.1` (gateway), `ping 172.16.10.20` (other LAN). Reply TTL = **127** (one router crossed).

---

## 5. LAB 4 TASK 1 — TWO LABS CONNECTED BY A ROUTER

**Task:** Lab 1 = `192.168.1.0/24`, Lab 2 = `192.168.2.0/24`, joined by Router0 (1841).

```
 Lab1 PCs:  PC0 192.168.1.2   PC1 192.168.1.3   gateway 192.168.1.1
 Lab2 PCs:  PC2 192.168.2.2   PC3 192.168.2.3   gateway 192.168.2.1

 Router0  Fa0/0 = 192.168.1.1 ── Switch0 ── PC0, PC1
          Fa0/1 = 192.168.2.1 ── Switch1 ── PC2, PC3
```
### Step-by-step
1. **Place:** 1 Router **1841**, 2 switches **2960-24TT**, 4 PCs (PC0, PC1, PC2, PC3).
   *If the router has no FastEthernet ports: click router → Physical tab → power off (click power button) → drag **HWIC/NM-1FE-TX** module into a slot → power on. The 1841 has 2 built-in FastEthernet ports, so usually you don't need this.*
2. **Cables (straight-through, solid):** PC0 & PC1 → Switch0; PC2 & PC3 → Switch1; **Router Fa0/0 → Switch0**; **Router Fa0/1 → Switch1**.
3. **Router CLI:**
```
Router> enable
Router# configure terminal
Router(config)# interface FastEthernet0/0
Router(config-if)# ip address 192.168.1.1 255.255.255.0
Router(config-if)# no shutdown
Router(config-if)# exit
Router(config)# interface FastEthernet0/1
Router(config-if)# ip address 192.168.2.1 255.255.255.0
Router(config-if)# no shutdown
Router(config-if)# end
Router# show ip interface brief
Router# show ip route
```
4. **PCs:** Desktop → IP Configuration → Static → IP, Mask `255.255.255.0`, **Default Gateway = the router's IP in that LAN**.
5. **Test:** PC0 → Command Prompt:
```
C:\> ping 192.168.1.3      (same LAN)
C:\> ping 192.168.2.2      (other LAN → via router)
```
Also Add Simple PDU PC0 → PC3 (Realtime) = **Successful**.

**Expected / real output from the student submission:** first ping across the router shows `Request timed out.` then replies with **`TTL=127`** (one router hop; Packet Tracer ARP delay). Same-LAN reply shows **`TTL=128`**.

### Static route (only if the question has routers in a chain — bonus)
```
Router(config)# ip route <dest-network> <mask> <next-hop-ip>
Router(config)# ip route 192.168.3.0 255.255.255.0 192.168.2.2
```
**Default route:** `ip route 0.0.0.0 0.0.0.0 <next-hop>`.
**RIP bonus:** `router rip` → `version 2` → `network 192.168.1.0` → `network 192.168.2.0`.
(The Lab 4 manual only *names* RIP/OSPF/EIGRP, so expect theory questions only.)

---

## 6. TASK 4 Q2 — TWO LABS + DHCP ON THE ROUTER
Covered in `06_DHCP_AND_DNS.md` §3 (router as DHCP server for both labs).
