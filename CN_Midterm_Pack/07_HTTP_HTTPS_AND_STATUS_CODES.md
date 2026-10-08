# 07 — HTTP / HTTPS / STATUS CODES (Lab 4)

---

## 1. THEORY

### HTTP — Hypertext Transfer Protocol
- Used when you type a web address: your **browser = client**, the computer with the page = **web server**.
- Client sends a **request**, server sends a **response** (the web page).
- **Port 80**, over **TCP**. **Unencrypted (plain text).** URL starts `http://`. Application layer (Layer 7).

### HTTPS — HTTP Secure
- = **HTTP + SSL/TLS**. **Encrypted**, so nobody on the path can read what you request.
- **Port 443**, over **TCP**. URL starts `https://`.
- Needs a **public-key signed certificate** on the server (from a certificate authority; free or a few dollars; or the admin creates one and loads it into browsers).
- Used by banking, payment gateways, email (Gmail), corporate sites.
- Before any HTTP data flows there is an **SSL/TLS handshake**.

### HTTP vs HTTPS (table — write exactly this)

| | HTTP | HTTPS |
|---|---|---|
| URL begins | `http://` | `https://` |
| Port | **80** | **443** |
| Security | Unsecured | Secured |
| Encryption | **No** | **Yes (SSL/TLS)** |
| Certificates | Not required | **Required** |
| Layer (per manual) | Application layer | Transport layer (TLS-secured) |
| Data on the wire | Plain, readable | Encrypted |
| Handshake | none | SSL/TLS handshake first |

### HTTP request/response pieces
```
Request :  GET /index.html HTTP/1.1
           Host: 192.168.1.2
Response:  HTTP/1.1 200 OK
           Content-Type: text/html
           <html>...</html>
```
Methods: **GET** (fetch), **POST** (send form data — login), HEAD, PUT, DELETE.

---

## 2. HTTP STATUS CODES (exam favourite — learn all 12)

| Class | Meaning |
|---|---|
| **1xx** | Informational |
| **2xx** | **Success** (200 OK) |
| **3xx** | Redirection (301 Moved, 302 Found) |
| **4xx** | **Client Error** — client seems to have erred |
| **5xx** | **Server Error** — server failed on a valid request |

### 4xx — CLIENT ERRORS
| Code | Name | Meaning |
|---|---|---|
| **400** | **Bad Request** | Server can't/won't process the request due to a client error (malformed syntax, bad framing, deceptive routing) |
| **401** | **Unauthorized** | **Authentication required** and failed or not provided. Response has `WWW-Authenticate` header. (Authentication *can* fix it) |
| **403** | **Forbidden** | Valid request but server **refuses**. **Authenticating makes no difference** (unlike 401) |
| **404** | **Not Found** | Resource not found; may exist again in future; client may retry |
| **408** | **Request Timeout** | Server timed out waiting for the request; client may repeat it later unchanged |

### 5xx — SERVER ERRORS
| Code | Name | Meaning |
|---|---|---|
| **500** | **Internal Server Error** | Generic error — unexpected condition, no more specific message fits |
| **501** | **Not Implemented** | Server doesn't recognize the method or can't fulfil it (maybe a future feature) |
| **502** | **Bad Gateway** | Server acting as gateway/proxy got an **invalid response from upstream server** |
| **503** | **Service Unavailable** | Server **overloaded or down for maintenance** — usually temporary |

**Memory trick:** 4xx = *you* messed up. 5xx = *server* messed up. 401 = "who are you?", 403 = "I know who you are, still no".

---

## 3. PACKET TRACER — WEB SERVER (HTTP & HTTPS) — MANUAL TOPOLOGY

```
 PC0 192.168.1.2 ─┐
                  ├── Switch0 ── Fa0/0 [Router1] Fa0/1 ═══ Server0 192.168.2.2
 PC1 192.168.1.3 ─┘          192.168.1.1        192.168.2.1
```
"One server room, one IT room, Lab#01 with two systems."

### Step 1 – Build
1. Router **1841**, switch **2960-24TT**, **Server-PT**, 2 PCs.
2. **Straight-through (solid):** PC0, PC1 → Switch0; Router **Fa0/0** → Switch0.
3. **Crossover (dashed):** Router **Fa0/1** → **Server0 Fa0**.

### Step 2 – IP addresses
| Device | IP | Mask | Gateway |
|---|---|---|---|
| PC0 | 192.168.1.2 | 255.255.255.0 | 192.168.1.1 |
| PC1 | 192.168.1.3 | 255.255.255.0 | 192.168.1.1 |
| Server0 | 192.168.2.2 | 255.255.255.0 | **192.168.2.1** |
| Router Fa0/0 | 192.168.1.1 | 255.255.255.0 | – |
| Router Fa0/1 | 192.168.2.1 | 255.255.255.0 | – |

Router:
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
```
**Server's gateway matters:** Server0 → Desktop → IP Configuration → Default Gateway `192.168.2.1`, else replies can't come back to the other network.

### Step 3 – Enable web service on the server
1. Click **Server0** → **Services** tab → **HTTP** (left list).
2. **HTTP = On** and **HTTPS = On** (both radio buttons).
3. You see the default files (`index.html`, `helloworld.html`, `image.html`, `copyrights.html`, `cscoptlogo177x111.jpg`). You can click **(edit)** to change `index.html`.

### Step 4 – Browse from a PC (HTTP)
1. **PC0** → **Desktop** → **Web Browser**.
2. In the URL bar type `http://192.168.2.2` (or just `192.168.2.2`) → click **Go**.
3. Expect the page: **"Cisco Packet Tracer — Welcome to Cisco Packet Tracer. Opening doors to new opportunities. Mind Wide Open."** + Quick Links.

