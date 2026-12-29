# 06 — Computer Networks & Network Security  (Syllabus Ch 5)  🔴  *(Day 4 morning)*

> Covers: OSI/TCP-IP, physical → application layer, topologies, devices, media, IP addressing & subnetting, CSMA/CD, routing, TCP/UDP, email/web protocols, security (crypto, firewalls, VPN, SSL).
> 🔴 = high-yield fact (very likely to appear). 🎯 = NEC-favourite fact (appeared in official model paper). ⚡ = exam-trick one-liner.
> 🔴 **This chapter is HIGH priority — heavy MCQ counts. Do it first on Day 4 morning.**

---

## 🔴 TOP 10 MOST-TESTED FACTS IN THIS CHAPTER (memorise first!)

1. **OSI = 7 layers:** Physical, Data Link, Network, Transport, Session, Presentation, Application. Mnemonic (top→bottom): **A**ll **P**eople **S**eem **T**o **N**eed **D**ata **P**rocessing. 🔴 PDU names: Transport = **segment**, Network = **packet**, Data Link = **frame**, Physical = **bit**.
2. **Where each protocol lives:** HTTP/SMTP/FTP/DNS = **Application**; TCP/UDP = **Transport**; IP/ICMP = **Network**; Ethernet/PPP = **Data Link**; cables/hub signalling = **Physical**. 🔴 NEC asks "which layer is X?" — nail this mapping.
3. **TCP = reliable, connection-oriented, ordered, retransmits (slow); UDP = connectionless, unreliable, no ordering (fast).** Web/FTP/email → TCP; video/VoIP/DNS/games → UDP. 🔴
4. **Ports 🔴:** 21 = FTP control (20 = data), 22 = SSH, 23 = Telnet, **25 = SMTP (send email)**, **53 = DNS**, 69 = TFTP, **80 = HTTP**, 110 = POP3, 123 = NTP, 143 = IMAP, **443 = HTTPS**.
5. **Direction one-liners 🔴:** **DNS = name → IP** (with caching); **DHCP = auto-assigns IPs**; **ARP = IP → MAC on a LAN**; **ICMP = ping/traceroute diagnostics**.
6. **IP classes 🔴:** Class A 1–126 (default mask 255.0.0.0, /8), Class B 128–191 (255.255.0.0, /16), Class C 192–223 (255.255.255.0, /24). Private blocks (10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16) share one public IP via **NAT**.
7. **Topology failure behaviour 🔴:** **Star** — one hub failure kills the WHOLE network; **Bus/Ring** — one cable break can segment everything; **Mesh** — most robust (multiple paths) but costliest wiring.
8. **Devices 🔴:** **Hub = dumb, repeats to ALL ports** (L1); **Switch = smart, learns MAC addresses, forwards only to the right port** (L2); **Router = connects DIFFERENT networks using IP** (L3); Gateway = works at all layers (L4+).
9. **IPv4 is 32-bit → address exhaustion → IPv6 is 128-bit.** 🔴 "Why IPv6?" = IPv4 ran out of addresses.
10. **Crypto 🔴:** symmetric = SAME key, fast (AES); asymmetric = public/private pair, slower (RSA); hash = one-way, fixed-length, integrity (SHA-256); **digital signature = sign with PRIVATE key, verify with PUBLIC key**. Bonus NEC facts: **CSMA/CD min frame = bandwidth × 2 × propagation delay**; **"encryption firewall" is NOT a firewall type**.

---

## 0. Why Do Networks Exist?

**What is this, really?** A computer alone is an island. Networks let computers *share* things — files, printers, data, the internet itself. Everything in this chapter answers three questions: how computers are physically connected (topology, media, devices), how data is packaged and delivered (OSI layers, IP, TCP/UDP), and how it's kept secret and safe (security).

### The four sizes of network (intuition)

| Network | Size / reach | Everyday example |
|---------|-------------|------------------|
| **PAN** (Personal Area) | ~10 m, around YOUR body | Bluetooth phone ↔ earbuds |
| **LAN** (Local Area) | one building/room | office Wi-Fi, home Wi-Fi |
| **MAN** (Metropolitan) | one CITY | city cable-TV network, bank branches across a city |
| **WAN** (Wide Area) | countries/world | **the Internet** — the biggest WAN |

⚡ Size ladder to memorise: **PAN < LAN < MAN < WAN** (body < building < city < world). NEC loves "Bluetooth belongs to which PAN/LAN?" → **PAN**.

### Client–server vs peer-to-peer

- **Client–server:** one machine *serves* (web server, file server), many *clients* ask. Central, easy to manage — the internet's default shape.
- **Peer-to-peer (P2P):** every machine is BOTH client and server — no central boss (BitTorrent, file sharing). Cheaper to grow, harder to manage.

⚡ One-liner: **"Client-server = you ask, it answers. P2P = everyone is both."**

