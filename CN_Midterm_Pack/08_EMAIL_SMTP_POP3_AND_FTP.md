# 08 — EMAIL (SMTP + POP3) AND FTP (Lab 5)

---

# PART A — EMAIL

## 1. THEORY

| Protocol | Job | Port | Layer / Transport |
|---|---|---|---|
| **SMTP** — Simple Mail Transfer Protocol | **SENDING** email (client → server, server → server). First defined RFC 821 (1982), updated RFC 5321 (2008) | **25** (server-to-server). **587** = clients submit outgoing mail. **465** = non-standard / deprecated but some providers allow | Application, over **TCP** |
| **POP3** — Post Office Protocol v3 | **RECEIVING / downloading** mail from the server | **110** | Application, TCP |
| **IMAP** | Receiving mail (keeps mail on server, sync) | 143 | Application, TCP |

- User mail apps typically use **SMTP only to send**; to **retrieve** they use **POP3 or IMAP**.
- SMTP = *push*, POP3 = *pull*.

```
 bba@fast.com                     Mail Server (fast.com)                  cs@fast.com
  [BBA PC] ──SMTP(25) send──────▶  [ SMTP | mailbox store | POP3 ]  ◀──POP3(110) receive── [CS PC]
```

---

## 2. TOPOLOGY (manual)
```
  Router 2811 (optional)
       |
   [Switch 2960]──── Mail Server  10.0.0.2
    /     |     \
  CS     EE     BBA    (3 PCs)
```
- All **straight-through** cables to the switch.
- **IPs (my assumption; manual only gives the server):**

| Device | IP | Mask |
|---|---|---|
| Mail Server | **10.0.0.2** | 255.255.255.0 |
| CS PC | 10.0.0.3 | 255.255.255.0 |
| EE PC | 10.0.0.4 | 255.255.255.0 |
| BBA PC | 10.0.0.5 | 255.255.255.0 |

(Set with PC → Desktop → IP Configuration → Static; Server → Desktop → IP Configuration → Static. Gateway not needed, same LAN.)

---

## 3. CONFIGURE THE MAIL SERVER (do this first)

1. Click the **Mail Server**.
2. Click the **Services** tab.
3. In the left list click **EMAIL**.
4. **SMTP Service = ON**, **POP3 Service = ON** (both radio buttons).
5. **Domain Name:** type `fast.com` → click **Set**.
6. **User Setup:** add the 3 users — type **User** and **Password**, click **+** (plus) each time:

| User | Password |
|---|---|
| `cs` | `123` |
| `ee` | `456` |
| `bba` | `789` |

7. They appear in the list box on the left of the form (cs, ee, bba).

## 4. CONFIGURE EACH PC'S EMAIL CLIENT

On **CS PC** (repeat for EE and BBA with their own values):
1. Click the PC → **Desktop** tab → **Email** icon. (First time it opens **Configure Mail**.)
2. Fill:

| Field | CS | EE | BBA |
|---|---|---|---|
| Your Name | `cs` | `ee` | `bba` |
| Email Address | `cs@fast.com` | `ee@fast.com` | `bba@fast.com` |
| **Incoming Mail Server** | `10.0.0.2` | `10.0.0.2` | `10.0.0.2` |
| **Outgoing Mail Server** | `10.0.0.2` | `10.0.0.2` | `10.0.0.2` |
| User Name | `cs` | `ee` | `bba` |
| Password | `123` | `456` | `789` |

3. Click **Save**.  (Incoming/Outgoing can be the **IP** or the domain name if DNS is set.)
4. The **MAIL BROWSER** window shows buttons: **Compose, Reply, Receive, Delete, Configure Mail**.

## 5. SEND AND RECEIVE (bba → cs)

**Send from BBA:**
1. BBA PC → Desktop → **Email** → **Compose**.
2. **To:** `cs@fast.com` · **Subject:** `test mail` · Body: `hi from bba`
3. Click **Send**.
4. Bottom shows: **"Sending mail to cs@fast.com, with subject: test mail ... Send Success."** ✔

**Receive on CS:**
1. CS PC → Desktop → **Email** → click **Receive**.
2. The mail appears: From `bba@fast.com`, Subject `test mail`. Click it to read.

**Verify:** "Send Success" + mail appears in CS inbox after **Receive**.
If it fails → see troubleshooting at the end.

## 6. SIMULATION (note SMTP/POP3 headers and ports)

1. Switch to **Simulation** mode. **Edit Filters → clear all → tick SMTP and POP3** (also TCP to see handshakes).
2. BBA → Compose → Send. Click **Capture/Forward** repeatedly.
3. Event List shows: `BBA → Switch (SMTP)`, `Switch → Mail Server (SMTP)`, TCP handshake packets, and later for CS Receive: `POP3`.
4. Click an SMTP packet → **OSI Model** tab: **Layer 7: SMTP**, **Layer 4: TCP Src Port ... Dst Port: 25**, Layer 3 IP (Src 10.0.0.x, Dst 10.0.0.2), Layer 2 Ethernet.
5. **Inbound PDU Details → TCP box:** **DEST PORT: 25** (SMTP). For POP3: **DEST PORT: 110**.

---

# PART B — FTP

## 7. THEORY

**FTP = File Transfer Protocol.** Standard protocol to **transfer files between a client and a server**. Client-server model. Runs over **TCP**. Uses **two separate connections**:

| Connection | Port | Carries |
|---|---|---|
| **Control** | **21** | Commands & replies (login, `put`, `dir`) |
| **Data** | **20** (active mode) | The actual files / directory listings |

- Authentication: clear-text **username + password** (or **anonymous** if the server allows). **Not secure** → secured versions: **FTPS** (FTP + SSL/TLS) or **SFTP** (SSH File Transfer Protocol).

### Active vs Passive mode
| | **Active** | **Passive** |
|---|---|---|
| Who opens data connection | **Server** connects *to the client* (from server port **20**) | **Client** connects *to the server* |
| Command | Client sends `PORT M` ("I'm listening on port M") | Client sends `PASV`; server replies with its IP + port; client opens data channel from an arbitrary client port |
| When used | Normal | Client is **behind a firewall / NAT** and can't accept incoming connections |
Both updated Sept 1998 for IPv6 (extended passive mode).

---

## 8. CONFIGURE FTP SERVER IN PT (3 PARTS)

Use the same topology (Mail Server can double as FTP server at `10.0.0.2`; or any Server-PT).

### Part i — Configure FTP service on the server
1. Click **Server** → **Services** tab → left list **FTP**.
2. **Service = On**.
3. **User Setup:** Username `Fast`, Password `1234`.
4. **Tick Permissions: Write ✔, Read ✔, List ✔** (leave **Delete** and **Rename** unticked) → manual: *"Limited to Read, Write & List"*.
5. Click the **+ (Add)** button. The table shows: `Fast  1234  RWL`  (default user `cisco / cisco` has `RWDNL`).

**Connect from a PC:**
1. PC (e.g. CS) → **Desktop** → **Command Prompt**.
2. Type:
```
C:\> ftp 10.0.0.2
```
3. Output & answers:
```
Trying to connect...10.0.0.2
Connected to 10.0.0.2
220- Welcome to PT Ftp server
Username:Fast
331- Username ok, need password
Password:1234
230- Logged in
(passive mode On)
ftp>
```
(Password isn't displayed as you type.)

### Part ii — Upload a file to the FTP server
1. On the PC: **Desktop → Text Editor**.
2. Type some text (e.g. `hello. I am CS PC.`).
3. **File → Save** → in the dialog "Enter the new File Name" type **`test.bin`** → **OK**.
4. **Desktop → Command Prompt** → connect: `ftp 10.0.0.2` → login `Fast` / `1234`.
5. At `ftp>` type:
```
ftp> put test.bin
```
Expected:
```
Writing file test.bin to 10.0.0.2:
File transfer in progress...
[Transfer complete - 17 bytes]
17 bytes copied in 0.037 secs (459 bytes/sec)
```

### Part iii — See the file from another PC
1. Go to **another PC** (EE) → Desktop → Command Prompt → `ftp 10.0.0.2` → login `Fast` / `1234`.
2. Type:
```
ftp> dir
```
It lists the server directory (many .bin files) and **`test.bin`** is in the list ✔.
3. Download it: `ftp> get test.bin`.

### FTP client commands (in Packet Tracer)
| Command | Does |
|---|---|
| `ftp <ip>` | Connect to server |
| `dir` | List files |
| `put <file>` | Upload client → server (**needs Write permission**) |
| `get <file>` | Download server → client (**needs Read**) |
| `delete <file>` | Delete (**needs Delete permission** — Fast doesn't have it) |
| `rename a b` | Rename (needs Rename) |
| `cd <dir>`, `pwd` | Change / show dir |
| `passive` | Toggle passive mode |
| `quit` | Disconnect |

### FTP SIMULATION (header format + how server resolves login)
1. **Simulation** mode → Edit Filters → clear → tick **FTP** (and TCP).
2. PC → Command Prompt → `ftp 10.0.0.2` → Capture/Forward.
3. You'll see: TCP handshake → FTP control messages: `220 Welcome`, `USER Fast` → `331 Username ok, need password` → `PASS 1234` → `230 Logged in`.
4. Click packets → **OSI Model / PDU Details**: Layer 7 **FTP**, Layer 4 TCP **dest port 21**.
5. **How the server resolves login:** server receives USER → checks the name exists in its User Setup table → replies **331 need password** → receives PASS → compares to stored password → replies **230 Logged in** (or **530 login incorrect**). Permissions (R/W/L) are then enforced for each command.

### FTP reply codes (bonus)
`220` ready · `331` need password · `230` logged in · `530` login failed · `226` transfer complete · `550` file unavailable / permission denied.

---

## 9. COMMON MISTAKES (Email/FTP)

| Problem | Fix |
|---|---|
| Email "Send fail" / "cannot connect to server" | Check **server IP in both Incoming + Outgoing**; SMTP & POP3 **ON**; server and PC IPs in the same subnet; cables green |
| Email sent but nothing received | Recipient address **domain must equal** the one set on the server (`@fast.com`); user must exist; click **Receive** |
| "Authentication failed" | User name/password on the PC must match **User Setup** on the server |
| Forgot to click **Set** after typing the domain name | Click **Set** |
| FTP "Login failed" | Username/password case-sensitive: `Fast` / `1234` |
| `put` says permission denied | Tick **Write** for that user and click **Save/Add** again |
| `put` cannot find file | File must exist on the PC (Text Editor → save as `test.bin`); name must match exactly |
| FTP can't connect | `ftp 10.0.0.2` — check IP and FTP service **On** |
