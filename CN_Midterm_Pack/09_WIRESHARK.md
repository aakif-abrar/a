# 09 — WIRESHARK & PACKET ANALYSIS (Lab 5, last section)

---

## 1. THEORY

**Wireshark** = free, open-source **packet analyzer (packet sniffer)**. Captures traffic on your network card and shows every packet decoded layer by layer.

**Why use it:** network **troubleshooting** (performance issues), tracing connections, viewing contents of network transactions, protocol development, education; cybersecurity people use it to spot suspicious traffic bursts.

**Packet Tracer vs Wireshark:** PT = simulator (fake traffic inside the program). Wireshark = **real** traffic on your real network card.

---

## 2. THE WIRESHARK WINDOW (3 panes)

```
┌───────────────────────────────────────────────────────────────────┐
│ Display filter bar  [ tcp                    ]  [Apply →]          │  ← type filters here, press ENTER
├───────────────────────────────────────────────────────────────────┤
│ PACKET LIST:  No. | Time | Source | Destination | Protocol | Len | Info │  ← top pane, one row per packet
├───────────────────────────────────────────────────────────────────┤
│ PACKET DETAILS (tree):  ▶ Frame  ▶ Ethernet II  ▶ IPv4  ▶ TCP  ▶ HTTP │  ← middle pane, click ▶ to expand each layer
├───────────────────────────────────────────────────────────────────┤
│ PACKET BYTES (hex + ASCII)                                          │  ← bottom pane
└───────────────────────────────────────────────────────────────────┘
```
- The detail tree = the OSI layers: **Frame (L1), Ethernet II (L2: MAC), Internet Protocol (L3: IP), TCP/UDP (L4: ports), application protocol (L7: HTTP/DNS…)**.
- **Colours:** green = TCP/HTTP, light blue = UDP/DNS, black/red = errors/resets.

---

## 3. HOW TO CAPTURE (step by step)

1. **Open Wireshark** (Start menu → Wireshark). *(Run as administrator if no interfaces appear; Windows needs Npcap installed.)*
2. **Select the technology you used for packet analysis** = choose the **network interface** on the welcome screen: **Wi-Fi** (wireless) or **Ethernet** (cable). Pick the one with the **moving graph line** (activity).
3. **Double-click it** (or click the blue **shark-fin ▶ Start** button) — capture starts, packets scroll.
4. Do your activity (e.g. open a website).
5. **Stop** with the red **■** button.
6. Save: **File → Save As…** → `capture.pcapng`.

---

## 4. DISPLAY FILTERS (type in the bar, then press **Enter**; bar turns **green** = valid, red = wrong)

The lab step: **"filter the packets by entering `tcp` (lowercase, no quotes, press Enter)".**

| Filter | Shows |
|---|---|
| **`tcp`** | Only TCP segments *(the lab's first filter)* |
| `udp` | Only UDP |
| **`http`** | HTTP packets only |
| `dns` | DNS queries/responses |
| `icmp` | ping packets |
| `arp` | ARP |
| `tls` (or `ssl`) | Encrypted HTTPS handshake/data |
| `ip.addr == 192.168.1.10` | Any packet to **or** from that IP |
| `ip.src == 192.168.1.10` | Packets **from** that IP |
| `ip.dst == 192.168.1.10` | Packets **to** that IP |
| `tcp.port == 80` | TCP traffic on port 80 |
| `tcp.port == 443` | HTTPS |
| `udp.port == 53` | DNS |
| `http.request.method == "POST"` | HTTP **POST** (form submissions e.g. logins) |
| `http.request` | HTTP requests only |
| `http.response.code == 404` | 404 responses |
| `tcp.flags.syn == 1` | TCP SYN (handshake start) |
| `eth.addr == aa:bb:cc:dd:ee:ff` | By MAC |
| `http && ip.addr == x.x.x.x` | Combine with `&&` (and), `||` (or), `!` (not) |

Comparison operators: `==  !=  >  <  contains`. Example: `http contains "login"`.

**Capture filter vs display filter:** capture filter (set *before* capturing) limits what is recorded (`port 80`); display filter (the bar above) hides packets *after* capture. Use **display filters**.

---

## 5. HTTP PACKET ANALYSIS — THE LAB DEMO (steal the password!)

**Goal of the demo:** show that **HTTP sends credentials in plain text**, so anyone sniffing can read them. (That's why HTTPS exists.)

1. Start Wireshark capture on your active interface (**Wi-Fi**/**Ethernet**).
2. Open a browser and go to: **`http://testphp.vulnweb.com/login.php`** *(this is a deliberately vulnerable test site made for practising — only use it for the lab)*.
3. Log in with **Username `test`**, **Password `test`** → click Login.
4. Back in Wireshark **stop** the capture (■).
5. Type filter **`http`** → Enter.
6. Find the row whose Info says **`POST /userinfo.php HTTP/1.1 (application/x-www-form-urlencoded)`**. *(Quick way: filter `http.request.method == "POST"`.)*
7. **Click that packet.** In the middle pane expand **Hypertext Transfer Protocol** and then **HTML Form URL Encoded: application/x-www-form-urlencoded**:
```
Form item: "uname" = "test"
Form item: "pass"  = "test"
```
→ **The username and password are visible in clear text.**
8. Other things readable in the same packet:
   - **Request line:** `POST /userinfo.php HTTP/1.1`
   - **Host:** `testphp.vulnweb.com`
   - **Referer:** `http://testphp.vulnweb.com/login.php`
   - **User-Agent** (your browser), **Accept**, **Accept-Language**, **Accept-Encoding: gzip, deflate**
   - **Full request URI:** `http://testphp.vulnweb.com/userinfo.php`
   - The surrounding rows show `[Prev request in frame]`, `[Response in frame]`, and the response **`HTTP/1.1 302 Found`** / `200 OK`.
9. **Follow the whole conversation:** right-click a packet → **Follow → TCP Stream** → shows the full request/response text.

### What you can understand from a packet (answer list)
From the detail tree you can read: **source & destination MAC** (Ethernet II), **source & destination IP, TTL, protocol** (IPv4), **source & destination port, sequence/ack numbers, flags** (TCP), and for HTTP the **method, URL, headers and data**. Destination port **80** → HTTP.

### TCP details you may be asked
- **Three-way handshake packets:** `[SYN]`, `[SYN, ACK]`, `[ACK]`.
- A normal data packet: `[PSH, ACK]`. End: `[FIN, ACK]`. Reset: `[RST]`.
- If you filter `tls` while visiting an **https://** site you see only **Client Hello / Server Hello / Application Data (encrypted)** — you can **NOT** read the password. **Contrast with HTTP = readable.**

---

## 6. COMPARISON TABLE FOR THEORY QUESTIONS

| | HTTP in Wireshark | HTTPS in Wireshark |
|---|---|---|
| Filter | `http` | `tls` |
| Port | 80 | 443 |
| Payload | readable text (can see `uname`/`pass`) | **encrypted** "Application Data" |
| Handshake | none | TLS Client Hello / Server Hello |

---

## 7. IF IT DOES NOT WORK
| Problem | Fix |
|---|---|
| No interfaces listed / "no permission" | Run Wireshark **as Administrator**; install **Npcap** |
| Capturing the wrong interface (flat line) | Choose the interface with the live activity graph (Wi-Fi vs Ethernet) |
| Don't see `http` rows | The site may redirect to HTTPS; use the exact `http://` URL; browsers cache — try Ctrl+F5 / private window |
| Filter bar red | Typo — lowercase protocol names, `==` with two equals, strings in quotes |
| Too many packets | Apply `ip.addr == <site IP>` or `http` |
