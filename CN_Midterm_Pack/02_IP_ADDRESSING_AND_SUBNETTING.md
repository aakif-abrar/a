# 02 — IP ADDRESSING (Lab 1 Tasks 3–9) — EVERY RULE + EVERY ANSWER

Your Lab 1 tasks use **CLASSFUL** addressing (no subnetting, default masks). If the question gives no mask, **use the class's default mask**.

---

## 1. IPv4 BASICS

- IPv4 address = **32 bits** = **4 octets** (bytes) written in decimal, separated by dots: `192.168.1.92`
- Each octet = 8 bits = value **0–255**.
- An address has two parts: **Network ID (network bits)** + **Host ID (host bits)**.
- **Subnet mask:** 1s = network bits, 0s = host bits.

### Binary place values (memorize)
```
128  64  32  16   8   4   2   1
```

### Decimal → binary (example 92)
```
92 = 64 + 16 + 8 + 4      → 0 1 0 1 1 1 0 0  = 01011100
```
### Binary → decimal (example 11000000)
```
128 + 64 = 192
```

---

## 2. IP CLASSES (Task 4) — look at the FIRST octet only

| Class | First octet range | Leading bits | Default mask | Network bits | Host bits | Use |
|---|---|---|---|---|---|---|
| **A** | **0 – 127** | `0` | **255.0.0.0** (/8) | 8 | 24 | Huge networks. **127.x.x.x = loopback** (reserved for testing) |
| **B** | **128 – 191** | `10` | **255.255.0.0** (/16) | 16 | 16 | Medium networks |
| **C** | **192 – 223** | `110` | **255.255.255.0** (/24) | 24 | 8 | Small networks |
| **D** | **224 – 239** | `1110` | – | – | – | **Multicast** |
| **E** | **240 – 255** | `1111` | – | – | – | **Experimental / research** |

```
Class A   N . H . H . H
Class B   N . N . H . H
Class C   N . N . N . H
```

### PRIVATE ADDRESS SPACE (not routable on the Internet)
| Class | Private range |
|---|---|
| A | `10.0.0.0` – `10.255.255.255` |
| B | `172.16.0.0` – `172.31.255.255` |
| C | `192.168.0.0` – `192.168.255.255` |

Special: `127.0.0.1` = loopback (this computer). `169.254.x.x` = APIPA (DHCP failed). `0.0.0.0` = "unknown / this host".

---

## 3. THE 6 FORMULAS (classful)

For an IP address: find class → default mask → keep network octets, zero the host octets.

| Item | How to get it |
|---|---|
| **Network ID** | Host bits all **0** |
| **Directed broadcast** | Host bits all **1** (broadcast to ONE network) |
| **Limited broadcast** | Always **255.255.255.255** (broadcast to local network only; routers never forward it) |
| **First valid host** | Network ID + 1 (host bits = …0001) |
| **Second valid host** | Network ID + 2 |
| **Last valid host** | Broadcast − 1 (host bits = …1110) |
| **Host ID** (the host part alone) | Network bits zeroed, host bits kept |
| **Number of hosts** | **2^(host bits) − 2** (A: 16,777,214 · B: 65,534 · C: 254) |

**Quick rule by class:**
- Class A: Network ID = `X.0.0.0`, broadcast = `X.255.255.255`, hosts = `X.0.0.1 … X.255.255.254`
- Class B: Network ID = `X.Y.0.0`, broadcast = `X.Y.255.255`
- Class C: Network ID = `X.Y.Z.0`, broadcast = `X.Y.Z.255`

---

## 4. TASK 3 — NETWORK ID & BROADCAST (ANSWERS)

| IP Address | Class | Network ID | Limited Broadcast | Directed Broadcast |
|---|---|---|---|---|
| 10.0.0.25 | A | 10.0.0.0 | 255.255.255.255 | 10.255.255.255 |
| 192.168.1.100 | C | 192.168.1.0 | 255.255.255.255 | 192.168.1.255 |
| 172.16.5.50 | B | 172.16.0.0 | 255.255.255.255 | 172.16.255.255 |
| 192.168.0.200 | C | 192.168.0.0 | 255.255.255.255 | 192.168.0.255 |
| 150.25.1.10 | B | 150.25.0.0 | 255.255.255.255 | 150.25.255.255 |
| 10.1.2.3 | A | 10.0.0.0 | 255.255.255.255 | 10.255.255.255 |
| 192.168.10.255 | C | 192.168.10.0 | 255.255.255.255 | 192.168.10.255 *(this IP **is** the broadcast address)* |
| 172.31.255.255 | B | 172.31.0.0 | 255.255.255.255 | 172.31.255.255 *(this IP **is** the broadcast address)* |
| 128.0.0.1 | B | 128.0.0.0 | 255.255.255.255 | 128.0.255.255 |
| 192.0.2.15 | C | 192.0.2.0 | 255.255.255.255 | 192.0.2.255 |

