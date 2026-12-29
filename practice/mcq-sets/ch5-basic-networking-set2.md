> Source: https://nec-license.gitbook.io/books/5.-concept-of-computer-network-and-network-security-system/mcqs/basic-networking/set-2.md
> What: Computer book ch.5 — Basic networking MCQ set 2
> Date: unknown

> For the complete documentation index, see [llms.txt](https://nec-license.gitbook.io/books/llms.txt). Markdown versions of documentation pages are available by appending `.md` to page URLs; this page is available as [Markdown](https://nec-license.gitbook.io/books/5.-concept-of-computer-network-and-network-security-system/mcqs/basic-networking/set-2.md). Agents can also search and read this documentation through its [MCP server](https://nec-license.gitbook.io/books/~gitbook/mcp).

# set-2

#### 51. Which of the following networking devices is used to connect two different networks?

1. Hub
2. Switch
3. Router
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Router

**What this question is asking:** Which device connects two DIFFERENT networks.

**The one fact/formula you need:** Switch/hub connect devices within ONE network; a router connects DIFFERENT networks together.

**Steps:**
1. Hub and switch operate inside a single LAN (layer 2).
2. Connecting network A to network B requires layer-3 routing decisions.
3. Router.

**Trap:** 'All of the above' (4) — hubs and switches never bridge two different networks; only routers do.

</details>

#### 52. An ______is a network security tool that monitors network traffic for suspicious activity and issues alerts when such activity is discovered.

1. Intrusion Detection System (IDS)
2. Intrusion Prevention System (IPS)
3. Both of the above
4. None of these

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Intrusion Detection System (IDS)

**What this question is asking:** Security tool that monitors traffic for suspicious activity and issues ALERTS.

**The one fact/formula you need:** IDS = detect + alert. IPS = detect + BLOCK.

**Steps:**
1. The stem says 'issues alerts when such activity is discovered' — no blocking mentioned.
2. Alert-only behavior is the definition of an Intrusion Detection System.
3. IDS.

**Trap:** IPS (2) also monitors — but IPS goes further and BLOCKS; the stem stops at 'alerts'.

</details>

#### 53. In computer networking, which protocol is used to map IP network address to hardware MAC address?

1. SNMP
2. ARP
3. TCP/IP
4. PPP

<details>

<summary>Show me the answer</summary>

**Answer:** 2. ARP

**What this question is asking:** Protocol that maps an IP network address to a hardware MAC address.

**The one fact/formula you need:** ARP (Address Resolution Protocol) resolves IP to MAC on a LAN.

**Steps:**
1. A device knows the destination IP but needs the MAC to build the frame.
2. ARP broadcasts 'who has this IP?' and gets the MAC back.
3. SNMP manages devices; TCP/IP is the suite; PPP is a serial link protocol.

**Trap:** RARP is the reverse (MAC to IP) — not listed; ARP here is IP to MAC.

</details>

#### 54. In OSI reference model, which layer is responsible for error-free, end-to-end (process-to-process) delivery of data from source host to destination host?

1. Network layer
2. Transport layer
3. Presentation layer
4. Application layer

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Transport layer

**What this question is asking:** Which OSI layer gives error-free, end-to-end (process-to-process) delivery.

**The one fact/formula you need:** Transport layer (L4) = end-to-end reliability, process-to-process delivery (TCP).

**Steps:**
1. 'End-to-end' and 'process-to-process' are transport-layer signatures — lower layers talk host-to-host or hop-to-hop.
2. Error-free delivery = TCP's job at layer 4.
3. Transport layer.

**Trap:** Network layer (1) routes host-to-host but does NOT guarantee error-free process-to-process delivery.

</details>

#### 55. The X.25 standard specifies

1. DTE/DCE interface
2. Start – stop data
3. Data bit rate
4. Dial up access

<details>

<summary>Show me the answer</summary>

**Answer:** 1. DTE/DCE interface

**What this question is asking:** What the X.25 standard specifies.

**The one fact/formula you need:** X.25 = the interface standard between DTE (your equipment) and DCE (the network's equipment).

**Steps:**
1. X.25 defines how a Data Terminal Equipment connects to a Data Circuit-terminating Equipment.
2. It does not define start-stop data formats or dial-up access as its subject.
3. DTE/DCE interface.

**Trap:** X.25 does run over dial-up lines — but what it SPECIFIES is the DTE/DCE interface, not the access method.

</details>

#### 56. Which one of the following network devices uses the higher number of layers in the OSI Model?

1. Switch
2. Router
3. Bridge
4. All use the same number of layers

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Router

**What this question is asking:** Which device operates at the HIGHER OSI layer.

**The one fact/formula you need:** Router = layer 3 (Network); switch and bridge = layer 2 (Data Link).

**Steps:**
1. Bridge and switch forward using MAC addresses — layer 2.
2. Router forwards using IP addresses — layer 3, one layer higher.
3. Highest layer among the options = router.

**Trap:** A gateway (not listed here) would beat all — among switch/bridge/router, the router wins.

</details>

#### 57. Firewall which is designed to monitor and filter incoming and outgoing network traffic based on an organization’s previously established security policies is implemented in

1. Hardware
2. Software
3. Combination of hardware and software
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** How can a policy-based firewall be implemented.

**The one fact/formula you need:** Firewalls exist as hardware appliances, software on a host, or a combination.

**Steps:**
1. Dedicated firewall appliances = hardware.
2. Host-based firewalls (e.g., built into the OS) = software.
3. Enterprise firewalls usually blend both.

**Trap:** Picking only 'hardware' (1) because firewalls sound like appliances — modern firewalls are frequently software or hybrid.

</details>

#### 58. In information security, asymmetric cryptography uses______.

1. Public and private keys for encryption and decryption
2. Same key for both encryption and decryption
3. Both of the above
4. None of these

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Public and private keys for encryption and decryption

**What this question is asking:** What asymmetric cryptography uses.

**The one fact/formula you need:** Asymmetric = a PAIR of keys: public key + private key, mathematically linked.

**Steps:**
1. 'Asymmetric' means the two keys are different — one public, one private.
2. 'Same key for both' describes SYMMETRIC cryptography.
3. Public and private keys.

**Trap:** Option 2 is the symmetric definition — the classic swap in crypto MCQs.

</details>

#### 59. Protocol Data Unit (PDU) of data link layer is known as

1. Frame
2. Datagram
3. Message
4. Segment

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Frame

**What this question is asking:** PDU of the data link layer.

**The one fact/formula you need:** Layer PDU names: L2 = FRAME, L3 = PACKET, L4 = SEGMENT.

**Steps:**
1. The data link layer wraps bits into frames with MAC addressing.
2. Datagram, message and segment belong to other layers or contexts.
3. Frame.

**Trap:** Don't mix up the ladder: frame (L2), then packet (L3), then segment (L4).

</details>

#### 60. Protocol Data Unit (PDU) of transport layer is known as

1. Frame
2. Datagram
3. Segment
4. Both B and C

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Segment

**What this question is asking:** PDU of the transport layer.

**The one fact/formula you need:** Transport layer PDU = SEGMENT (TCP's unit); UDP's unit is a datagram.

**Steps:**
1. The standard exam answer for 'transport PDU' is segment.
2. UDP's PDU is technically a datagram — which is why 'Both B and C' (4) tempts.
3. The book keys segment (TCP being the reference transport protocol).

**Trap:** 'Both B and C' (4) is the trap — the book's standard answer is segment; datagram is the UDP special case, not the general label.

</details>

#### 61. Protocol Data Unit (PDU) of network layer is known as

1. Frame
2. Packet
3. Datagram
4. Segment

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Packet

**What this question is asking:** PDU of the network layer.

**The one fact/formula you need:** Network layer PDU = PACKET (IP's unit).

**Steps:**
1. Layer 3 encapsulates transport segments into packets with IP addressing.
2. Frame is layer 2; segment is layer 4.
3. Packet.

**Trap:** Datagram (3) appears because IP's unit is sometimes called a datagram — but among these options the book wants packet.

</details>

#### 62. A pseudo private data network that uses public bandwidth in combination with a tunneling protocol and security procedures is called

1. Value Added Network (VAN)
2. Virtual Private Network (VPN)
3. Virtual Local Area Network (VLAN)
4. Intranet

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Virtual Private Network (VPN)

**What this question is asking:** Pseudo-private network using public bandwidth with tunneling and security.

**The one fact/formula you need:** VPN = Virtual Private Network: a private tunnel over public infrastructure.

**Steps:**
1. 'Pseudo private' + 'public bandwidth' + 'tunneling' = the three VPN keywords.
2. VAN is a value-added service network; VLAN is a logical LAN split; intranet is internal-only.
3. VPN.

**Trap:** VLAN (3) also 'splits' networks — but logically within one LAN; a VPN tunnels across public networks.

</details>

#### 63. In OSI model, ______layer is responsible for getting packets from source node to the destination node.

1. Transport layer
2. Network layer
3. Data link layer
4. Physical layer

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Network layer

**What this question is asking:** Which OSI layer gets packets from source node to destination node.

**The one fact/formula you need:** Network layer (L3) = routing: choosing the path for packets across nodes.

**Steps:**
1. Moving packets node-to-node across networks is routing.
2. Routing is the Network layer's core function.
3. Network layer.

**Trap:** Data link (3) moves frames between ADJACENT nodes only; getting packets to a REMOTE destination is layer 3.

</details>

#### 64. Medium Access Control (MAC) address consists of --- number of bits.

1. 32
2. 48
3. 64
4. 128

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 48

**What this question is asking:** How many bits a MAC address has.

**The one fact/formula you need:** MAC address = 48 bits = 6 bytes = 12 hexadecimal digits (e.g., AA:BB:CC:11:22:33).

**Steps:**
1. 48 bits divided by 8 = 6 bytes.
2. 6 bytes times 2 hex digits per byte = 12 hex digits — the familiar AA:BB:CC:DD:EE:FF format.
3. 32 bits would be an IPv4 address; 128 bits an IPv6 address.

**Trap:** Don't confuse with IP: IPv4 = 32 bits (option 1), IPv6 = 128 bits (option 4); MAC = 48.

</details>

#### 65. FDDI stands for

1. Fiber Detected Data Interface
2. Fiber Detected Data Interchange
3. Fiber Distributed Data Interchange
4. Fiber Distributed Data Interface

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Fiber Distributed Data Interface

**What this question is asking:** What FDDI stands for.

**The one fact/formula you need:** FDDI = Fiber Distributed Data Interface — a token-passing fiber LAN standard.

**Steps:**
1. The acronym expands Fiber + Distributed + Data + Interface.
2. 'Detected' and 'Interchange' variants are distractors.
3. Fiber Distributed Data Interface.

**Trap:** 'Detected' and 'Interchange' (options 1-3) sound plausible but are fabrications — only 'Interface' is right.

</details>

#### 66. Firewalls cannot prevent ______attack.

1. Denial of Service (DoS)
2. Distributed Denial of Service (DDoS)
3. Both of the above
4. None of these

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Both of the above

**What this question is asking:** Which attack can a firewall NOT prevent.

**The one fact/formula you need:** Firewalls filter by rules; DoS/DDoS overwhelm by VOLUME of traffic that may look allowed.

**Steps:**
1. A firewall blocks based on rules — but a DoS flood of 'allowed-looking' packets still arrives.
2. DDoS is the same problem multiplied across many sources.
3. Firewalls cannot stop either DoS or DDoS.

**Trap:** Firewalls DO have flood-limit features — but the book's point stands: volume attacks slip through rule-based filtering.

</details>

#### 67. Symmetric cryptography uses

1. Public and private keys for encryption and decryption
2. Same key for both encryption and decryption
3. Both of the above
4. None of these

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Same key for both encryption and decryption

**What this question is asking:** What symmetric cryptography uses.

**The one fact/formula you need:** Symmetric = ONE shared key for both encryption and decryption.

**Steps:**
1. 'Symmetric' = same key both ways.
2. Public/private pairs describe asymmetric cryptography.
3. Same key for both encryption and decryption.

**Trap:** Option 1 is the asymmetric definition — the classic swap in crypto MCQs.

</details>

#### 68. In OSI network architecture, the dialogue control and token management are the responsibilities of

1. Session layer
2. Network layer
3. Transport layer
4. Data link layer

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Session layer

**What this question is asking:** Which OSI layer handles dialogue control and token management.

**The one fact/formula you need:** Session layer (L5) = dialogue control, token management, synchronization.

**Steps:**
1. The stem lists the session layer's textbook duties verbatim.
2. Network routes; transport delivers end-to-end; data link frames.
3. Session layer.

**Trap:** Transport (3) manages flow between HOSTS — dialogue control between APPLICATIONS is session's job.

</details>

#### 69. How many OSI layers are covered in the X.25 standard?

1. Two
2. Three
3. Four
4. Seven

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Three

**What this question is asking:** How many OSI layers are covered in the X.25 standard.

**The one fact/formula you need:** X.25 covers the bottom THREE OSI layers: Physical, Data Link, Network.

**Steps:**
1. X.25 defines the physical interface (L1).
2. Its link protocol (L2, LAPB) gives reliable hops.
3. Its packet layer (L3) handles addressing/routing across networks.
4. Three layers.

**Trap:** X.25 does NOT reach the upper layers — sessions and applications ride on top of it, unstandardized.

</details>

#### 70. Which of the following communication modes support two-way traffic but in only one direction at a time?

1. Simplex
2. Half Duplex
3. Duplex
4. None of these

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Half Duplex

**What this question is asking:** Which communication mode supports two-way traffic but in only one direction at a time.

**The one fact/formula you need:** Half-duplex = both directions possible, one at a time (walkie-talkie). Full-duplex = both simultaneously (phone).

**Steps:**
1. Simplex: one direction only (broadcast).
2. Half-duplex: two-way, but one direction at a time — exactly the stem.
3. 'Duplex' (full) would mean both at once.

**Trap:** Full duplex (3) is the tempting overshoot — 'two-way' alone doesn't mean 'simultaneously'.

</details>

#### 71. Which one of the following uses the highest number of layers in the OSI model?

1. Bridge
2. Switch
3. Router
4. Gateway

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Gateway

**What this question is asking:** Which device uses the highest number of OSI layers.

**The one fact/formula you need:** Gateway operates at ALL seven layers; router at 3; switch/bridge at 2.

**Steps:**
1. Bridge and switch stop at layer 2.
2. Router goes to layer 3.
3. A gateway translates across ALL layers — the most complex device.

**Trap:** Router (3) feels like the 'smart' device — but a gateway is smarter still, working up to layer 7.

</details>

#### 72. What is the subnet mask of Class C IP address with 4 bits of subnetting?

1. 255.255.240.0
2. 255.255.255.240
3. 255.255.16.0
4. 255.255.255.16

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 255.255.255.240

**What this question is asking:** Subnet mask of a Class C address with 4 bits of subnetting.

**The one fact/formula you need:** Class C default mask = 255.255.255.0; borrowing 4 subnet bits adds 11110000 = 240 to the last octet.

**Steps:**
1. Class C default: 255.255.255.0 (/24).
2. Borrow 4 bits for subnets: last octet becomes 1111 0000.
3. 11110000 in binary = 128+64+32+16 = 240.
4. Mask = 255.255.255.240.

**Trap:** 255.255.240.0 (option 1) borrows bits in the THIRD octet — subnet bits always come from the LAST octet first.

</details>

#### 73. In Local Area Network (LAN), ______protocol maps a dynamic IP address to a permanent physical media access control (MAC) address.

1. Address Resolution protocol
2. Point to Point protocol
3. Network Address Translation protocol
4. None of these

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Address Resolution protocol

**What this question is asking:** Which LAN protocol maps a dynamic IP address to a permanent MAC address.

**The one fact/formula you need:** ARP (Address Resolution Protocol) resolves a known IP to its MAC address.

**Steps:**
1. A device with a dynamically assigned IP still needs the MAC to talk on the LAN.
2. ARP performs exactly that IP-to-MAC mapping.
3. PPP is a serial link protocol; NAT translates addresses between networks — different jobs.

**Trap:** NAT (3) also 'maps' addresses — but private-to-public between networks, not IP-to-MAC on a LAN.

</details>

#### 74. While transmitting signal in the data link layer, ______is correct in case of CSMA/CD.

1. CSMA/CD is effective before a collision
2. CSMA/CD is effective after a collision
3. CSMA/CD is effective in both before and after a collision
4. None of these

<details>

<summary>Show me the answer</summary>

**Answer:** 2. CSMA/CD is effective after a collision

**What this question is asking:** When is CSMA/CD effective during transmission.

**The one fact/formula you need:** CSMA/CD = Carrier Sense Multiple Access with Collision DETECTION — it reacts AFTER a collision happens.

**Steps:**
1. CD means the station listens WHILE transmitting and detects a collision once it occurs.
2. On detection it jams, waits a random back-off, and retries.
3. So CSMA/CD is effective after a collision.

**Trap:** CSMA/CA (avoidance, used in Wi-Fi) works BEFORE a collision — don't swap CD and CA.

</details>

#### 75. Which statement is not correct in case of VLAN?

1. VLAN is a logical overlay network that groups together a subset of devices that share a physical LAN
2. VLANs can help manage broadcast traffic by forming multiple broadcast domains.
3. VLAN separates an existing physical network into multiple physical networks
4. Implementing VLANs reduces the security risks

<details>

<summary>Show me the answer</summary>

**Answer:** 3. VLAN separates an existing physical network into multiple physical networks

**What this question is asking:** Which statement about VLAN is NOT correct.

**The one fact/formula you need:** A VLAN is a LOGICAL split of one physical network — it never creates separate physical networks.

**Steps:**
1. Statement 1: VLAN groups devices logically on a shared physical LAN — true.
2. Statement 2: VLANs create multiple broadcast domains — true.
3. Statement 3 claims VLAN separates the network into multiple PHYSICAL networks — false; the split is logical (software).
4. Statement 4: VLANs reduce security risks by isolating groups — accepted as true.

**Trap:** Statements 1, 2 and 4 all sound right — the lie hides in the word 'physical' in statement 3.

</details>

#### 76. While transmitting signal in the data link layer, ______method has the highest number of collisions observed.

1. 1-Persistent CSMA
2. P-Persistent CSMA
3. Non-Persistent CSMA
4. None of these

<details>

<summary>Show me the answer</summary>

**Answer:** 1. 1-Persistent CSMA

**What this question is asking:** Which CSMA method has the highest number of collisions.

**The one fact/formula you need:** 1-Persistent CSMA transmits IMMEDIATELY when the channel is idle — the most aggressive, most collision-prone.

**Steps:**
1. 1-Persistent: idle channel = send now — simultaneous senders collide the most.
2. P-Persistent: sends with probability p — fewer collisions.
3. Non-persistent: waits a random time after busy — fewest collisions.

**Trap:** 'Non-persistent' (3) sounds cautious-smart — but caution REDUCES collisions; aggression causes them.

</details>

#### 77. The subnet mask represented by the CIDR notation 20 (/20) is

1. 255.255.255.0
2. 255.255.248.0
3. 255.255.240.0
4. 255.255.224.0

<details>

<summary>Show me the answer</summary>

**Answer:** 3. 255.255.240.0

**What this question is asking:** Subnet mask for CIDR /20.

**The one fact/formula you need:** /20 = 20 leading 1s = 8 + 8 + 4; the third octet becomes 11110000 = 240.

**Steps:**
1. 20 bits: first octet 255 (8), second octet 255 (8), that leaves 4 bits.
2. Third octet: 11110000 = 128+64+32+16 = 240.
3. Fourth octet: all zeros = 0.
4. Mask = 255.255.240.0.

**Trap:** 255.255.255.0 is /24 — counting the bits carefully beats guessing from the shape.

</details>

#### 78. ______is the feature of NAT in Internet connectivity.

1. It connects a large number of hosts to the global Internet using a smaller number of public IP address, thereby conserving IP address space
2. It enhances security for private networks by keeping internal addressing private from the external network
3. Both of the above
4. None of these

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Both of the above

**What this question is asking:** Which is a feature of NAT.

**The one fact/formula you need:** NAT conserves public IP space (many hosts share few public IPs) AND hides internal addressing (security).

**Steps:**
1. Feature 1: many private hosts map to a small number of public IPs — saves address space.
2. Feature 2: internal IPs never appear outside — external hosts can't target them directly.
3. Both are genuine NAT features.

**Trap:** NAT is NOT encryption — it hides addresses, but the traffic itself is still readable without TLS/IPSec.

</details>

#### 79. A routing protocol that refers to a gateway protocol which enables the Internet to exchange routing information between autonomous systems (AS) is known as

1. BGP
2. OSPF
3. RIP
4. Both B and C

<details>

<summary>Show me the answer</summary>

**Answer:** 1. BGP

**What this question is asking:** Gateway protocol that exchanges routing information BETWEEN autonomous systems.

**The one fact/formula you need:** BGP (Border Gateway Protocol) = the Internet's inter-AS routing protocol (an EGP).

**Steps:**
1. 'Between autonomous systems' is the key phrase.
2. OSPF and RIP work INSIDE a single AS (IGPs).
3. BGP.

**Trap:** 'Both B and C' (4) — OSPF and RIP are interior protocols; only BGP crosses AS boundaries.

</details>

#### 80. Which transport layer protocol doesn't guarantee the delivery of packets?

1. TCP
2. UDP
3. Both of the above
4. None of these

<details>

<summary>Show me the answer</summary>

**Answer:** 2. UDP

**What this question is asking:** Which transport layer protocol doesn't guarantee delivery.

**The one fact/formula you need:** TCP = reliable (acknowledgments + retransmissions). UDP = fire-and-forget, no delivery guarantee.

**Steps:**
1. TCP tracks every segment and retransmits what is lost.
2. UDP sends datagrams with no acknowledgment — delivery is NOT guaranteed.
3. UDP.

**Trap:** UDP still CHECKS something (a checksum) — but error detection is not delivery GUARANTEE; no retransmission happens.

</details>

#### 81. Which of the following statements is not true in case of circuit switching and packet switching?

1. Circuit switching is connection oriented but packet switching is connectionless
2. In-Circuit switching, data is processed at the source system only
3. In Packet switching, data is processed at all intermediate nodes including the source system
4. Bandwidth utilization is more in circuit switching than packet switching

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Bandwidth utilization is more in circuit switching than packet switching

**What this question is asking:** Which statement about circuit vs packet switching is NOT true.

**The one fact/formula you need:** Circuit switching RESERVES a path (bandwidth wasted when silent); packet switching shares links (better utilization).

**Steps:**
1. Statement 1: circuit switching is connection-oriented, packet switching can be connectionless — true.
2. Statement 2: in circuit switching, data is processed at the source only — true (intermediate nodes just forward on the reserved path).
3. Statement 3: packet switching processes data at all intermediate nodes — true (store-and-forward).
4. Statement 4 claims circuit switching has MORE bandwidth utilization — false; reserved-but-idle bandwidth makes packet switching more efficient.

**Trap:** Statement 4 sounds plausible if you think 'dedicated = efficient' — but idle reserved capacity is exactly WASTED bandwidth.

</details>

#### 82. ______is a network server that automatically assigns IP addresses, default gateways and other network parameters to client devices.

1. DNS
2. DHCP
3. Web Server
4. Proxy Server

<details>

<summary>Show me the answer</summary>

**Answer:** 2. DHCP

**What this question is asking:** Server that automatically assigns IP addresses, gateways and other parameters.

**The one fact/formula you need:** DHCP (Dynamic Host Configuration Protocol) hands out addresses and network settings automatically.

**Steps:**
1. The stem lists DHCP's exact job: IP, gateway, and other parameters on join.
2. DNS resolves names; web/proxy servers serve content.
3. DHCP.

**Trap:** DNS (1) also deals with addresses — but it RESOLVES names to IPs; it does not ASSIGN configuration.

</details>

#### 83. In IT/IS security, which happens first, Authentication or Authorization?

1. Authentication
2. Authorization
3. Simultaneously
4. Anyone can happen first

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Authentication

**What this question is asking:** Which happens first: authentication or authorization.

**The one fact/formula you need:** Authentication (who are you?) comes FIRST; authorization (what may you do?) follows.

**Steps:**
1. You must first prove identity — password, token, biometric.
2. Only after identity is verified does the system check permissions.
3. Authentication first.

**Trap:** 'Simultaneously' (3) feels modern — but logically permissions depend on WHO is authenticated, so order is fixed.

</details>

#### 84. A computer related threat which attempts to obtain sensitive information by masquerading as a trustworthy entity is called

1. E-mail fraud
2. SPAM
3. Phishing
4. None of these

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Phishing

**What this question is asking:** Threat that obtains sensitive information by masquerading as a trustworthy entity.

**The one fact/formula you need:** Phishing = impersonation of a trusted entity to steal credentials/information.

**Steps:**
1. 'Masquerading as trustworthy' is phishing's definition.
2. SPAM is unwanted bulk mail — not necessarily deceptive about identity.
3. E-mail fraud is broader; the specific masquerade trick is phishing.

**Trap:** SPAM (2) is also annoying e-mail — but spam isn't defined by IMPERSONATING a trusted entity.

</details>

#### 85. ______VPN allows users to connect remotely to an entire network and all its applications.

1. IPSec VPN
2. SSL VPN
3. TLS VPN
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. IPSec VPN

**What this question is asking:** Which VPN type lets users connect remotely to an ENTIRE network and all its applications.

**The one fact/formula you need:** IPSec VPN tunnels the WHOLE network (site-to-site or full remote access); SSL/TLS VPN grants access to specific applications.

**Steps:**
1. 'Entire network and all its applications' = network-level tunneling.
2. IPSec operates at the network layer and tunnels everything.
3. SSL VPN would expose only selected apps.

**Trap:** SSL VPN (2) is the popular 'remote access' answer — but it is APPLICATION-scoped; the stem says entire network.

</details>

#### 86. In IT/IS security, which access control type is the most secure and inflexible?

1. Discretionary Access Control
2. Mandatory Access Control
3. Role-Based Access Control
4. Rule-Based Access Control

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Mandatory Access Control

**What this question is asking:** Which access control type is the most secure and inflexible.

**The one fact/formula you need:** Mandatory Access Control (MAC): the SYSTEM assigns labels/permissions; users cannot change them.

**Steps:**
1. Discretionary (DAC): owners decide — flexible, less secure.
2. Role-Based (RBAC): permissions follow roles — flexible.
3. Mandatory (MAC): strict system-enforced policy (e.g., military classification) — most secure, least flexible.

**Trap:** Role-Based (3) sounds enterprise-standard — but 'inflexible + most secure' describes MAC's rigid labels.

</details>

#### 87. Which of the following statements is not true in case of IP address and MAC address?

1. Both addresses uniquely identify the device on a network
2. Both IP and MAC are logical addresses
3. Compared to MAC address, IP address operates on a higher layer of the OSI model
4. None of these

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Both IP and MAC are logical addresses

**What this question is asking:** Which statement about IP and MAC addresses is NOT true.

**The one fact/formula you need:** IP = logical address; MAC = physical address — they are NOT both logical.

**Steps:**
1. Statement 1: both uniquely identify a device — accepted as true.
2. Statement 2 claims BOTH are logical — false; MAC is the PHYSICAL address.
3. Statement 3: IP operates on a higher OSI layer than MAC — true (L3 vs L2).
4. So the untrue statement is 2.

**Trap:** Statement 1 is shaky in real life (hubs have no addresses) — but the book's clear lie is 'both logical'.

</details>

#### 88. In computer networks, ______refers to a gateway protocol that enables the internet to exchange routing information between autonomous systems (ASs).

1. Open Shortest Path First
2. Routing Information Protocol
3. Border Gateway Protocol
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Border Gateway Protocol

**What this question is asking:** Protocol that lets the Internet exchange routing information between autonomous systems.

**The one fact/formula you need:** BGP (Border Gateway Protocol) = inter-AS gateway/routing protocol.

**Steps:**
1. Same fact as the earlier BGP question: between ASs = BGP.
2. OSPF and RIP are intra-AS (interior) protocols.
3. Border Gateway Protocol.

**Trap:** 'All of the above' (4) — OSPF/RIP never carry inter-AS routes; including them is wrong.

</details>

#### 89. In computer networks, ______is not a remote access protocol.

1. SSH
2. RDP
3. RAS
4. SNMP

<details>

<summary>Show me the answer</summary>

**Answer:** 4. SNMP

**What this question is asking:** Which is NOT a remote access protocol.

**The one fact/formula you need:** SSH and RDP give remote control of a machine; RAS is dial-in remote access; SNMP MANAGES devices.

**Steps:**
1. SSH: secure remote shell. RDP: remote desktop. RAS: Remote Access Service.
2. SNMP (Simple Network Management Protocol) monitors/controls devices — a management protocol.
3. SNMP is the odd one out.

**Trap:** SNMP does access devices remotely — but for MANAGEMENT (reads/writes of MIBs), not for logging into a machine.

</details>

#### 90. Which of the following windows commands is used in network troubleshooting?

1. Ping
2. Tracert
3. Ipconfig
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Which Windows commands are used in network troubleshooting.

**The one fact/formula you need:** Ping, Tracert and Ipconfig are all standard Windows network diagnostics.

**Steps:**
1. Ping: reachability test. Tracert: path tracing. Ipconfig: IP configuration display.
2. All three are Windows command-line network tools.
3. All of the above.

**Trap:** Ipconfig 'only shows settings' — but showing your IP/mask/gateway IS a troubleshooting step.

</details>

#### 91. Which statement is not correct in case of digital and handwritten signatures?

1. A digital signature is a mathematical algorithm used to validate the authenticity and integrity of an electronic document
2. Digital signature provides far more inherent security than handwritten signature
3. Just like a handwritten signature, a digital signature is unique for every document
4. Digital signature ensures authentication, integrity and non-repudiation of the signed document

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Just like a handwritten signature, a digital signature is unique for every document

**What this question is asking:** Which statement about digital vs handwritten signatures is NOT correct.

**The one fact/formula you need:** Handwritten signatures look the SAME on every document; digital signatures are UNIQUE per document.

**Steps:**
1. Statements 1, 2 and 4 are true: digital signatures validate authenticity/integrity, beat handwritten security, and give non-repudiation.
2. Statement 3's 'just like a handwritten signature' comparison is false — handwriting repeats, digital signatures differ per document.
3. The incorrect statement is 3.

**Trap:** Non-repudiation (4) sounds exotic — but it IS a digital-signature guarantee; don't discard it.

</details>

#### 92. Identify the incorrect statement in case of IPS and IDS, in network security.

1. IDS is a device or software application that monitors a network or systems for malicious activity or policy violations
2. IPS controls access to IT networks in order to protect systems from attack and abuse
3. Both IDS and IPS can block malicious traffic if an attack is identified before it spreads to the rest of the network
4. None of these

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Both IDS and IPS can block malicious traffic if an attack is identified before it spreads to the rest of the network

**What this question is asking:** Which statement about IPS and IDS is INCORRECT.

**The one fact/formula you need:** IDS detects and alerts ONLY; only IPS can BLOCK traffic.

**Steps:**
1. Statement 1: IDS monitors for malicious activity — true.
2. Statement 2: IPS controls access to protect systems — true.
3. Statement 3 claims BOTH can block — false; IDS has no blocking action.
4. The incorrect statement is 3.

**Trap:** Statement 2 ('IPS controls access') sounds like firewall language — but IPS does gate traffic, so it stays true.

</details>

#### 93. Which cryptography needs an encryption key to be shared among users to communicate securely with each other?

1. Symmetric cryptography
2. Asymmetric cryptography
3. Both of the above
4. None of these

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Symmetric cryptography

**What this question is asking:** Which cryptography needs an encryption key shared among users.

**The one fact/formula you need:** Symmetric cryptography: sender and receiver must share the SAME secret key.

**Steps:**
1. Symmetric = one key, both directions — it must be shared securely first.
2. Asymmetric = public/private pair — no shared secret needed.
3. Symmetric cryptography.

**Trap:** Asymmetric (2) solves the sharing problem — that is its whole point, so it can't be the answer.

</details>

#### 94. While transmitting signal in the data link layer, CSMA/CA is effective ______.

1. Before a collision
2. After a collision
3. Both before and after a collision
4. None of these

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Before a collision

**What this question is asking:** When is CSMA/CA effective.

**The one fact/formula you need:** CSMA/CA = Collision AVOIDANCE — it acts BEFORE a collision can happen (unlike CD, which detects after).

**Steps:**
1. CA senses the channel and waits/reserves before transmitting.
2. Its goal: prevent collisions from occurring at all (used in Wi-Fi).
3. Effective before a collision.

**Trap:** Do not swap CD and CA — Detection reacts AFTER; Avoidance prevents BEFORE.

</details>

#### 95. The subnet mask represented by the CIDR notation 25 (125) is

1. 255.255.255.0
2. 255.255.255.128
3. 255.255.255.192
4. 255.255.128.0

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 255.255.255.128

**What this question is asking:** Subnet mask for CIDR /25.

**The one fact/formula you need:** /25 = 25 leading 1s = 8 + 8 + 8 + 1; the last octet becomes 10000000 = 128.

**Steps:**
1. 25 bits: first three octets fully 1s = 255.255.255.
2. One bit left in the last octet: 10000000.
3. 10000000 = 128.
4. Mask = 255.255.255.128.

**Trap:** The stem's '(125)' is a typo for /25 — compute from the bit count, not the parenthetical.

</details>

#### 96. A routing protocol that refers to a gateway protocol which enables the Internet to exchange routing information within an autonomous system (AS) is known as

1. BGP
2. OSPF
3. RIP
4. Both B and C

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Both B and C

**What this question is asking:** Routing protocol family for exchanging routes WITHIN an autonomous system.

**The one fact/formula you need:** OSPF and RIP are Interior Gateway Protocols (IGPs) — they route INSIDE one AS; BGP routes BETWEEN ASs.

**Steps:**
1. 'Within an autonomous system' = interior routing.
2. OSPF (link-state) and RIP (distance-vector) are both IGPs.
3. Both B and C.

**Trap:** BGP (1) is the famous routing protocol — but it is EXterior; the stem says within.

</details>

#### 97. In ______, receiver’s data is prevented from being overwhelmed.

1. Flow control
2. Congestion control
3. Both flow and congestion control
4. None of these

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Flow control

**What this question is asking:** Which mechanism prevents the RECEIVER's data from being overwhelmed.

**The one fact/formula you need:** Flow control = sender adjusts its rate so the RECEIVER can keep up (end-to-end).

**Steps:**
1. Flow control matches transmission speed to receiver capacity.
2. Congestion control protects the NETWORK from overload, not the receiver.
3. Flow control.

**Trap:** Congestion control (2) is the near-miss — it protects routers/links; the stem says RECEIVER.

</details>

#### 98. Which mechanism controls the entry of data packets into the network; enabling a better use of a shared network infrastructure and avoiding congestive collapse?

1. Flow control
2. Congestion control
3. Both flow and congestion control
4. None of these

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Congestion control

**What this question is asking:** Which mechanism controls the entry of packets into the network to avoid congestive collapse.

**The one fact/formula you need:** Congestion control = regulates how much data enters the network, preventing collapse under overload.

**Steps:**
1. The stem describes NETWORK-wide protection, not one receiver.
2. Flow control is receiver-focused; congestion control is network-focused.
3. Congestion control.

**Trap:** 'Both' (3) is tempting — but the stem's 'entry into the network' and 'congestive collapse' are congestion-control signatures.

</details>

#### 99. In the cryptography world, RSA algorithm is used for ______.

1. Symmetric cryptography
2. Asymmetric cryptography
3. Both of the above
4. None of these

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Asymmetric cryptography

**What this question is asking:** RSA algorithm is used for which kind of cryptography.

**The one fact/formula you need:** RSA = asymmetric cryptography: a public key to encrypt/verify, a private key to decrypt/sign.

**Steps:**
1. RSA uses a mathematically linked key PAIR.
2. Symmetric algorithms (DES, AES) use one shared key.
3. Asymmetric cryptography.

**Trap:** AES is the symmetric giant — RSA's key pair is what makes it asymmetric.

</details>

#### 100. A digital signature is a mathematical technique which validates ______of the message, software or digital documents.

1. Authenticity
2. Message Integrity
3. Non-repudiation
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** A digital signature validates what of a message or document.

**The one fact/formula you need:** Digital signatures provide authenticity, integrity AND non-repudiation — all three.

**Steps:**
1. Authenticity: proves who signed (private key only the signer holds).
2. Integrity: the signature covers the document's hash — any change breaks it.
3. Non-repudiation: the signer cannot later deny signing.
4. All of the above.

**Trap:** People often stop at 'integrity' — but the private-key binding also gives authentication and non-repudiation.

</details>

#### 101. A process which verifies the identity of a user who wants to access the system is called

1. Authentication
2. Non-repudiation
3. Integrity
4. None of these

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Authentication

**What this question is asking:** Process that verifies the identity of a user wanting to access the system.

**The one fact/formula you need:** Authentication = verifying WHO you are (password, token, biometric).

**Steps:**
1. Verifying identity is authentication's definition.
2. Authorization comes AFTER, deciding what you may do.
3. Authentication.

**Trap:** Integrity (3) protects data from alteration — it says nothing about user identity.

</details>

#### 102. In information security, --- ensures that a message has not been tampered with or altered during transmission.

1. Authentication
2. Non-repudiation
3. Integrity
4. None of these

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Integrity

**What this question is asking:** What ensures a message has not been tampered with during transmission.

**The one fact/formula you need:** Integrity = the data is unchanged; typically verified with a hash/checksum.

**Steps:**
1. 'Not tampered with or altered' is the integrity definition.
2. Authentication proves identity; non-repudiation prevents denial.
3. Integrity.

**Trap:** Authentication (1) also 'verifies' — but it verifies WHO, not WHETHER the content changed.

</details>

#### 103. Which feature of digital signature ensures that no party can deny the authenticity of their signature on a document?

1. Authentication
2. Non-repudiation
3. Integrity
4. None of these

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Non-repudiation

**What this question is asking:** Which digital-signature feature stops a party from denying their signature.

**The one fact/formula you need:** Non-repudiation = the signer cannot later claim 'I didn't sign it' (only their private key could produce it).

**Steps:**
1. The stem describes denial-proofing — non-repudiation.
2. Authentication proves identity at signing time; integrity protects content.
3. Non-repudiation.

**Trap:** Authentication (1) is close — but it confirms identity AT signing; non-repudiation blocks DENIAL LATER.

</details>