### Step 5 – Browse using HTTPS
URL `https://192.168.2.2` → **Go** → same page loads (encrypted).

### Step 6 – Simulation: see the HTTP header and port 80
1. Switch to **Simulation** mode. **Edit Filters → Show All/None** (clear), tick **HTTP** (and **TCP**).
2. In the browser type `http://192.168.2.2` → Go.
3. Click **Capture/Forward** repeatedly; click the **envelope/packet** in the Event List to open **PDU Information**.
4. **Inbound/Outbound PDU Details** → scroll to **TCP** box: **Destination Port = 80** (Source port = random high number like 1032). Layers listed: Layer 7 HTTP, Layer 4 TCP, Layer 3 IP, Layer 2 Ethernet.

### Step 7 – Same with HTTPS
Filter **HTTPS**, URL `https://192.168.2.2`. **TCP destination port = 443.**

```
TCP header (what you see):
 Source Port: 1032        Destination Port: 80   (HTTP)
 Source Port: 1034        Destination Port: 443  (HTTPS)
 Sequence Number, Acknowledgement Number, Flags (SYN = 0b000010), Window 65535, Checksum, ...
```

---

## 4. LAB 4 TASK 3 — HTTP + HTTPS WITH ROUTER + DHCP (student solution)

**Task:** *"Implement the attached network, configure HTTP and HTTPS server. Note down the IP addresses assigned through DHCP, check connectivity using HTTP and HTTPS requests. Analyze the communication in Simulation mode using the OSI Model; note the differences."*

**Topology:**
```
 [Server0 HTTP/HTTPS 192.168.1.2] ═══ Fa0/1 192.168.1.1 [Router0 1841] Fa0/0 10.0.0.1 ─── Switch0
                                                                                 │  PC0 10.0.0.2 (static)
                                                                                 │  PC1 10.0.0.3 (static)
                                                                                 │  PC2 (DHCP)
                                                                                 └  PC3 (DHCP)
```
**Configure:**
1. **Router:**
```
Router(config)# interface FastEthernet0/0
Router(config-if)# ip address 10.0.0.1 255.255.255.0
Router(config-if)# no shutdown
Router(config-if)# exit
Router(config)# interface FastEthernet0/1
Router(config-if)# ip address 192.168.1.1 255.255.255.0
Router(config-if)# no shutdown
Router(config-if)# exit
Router(config)# ip dhcp excluded-address 10.0.0.1 10.0.0.3
Router(config)# ip dhcp pool LAN_POOL
Router(dhcp-config)# network 10.0.0.0 255.255.255.0
Router(dhcp-config)# default-router 10.0.0.1
Router(dhcp-config)# dns-server 8.8.8.8
Router(dhcp-config)# end
```
2. **Server0:** IP `192.168.1.2`, mask `255.255.255.0`, **gateway `192.168.1.1`**; Services → HTTP **On**, HTTPS **On**.
3. **PC0/PC1:** static `10.0.0.2` / `10.0.0.3`, mask `255.255.255.0`, **gateway `10.0.0.1`**.
4. **PC2/PC3:** IP Configuration → **DHCP**. They obtained e.g. **10.0.0.4** and **10.0.0.5** (note these in your answer).
5. Browse: `http://192.168.1.2` and `https://192.168.1.2` from each PC → page loads.
6. Simulation (filters HTTP / HTTPS / TCP) → OSI Model tab.

**Observation answer (write this):**
- **HTTP:** the OSI Model tab shows the request built at **Layer 7 (HTTP)**, then **Layer 4 (TCP) with destination port 80**, then IP, Ethernet. **No encryption and no SSL/TLS negotiation.** Data readable.
- **HTTPS:** an **SSL/TLS handshake** occurs **before** the HTTP data exchange; **destination port 443**; the HTTP data is **encrypted**.
- **Conclusion:** HTTPS = HTTP secured with SSL/TLS; HTTP sends application data unencrypted.

| Feature | HTTP | HTTPS |
|---|---|---|
| Destination Port | 80 | 443 |
| Layer 7 | HTTP | HTTP over SSL/TLS |
| Data | Plain/readable | Encrypted |
| Security | No encryption | SSL/TLS encryption |
| Handshake | No SSL/TLS handshake | SSL/TLS handshake before HTTP data |

---

## 5. WHAT IS HAPPENING (ASCII) — what a browser request does
```
 PC types http://ctrib
   1. DNS query  (UDP/53)  ─────────────► DNS server
   2.            ◄──────────── DNS reply:  ctrib = 10.0.0.3
   3. ARP (find MAC of 10.0.0.3, or of the gateway if remote network)
   4. TCP 3-way handshake  (SYN, SYN-ACK, ACK) to 10.0.0.3:80
   5. HTTP GET /  ──────────────────────► web server
   6.             ◄──────────── HTTP 200 OK + page
   7. TCP close
```
