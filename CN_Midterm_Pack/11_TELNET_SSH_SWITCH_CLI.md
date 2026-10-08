# 11 — TELNET & SSH ON A SWITCH (Lab 6) — COMPLETE

---

## 1. THEORY

### Telnet
- **Terminal emulation program for TCP/IP networks.** Your PC runs the Telnet client and connects to a server/switch/router; commands you type are **executed as if typed on its console**. Lets you **remotely control** devices. Needs a valid **username/password** to log in.
- **Port 23**, TCP, application layer.
- **NOT encrypted** — usernames, passwords and commands travel in **plain text** (can be sniffed with Wireshark).

### SSH (Secure Shell)
- **Application-layer (Layer 7)** network protocol / suite of utilities. **Port 22**, TCP.
- Supports **password authentication** (username + password) and **key-based authentication** (key pair).
- **Encrypts all communication** (login, commands, data) between the two computers → used to securely administer remote machines over the Internet.

### Telnet vs SSH (table for Task 5)

| Feature | Telnet | SSH |
|---|---|---|
| Remote access | Yes | Yes |
| Port | 23 | 22 |
| Authentication | Username/password or VTY line password | Username/password (local user) or key pair |
| **Encryption** | **No (plain text)** | **Yes** |
| Configuration complexity | Simple | More complex (hostname, domain, RSA keys, version) |
| Security | Weak — readable by sniffers | Strong |
| Use today | Labs / legacy only | **Standard for secure admin** |

**Why SSH is preferred:** it encrypts the session, protecting login credentials, commands and data; Telnet sends everything in clear text.

### VTY lines
**VTY = Virtual TeleTYpe lines** = virtual ports for **remote** (Telnet/SSH) access to the device. **Each Telnet/SSH (and FTP) session needs one vty line.** A 2960 has `0 15` (16 lines); older ones `0 4`. The **console** line is the physical cable.

---

## 2. TOPOLOGY (manual)
```
                 Switch0 (2960)  mgmt IP: VLAN 1 = 192.168.1.1
                /     |      \
            Fa0/1   Fa0/2   Fa0/3
             /        |        \
          PC0         PC1       PC2
       192.168.1.2  192.168.1.3  192.168.1.4     (mask 255.255.255.0 on all)
```
Cables: **straight-through** PC → switch. By default all ports are in **VLAN 1**.

### Set PC IPs
Each PC → **Desktop → IP Configuration → Static** → IP above, mask `255.255.255.0` (gateway not needed — same subnet).

---

## 3. STEP 1/2 — MANAGEMENT IP ON THE SWITCH (the "virtual interface" SVI on VLAN 1)

A Layer-2 switch has no IP on its ports. To manage it remotely you give an IP to the **management interface = `interface vlan 1` (SVI)**.

Click Switch0 → **CLI** tab (press Enter):
```
Switch> enable
Switch# configure terminal
Switch(config)# interface vlan 1
Switch(config-if)# ip address 192.168.1.1 255.255.255.0
Switch(config-if)# no shutdown
Switch(config-if)# exit
```
Output:
```
%LINK-5-CHANGED: Interface Vlan1, changed state to up
%LINEPROTO-5-UPDOWN: Line protocol on Interface Vlan1, changed state to up
```
*(The manual shows `...changed state to up` then `LINEPROTO ... changed state to up` after the cable ports come up. If you see **down**, wait for ports to go green — VLAN 1 comes up only when at least one port in VLAN 1 is up.)*

**Verify:**
```
Switch# show ip interface brief         ← Vlan1  192.168.1.1  up  up
```
From **PC0** Command Prompt: `ping 192.168.1.1` → replies = **Task 1 done**.
*(If the switch must be reached from another network also add `ip default-gateway <router-ip>` in global config.)*

---

## 4. STEP 3 — TELNET: WITHOUT AUTHENTICATION IT REFUSES

From PC0: **Desktop → Command Prompt**:
```
C:\> telnet 192.168.1.1
Trying 192.168.1.1 ...Open
[Connection to 192.168.1.1 closed by foreign host]
```
**Why:** no VTY password is configured → the switch drops the connection. (Telnet "is refused because authentication isn't applied yet".)