- **Circuit switching** (dedicated path for the whole call — old telephone) vs **packet switching** (data chopped into packets, each routed independently — the internet).
- **Unicast** (one → one), **multicast** (one → many selected), **broadcast** (one → EVERYONE), **anycast** (one → nearest of many).
- **Bandwidth** (capacity, bps) vs **throughput** (actual achieved rate) vs **latency** (delay) vs **jitter** (variation in delay) vs **packet loss**.

### Topologies 🔴 — pros, cons, failure behaviour

**What is this, really?** "Topology" = the *shape* of who is plugged into whom. The exam tests what happens when ONE link or device fails in each shape.

| Shape | Picture | Pros | Cons | Failure behaviour 🔴 |
|-------|---------|------|------|---------------------|
| **Bus** | all machines tap ONE shared cable | cheap, simple | collisions; hard to troubleshoot | **ONE break in the backbone = whole network segments** 🔴 |
| **Star** | every machine plugs into a central hub/switch | easy to add machines; one machine can fail alone | depends on the centre | **hub/switch fails = ENTIRE network dies** 🔴 (most-tested!) |
| **Ring** | machines form a closed circle, token passes | orderly access (no collisions) | each hop adds delay | **one break can kill the ring** (unless dual-ring) |
| **Mesh** | many nodes linked to many others | **most robust** — alternate paths exist | expensive wiring, complex | very hard to fail (a link break just reroutes) 🔴 |

⚡ Exam trick: "Which topology's failure is MOST catastrophic?" → **Star (hub failure)**. "Which is most reliable?" → **Mesh**.

- **Tree** = stars stacked hierarchically; **point-to-point** = direct link between two machines only.

## 1. Network Concepts & Models

(Network types PAN/LAN/MAN/WAN, topologies, client-server vs P2P, switching, and performance terms are all covered in §0 above — nothing removed, just reorganised for clarity.)

### OSI Model (7 layers) — memorise order & function

**What is this, really?** The OSI model is the world's agreed "division of labour" for networking: every job in sending data from computer A to B is assigned to one of 7 layers, and each layer only talks to the layer directly above/below it. Why bother? So a cable guy, a router engineer, and a web developer can all say "layer 4" and mean the same thing. **Encapsulation** = each layer wraps the data with its own header as it goes DOWN (application → physical); **decapsulation** = unwrap at the receiver going UP.
| # | Layer | Function | Example protocol/device |
|---|-------|----------|-------------------------|
| 7 | **Application** | user services | HTTP, SMTP, FTP, DNS |
| 6 | **Presentation** | formatting, encryption, compression | SSL/TLS (often), JPEG, ASCII |
| 5 | **Session** | sessions, checkpoints | NetBIOS, RPC |
| 4 | **Transport** | end-to-end, reliability, ports | **TCP, UDP** |
| 3 | **Network** | addressing, routing | **IP, ICMP**; routers |
| 2 | **Data Link** | framing, MAC, error detect | **PPP, Ethernet (MAC)**, switches |
| 1 | **Physical** | bits, cables, signals | **Ethernet (PHY)**, hubs, cables |

- Mnemonic (top→bottom): **A**ll **P**eople **S**eem **T**o **N**eed **D**ata **P**rocessing.
- **Encapsulation** (down): data→segment→packet→frame→bits; **decapsulation** (up).
- **PDU names 🔴:** Transport = **segment**, Network = **packet**, Data Link = **frame**, Physical = **bit**.

⚡ Layer-job one-liners: **L1 bits/cables · L2 frames/MAC · L3 addresses/routing (IP) · L4 end-to-end reliability (ports!) · L5 sessions · L6 encryption/formatting · L7 apps (HTTP etc.)**. If an MCQ names a protocol, first ask "which job?" then map to the layer.

### TCP/IP Model (4 or 5 layers) — how OSI maps onto it 🔴

**What is this, really?** The Internet actually runs on the simpler TCP/IP model: it merges OSI's top 3 layers (Session+Presentation+Application) into ONE "Application" layer, and bottom 2 (Physical+Data Link) into ONE "Link" layer. Exam trick: "HTTP is at which OSI layer?" → **Application**; "TCP?" → **Transport**; "IP?" → **Network (Internet)**; "Ethernet?" → **Link (and its PHY part = Physical)**.

| TCP/IP layer | What it does | OSI layers it swallows | Example protocols |
|--------------|--------------|------------------------|-------------------|
| **Application** | user services | 5+6+7 (Session, Presentation, Application) | HTTP, HTTPS, SMTP, FTP, DNS |
| **Transport** | end-to-end, ports, reliability | 4 | **TCP, UDP** |
| **Internet** | addressing, routing | 3 | **IP, ICMP** |
| **Network Access / Link** | frames, MAC, hardware | 1+2 | **Ethernet, PPP, Wi-Fi** |

