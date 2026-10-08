# 12 — TROUBLESHOOTING (Symptom → Likely cause → How to check → How to fix)

**Golden method (bottom-up, follow the OSI layers):**
1. **Layer 1** – cables plugged? link light green? right cable type? device powered on?
2. **Layer 2** – switch port up? STP finished (green)? VLAN same?
3. **Layer 3** – IP + mask correct? same subnet? gateway set? router interface up (`no shutdown`)? routes?
4. **Layer 4–7** – service ON? port right? DNS right? username/password right?

**The 5-ping ladder (find where it breaks):**
`ping 127.0.0.1` → `ping own IP` → `ping gateway` → `ping remote IP` → `ping remote NAME`
- fails at own IP → NIC/IP config.  Fails at gateway → LAN/cable/subnet.  Fails at remote IP → routing/router/ACL/remote config.  Only name fails → **DNS**.

---

## A. CONNECTIVITY ("PC1 cannot ping PC2")

| Symptom | Likely cause | How to check | How to fix |
|---|---|---|---|
| **PC1 cannot ping PC2** (same LAN) | Wrong IP / wrong mask | `ipconfig` on both | Put both in the same network (e.g. `192.168.1.10` & `192.168.1.11`, mask `255.255.255.0`) |
| | **Different subnets** (e.g. `192.168.1.x` vs `192.168.2.x`) with no router | Compare network IDs | Same subnet, **or** add a router + gateways |
| | Cable wrong type (red link light) | Look at link lights | Same device → **crossover**; different devices → **straight-through** |
| | Switch port amber (STP) | Light colour | Wait ~30 s / fast-forward |
| | Interface/port shut down | Port status in Config tab | Turn Port Status **On**; on router `no shutdown` |
| | Duplicate IP | `ipconfig` on all | Give unique IPs |
| | VLAN mismatch (ports in different VLANs) | `show vlan brief` | Put ports in same VLAN (default VLAN 1) |
| | ACL / firewall blocking | `show access-lists` | Remove/permit (not in your labs but possible) |
| **First ping "Request timed out" then 3 replies** | **ARP resolution** at first packet — normal | Ping again | Not an error |
| **Different networks: ping own LAN OK, other LAN fails** | **No default gateway** on PC | `ipconfig` shows Gateway `0.0.0.0` | Set gateway = router interface IP in that LAN |
| | Wrong gateway (not in PC's subnet) | Compare | Gateway must be router's IP of **that** LAN |
| | Router interface down / no IP | `show ip interface brief` | `ip address …` + `no shutdown` |
| | Router missing the network | `show ip route` (needs a `C` line for each LAN) | Configure both interfaces; static route for far networks |
| | Server has no gateway so replies can't return | Server → IP Configuration | Set server's gateway to router IP |
| **`Destination host unreachable`** | Sender/router has **no route** to that network | `ipconfig`, `show ip route` | Fix gateway/route/mask |
| **`Request timed out`** (all 4) | Host off/unreachable, firewall, no route back | Ping gateway first | Fix the piece found missing |
| **Ping by IP works, by name fails** | **DNS** problem | `nslookup name` | Add A record; set DNS server on PC; correct name |
| **PDU "Failed"** in PT | Any of the above; also first PDU ARP | Fire again; ping from CMD | Fix config, reset (Power Cycle) |

---

## B. CABLING / PHYSICAL (Lab 1–2)

| Symptom | Cause | Check | Fix |
|---|---|---|---|
| **Red link light** | Wrong cable (e.g. straight between two PCs/switches in PT) | Cable type | Replace: same type → crossover, different → straight |
| **No light at all** | Device off / wrong port / port shut | Power button, port | Turn on, re-plug |
| **Amber light, never turns green** | STP **blocking** a redundant link (ring/loop) — intentional | Is there a loop? | Normal; it's the blocked link |
| **Amber for 30 s after connecting** | STP learning | Wait | Wait / fast forward |
| Hub network slow / frozen with loop | Hubs can't stop loops → broadcast storm/collisions | Topology | Use **switches** (STP) or remove loop |
| Cannot find "FastEthernet" port on router | Router has no module | Router → Physical | Power off → drag NM/HWIC module → power on (1841 normally has Fa0/0, Fa0/1) |

---

## C. IP ADDRESSING / SUBNET (Lab 1)

| Symptom | Cause | Fix |
|---|---|---|
| Wrong class answer | Look only at **first octet** | 1–126 A, 127 loopback, 128–191 B, 192–223 C, 224–239 D, 240–255 E |
| Wrong network ID | Used wrong mask | Use class default; zero host octets |
| Counting hosts wrong | Forgot −2 | hosts = 2ⁿ − 2 |
| `192.168.10.255` as host | It's the **broadcast** | Can't be assigned to a host |
| Gateway outside the subnet | e.g. PC `192.168.1.5/24`, gateway `192.168.2.1` | Gateway must be in the same subnet |
| Address `169.254.x.x` | DHCP failed (APIPA) | See DHCP section |

---

## D. DHCP

| Symptom | Cause | Check | Fix |
|---|---|---|---|
| PC shows **169.254.x.x** or "DHCP request failed" | No DHCP server reachable | Server → Services → DHCP **On**? Cable green? | Turn On, fix cable, **Save** the pool |
| Pool configured but PCs don't get addresses | Forgot **Add/Save** | Pool in table? | Click Add/Save |
| Server has no IP | DHCP server itself needs **static IP** | Desktop → IP Config | Give static IP in same subnet |
| PCs get wrong subnet / no gateway | Pool's gateway/DNS fields wrong | Pool table | Fill Default Gateway, DNS, start IP, mask |
| Duplicate IP conflict with static PCs | Static IPs inside the pool range | Compare ranges | Static outside pool (`.10–.17`, pool from `.100`) / `ip dhcp excluded-address` |
| Router DHCP: clients get nothing | Interface down, no `network` line, wrong `default-router` | `show ip dhcp pool`, `show ip interface brief` | Fix pool commands, `no shutdown`; PCs must be on that router's LAN |
| DHCP across a router doesn't work | DHCP Discover is broadcast; router doesn't forward | Is server in the same LAN? | Put server in same LAN, or use `ip helper-address <server>` on the router interface, or use the router as DHCP server |
| Out of addresses | Max users too small | Pool | Increase "Maximum Number of Users" |

---

## E. DNS / HTTP

| Symptom | Cause | Check | Fix |
|---|---|---|---|
| Browser: name doesn't open, IP does | DNS record missing/wrong or PC has no DNS server | `ping name` → "could not find host"; PC DNS field | Add A record; set DNS server on PC (or via DHCP pool) |
| CNAME doesn't resolve | A record missing / CNAME points to wrong name | DNS table | Create A record first; CNAME's target = the A-record **name** |
| DNS service silent | DNS Service **Off** | Services → DNS | Turn **On** |
| Web page doesn't load by IP | HTTP service **Off** | Server → Services → HTTP | Turn HTTP/HTTPS **On** |
| Ping to server works, web page doesn't | **HTTP service unavailable** | Server HTTP On? | Enable it |
| `https://` doesn't work | HTTPS Off | Server → HTTP | HTTPS **On** |
| Server unreachable | Wrong IP, cable, server gateway missing | `ping server` | Fix IP/gateway/cable |
| "404 Not Found" | File doesn't exist on server | HTTP file manager | Create the file / use `index.html` |
| "401/403" | Authentication / permissions | – | Provide credentials / allow access |
| "408 Request timeout" | Server didn't receive request in time | Network | Retry, check link |
| "5xx" | Server-side fault / overload | Server | Fix server, retry later |

**Lab 4 Q5 — the five error types (ready-made answers)**

1. **Server Unreachable Error** — client cannot reach the server (disconnected, down, wrong IP). *Example:* server IP changed from 10.0.0.3, client still uses old IP → `Request timed out`. *Identify:* `ping` the server. *Fix:* check server IP, cable/link, config.
2. **DNS Resolution Error** — client cannot convert a hostname to an IP. *Example:* DNS record for `computer-networks` missing → `http://computer-networks` fails although `http://10.0.0.3` works. *Fix:* check client's DNS server address and add/correct the record on the DNS server.
3. **HTTP Service Unavailable Error** — server reachable but its HTTP service is off. *Example:* HTTP Off in server Services → ping 10.0.0.3 works, webpage doesn't. *Fix:* enable HTTP and verify.
4. **DHCP Failure** — client can't get IP/gateway/DNS from DHCP server. *Example:* DHCP service disabled → PC stays without address (169.254.x.x / "request failed"). *Fix:* enable DHCP, check pool config, check connectivity to server.
5. **Incorrect IP Configuration** — wrong IP/mask/gateway/DNS. *Example:* LAN 10.0.0.0/24 but a PC has the wrong mask → can't communicate. *Fix:* correct IP and subnet mask to match the network.

---

## F. EMAIL / FTP

| Symptom | Cause | Fix |
|---|---|---|
| "Send fail" / can't connect to mail server | Wrong incoming/outgoing server IP; SMTP/POP3 Off; different subnet | Set both server fields = mail server IP; turn SMTP & POP3 **ON**; same subnet |
| Authentication error | Username/password mismatch | Match **User Setup** (`cs/123`, `ee/456`, `bba/789`) |
| Mail sent but not received | Domain mismatch; forgot **Receive** | Address must end `@fast.com` (the domain set on the server — click **Set**); press **Receive** |
| `ftp` cannot connect | Wrong IP, FTP service Off | `ftp 10.0.0.2`; FTP **On** |
| `530 Login incorrect` | Wrong user/pass | `Fast` / `1234` (case sensitive) |
| `put` denied | No Write permission | Tick Write (+Read, List), **Add/Save** |
| `put` file not found | File wasn't created on that PC | Text Editor → save `test.bin` first |
| `dir` doesn't show file | Wrong server/dir / upload failed | Re-run `put`, then `dir` |

---

## G. ROUTER CLI

| Symptom | Cause | Fix |
|---|---|---|
| `show ip int brief` says **administratively down** | Forgot `no shutdown` | `interface … ` → `no shutdown` |
| `down / down` | Cable unplugged/wrong cable/other end off | Fix cable (router↔PC/server = crossover; router↔switch = straight in PT) |
| `up / down` | Other side not ready/clock/encapsulation | Wait for switch STP / check other end |
| `% Invalid input detected at '^' marker` | Typo or wrong mode | Check spelling & prompt (`(config)#` vs `(config-if)#`) |
| `% Incomplete command` | Missing parameter | Add the missing word (e.g. mask) |
| `% Ambiguous command` | Abbreviation matches several | Type more letters |
| Command not found in `Router>` | In user mode | `enable` first |
| Config lost after reload | Not saved | `copy running-config startup-config` |
| Can't ping through router | Gateways missing on PCs; interface down | Set gateways; `no shutdown` |
| Route missing in `show ip route` | Interface down or no IP | Fix interface |

---

## H. TELNET / SSH / SWITCH

| Symptom | Cause | Fix |
|---|---|---|
| `Connection closed by foreign host` immediately on telnet | No VTY password/login | `line vty 0 15` → `password cisco` → `login` |
| Telnet connects but `% No password set.` on `en` | No enable password | `enable secret cs` |
| `ssh` — `% Connection refused` / closed | VTY `transport input telnet`, keys missing, or no SSH config | `transport input ssh`; hostname+domain+`crypto key generate rsa`+`ip ssh version 2` |
| `crypto key generate rsa` error "define a domain-name" | No domain | `ip domain name x.com` first |
| SSH login rejected with right password | Using `login local` but no matching username | `username admin secret admin123` |
| Can't ping the switch | VLAN 1 IP missing / shut / PC in other subnet | `interface vlan 1` → IP → `no shutdown`; PC `192.168.1.x/24` |
| Vlan1 down/down | No active port in VLAN 1 | Connect a PC; wait green |
| Telnet still works after "SSH only" | `transport input` not set to ssh only | `transport input ssh` on **all** vty lines used (0 15) |

---

## I. PYTHON / SOCKET (see also file 10 §7)

| Symptom | Cause | Fix |
|---|---|---|
| `ConnectionRefusedError` | Client started before server / wrong port | Start server first; same port |
| `Address already in use` | Old server still running | Ctrl+C, wait, change port, or `SO_REUSEADDR` |
| `TypeError: bytes-like object required` | Sent `str` | `.encode()` |
| `TypeError: string argument without an encoding` | `bytes("x")` | `bytes("x","utf-8")` |
| Program hangs | `accept()/recv()` are blocking | Run the other side |
| Port scanner takes minutes | Timeouts on closed ports | `settimeout(0.5)` |
| `getservbyport` raises `OSError` | No registered service | Wrap in `try/except` |

---

## J. WIRESHARK

| Symptom | Fix |
|---|---|
| No interfaces / no capture rights | Run as admin; install Npcap |
| Nothing captured | Wrong interface — choose the one with live traffic |
| Filter box red | Fix syntax: lowercase, `==`, quotes around strings |
| No `http` packets | URL redirected to HTTPS; use `http://…`, clear cache |
| Can't read https password | Correct! HTTPS is encrypted; that's the point |