### Configure VTY lines + password (Task 2)
```
Switch(config)# line vty 0 15
Switch(config-line)# password cisco
Switch(config-line)# login
Switch(config-line)# end
```
```
%SYS-5-CONFIG_I: Configured from console by console
```
| Command | Meaning |
|---|---|
| `line vty 0 15` | Select all 16 virtual terminal lines |
| `password cisco` | Password for **remote line access** is `cisco` |
| `login` | **Require** that line password |

### Test again from PC1
```
C:\> telnet 192.168.1.1
Trying 192.168.1.1 ...Open

User Access Verification

Password:            ← type: cisco   (not shown)
Switch>              ← you reached USER EXEC mode  ✔ (Task 2 goal)
Switch> en
% No password set.   ← cannot go into privileged mode (Task 2 "attempt")
Switch>
```
Telnet over; leave with `exit`.

### Add privileged-mode password (Task 3)
On the switch console:
```
Switch# configure terminal
Switch(config)# enable password cs
Switch(config)# exit
```
Better (encrypted, preferred): `enable secret cs`   *(`secret` is stored hashed; if both exist, `secret` wins)*.

### Now from PC1 via Telnet
```
C:\> telnet 192.168.1.1
Password: cisco
Switch> en
Password: cs                 ← enable password
Switch# config t
Enter configuration commands, one per line. End with CNTL/Z.
Switch(config)#              ← full config mode from the PC ✔
```
Exact manual proof: `Switch>en` → `% No password set.` … then `Switch>en` → `Password:` → `Switch#config t` → `Switch(config)#`.

### ❓ TASK 3 QUESTION — "Why are two different authentication steps involved?"
**Answer:**
1. **VTY / line password (`password cisco` + `login`)** controls **who can connect remotely** to the device at all (access to **user EXEC** mode — limited, view-only).
2. **Enable password/secret** controls **who can enter privileged EXEC mode** (full control: view configuration, change it, reload).
This is **layered security / least privilege** (defense in depth): getting in remotely does **not** automatically give configuration power; even someone who learns the line password still needs the second password to change the device.

---

## 5. SSH CONFIGURATION (Task 4 + manual)

### Requirements (memorize — 6 things)
1. **Hostname** not the default (`Switch`)  → `hostname lab01`
2. **Domain name** → `ip domain name fast-cn`  (RSA key name = hostname.domain)
3. **Local username + password** → `username admin secret admin123`
4. **RSA keys** → `crypto key generate rsa` (answer **1024** for the modulus)
5. **SSH version 2** → `ip ssh version 2`
6. **VTY lines**: `login local` + `transport input ssh`

### 5A — THE MANUAL VERSION (exact)
```
Switch# configure terminal
Switch(config)# hostname lab01
lab01(config)# ip domain name fast-cn
lab01(config)# crypto key generate rsa
The name for the keys will be: lab01.fast-cn
Choose the size of the key modulus in the range of 360 to 4096 for your
  General Purpose Keys. Choosing a key modulus greater than 512 may take
  a few minutes.
How many bits in the modulus [512]: 1024
% Generating 1024 bit RSA keys, keys will be non-exportable...[OK]

*Mar 1 0:25:35.449: %SSH-5-ENABLED: SSH 1.99 has been enabled
lab01(config)# ip ssh version 2
lab01(config)# line vty 0 15
lab01(config-line)# transport input ssh
```
(Note: `ip s` is ambiguous → type the full `ip ssh version 2`.)