---

## 5. TASK 4 — IP CLASSES (ANSWERS)

| # | IP | Class | # | IP | Class |
|---|---|---|---|---|---|
| 1 | 192.168.1.1 | **C** | 11 | 248.0.0.5 | **E** |
| 2 | 10.0.0.1 | **A** | 12 | 11.0.0.50 | **A** |
| 3 | 224.0.0.5 | **D** | 13 | 192.0.2.10 | **C** |
| 4 | 172.16.5.10 | **B** | 14 | 224.5.5.5 | **D** |
| 5 | 240.0.0.1 | **E** | 15 | 128.50.10.25 | **B** |
| 6 | 128.1.0.10 | **B** | 16 | 10.10.10.1 | **A** |
| 7 | 192.168.0.100 | **C** | 17 | 172.20.1.100 | **B** |
| 8 | 50.0.0.25 | **A** | 18 | 192.168.5.5 | **C** |
| 9 | 172.31.255.254 | **B** | 19 | 240.5.5.5 | **E** |
| 10 | 230.1.1.1 | **D** | 20 | 1.1.1.1 | **A** |

---

## 6. TASK 5 — NETWORK BITS vs HOST BITS (ANSWERS)

(Yellow = network part, Green = host part. Write like `[network].[host]`.)

| # | IP | Class | Network bits (yellow) | Host bits (green) |
|---|---|---|---|---|
| 1 | 10.0.0.1 | A | **10** | 0.0.1 |
| 2 | 192.168.1.1 | C | **192.168.1** | 1 |
| 3 | 128.16.5.200 | B | **128.16** | 5.200 |
| 4 | 50.25.50.100 | A | **50** | 25.50.100 |
| 5 | 172.31.255.255 | B | **172.31** | 255.255 |
| 6 | 198.51.100.10 | C | **198.51.100** | 10 |
| 7 | 193.0.0.100 | C | **193.0.0** | 100 |
| 8 | 100.75.200.25 | A | **100** | 75.200.25 |
| 9 | 150.200.100.50 | B | **150.200** | 100.50 |
| 10 | 192.168.10.25 | C | **192.168.10** | 25 |

Bit counts: Class A = 8 net + 24 host · Class B = 16 + 16 · Class C = 24 + 8.

---

## 7. TASK 6 — DEFAULT SUBNET MASKS (ANSWERS)

| # | IP | Class | Mask | # | IP | Class | Mask |
|---|---|---|---|---|---|---|---|
| 1 | 192.168.0.15 | C | 255.255.255.0 | 6 | 192.168.10.50 | C | 255.255.255.0 |
| 2 | 10.1.2.25 | A | 255.0.0.0 | 7 | 150.100.50.200 | B | 255.255.0.0 |
| 3 | 172.16.5.100 | B | 255.255.0.0 | 8 | 128.25.30.10 | B | 255.255.0.0 |
| 4 | 198.51.100.75 | C | 255.255.255.0 | 9 | 10.25.35.45 | A | 255.0.0.0 |
| 5 | 203.0.113.10 | C | 255.255.255.0 | 10 | 172.31.0.200 | B | 255.255.0.0 |

---

## 8. TASK 7 — NETWORK ID & HOST ID FROM MASK (ANSWERS)

**Method:** AND the IP with the mask. Where mask octet = 255 → copy IP octet. Where mask octet = 0 → write 0. **Host ID** = the opposite (zero the network octets, keep the host octets).

| # | IP | Mask | Network ID | Host ID |
|---|---|---|---|---|
| 1 | 10.0.0.1 | 255.0.0.0 | 10.0.0.0 | 0.0.0.1 |
| 2 | 172.16.5.10 | 255.255.0.0 | 172.16.0.0 | 0.0.5.10 |
| 3 | 192.168.1.100 | 255.255.255.0 | 192.168.1.0 | 0.0.0.100 |
| 4 | 128.10.20.30 | 255.255.0.0 | 128.10.0.0 | 0.0.20.30 |
| 5 | 11.0.0.25 | 255.0.0.0 | 11.0.0.0 | 0.0.0.25 |
| 6 | 150.25.50.100 | 255.255.0.0 | 150.25.0.0 | 0.0.50.100 |
| 7 | 192.168.10.255 | 255.255.255.0 | 192.168.10.0 | 0.0.0.255 |
| 8 | 50.100.0.1 | 255.0.0.0 | 50.0.0.0 | 0.100.0.1 |
| 9 | 172.31.255.255 | 255.255.0.0 | 172.31.0.0 | 0.0.255.255 |
| 10 | 100.100.100.100 | 255.0.0.0 | 100.0.0.0 | 0.100.100.100 |

