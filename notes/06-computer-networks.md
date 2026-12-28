# 06 — Computer Networks & Network Security  (Syllabus Ch 5)

> Covers: OSI/TCP-IP, physical → application layer, CSMA/CD, routing, TCP/UDP, email/web protocols, security (crypto, firewalls, VPN, SSL).
> 🎯 = NEC-favourite fact (appeared in official model paper).

---

## 1. Network Concepts & Models

- **LAN** (local, small area), **MAN** (city), **WAN** (wide, e.g., internet), **PAN** (personal area, e.g., Bluetooth), **PAN = Bluetooth's domain.**
- **Topology:** bus, star, ring, mesh, tree, point-to-point.
- **Client-server vs peer-to-peer**; **circuit vs packet switching**; **unicast/multicast/broadcast/anycast**.
- **Bandwidth** (capacity, bps), **throughput** (actual rate), **latency/delay** (time), **jitter** (variation), **packet loss**.

### OSI Model (7 layers) — memorise order & function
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
- **PDU names:** Transport = **segment**, Network = **packet**, Data Link = **frame**, Physical = **bit**.

### TCP/IP Model (4 or 5 layers)
- **Application** (HTTP, SMTP, FTP, DNS) / **Transport** (TCP, UDP) / **Internet** (IP) / **Network Access / Link** (Ethernet, PPP).

## 2. Physical Layer  🎯

> 🎯 **NEC Q25:** "Which is an example of a **physical layer** protocol?" → **Ethernet** (option a). (Ethernet's PHY/signalling = layer 1; its MAC = layer 2. TCP = transport, HTTP = application, ISP = not a protocol.)

- **Guided media:** twisted pair (UTP/STP), coaxial, **fiber optic** (light, high bandwidth, long distance, immune to EMI).
- **Unguided:** radio, microwave (LOS), satellite, infrared.
- **Transmission impairments:** attenuation, distortion, noise (thermal, impulse, crosstalk).
- **Multiplexing:** **FDM** (frequency), **TDM** (time), **CDM/WDM** (code/wavelength) — share a medium among users.
- **Modulation:** ASK, FSK, PSK, QAM (digital); baseband vs broadband.
- **Devices:** hub (L1), repeater (L1), **switch** (L2), **router** (L3), gateway (L4+).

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

> 🎯 **NEC Q28:** "Which protocol provides **error detection and correction** at the transport layer?" → **TCP** (option a). TCP = reliable, connection-oriented, error-checked (checksum + retransmission), ordered. UDP = no such guarantee.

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
- **SMTP:** email **sending** (port 25); **POP3** (110) & **IMAP** (143) = email **receiving**.
- **MIME:**

> 🎯 **NEC Q81:** "………is a supplementary protocol that allows **non-ASCII data** to be sent through email." → **MIME** (option d). MIME (Multipurpose Internet Mail Extensions) encodes binary/attachments (images, etc.) into ASCII (Base64/quoted-printable) so email (ASCII-only) can carry them.

- **FTP:**

> 🎯 **NEC Q81-style:** "What does **FTP** stand for?" → **File Transfer Protocol** (option a). Uses ports 20 (data) & 21 (control); two connections.

- **DNS:** hierarchical distributed name→IP (root, TLD, authoritative servers); records A, AAAA, CNAME, MX, NS.
- **Telnet** (23) = remote terminal (plaintext); **SSH** (22) = secure remote shell.
- **SNMP:** network management; **NTP:** time sync.
- **DHCP:** auto IP assignment; **ICMP:** diagnostics.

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

### Cryptography
- **Symmetric (secret-key):** same key encrypt/decrypt — **fast**; AES, DES, 3DES, Blowfish; key-distribution problem.
- **Asymmetric (public-key):** public/private key pair — **RSA, ECC, Diffie-Hellman**; slower; solves key exchange; used for key exchange & digital signatures.
- **Hash functions:** one-way, fixed-length digest — **SHA-256, MD5**; integrity, password storage (not encryption).
- **Digital signature:** sign with **private** key, verify with **public** → authenticity + integrity + non-repudiation.
- **Digital certificate:** binds public key to identity (issued by **CA** — Certificate Authority); **PKI**.
- **SSL/TLS:**

> 🎯 **NEC Q82:** "Which OSI layer does **SSL** operate on?" → the exam options are Application / Transport / Network / Data Link. **SSL/TLS sits between the Application and Transport layers** (in the 7-layer OSI it's usually mapped to the **Session** layer; in TCP/IP it's grouped with the **Application** layer). Given the four choices, the expected answer is **Application (a)** — SSL wraps application data (e.g., HTTPS = HTTP over SSL/TLS).
> **Remember:** SSL is **not** at the network layer (that's IPsec's job). It encrypts the payload of TCP, sitting above transport, below application.

- **TLS 1.3 / SSL 3.0** (SSL is deprecated → use TLS). **HTTPS** (443) = HTTP + TLS.
- **Attacks:** eavesdropping, **man-in-the-middle**, DoS/DDoS, **SQL injection**, **XSS** (cross-site scripting), **phishing**, **spoofing**, **sniffing**, **replay**.
- **Defences:** encryption, firewalls, IDS, input validation, authentication, patching.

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
