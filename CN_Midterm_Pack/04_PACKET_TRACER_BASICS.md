# 04 — CISCO PACKET TRACER FROM ZERO (Lab 2 — every click)

**Packet Tracer (PT)** = Cisco's network **simulator**. Shows protocols in **Real-Time** or **Simulation** mode: Layer 2 (Ethernet, PPP), Layer 3 (IP, ICMP, ARP), Layer 4 (TCP, UDP), and routing protocols. Files are saved as **`.pkt`**.

---

## 0. THE SCREEN (know where things are)

```
┌──────────────────────────────────────────────────────────────────┐
│ File Edit Options View Tools Extensions Help          (menu bar)  │
├────┬─────────────────────────────────────────────────────────────┤
│tool│  Logical workspace  (the big white area = YOUR TOPOLOGY)     │
│bar │                                                              │
│(right side: Select, Move, Note, DELETE (X), Inspect,              │
│ ENVELOPE = "Add Simple PDU", "Add Complex PDU")                   │
├────┴─────────────────────────────────────────────────────────────┤
│ Realtime / Simulation toggle  (bottom-right corner)               │
├──────────────────────────────────────────────────────────────────┤
│ BOTTOM-LEFT:  row 1 = device CATEGORIES                           │
│               row 2 = devices in the chosen category               │
│  [Network Devices][End Devices][Components][Connections][Misc]...  │
│  Power-cycle / fast-forward buttons are also bottom-left          │
│ BOTTOM-RIGHT: PDU List window (Fire, Last Status, Source, Dest)   │
└──────────────────────────────────────────────────────────────────┘
```
- **Network Devices** icon → sub-icons: **Routers, Switches, Hubs, Wireless, WAN emulation**.
- **End Devices** icon → PC, Laptop, Server, Printer, etc.
- **Connections** icon (lightning bolt) → cables.

---

## 1. STEP I – START PT
Open **Cisco Packet Tracer** from the Start menu / desktop icon. A blank workspace appears (login may be skipped: choose "Guest login" if asked — or close the sign-in).

## 2. STEP II/III – ADD HOSTS (END DEVICES)
1. Bottom-left, click **End Devices** (the little computer icon).
2. In the row to its right, **click once** on **Generic PC** (PC-PT). *(Laptop-PT or Server-PT as needed.)*
3. Move the mouse onto the white workspace → the cursor becomes a **"+"**.
4. **Click once** → the device is dropped. Repeat for every PC.
5. Tip: hold **Ctrl** while clicking the icon to drop many devices without re-selecting.
6. To rename: click the device name label under it and type, or Config tab → Settings → Display Name.

## 3. ADD A HUB OR SWITCH
1. Click **Network Devices** → **Hubs** (or **Switches**).
2. Click **Hub-PT** (generic hub) **or** a **2950-24 / 2960-24TT** switch.
3. Click on the workspace where you want it (below your PCs).

## 4. CABLES (STEP IV) — click the **Connections** (lightning bolt) icon
| Icon | Cable | Looks like | Use |
|---|---|---|---|
| ⚡ Automatically Choose | PT picks the cable | – | Quick, but may pick wrong; fine for exam if link lights go green |
| Light-blue wavy | **Console** | – | Admin access to a switch/router (not needed for labs) |
| **Solid black** | **Copper Straight-Through** | solid line | **Different devices**: PC–switch, PC–hub, router–switch |
| **Dashed black** | **Copper Cross-over** | dashed line | **Same devices**: PC–PC, switch–switch, hub–switch, PC–router, router–server |
| Orange | Fiber | – | – |
| Red zig-zag | Serial DCE/DTE | – | router–router WAN |

### Connecting PC to a hub/switch (do this exactly)
1. Click **Connections** → click **Copper Straight-through** (solid black).
2. **Click once on PC0** → a port menu pops up → choose **FastEthernet0** (a.k.a. `Fa0`).
3. **Drag** the cursor to the hub/switch and **click once** on it → choose a port (**Port 0** on a hub, **FastEthernet0/1** on a switch). *Which port you pick doesn't matter.*
4. Repeat for every device.
5. To cancel a cable mid-way: **Esc** or right-click.

### Link lights (read them like a pro)
| Light on the cable end | Meaning |
|---|---|
| 🟢 **Green triangle** | Link UP and working (forwarding) |
| 🟠 **Amber/orange** | **Switch port is in STP listening/learning/BLOCKING**. Wait ~30 s; it turns green. A permanently amber port in a looped topology = **STP blocked it on purpose** |
| 🔴 **Red** | Link DOWN: wrong cable type, port shutdown, or device off |
| none | Device powered off |