⚡ One-liner: **TCP/IP's Application layer is fat — it eats OSI's top three.** If an option list includes "Session layer" for TCP/IP, that's wrong — TCP/IP has only 4.

## 2. Physical Layer  🎯

> 🎯 **NEC Q25:** "Which is an example of a **physical layer** protocol?" → **Ethernet** (option a). (Ethernet's PHY/signalling = layer 1; its MAC = layer 2. TCP = transport, HTTP = application, ISP = not a protocol.)

**What is this, really?** Layer 1 = the raw materials: the actual wire or radio wave that carries bits as signals. The exam's angle: which medium is fastest, which shrugs off interference, and which device belongs at this layer.

### Transmission media — speed & immunity one-liners 🔴

| Medium | Carries | Speed | Immunity | One-liner |
|--------|---------|-------|----------|-----------|
| **Twisted pair (UTP/STP)** | electrical signals in copper | medium (10–1000 Mbps, Cat5e/6) | shielded pair cancels some noise; short range | "the cheap LAN cable in your router" |
| **Coaxial** | electrical, thicker copper | medium | better shielding than UTP | "old TV cable — thicker, pricier than UTP" |
| **Fibre optic 🔴** | **LIGHT pulses in glass** | **HIGHEST — tens of Gbps, km+ distances** | **totally immune to EMI/lightning** (no electricity!) | "**light, fastest, longest, immune** — the answer to 'best medium'" |
| **Wireless** (radio/microwave/satellite/infrared) | EM waves | varies | weather/interference-sensitive; microwave needs **LOS** (line of sight); satellite = huge delay | "convenient but fragile; Wi-Fi/microwave/satellite" |

⚡ Exam trick: "Which is immune to electromagnetic interference?" → **fibre optic** (light, not electricity). "Which needs line of sight?" → **microwave**.

- **Guided media** (wired): twisted pair, coaxial, fibre. **Unguided** (wireless): radio, microwave (LOS), satellite, infrared.
- **Transmission impairments:** attenuation (signal gets weak with distance), distortion (shape changes), noise (thermal, impulse, crosstalk = one wire's signal leaking into another).
- **Multiplexing:** **FDM** (split by frequency), **TDM** (split by time slots), **CDM/WDM** (code / wavelength) — share one medium among many users.
- **Modulation:** ASK, FSK, PSK, QAM (digital); baseband vs broadband.

### Network devices — ONE table to memorise 🔴

**What is this, really?** Devices differ by *which layer they think at* and *how dumb/smart they are*:

| Device | Layer | What it does | Dumb or smart? |
|--------|-------|--------------|----------------|
| **Hub / Repeater** | **L1 (Physical)** | receives bits, blasts them out to **ALL ports** — no decisions | **DUMB** 🔴 (wastes bandwidth, collisions everywhere) |
| **Bridge** | L2 | joins two LAN segments, filters by MAC (only 2 segments) | semi-smart |
| **Switch 🔴** | **L2 (Data Link)** | **learns MAC addresses** (MAC table), forwards a frame ONLY to the port that needs it | **SMART** 🔴 |
| **Router 🔴** | **L3 (Network)** | connects **DIFFERENT networks** (LAN ↔ internet), forwards by **IP address**, picks best path | smart, routing tables |
| **Gateway** | **L4+ (all layers)** | translates between *completely different* protocols/networks (e.g., email gateways) | smartest 🔴 |

⚡ One-liner pair the exam loves: **"Hub = dumb, all ports; switch = smart, MAC table; router = IP, between networks."** Also: switch works on **MAC**, router works on **IP** — never swap.

## 3. Data Link Layer  🎯

> 🎯 **NEC Q26:** "PPP of the OSI model operates at…" → **Data link layer** (option b). PPP = Point-to-Point Protocol (dial-up/broadband links): framing, authentication (PAP/CHAP), LCP + NCP.

### Framing, error & flow control
- **Framing:** define frame boundaries (byte-stuffing, bit-stuffing, HDLC, PPP).
- **Error detection:** **parity** (1 bit, detects odd # errors), **CRC** (cyclic redundancy — strong, used in Ethernet), **checksum** (IP/TCP — **detects** but does **NOT correct** errors), Hamming code (detects & corrects 1 bit).
- **Flow control:** stop-and-wait, **sliding window** (Go-Back-N, Selective Repeat) — match sender/receiver speeds.
- **MAC (Media Access Control):** who transmits on a shared medium.

### CSMA/CD & minimum frame size  🎯 (VERIFIED — high-yield numeric)
- **CSMA/CD** = Carrier Sense Multiple Access / Collision Detection (classic Ethernet): sense → transmit → detect collision → jam → **back off** (random) → retry.
- To detect collisions, the frame must be long enough that the sender is still transmitting when the collision signal returns → **minimum frame size = bandwidth × round-trip (2 × propagation) time.**

**Formula:**  **L_min = Bandwidth × 2 × T_p**,  where T_p = distance / signal speed.

> 🎯 **NEC Q78 (worked):** CSMA/CD LAN, **1 Gbps**, cable **1 km**, signal speed **2×10⁵ km/s = 2×10⁸ m/s** → minimum frame size?
> - T_p = 1000 m / (2×10⁸ m/s) = **5 µs**
> - Round trip 2T_p = **10 µs**
> - L_min = 10⁹ bits/s × 10×10⁻⁶ s = **10,000 bits = 1,250 bytes** → **option (d) 10000.**
> **Method:** L_min = bandwidth × 2 × (distance/speed). (A 2.5 km variant → 25,000 bits.)

- **CSMA/CA** (Collision Avoidance) = used in **Wi-Fi (802.11)** (can't detect while transmitting → avoids instead).
- **ALOHA:** pure (random) & **slotted** (synchronised) — ~37% & ~37% efficiency.
- **Spanning Tree (STP):** prevents loops in switched networks. **VLAN:** logical segmentation.

## 4. Network Layer (IP & Routing)  🎯

> 🎯 **NEC Q27:** "Which is a type of **routing algorithm** used in the network layer?" → **"All of the above"** (option d): **link-state, distance-vector, and path-vector** are all routing algorithms.

### IP
- **IPv4:** 32-bit address (e.g., 192.168.1.1), dotted decimal; **IPv6:** 128-bit (hex, colon-separated).
- **Classes:** A (0–127 net), B (128–191), C (192–223), D (multicast 224–239), E (reserved).
- **Subnetting:** borrow host bits for subnet → subnet mask (e.g., /24 = 255.255.255.0). CIDR = variable-length masks.
- **IP addresses:** **public** (internet-routable) vs **private** (10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16 — use **NAT** to share one public IP).
- **NAT:** Network Address Translation (private → public). **DHCP:** dynamic IP assignment. **DNS:** domain name → IP.
- **ICMP:** error messages & diagnostics (**ping** = echo, **traceroute**).
- **ARP:** resolve **IP → MAC** on a LAN. **RARP:** MAC → IP.

#### IPv4 classes & default masks — worked 🔴

**What is this, really?** An IPv4 address splits into two halves: the **network part** (which neighbourhood you're in) and the **host part** (which house). The **default mask** says where the split is — 8, 16, or 24 ones. "How many hosts?" = 2^(host bits) − 2 (minus all-zeros = network address and all-ones = broadcast — the classic exam trap!).

| Class | First octet range | Default split | Default mask | Hosts per network 🔴 |
|-------|-------------------|---------------|--------------|---------------------|
| **A** | 1–126 (0–127 range) | 8 net + 24 host | **255.0.0.0 (/8)** | 2²⁴ − 2 ≈ **16.7 million** (huge) |
| **B** | 128–191 | 16 net + 16 host | **255.255.0.0 (/16)** | 2¹⁶ − 2 = **65,534** |
| **C** | 192–223 | 24 net + 8 host | **255.255.255.0 (/24)** | 2⁸ − 2 = **254** 🔴 (most-tested number!) |
| D | 224–239 | — | — | multicast only |
| E | 240–255 | — | — | reserved |

**Worked example 1 (Class C host count):** 192.168.1.0/24 — how many usable hosts?
- /24 → 24 network bits, host bits = 32 − 24 = **8**.
- Usable hosts = 2⁸ − 2 = 256 − 2 = **254**. (−2: first address .0 = network ID, last .255 = broadcast.)

**Worked example 2 (identify the class):** 172.16.30.5 — which class?
- First octet = 172 → falls in 128–191 → **Class B**. Default mask = 255.255.0.0.

⚡ One-liner: **"A is /8, B is /16, C is /24 — and C gives 254 hosts."** That 254 appears constantly in MCQs.

#### Subnetting — FULL worked example 🔴 (the NEC-style numeric)

**What is this, really?** Subnetting = slicing one network into smaller networks by *borrowing host bits as subnet bits*. Borrow n bits → **2ⁿ subnets**, each smaller. You don't change the IP — you just change the MASK.

**Task:** 192.168.1.0/24 → split into **2 subnets**. Give each subnet's mask, range, and usable hosts.

- Step 1 — how many bits to borrow? Need 2 subnets: 2ⁿ ≥ 2 → **n = 1** bit.
- Step 2 — new prefix: /24 + 1 = **/25** → mask = 255.255.255.**128** (the borrowed bit is worth 2⁷ = 128 in the 4th octet).
- Step 3 — remaining host bits: 32 − 25 = **7** → usable hosts per subnet = 2⁷ − 2 = 128 − 2 = **126**.
- Step 4 — block size = 256 − 128 = **128** (the mask's last octet tells you the step). Subnet boundaries: 0 and 128.

| Subnet | Network address | Usable host range 🔴 | Broadcast | Mask |
|--------|----------------|---------------------|-----------|------|
| **1st** | 192.168.1.**0** | 192.168.1.**1 – 192.168.1.126** | 192.168.1.**127** | /25 = 255.255.255.128 |
| **2nd** | 192.168.1.**128** | 192.168.1.**129 – 192.168.1.254** | 192.168.1.**255** | /25 = 255.255.255.128 |

**Pattern for ANY subnetting MCQ:**
1. subnets = 2^(borrowed bits); 2. hosts = 2^(host bits) − 2; 3. block size = 256 − (mask's changed octet); 4. network IDs are multiples of the block size; 5. broadcast = next network − 1; 6. usable range = network+1 … broadcast−1.

**Worked example (4 subnets):** 192.168.1.0/24 → 4 subnets? borrow 2 bits → /26 = 255.255.255.**192**, block = 64, hosts = 2⁶ − 2 = 62. Subnets: .0 (1–62, bcast 63), .64 (65–126, bcast 127), .128 (129–190, bcast 191), .192 (193–254, bcast 255).

> **Trap:** "How many HOSTS?" is always 2^h **− 2** (not 2^h); "how many SUBNETS?" is 2^n (no minus, in modern exam convention). Also 127 is a *broadcast* address, never a host.

#### NAT & IPv6 one-liners 🔴

- **NAT:** many private-IP devices share ONE public IP; the router rewrites source IP/port in the header on the way out (and back on the way in). ⚡ "Why does my phone show 192.168.x.x?" → **NAT/private addressing**.
- **IPv6 — why:** IPv4's 32 bits = ~4.3 billion addresses, and they RAN OUT. IPv6 = **128 bits** (340 undecillion) in hex, colon-separated. ⚡ **"Why IPv6? → IPv4 address exhaustion (32-bit)."** Also built-in: no NAT needed, auto-configuration, better security headers.

> 🎯 **NEC Q79:** "Which command views the **ARP cache** in Windows?" → **`arp -a`** (option b). (`ipconfig` = config, `ping` = connectivity, `netstat` = connections/ports.)

### Routing
> 🎯 **NEC (shared) Q79-style:** BGP peers share routing info when configured with the **`neighbor`** command → **option (c) "neighbor command."** (Same `peer`/`neighbor` statement defines a BGP peer.)

| Routing type | Algorithms / protocols | Notes |
|--------------|------------------------|-------|
| **Static** | manual | simple, no adaptivity |
| **Dynamic/Adaptive** | auto | adapts to topology |
| **Distance-vector** | **RIP** (hop count, max 15) | "bad-news" slow to converge; counts to infinity |
| **Link-state** | **OSPF** (Dijkstra) | full topology map, fast convergence |
| **Path-vector** | **BGP** | inter-AS (autonomous systems) |
| Hierarchical | | backbone + area design |

- **Metric:** hop count, cost, delay, bandwidth. **Convergence:** routers agreeing on topology.
- **Unicast routing** (one-to-one) vs **multicast** (one-to-many). **BGP** = inter-domain; **OSPF/EIGRP/RIP** = interior.
- **Split horizon, poison reverse:** avoid loops (distance-vector).

## 5. Transport Layer (TCP vs UDP)  🎯

**What is this, really?** Layer 3 (IP) gets a packet from anywhere to anywhere — like a postal system that just drops letters at addresses, with NO promise of arrival. Layer 4 asks "who *app* on the other end?" (ports!) and offers two service styles:
- **TCP = registered letter with receipt:** set up a connection first (3-way handshake), number every segment, wait for acknowledgements, RETRANSMIT what's lost, deliver IN ORDER. Guaranteed, but slower.
- **UDP = postcard:** just shout it out the door. No setup, no retransmission, no ordering — but minimal overhead and fast. Perfect when a late/correct packet is useless anyway (live video: a lost frame is better skipped than re-fetched).

> 🎯 **NEC Q28:** "Which protocol provides **error detection and correction** at the transport layer?" → **TCP** (option a). TCP = reliable, connection-oriented, error-checked (checksum + retransmission), ordered. UDP = no such guarantee.

⚡ When-which one-liner: **"Web, email, file transfer → TCP (must be exact). Video, voice (VoIP), DNS, games → UDP (must be fast)."** If an MCQ says "which is connectionless?" → **UDP**; "which guarantees delivery?" → **TCP**.

| Feature | **TCP** | **UDP** |
|---------|---------|---------|
| Connection | **connection-oriented** (3-way handshake) | **connectionless** |
| Reliability | **reliable** (ACK, retransmit, ordered) | **unreliable** (best-effort) |
| Error detection | checksum | checksum (optional) |
| Flow/congestion control | **yes** | no |
| Speed | slower | **faster, low latency** |
| Order | in-order | none |
| Use | HTTP, SMTP, FTP (need reliability) | DNS, VoIP, video/streaming, gaming |
| Header | 20 bytes | 8 bytes |

> 🎯 **NEC Q78 (shared):** "Which protocol provides **connectionless, unreliable** service?" → **UDP** (option b).

- **Port numbers:** identify applications. **Well-known 0–1023**; registered 1024–49151; dynamic 49152–65535.
- **Socket = (IP, port)** pair → end-to-end connection endpoint.
- **3-way handshake (TCP SYN):** SYN → SYN-ACK → ACK. **Teardown:** FIN exchange.
- **Congestion control:** slow start, congestion avoidance, fast retransmit/recovery.

### Key ports (memorise)  🎯
| Port | Protocol |
|------|----------|
| **20** | FTP **data** |
| **21** | FTP **control** |
| **22** | **SSH** |
| **23** | **Telnet** |
| **25** | **SMTP** (email send) |
| **53** | **DNS** (UDP/TCP) |
| **69** | **TFTP** |
| **80** | **HTTP** |
| **110** | **POP3** (email retrieve) |
| **123** | NTP |
| **143** | IMAP |
| **443** | **HTTPS** (HTTP over TLS/SSL) |

> 🎯 **NEC Q80:** "Port number **25** is associated with…" → **SMTP** (option c).

## 6. Application Layer  🎯

> 🎯 **NEC Q29:** "Which application-layer protocol is used for **sending and receiving email**?" → **SMTP** (option c). (SMTP = send/relay; POP3/IMAP = retrieve. The exam's answer for "sending and receiving email" is **SMTP**.)

- **HTTP:** hypertext transfer (web); request/response; **methods** GET, POST, PUT, DELETE; stateless; **HTTP status** 2xx OK, 3xx redirect, 4xx client error (404 not found), 5xx server error. **HTTPS = HTTP + TLS** (port 443).
  - **GET** = *ask for* data (nothing changes on the server — loading a page, searching). **POST** = *submit* data (server state changes — login form, upload). ⚡ "Which method sends form data? → POST; which only retrieves? → GET."
  - **Status codes to memorise 🔴:** **200 = OK** (success) · 301/302 = redirect · **404 = Not Found** (client asked for something that doesn't exist) · **500 = Internal Server Error** (server broke). ⚡ Rule: **4xx = the CLIENT's fault, 5xx = the SERVER's fault** — that one line answers most status MCQs.
- **SMTP:** email **sending** (port 25); **POP3** (110) & **IMAP** (143) = email **receiving**.
  - ⚡ Split: **SMTP sends (pushes to server); POP3 downloads (and usually deletes from server); IMAP syncs (keeps mail on server, multiple devices).** NEC's "sending and receiving email" answer = **SMTP**.
- **MIME:**

> 🎯 **NEC Q81:** "………is a supplementary protocol that allows **non-ASCII data** to be sent through email." → **MIME** (option d). MIME (Multipurpose Internet Mail Extensions) encodes binary/attachments (images, etc.) into ASCII (Base64/quoted-printable) so email (ASCII-only) can carry them.

- **FTP:** File Transfer Protocol — uploads/downloads files between client and server; uses **TWO connections**: port **21 = control** (commands) and port **20 = data**. ⚡ "FTP's ports?" → **21 & 20**.

> 🎯 **NEC Q81-style:** "What does **FTP** stand for?" → **File Transfer Protocol** (option a). Uses ports 20 (data) & 21 (control); two connections.

- **DNS:** hierarchical distributed name→IP (root, TLD, authoritative servers); records A, AAAA, CNAME, MX, NS.
  - ⚡ **Why DNS caches?** Without caching, every single visit to a website would need multiple round-trips to root → TLD → authoritative servers. Caches (browser, OS, resolver, local DNS server) remember recent answers → instant lookups and far less internet traffic. "DNS = the internet's phonebook: name → IP, and caching makes it fast."
- **Telnet** (23) = remote terminal (plaintext); **SSH** (22) = secure remote shell. ⚡ "Telnet's flaw?" → **no encryption** (SSH fixed it).
- **SNMP:** network management; **NTP:** time sync.
- **DHCP:** auto IP assignment — a new device boots and shouts "give me an IP!", the server leases one automatically (so you never type IPs by hand). ⚡ "Which protocol assigns IPs automatically? → DHCP." (Compare: DNS *resolves names*, ARP *maps IP→MAC* — three different jobs, three protocols.)
- **ICMP:** diagnostics (inside IP, no TCP/UDP): **ping** = "are you alive?" (echo request/reply), **traceroute** = "which hops did my packet cross?"

## 7. Network Security  🎯

### Firewalls
> 🎯 **NEC Q30:** "Which is **NOT** a common type of firewall?" → **Encryption firewall** (option d). Real firewall types: **packet-filtering, stateful-inspection, proxy/application-level, circuit-level gateway.** "Encryption firewall" is not a firewall category (encryption is a *feature*, not a firewall type).

| Firewall type | How it works |
|---------------|--------------|
| **Packet-filtering** | inspects each packet header (IP, port, protocol) vs rules |
| **Stateful inspection** | tracks connection **state**; allows return traffic intelligently |
| **Proxy / application-level** | intermediary for specific apps (filters at app layer) |
| **Circuit-level** | validates TCP handshake/session (e.g., SOCKS) |
| Next-Gen (NGFW) | + deep packet inspection, IDPS |

- **Firewall** = filters traffic between trusted (inside) & untrusted (outside) networks; **DMZ** = demilitarised zone for public servers.
- **IDS** (Intrusion Detection System): monitors for malicious activity (signature/anomaly). **IPS** = blocks.

### VPN  🎯
> 🎯 **NEC Q80 (shared):** "Main purpose of a **Virtual Private Network (VPN)**?" → **"To create a secure, encrypted connection over a public network"** (option b). A VPN tunnels & encrypts traffic over the internet (private "tunnel" over public infra). Used for remote access & site-to-site.

- **VPN technologies:** IPsec, SSL/TLS VPN, WireGuard, OpenVPN; **tunneling** encapsulates packets.

### Cryptography 🔴

**What is this, really?** You want to send a secret message over a public network. Encryption = scramble it so only the right key unscrambles. Two philosophies:

| | **Symmetric (secret-key)** | **Asymmetric (public-key)** |
|---|---|---|
| Keys | ONE shared key: encrypt = decrypt key | **PAIR**: public key (share freely) + private key (never share) |
| Speed | **FAST** 🔴 | slower 🔴 |
| Algorithms | **AES**, DES, 3DES, Blowfish | **RSA**, ECC, Diffie-Hellman |
| Problem | how do you SAFELY deliver the shared key? | overkill for bulk data |
| Used for | encrypting the actual bulk data | **key exchange & digital signatures** |

⚡ One-liner: **"Symmetric = one key, fast (AES). Asymmetric = two keys, solves the key-delivery problem (RSA)."** Real systems use BOTH: asymmetric to agree a session key, symmetric to encrypt the flood of data (that's exactly what TLS does).

- **Hash functions:** one-way (can't run backwards), fixed-length digest — **SHA-256, MD5**; used for **integrity** (change one bit of the file → digest completely changes) and password storage. ⚡ "Hash = fingerprint of data: proves it wasn't tampered with. NOT encryption (no key, no reverse)."
- **Digital signature 🔴:** sender signs the HASH with their **PRIVATE** key; anyone verifies with the sender's **PUBLIC** key → authenticity + integrity + **non-repudiation** (can't later deny signing). ⚡ Signature direction: **sign private, verify public** (the OPPOSITE of encryption, which is encrypt public, decrypt private). > **Trap:** exam loves swapping these two directions.
- **Digital certificate:** binds public key to identity (issued by **CA** — Certificate Authority); **PKI**.
- **SSL/TLS 🔴:** encrypts traffic BETWEEN browser and server (HTTPS = HTTP on top of TLS, port 443). It sits **between Application and Transport** layers — session-layer job in OSI.

- **TLS 1.3 / SSL 3.0** (SSL is deprecated → use TLS). **HTTPS** (443) = HTTP + TLS.

### Common attacks — one-liners each 🔴

| Attack | One-liner | Defence |
|--------|-----------|---------|
| **DoS / DDoS 🔴** | Flood the server with junk requests until it collapses (Distributed = from MANY zombies/botnet) | bandwidth, filtering, rate-limiting |
| **Phishing 🔴** | Fake email/site that *looks* like your bank, to steal login details | user awareness, verification |
| **SQL injection 🔴** | Sneak SQL commands into an input field ("'; DROP TABLE...") to make the database obey | **input validation / parameterised queries** |
| **MITM (man-in-the-middle) 🔴** | Attacker secretly sits BETWEEN two parties, reading/altering both sides' traffic | encryption (TLS), certificates |
| **XSS** | Inject JavaScript into a webpage that runs in OTHER users' browsers | output encoding |
| **Spoofing** | Forge an address (IP/email) to impersonate a trusted machine | filtering, authentication |
| **Sniffing** | Eavesdrop on unencrypted traffic on the wire | encryption |
| **Replay** | Capture a valid packet and resend it later | timestamps/sequence numbers |

⚡ Defence mnemonic row: **DoS→filtering · Phishing→awareness · SQLi→input validation · MITM→encryption**.

> 🎯 **NEC Q82:** "Which OSI layer does **SSL** operate on?" → the exam options are Application / Transport / Network / Data Link. **SSL/TLS sits between the Application and Transport layers** (in the 7-layer OSI it's usually mapped to the **Session** layer; in TCP/IP it's grouped with the **Application** layer). Given the four choices, the expected answer is **Application (a)** — SSL wraps application data (e.g., HTTPS = HTTP over SSL/TLS).
> **Remember:** SSL is **not** at the network layer (that's IPsec's job). It encrypts the payload of TCP, sitting above transport, below application.

- **TLS 1.3 / SSL 3.0** (SSL is deprecated → use TLS).
- Full attack list for MCQs: **eavesdropping, man-in-the-middle, DoS/DDoS, SQL injection, XSS, phishing, spoofing, sniffing, replay**.

## 8. QoS & Switching (bonus)

- **QoS (Quality of Service):** priority, traffic shaping, bandwidth reservation for voice/video (latency, jitter, loss guarantees). **DiffServ, IntServ, RSVP.**
- **Switching:** **circuit** (dedicated path — TDM/FDM; used in telephony), **packet** (datagram — IP; connectionless), **virtual circuit** (ATM, frame relay), **message** (store-and-forward).
- **Multiplexing** (FDM/TDM/CDM/WDM) is heavily used in **circuit switching** to share the medium.

## 9. 🎯 NEC-Favourite Facts (Ch 5) — memorise

1. **Ethernet = physical-layer example**; **PPP = data-link layer.**
2. **Routing algorithms: link-state, distance-vector, path-vector → "all of the above."**
3. **TCP = error detection & correction at transport (reliable, connection-oriented).**
4. **UDP = connectionless, unreliable (faster).**
5. **SMTP (port 25) = email sending; MIME = non-ASCII email attachments; FTP = File Transfer Protocol; HTTP = web (80), HTTPS (443).**
6. **"Encryption firewall" is NOT a firewall type** (real: packet-filter, stateful, proxy, circuit-level).
7. **CSMA/CD min frame = bandwidth × 2 × propagation delay**; 1 Gbps / 1 km / 2×10⁸ m/s → **10,000 bits (1,250 bytes).**
8. **BGP peers share routes via the `neighbor` command.**
9. **VPN = secure, encrypted tunnel over a public network.**
10. **`arp -a` shows the ARP cache (Windows).**
11. **Port 25 = SMTP; SSL/TLS sits between application & transport (exam answer: Application).**
12. **PDU names:** segment (transport), packet (network), frame (data link), bit (physical).
13. **ARP = IP→MAC (LAN); DNS = name→IP; DHCP = assigns IPs; NAT = private→public.**
14. **CRC (Ethernet) detects errors; checksum detects (IP/TCP) but does NOT correct; Hamming corrects 1 bit.**
15. **Symmetric = fast/same key (AES); asymmetric = public/private (RSA); hash (SHA-256) = integrity.**

---

### Quick self-test before you move on (cover the answers!)

1. Which OSI layer does a **router** work at, and which does a **switch**? → **Router = Network (L3, IP); switch = Data Link (L2, MAC).** Hub = Physical (L1).
2. TCP or UDP for: (a) web page, (b) live video call, (c) DNS query? → **(a) TCP, (b) UDP, (c) UDP** (video/VoIP/DNS = fast, can tolerate loss; web = must be exact).
3. Port 25 and port 443? → **25 = SMTP (email sending); 443 = HTTPS (HTTP over TLS).** Bonus: 80 = HTTP, 53 = DNS, 21 = FTP control.
4. ARP maps ____ → ____; DNS maps ____ → ____? → **ARP: IP → MAC (on a LAN); DNS: name → IP.** (And DHCP *assigns* IPs automatically.)
5. Class C default mask, and usable hosts on 192.168.1.0/24? → **255.255.255.0 (/24); 2⁸ − 2 = 254 hosts.** (−2 = network + broadcast addresses.)
6. 192.168.1.0/24 split into 2 subnets — mask, ranges? → **/25 = 255.255.255.128; subnet 1: 1–126 (bcast 127); subnet 2: 129–254 (bcast 255); 126 hosts each.**
7. Which topology dies completely if its central device fails? → **Star (hub failure).** Most robust? → **Mesh.**
8. Why did IPv6 arrive? → **IPv4's 32-bit addresses ran out** → IPv6 = 128-bit.
9. Digital signature: you sign with ___ key, others verify with ___ key? → **sign = PRIVATE, verify = PUBLIC** (opposite of encryption direction!).
10. What does a **hash** prove, and can you reverse it? → **Integrity (fingerprint of data)**; **one-way, cannot be reversed** (not encryption).

---

*Read top-to-bottom: §0 why networks + sizes + topologies → §1 OSI/TCP-IP mapping → §2 media + devices → §3 data link (CSMA/CD numeric!) → §4 IP/subnetting numeric → §5 TCP vs UDP + ports → §6 app protocols → §7 security → §8 QoS/switching → §9 final memorise list. Everything you need for this chapter's MCQs is above — no external reference required.*