Binary AND example (row 3, last octet): `100 & 0 = 0`. (Last octet: `01100100 AND 00000000 = 00000000`.)

---

## 9. TASK 8 — NUMBER SYSTEMS & IPv6 (ANSWERS)

### (a) Binary → decimal → hex
`11000000.10101000.00000001.01011100`

| Octet | Binary | Decimal | Hex |
|---|---|---|---|
| 1 | 11000000 | 128+64 = **192** | **C0** |
| 2 | 10101000 | 128+32+8 = **168** | **A8** |
| 3 | 00000001 | **1** | **01** |
| 4 | 01011100 | 64+16+8+4 = **92** | **5C** |

- **Decimal: `192.168.1.92`**
- **Hex: `C0.A8.01.5C`** (or `C0A8015C`)

Hex quick table: `0-9` then `A=10 B=11 C=12 D=13 E=14 F=15`. Split a byte into two 4-bit halves: `1100 0000` → `C 0`; `1010 1000` → `A 8`; `0101 1100` → `5 C`.

### (b) IPv6 shortening
**IPv6** = **128 bits**, 8 groups of 4 hex digits separated by `:`.

**Two rules:**
1. Drop **leading zeros** in each group (`0db8` → `db8`, `0042` → `42`, `0000` → `0`).
2. Replace **one** run of consecutive all-zero groups with `::` (only **once**; choose the longest run).

| Full | Short |
|---|---|
| `2001:0db8:0000:0000:0000:ff00:0042:8329` | **`2001:db8::ff00:42:8329`** |
| `2001:0db8:85a3:0000:0000:8a2e:0370:7334` | **`2001:db8:85a3::8a2e:370:7334`** |

Steps for the first: drop leading zeros → `2001:db8:0:0:0:ff00:42:8329` → three zero groups → `::` → `2001:db8::ff00:42:8329`.

---

## 10. TASK 9 — SECOND VALID HOST & LAST VALID HOST (ANSWERS)

Rule: **Second valid host = Network ID + 2**, **Last valid host = Broadcast − 1**.

| # | IP | Class | Network ID | Second valid host | Directed broadcast | Last valid host |
|---|---|---|---|---|---|---|
| 1 | 10.15.30.45 | A | 10.0.0.0 | **10.0.0.2** | 10.255.255.255 | **10.255.255.254** |
| 2 | 172.30.100.50 | B | 172.30.0.0 | **172.30.0.2** | 172.30.255.255 | **172.30.255.254** |
| 3 | 192.168.5.75 | C | 192.168.5.0 | **192.168.5.2** | 192.168.5.255 | **192.168.5.254** |
| 4 | 8.20.40.60 | A | 8.0.0.0 | **8.0.0.2** | 8.255.255.255 | **8.255.255.254** |
| 5 | 192.0.2.150 | C | 192.0.2.0 | **192.0.2.2** | 192.0.2.255 | **192.0.2.254** |

(First valid host = Network ID + 1, e.g. `10.0.0.1`.)

---

## 11. BONUS — SUBNETTING IN 60 SECONDS (in case a question uses /26 etc.)

**CIDR notation:** `/n` = n ones in the mask. `/24 = 255.255.255.0`, `/16 = 255.255.0.0`, `/8 = 255.0.0.0`.

Mask octet values (memorize):

| Ones in octet | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Value | 128 | 192 | 224 | 240 | 248 | 252 | 254 | 255 |

| CIDR | Mask | Block size (in the interesting octet) | Hosts/subnet |
|---|---|---|---|
| /25 | 255.255.255.128 | 128 | 126 |
| /26 | 255.255.255.192 | 64 | 62 |
| /27 | 255.255.255.224 | 32 | 30 |
| /28 | 255.255.255.240 | 16 | 14 |
| /29 | 255.255.255.248 | 8 | 6 |
| /30 | 255.255.255.252 | 4 | 2 |

**Steps** for `192.168.1.100/26`:
1. Block size = 256 − 192 = **64** → subnets start at 0, 64, 128, 192.
2. 100 falls in the 64–127 block → **Network = 192.168.1.64**, **Broadcast = 192.168.1.127**.
3. **Hosts = 192.168.1.65 – 192.168.1.126** (62 hosts).

**Subnets from borrowed bits:** `number of subnets = 2^(borrowed bits)`, `hosts = 2^(remaining host bits) − 2`.

---

## 12. SELF-CHECK SCRIPT (optional — run on any laptop with Python to verify answers)

```python
import ipaddress
ip = "172.16.5.50/16"            # change me
n = ipaddress.ip_interface(ip).network
print("Network ID :", n.network_address)
print("Broadcast  :", n.broadcast_address)
print("Netmask    :", n.netmask)
hosts = list(n.hosts())
print("First host :", hosts[0], "| Second:", hosts[1], "| Last:", hosts[-1])
print("Usable     :", len(hosts))
```