**From PC2 (Command Prompt):**
```
C:\> ssh -l admin 192.168.1.1
Password:                     ← the line/VTY password (cisco) in the manual flow
lab01>                        ← logged in
lab01> en
Password:                     ← enable password
lab01# config t
lab01(config)# interface FastEthernet0/4
lab01(config-if)# no shutdown     ← proves we can configure the switch via SSH
```
`ssh -l <username> <ip>` : **-l** = login name (that's lowercase **L**).

### 5B — CHANGE THE USERNAME / PROPER LOCAL AUTH (manual last page)
```
lab01(config)# username CS-FAST secret abc
lab01(config)# line vty 0 15
lab01(config-line)# login local
```
**From a PC:**
```
C:\> ssh -l CS-FAST 192.168.1.1
Password: abc
lab01>
```
`login local` = authenticate against the **locally configured usernames** (individual accounts) instead of one shared line password.

### 5C — THE COMPLETE RECOMMENDED BLOCK (use this in the exam — copy/paste)
```
enable
configure terminal
hostname SW
ip domain name cnlab.com
username admin secret admin123
enable secret cs
crypto key generate rsa
! (when asked "How many bits in the modulus [512]:"  type 1024  and press Enter)
ip ssh version 2
interface vlan 1
 ip address 192.168.1.1 255.255.255.0
 no shutdown
 exit
line vty 0 15
 login local
 transport input ssh
 end
copy running-config startup-config
```
(Lines beginning with `!` are comments — don't type them. In PT you can paste the whole block into the CLI; at the RSA prompt type 1024.)

### VERIFY
```
SW# show ip ssh                  ← "SSH Enabled - version 2.0"
SW# show ssh                     ← lists active SSH sessions (after a PC connected)
SW# show running-config          ← check: hostname, ip domain-name, username, line vty 0 15 / login local / transport input ssh
SW# show ip interface brief      ← Vlan1 up/up with 192.168.1.1
SW# show users                   ← who is connected right now
```
From PC: `ssh -l admin 192.168.1.1` → password `admin123` → `SW>` prompt.

---

## 6. LAB 6 TASKS — SOLUTIONS

### Task 1 — Basic switch management
- **Topology:** 1 PC + 1 switch (2960), straight-through (PC Fa0 → Switch Fa0/1).
- **PC:** `192.168.1.2 / 255.255.255.0`.
- **Switch CLI:**
```
Switch> enable
Switch# configure terminal
Switch(config)# interface vlan 1
Switch(config-if)# ip address 192.168.1.1 255.255.255.0
Switch(config-if)# no shutdown
Switch(config-if)# end
Switch# show ip interface brief
```
- **Verify:** PC → `ping 192.168.1.1` → `Reply from 192.168.1.1 … Lost = 0 (0% loss)`.
- **Deliverables:** topology screenshot, PC IP screenshot, switch config commands, successful ping.

### Task 2 — Configure Telnet access
Same topology. Switch:
```
Switch(config)# line vty 0 15
Switch(config-line)# password cisco
Switch(config-line)# login
Switch(config-line)# transport input telnet     ← optional, restricts to Telnet
Switch(config-line)# end
```
PC: `telnet 192.168.1.1` → `Password: cisco` → `Switch>` (**user EXEC** reached) → `en` → **`% No password set.`** (no enable password yet).

### Task 3 — Telnet with privileged access
Add: `Switch(config)# enable password cs` (or `enable secret cs`).
PC: `telnet 192.168.1.1` → `cisco` → `en` → `cs` → `Switch#` → `config t` → `Switch(config)#`.
**Why two authentication steps?** (answer in §4 above.)

### Task 4 — SSH instead of Telnet (the "Packet Analysis in Cisco" header in the sheet)
Apply: hostname, domain, local username/password, RSA keys, VTY lines, **local authentication**, **SSH-only** access:
```
Switch(config)# hostname SW
SW(config)# ip domain name cnlab.com
SW(config)# username admin secret admin123
SW(config)# crypto key generate rsa          ← 1024
SW(config)# ip ssh version 2
SW(config)# line vty 0 15
SW(config-line)# login local
SW(config-line)# transport input ssh
SW(config-line)# end
```
PC: `ssh -l admin 192.168.1.1` → `admin123` → `SW>`.
*(Packet-analysis angle: in Simulation mode filter **SSH/TCP** — destination port **22**, payload encrypted; with Telnet filter **TELNET** — port **23**, text readable.)*

### Task 5 — Both Telnet and SSH; ≥2 PCs + 1 switch
- **Topology:** 1 switch + PC1 `192.168.1.2`, PC2 `192.168.1.3` (+ optional PC3), switch VLAN 1 `192.168.1.1`.
- **Config allowing both protocols:**
```
hostname SW
ip domain name cnlab.com
username admin secret admin123
crypto key generate rsa            ! 1024
ip ssh version 2
enable secret cs
line vty 0 15
 password cisco                    ! used for Telnet if login is plain "login"
 login local                       ! use the local username admin / admin123 for BOTH
 transport input telnet ssh        ! allow both
```
- **PC1 Telnet:** `telnet 192.168.1.1` → log in.
- **PC2 SSH:** `ssh -l admin 192.168.1.1` → log in.

**Compare the configuration needed:**
- **Telnet:** VTY lines configured with authentication; transport set to telnet:
```
line vty 0 4
 login local          (or: password cisco + login)
 transport input telnet
```
- **SSH:** extra requirements → hostname, domain name, local user, RSA keys, SSH version; VTY set to ssh:
```
hostname SW
ip domain-name cnlab.com
username admin secret admin123
crypto key generate rsa
ip ssh version 2
line vty 0 4
 login local
 transport input ssh
```
**Which protocol is encrypted? → SSH.** **Why preferred?** Encrypts credentials/commands/data; Telnet is clear text. Comparison table is in §1.

### Task 6 — Secure remote administration (SSH only, individual credentials, Telnet blocked)
Steps:
1. **Management IP:** `interface vlan 1` → `ip address 192.168.1.1 255.255.255.0` → `no shutdown`.
2. **Local admin account:** `username admin secret admin123`.
3. **Configure SSH:** `hostname SW`, `ip domain name cnlab.com`, `crypto key generate rsa` (1024), `ip ssh version 2`.
4. **VTY lines:** `line vty 0 15` → `login local` (uses **individual** accounts).
5. **Permit SSH / prevent Telnet:** `transport input ssh` (this is what blocks Telnet).
6. **Test SSH works:** PC `ssh -l admin 192.168.1.1` → password → prompt ✔.
7. **Test Telnet is rejected:** PC `telnet 192.168.1.1` → connection refused / closed by foreign host — **no login prompt** ✔.

Full block = §5C but with `transport input ssh` only (no `password cisco` line needed).

---

## 7. SAVE, VERIFY, RESET CHEAT
| Need | Command / action |
|---|---|
| Save config | `copy running-config startup-config` (or `write`) |
| See config | `show running-config` |
| See saved config | `show startup-config` |
| Remove one command | put `no` in front, e.g. `no enable password` |
| Remove Telnet/SSH config | `line vty 0 15` → `no password` / `no login` |
| Erase everything | `erase startup-config` → `reload` (or PT **Power Cycle Devices**) |
| Delete the RSA keys | `crypto key zeroize rsa` |

---

## 8. MISTAKES SEEN IN REAL SUBMISSIONS (avoid)
| Mistake | Result | Fix |
|---|---|---|
| Typed **`192,168.1.1`** (comma) | `% Invalid input detected at '^' marker.` | Use dots |
| `ip s` | `% Ambiguous command` | Type full `ip ssh version 2` |
| `crypto key generate rsa` before setting **hostname/domain** | `% Please define a domain-name first.` / uses default `Switch` | Set `hostname` and `ip domain name` first |
| `ip ssh version 2` with 512-bit keys | SSH v2 needs **≥ 768** bits | Generate **1024** |
| Used `login` but also `login local` confusion | Wrong password prompts | `login` = line password; `login local` = username+password |
| `transport input ssh` but trying Telnet | Expected rejection | That's correct behaviour |
| Telnet "closed by foreign host" immediately | No vty password/login | Add `password cisco` + `login` (or `login local` + username) |
| `% No password set.` on `en` | No enable password | `enable secret …` |
| Vlan1 stays **down** | No port up in VLAN 1 / forgot `no shutdown` | `no shutdown` + connect a PC, wait green |
| Pinging works but ssh doesn't | Keys/domain missing, or `transport input telnet` | Check `show ip ssh` and vty config |
