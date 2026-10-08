# 03 — WINDOWS & LINUX NETWORK COMMANDS (Lab 1 Task 1, 10, 11)

---

## 1. HOW TO OPEN THE COMMAND LINE

| OS | How |
|---|---|
| **Windows** | Press **Win + R** → type `cmd` → **Enter**. (Or Start menu → type "Command Prompt" → open.) A black window with `C:\Users\you>` appears. |
| **Linux** | Press **Ctrl + Alt + T** (opens Terminal). Many commands need root: put `sudo` in front, e.g. `sudo ifconfig`. |
| **macOS** | Cmd + Space → "Terminal". Uses the Linux-style commands. |
| **Packet Tracer PC** | Click the PC → **Desktop** tab → **Command Prompt**. Prompt is `C:\>` (same as Windows). |

Help for any command: `command /?` (Windows) or `man command` (Linux) or `command -h`.
Type a command and press **Enter**. Take the screenshot (Win + Shift + S on Windows) when the output is on screen.

---

## 2. THE COMMAND TABLE (Lab 1 Task 1 — all 8 + Linux equivalents)

| # | Windows | Linux | What it does (ONE-LINE answer) |
|---|---|---|---|
| 1 | `ipconfig` | `ifconfig` (or `ip a`) | Displays the basic IP configuration: **IPv4 address, subnet mask, default gateway** |
| 2 | `ipconfig /all` | `ifconfig -a` | Displays detailed config: **MAC (physical) address, DHCP status, DNS servers**, IPv4/IPv6, gateway, lease times |
| 3 | `ping <ip or name>` | `ping <ip or name>` | Tests connectivity to another host by sending ICMP echo packets and measuring **round-trip time** |
| 4 | `hostname` | `hostname` | Displays the **name assigned to the computer** on the network |
| 5 | `tracert <dest>` | `traceroute <dest>` | Traces the **path (hops/routers)** packets take from your PC to a destination |
| 6 | `nslookup <name>` | `nslookup <name>` | Queries **DNS** to get the IP address of a domain name (and vice-versa) |
| 7 | `netstat` | `netstat` | Displays **active connections, listening ports** and network statistics |
| 8 | `route print` | `route -n` (or `netstat -r`) | Displays the computer's **IP routing table** |

Bonus: `arp -a` (shows IP↔MAC table), `ipconfig /release`, `ipconfig /renew` (DHCP), `ipconfig /flushdns`.

---

## 3. EACH COMMAND IN DETAIL

### 3.1 `ipconfig`
```
C:\> ipconfig

Ethernet adapter Ethernet:
   IPv4 Address. . . . . . . . . . . : 192.168.1.10
   Subnet Mask . . . . . . . . . . . : 255.255.255.0
   Default Gateway . . . . . . . . . : 192.168.1.1
```
- **IP address** = your computer. **Default gateway** = your router (Task 10a answer is this line).

### 3.2 `ipconfig /all`
Extra lines you must know:
```
   Host Name . . . . . . . . . . . . : DESKTOP-ABC123
   Physical Address. . . . . . . . . : 00-1A-2B-3C-4D-5E     ← MAC address
   DHCP Enabled. . . . . . . . . . . : Yes                  ← got IP automatically
   DHCP Server . . . . . . . . . . . : 192.168.1.1
   DNS Servers . . . . . . . . . . . : 8.8.8.8
   Lease Obtained / Lease Expires
```

### 3.3 `ping`
```
C:\> ping www.google.com

Pinging www.google.com [142.250.x.x] with 32 bytes of data:
Reply from 142.250.x.x: bytes=32 time=24ms TTL=117
Reply from 142.250.x.x: bytes=32 time=23ms TTL=117
Reply from 142.250.x.x: bytes=32 time=25ms TTL=117
Reply from 142.250.x.x: bytes=32 time=24ms TTL=117

Ping statistics for 142.250.x.x:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 23ms, Maximum = 25ms, Average = 24ms
```
- **Success** = `Reply from …` and **0% loss**. **Report the round-trip time = `time=` / Average.**
- Uses **ICMP** (Echo Request → Echo Reply). Layer 3.
- Options: Windows `ping -t` (continuous, Ctrl+C to stop), `ping -n 10 host`; Linux `ping -c 4 host` (Linux pings forever by default).
- **TTL** values hint at OS: Windows 128, Linux 64, Cisco 255. Each router decrements TTL by 1 (e.g. TTL=127 means it crossed one router from a Windows PC — you saw this in Lab 4!).

Ping failure messages:
| Message | Meaning |
|---|---|
| `Request timed out.` | Packet sent, no reply (host down, firewall, no route back, ARP first packet in PT) |
| `Destination host unreachable.` | Router/your PC has **no route** to that network (missing gateway / wrong subnet) |
| `Ping request could not find host xyz` | **DNS** can't resolve the name |
| `General failure` | NIC disabled / no IP |

**The 4-step ping test (do in this order):**
`ping 127.0.0.1` (own TCP/IP stack) → `ping own-IP` → `ping gateway` → `ping remote IP` → `ping name` (tests DNS).