Hover the mouse over a light to see the port name (`Fa` = FastEthernet 100 Mbps).

---

## 5. STEP V – STATIC IP + MASK ON A PC (THE #1 THING YOU MUST DO)

**Method A (Desktop tab — easiest and used in Labs 4, 5, 6):**
1. **Click the PC** (single click) → a window opens.
2. Click the **Desktop** tab.
3. Click **IP Configuration**.
4. Select **Static** (radio button).
5. Type:
   - **IPv4 Address** → e.g. `192.168.1.10`
   - **Subnet Mask** → press **Tab**; it auto-fills the class default (e.g. `255.255.255.0`) → correct it if needed
   - **Default Gateway** → router's interface IP (leave empty if there's no router)
   - **DNS Server** → DNS server IP (leave empty if none)
6. Close the window with the **X** (changes save automatically).

**Method B (Config tab — Lab 2 manual):**
1. Click PC → **Config** tab → left panel **FastEthernet0** (INTERFACE section).
2. Type IP Address and Subnet Mask in the **IP Configuration** box (it's already on *Static* by default).
3. The **Settings** option (GLOBAL section) holds **Display Name, Gateway, DNS Server**.
4. Bandwidth/Duplex default to **Auto** (hub → Half duplex, switch → Full duplex, 100 Mbps if the port supports it).

**Verify it:** hover the mouse over the PC (arrow tool) → a tooltip shows IP, mask, gateway, MAC. Or PC → Desktop → Command Prompt → `ipconfig`.

**Lab 2 manual sample:** PC0 = `172.16.1.10`, mask `255.255.0.0`, (optional) gateway `172.16.1.1`, DNS `172.16.1.100`.

### Rule to remember
**Two PCs talk directly only if their IP addresses are in the SAME network** (same network ID after applying the mask).
- `192.168.1.10 /24` and `192.168.1.11 /24` → same network ✅
- `192.168.1.10 /24` and `192.168.2.100 /24` → **different** networks ❌ (need a router)

---

## 6. STEP VII – JOINING DEVICES TO EACH OTHER

| Link | Cable | Ports (examples from manual) |
|---|---|---|
| Hub0 ↔ Switch0 | **Crossover (dashed)** | Hub **Port 5** ↔ Switch **FastEthernet0/4** |
| PC ↔ PC | **Crossover** | Fa0 ↔ Fa0 |
| Switch ↔ Switch | **Crossover** (manual) | Fa0/x ↔ Fa0/y |

Hub link light turns green at once. Switch link light starts **amber** → **green** after STP converges (~30 s).

---

## 7. STEP VIII – VERIFY CONNECTIVITY IN **REALTIME** MODE (PDU)

1. Make sure the bottom-right toggle says **Realtime** (not Simulation).
2. Right toolbar → click the **closed envelope** icon = **Add Simple PDU** (tooltip: "Add Simple PDU (P)"; shortcut **P**).
3. **Click source PC (PC0)**, then **click destination PC (PC3)**.
4. Look at the **PDU List Window** (bottom-right): **Last Status = Successful** (green) ✔ or **Failed** (red) ✘.
5. The first PDU may show *Failed*/timeout because of the **ARP** learning; fire it again (**Fire** column in PDU list) and it succeeds.

**Command-line alternative (more reliable/more marks):** PC → Desktop → **Command Prompt**:
```
C:\> ping 192.168.1.11
```
Expected:
```
Reply from 192.168.1.11: bytes=32 time=2ms TTL=128
...
Packets: Sent = 4, Received = 4, Lost = 0 (0% loss)
```
The first line often says `Request timed out.` then 3 replies (= 25 % loss) — that is **ARP**, normal.

## 8. STEP IX – RESET THE NETWORK (do this before every new test)
1. In the PDU List window (bottom right) click **Delete** (deletes scenario PDUs).
2. Bottom-left corner click **Power Cycle Devices** → confirm **Yes** (clears ARP tables, MAC tables, restarts everything).
3. **Wait for STP**: switch ports amber → green (~30 s). Use the **fast-forward** (>>) button next to the clock to speed it up.

## 9. STEP X – SIMULATION MODE (see packets move)
1. Click **Simulation** (bottom-right toggle, stopwatch icon). A **Simulation Panel** opens with an Event List.
2. Click **Edit Filters** → click **Show All/None** to deselect everything → tick only **ICMP** (or ARP, HTTP, DNS, DHCP, SMTP, POP3, FTP, TCP, UDP as the question needs).
3. Add Simple PDU (envelope) → click PC0 → click PC3.
4. Click **Capture / Forward** (play-step button) repeatedly. Watch the envelopes move between PC → hub/switch → PC. Continue until the PDU List shows **Successful**.
5. **Click any envelope/row** in Event List → **PDU Information** window:
   - **OSI Model** tab: shows what each layer (7→1) did at that device ("In Layers / Out Layers").
   - **Inbound PDU Details / Outbound PDU Details**: header fields (MAC addresses, IP header, TCP/UDP ports, ICMP type).
6. **Clear Event List** (or **Reset Simulation**) when finished.

### What you should describe for a ping between two PCs on a switch (Lab 2 Task 3 answer)
1. **ARP Request** (broadcast `FFFF.FFFF.FFFF`): "Who has 192.168.1.6?" — the source doesn't know the destination MAC.
2. **Switch floods** the ARP frame out of all ports except the incoming one (unknown/broadcast).
3. **ARP Reply** (unicast) from the target PC with its MAC; the switch **learns** both MACs.
4. **ICMP Echo Request** goes **unicast** via the switch's MAC table to the destination.
5. **ICMP Echo Reply** comes back; PDU status = **Successful**.

## 10. STEP XI – SAVE
**File → Save As…** → choose a folder → name e.g. `Lab2_Task1_YourName.pkt` → **Save**. (Ctrl+S after the first time.) Submit the `.pkt` if the question says so.

## 11. STEP VI – DELETE A DEVICE OR LINK
Right toolbar → **Delete** (red X) → click the device/cable. (Or select and press **Delete** key.)

---

## 12. HUB vs SWITCH IN PT (what to observe for Lab 2 Task 5)

**Build:** 10 PCs (2 per switch) + 5 switches (or hubs) joined in a **ring** (5-sided).
```
              PC2   PC9
                \   /
                Switch4
               /       \
   PC7─Switch0           Switch3─PC8
   PC0─/    \           /     \─PC1
          Switch1══════Switch2
         /     \       /     \
       PC3     PC5   PC6     PC4
```
**With HUBS in a ring:** hubs repeat every signal out all ports (Layer 1 flooding). They can't stop loops → **endless broadcast/collisions**, network stalls. All PCs get every frame; non-destination PCs drop it.

**With SWITCHES in a ring:** Layer-2 switches keep a **MAC address table**; unknown/broadcast frames are flooded **once**; learned MACs are forwarded to the right port only. **STP (Spanning Tree Protocol)** elects a **Root Bridge** and puts **one redundant link in BLOCKING state** → shown as an **amber/orange** light. This prevents loops/broadcast storms.

**Blocked-link question (answer):** A PDU between two PCs that are neighbours across the blocked link does **not** take the short direct path; it goes the **long way around** the ring through the forwarding links. The blocked link only becomes active (turns green) if another link in the ring fails — that gives **redundancy without loops**.

---

## 13. LAB 2 TASK-BY-TASK CHEAT (full solutions also in file 13)

### Task 1 — Two offices, two PCs (direct link)
- **Devices:** 2 PCs (NICs built in). **Cable:** **Copper Cross-over** (same device type).
- **Build:** PC-A Fa0 ⟷ PC-B Fa0 with crossover.
- **IPs asked:** A = `192.168.1.10/24`, B = `192.168.2.100/24`.
- **Result: ping FAILS** — different networks (`192.168.1.0` vs `192.168.2.0`), no router/gateway; PC-A sees destination isn't local and has nowhere to send.
- **Fix:** put both on the **same network**, e.g. B = `192.168.1.11` (mask `255.255.255.0`) → ping works, PDU **Successful** in both Real-time and Simulation.

### Task 2 — Bus / Ring / Star for Ahmed (6 PCs)
See file 01 §2 (11/12/6 cables; star recommended). All PCs in one subnet (e.g. `192.168.1.0/24`).

### Task 3 — CS building, 4 labs × 2 PCs
- **Design:** 1 switch per lab (4 switches) + all PCs to their lab switch (straight) + switches joined **in a line or to a central switch** (crossover/straight). One subnet `192.168.1.0/24`.
- **Addressing table:** Lab1 PC1 `.1`, PC2 `.2`; Lab2 `.3`, `.4`; Lab3 `.5`, `.6`; Lab4 `.7`, `.8`; mask `255.255.255.0`.
- **Verify:** same-lab ping, cross-lab ping, PDUs; describe one in Simulation mode (ARP → flood → reply → ICMP).

### Task 4 — DHCP lab network (4 labs, ≥4 PCs each, instructor/assistant static)
See file 06. Staff PCs: static (`.10`–`.17` in the student answer). Student PCs: DHCP (`.100`+). 8.8.8.8 and google.com **fail** (no router, no DNS).

### Task 5 — 10 end devices + 5 networking devices in a ring
Hub version vs switch version (above).