### 3.4 `hostname`
```
C:\> hostname
DESKTOP-ABC123
```

### 3.5 `tracert` (Windows) / `traceroute` (Linux)
```
C:\> tracert www.wikipedia.org

Tracing route to dyna.wikimedia.org [103.102.166.224]
over a maximum of 30 hops:
  1     2 ms     1 ms     1 ms  192.168.1.1          ← your gateway
  2     8 ms     7 ms     9 ms  10.20.0.1
  3    12 ms    11 ms    12 ms  203.x.x.x
  ...
 10    35 ms    34 ms    36 ms  103.102.166.224
Trace complete.
```
- **Number of hops (rows) = number of routers (the last row is the destination itself).** So routers = hops − 1. Write each IP in a table (Task 10d).
- `* * *  Request timed out` on a hop = that router doesn't answer ICMP; trace continues.
- Works by sending packets with TTL = 1, 2, 3 … and reading the "TTL expired" replies.
- Faster: `tracert -d host` (no name lookup).

### 3.6 `nslookup`
```
C:\> nslookup www.google.com
Server:  dns.google
Address:  8.8.8.8

Non-authoritative answer:
Name:    www.google.com
Addresses:  142.250.x.x
```
- Top two lines = **your DNS server**. Below = the answer (name ↔ IP).
- Reverse lookup: `nslookup 8.8.8.8`.
- In Packet Tracer PC cmd: `nslookup ctrib` works if a DNS server is configured.

### 3.7 `netstat`
```
C:\> netstat
Proto  Local Address        Foreign Address       State
TCP    192.168.1.10:50123   142.250.x.x:443       ESTABLISHED
```
- Options: `netstat -a` (all incl. listening), `netstat -n` (numbers, no names), `netstat -an` (most used), `netstat -b` (program name, needs admin), `netstat -r` (routing table = `route print`), `netstat -e` (statistics).
- States: **LISTENING** (waiting), **ESTABLISHED** (connected), **TIME_WAIT**, **CLOSE_WAIT**.

### 3.8 `route print`
```
IPv4 Route Table
Network Destination    Netmask          Gateway       Interface     Metric
0.0.0.0                0.0.0.0          192.168.1.1   192.168.1.10  25   ← default route
127.0.0.0              255.0.0.0        On-link       127.0.0.1     331  ← loopback
192.168.1.0            255.255.255.0    On-link       192.168.1.10  281  ← my LAN
```
- `0.0.0.0 / 0.0.0.0` = **default route** (anything unknown → gateway).

### 3.9 Linux `ifconfig`
```
$ ifconfig
eth0: flags=4163<UP,BROADCAST,RUNNING,MULTICAST>  mtu 1500
      inet 192.168.1.10  netmask 255.255.255.0  broadcast 192.168.1.255
      ether 00:1a:2b:3c:4d:5e  txqueuelen 1000
```
- `inet` = IPv4, `netmask`, `broadcast`, `ether` = MAC. If `ifconfig` is missing: `ip a`.

---

## 4. LAB 1 TASK 10 — HANDS-ON (what to type, what to write)

| Part | Command | What to report |
|---|---|---|
| a) IP + default gateway | `ipconfig` | "IPv4 address = ___ ; Default Gateway = ___" |
| b) Connectivity to google | `ping www.google.com` | "Successful, 4 sent / 4 received / 0 % loss, average RTT = __ ms" (or "Failed" + message) |
| c) Hostname | `hostname` (and `ipconfig /all` → Host Name) | "The device name on the local network is ___" |
| d) Path to wikipedia | `tracert www.wikipedia.org` | "N hops, so N−1 routers (+ destination). IPs: 1) ___ 2) ___ …" |

Screenshot rule: each screenshot must be **labelled** with the command name.

---

## 5. LAB 1 TASK 11 — TROUBLESHOOTING (ANSWER)

**Q: Ping to `10.0.0.5` works but ping to `server01` fails. Why?**

**Answer:** The problem is **DNS (name resolution) failure.**
- Ping by IP works → network connectivity, routing and the server are all fine.
- Ping by name fails → the computer cannot **translate "server01" into an IP address**.

Possible causes:
1. The **DNS server has no record** (A record) for `server01` → `10.0.0.5`.
2. The local **hosts file** has no entry for `server01`.
3. **Wrong / missing DNS server address** configured on the client's network adapter.
4. Name typed wrongly / wrong domain suffix.

Fix: add the A record on the DNS server, or set the correct DNS server IP on the PC, or add to hosts file. Verify with `nslookup server01`.

---

## 6. PACKET TRACER PC COMMAND PROMPT — what exists

Inside Packet Tracer: PC → **Desktop → Command Prompt**. Supported: `ipconfig`, `ipconfig /all`, `ping`, `tracert`, `nslookup`, `telnet`, `ssh`, `ftp`, `arp -a`, `netstat`. (Not all options of real Windows.)
