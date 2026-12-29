> Source: https://nec-license.gitbook.io/books/5.-concept-of-computer-network-and-network-security-system/mcqs/advanced-networking/set-1.md
> What: Computer book ch.5 — Advanced networking MCQ set 1
> Date: unknown

> For the complete documentation index, see [llms.txt](https://nec-license.gitbook.io/books/llms.txt). Markdown versions of documentation pages are available by appending `.md` to page URLs; this page is available as [Markdown](https://nec-license.gitbook.io/books/5.-concept-of-computer-network-and-network-security-system/mcqs/advanced-networking/set-1.md). Agents can also search and read this documentation through its [MCP server](https://nec-license.gitbook.io/books/~gitbook/mcp).

# set-1

#### 1. What is the main function of a network protocol?

1. To define the rules for transmitting data over a network
2. To provide a common language for communicating devices
3. To ensure the security of data transmission
4. Both a and b

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Both a and b

**What this question is asking:** What a network protocol's main function is.

**The one fact/formula you need:** A protocol = the rules for transmitting data over a network + a common language that lets different devices communicate.

**Steps:**
1. Option 1: defines transmission rules — true, that is what a protocol is.
2. Option 2: provides a common language for devices — true; protocols let heterogeneous machines interoperate.
3. Option 3 (security) is not the CORE function — security is layered on top (TLS, IPsec).
4. Both a and b are functions → option 4.

**Trap:** 'Ensure the security' (3) — protocols CAN carry security, but their core job is rules + common language.

</details>

#### 2. What is the OSI (Open Systems Interconnection) model used for?

1. To define the physical components of a network
2. To describe the process of transmitting data over a network
3. To provide a standardized framework for communication between devices in a network
4. To define the architecture of a computer

<details>

<summary>Show me the answer</summary>

**Answer:** 3. To provide a standardized framework for communication between devices in a network

**What this question is asking:** What the OSI model is used for.

**The one fact/formula you need:** OSI = a 7-layer STANDARDIZED reference framework describing how network communication happens.

**Steps:**
1. OSI is not a list of physical components (1) nor computer architecture (4).
2. It does describe the transmission process (2) — but its PURPOSE is standardization: one common reference all vendors build to.
3. Standardized framework for communication → option 3.

**Trap:** Option 2 ('describe the process') is half-right — the key word is STANDARDIZED: a shared reference model, not just a description.

</details>

#### 3. What is the difference between a switch and a router?

1. Switches are used to connect multiple devices to a single network, while routers are used to connect multiple networks together
2. Routers are used to connect multiple devices to a single network, while switches are used to connect multiple networks together
3. Switches are used to control the flow of data, while routers are used to direct data to its destination
4. Routers are used to control the flow of data, while switches are used to direct data to its destination

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Switches are used to connect multiple devices to a single network, while routers are used to connect multiple networks together

**What this question is asking:** The difference between a switch and a router.

**The one fact/formula you need:** Switch = connects devices within ONE network (layer 2, MAC). Router = connects DIFFERENT networks together (layer 3, IP).

**Steps:**
1. A switch forwards frames by MAC address inside a single LAN.
2. A router routes packets by IP address between separate networks.
3. Option 1 states exactly that; option 2 swaps the two devices.

**Trap:** Option 2 is option 1 with the device names SWAPPED — read carefully which job belongs to which device.

</details>

#### 4. What is the main function of a hub in a network?

1. To control the flow of data
2. To direct data to its destination
3. To connect multiple devices to a single network
4. To provide network security

<details>

<summary>Show me the answer</summary>

**Answer:** 3. To connect multiple devices to a single network

**What this question is asking:** A hub's main function.

**The one fact/formula you need:** Hub = a multi-port repeater: it joins devices to one network and repeats every signal to all ports.

**Steps:**
1. A hub receives a signal on one port and blasts it out all the others — no intelligence.
2. It does not control flow (1), direct to destinations (2), or provide security (4).
3. Its only job is connecting devices → option 3.

**Trap:** 'Direct data to its destination' (2) describes a switch/router — a hub directs NOTHING; it shouts to everyone.

</details>

#### 5. What is the primary function of a bridge in a network?

1. To connect multiple networks together
2. To connect multiple devices to a single network
3. To control the flow of data between two or more networks
4. To provide network security

<details>

<summary>Show me the answer</summary>

**Answer:** 3. To control the flow of data between two or more networks

**What this question is asking:** A bridge's primary function.

**The one fact/formula you need:** Bridge = joins two network segments and FILTERS traffic by MAC address (forward, filter, flood decisions).

**Steps:**
1. A bridge connects two segments of a network.
2. It decides what crosses the boundary by reading MAC addresses — controlling the flow between segments.
3. The book's option 3 captures that filtering role.

**Trap:** 'Connect multiple devices to a single network' (2) is hub/switch territory — a bridge's distinguishing feature is FILTERING between segments.

</details>

#### 6. What is the most common type of transmission media used in networking?

1. Twisted pair cable
2. Coaxial cable
3. Optical fiber
4. Wireless

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Twisted pair cable

**What this question is asking:** The most common type of transmission media.

**The one fact/formula you need:** Twisted pair cable dominates LANs — cheap, flexible, easy to install.

**Steps:**
1. Twisted pair (Cat5e/Cat6) is the default cabling in LANs worldwide.
2. Coax is legacy; fiber is growing but costlier; wireless is a medium but not the book's 'most common' pick.
3. Twisted pair cable → option 1.

**Trap:** Wireless (4) is everywhere in homes — but the book's answer for 'most common transmission media' is twisted pair cable.

</details>

#### 7. What is the OSI model used for?

1. To define the physical components of a network
2. To describe the process of transmitting data over a network
3. To provide a standardized framework for communication between devices in a network
4. To define the architecture of a computer

<details>

<summary>Show me the answer</summary>

**Answer:** 3. To provide a standardized framework for communication between devices in a network

**What this question is asking:** What the OSI model is used for (repeat).

**The one fact/formula you need:** OSI = a standardized 7-layer communication framework.

**Steps:**
1. Same fact as the earlier OSI question.
2. It standardizes how devices communicate — a reference framework, not hardware specs.
3. Option 3.

**Trap:** Same trap as before — option 2 is half-right; STANDARDIZATION is the point.

</details>

#### 8. How many layers does the OSI model have?

1. 4 layers
2. 5 layers
3. 7 layers
4. 8 layers

<details>

<summary>Show me the answer</summary>

**Answer:** 3. 7 layers

**What this question is asking:** How many layers the OSI model has.

**The one fact/formula you need:** OSI = 7 layers: Physical, Data Link, Network, Transport, Session, Presentation, Application.

**Steps:**
1. Count bottom-up: 1 Physical, 2 Data Link, 3 Network, 4 Transport.
2. Then 5 Session, 6 Presentation, 7 Application.
3. Seven layers.

**Trap:** 4 is the TCP/IP count — do not mix the two models' layer numbers.

</details>

#### 9. Which layer of the OSI model is responsible for reliable end-to-end data transmission?

1. Physical layer
2. Data Link layer
3. Network layer
4. Transport layer

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Transport layer

**What this question is asking:** Which OSI layer handles reliable end-to-end data transmission.

**The one fact/formula you need:** Transport (L4) = end-to-end reliability: sequencing, acknowledgments, retransmission (TCP).

**Steps:**
1. 'End-to-end' means across the whole path, host to host — layer 4's domain.
2. Physical and Data Link work hop-by-hop; Network routes without reliability guarantees.
3. Reliable end-to-end = Transport layer.

**Trap:** Network layer (3) gets data across — but WITHOUT reliability; that guarantee is TCP's (L4) job.

</details>

#### 10. Which layer of the OSI model is responsible for defining the electrical and physical specifications for transmitting data over a network?

1. Physical layer
2. Data Link layer
3. Network layer
4. Transport layer

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Physical layer

**What this question is asking:** Which layer defines electrical and physical specifications.

**The one fact/formula you need:** Physical (L1) = voltages, cable standards, connector pinouts, bit timing.

**Steps:**
1. The stem's words 'electrical and physical specifications' ARE the Physical layer's definition.
2. Higher layers deal with logic and addressing, not volts and pins.
3. Physical layer.

**Trap:** Data Link (2) also touches the wire — but cabling and voltage specs belong to L1.

</details>

#### 11. Which layer of the OSI model is responsible for providing a standardized way of transmitting data between devices on a network?

1. Physical layer
2. Data Link layer
3. Network layer
4. Session layer

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Data Link layer

**What this question is asking:** Which layer provides a standardized way of transmitting data between devices on a network.

**The one fact/formula you need:** Data Link (L2) = framing, MAC addressing, medium access — how devices on ONE network actually exchange data.

**Steps:**
1. 'Between devices on a network' = same local network → layer 2's domain.
2. Data Link standardizes frames and access methods (Ethernet, Wi-Fi).
3. Data Link layer.

**Trap:** Physical (1) carries the raw bits — but the standardized exchange FORMAT between devices is L2.

</details>

#### 12. Which layer of the OSI model is responsible for managing the flow of data between applications on different devices?

1. Physical layer
2. Data Link layer
3. Presentation layer
4. Application layer

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Application layer

**What this question is asking:** Which layer manages the flow of data between applications on different devices (per the book).

**The one fact/formula you need:** The book keys the Application layer — note that textbook end-to-end FLOW CONTROL is the Transport layer's job, and Transport is absent from this question's options.

**Steps:**
1. Options are Physical, Data Link, Presentation, Application — no Transport layer offered.
2. Data originates and terminates at APPLICATIONS; the book assigns this responsibility to the Application layer.
3. Pick Application (4) as the book's key.

**Trap:** If you know flow control = Transport layer, you'll notice Transport is missing — don't substitute Data Link (hop-to-hop flow); the book wants Application here.

</details>

#### 13. Which layer of the OSI model is responsible for breaking down data into smaller units for transmission over a network?

1. Physical layer
2. Data Link layer
3. Network layer
4. Session layer

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Network layer

**What this question is asking:** Which layer breaks data into smaller units for transmission.

**The one fact/formula you need:** The Network layer (L3) packetizes data into addressed packets for transmission across networks.

**Steps:**
1. Large data must be broken into packets to travel through networks.
2. Packetization with addressing = Network layer's job.
3. Network layer.

**Trap:** Splitting into SEGMENTS is Transport's job (L4, not among the options) — but 'packets for transmission over a network' is the book's L3 answer.

</details>

#### 14. Which layer of the OSI model is responsible for ensuring the integrity and accuracy of data transmission over a network?

1. Physical layer
2. Data Link layer
3. Network layer
4. Transport layer

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Transport layer

**What this question is asking:** Which layer ensures integrity and accuracy of data transmission.

**The one fact/formula you need:** Transport (L4, TCP) = error detection, sequencing, retransmission — accurate end-to-end delivery.

**Steps:**
1. Integrity and accuracy = checksums plus retransmission of lost or corrupted data.
2. That reliability machinery lives at the Transport layer.
3. Transport layer.

**Trap:** Data Link (2) checks individual frames too — but END-to-END integrity across the path is Transport's job.

</details>

#### 15. Which layer of the OSI model is responsible for establishing, maintaining, and terminating connections between applications on different devices?

1. Physical layer
2. Data Link layer
3. Network layer
4. Session layer

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Session layer

**What this question is asking:** Which layer establishes, maintains and terminates connections between applications.

**The one fact/formula you need:** Session (L5) = dialogue control: set up, keep alive, and end conversations between applications.

**Steps:**
1. 'Establish, maintain, terminate' is the session lifecycle.
2. That is the Session layer's textbook definition.
3. Session layer.

**Trap:** TCP connections live at Transport (L4) — but connections 'between APPLICATIONS' (dialogues) are the Session layer's label.

</details>

#### 16. Which layer of the OSI model is responsible for ensuring the secure and confidential transmission of data over a network?

1. Physical layer
2. Data Link layer
3. Network layer
4. Security layer

> ⚠️ **BROKEN QUESTION — do not memorize the answer.** The options include a 'Security layer', but the OSI model has no such layer (Physical, Data Link, Network, Transport, Session, Presentation, Application). Confidentiality/encryption is the job of the Presentation layer (L6), which is not among the options; the explanation merely restates the invented option. Concept tested: **OSI has exactly 7 layers; encryption/formatting = Presentation layer**. Exam tactic: flag in Pass 1; in Pass 2, if forced, pick the book's key (4) within 60 seconds — but do not memorize 'Security layer' as a real OSI layer.

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Security layer

**What this question is asking:** Which layer ensures secure and confidential transmission (per the book's options).

**The one fact/formula you need:** OSI has 7 layers — Physical, Data Link, Network, Transport, Session, Presentation, Application. There is NO 'Security layer'; confidentiality/encryption is the Presentation layer's (L6) job, and it is not among the options.

**Steps:**
1. Options 1-3 are real layers but do not provide confidentiality: Physical (bits), Data Link (frames), Network (routing).
2. The book keys option 4, 'Security layer' — but no such layer exists in the OSI model.
3. The technically correct answer would be the Presentation layer (encryption/formatting) — absent from the options.
4. Keep the book's key (4) for scoring, but treat this item as broken (see the note above the answer).

**Trap:** 'Security layer' sounds official — it is NOT an OSI layer; if the exam repeats this, memorize the book's key but know Presentation is the real encryption layer.

</details>

#### 17. What is the main purpose of the TCP/IP model?

1. To provide a standardized way of transmitting data between devices on a network
2. To define the electrical and physical specifications for transmitting data over a network
3. To ensure the reliability and accuracy of data transmission over a network
4. To define the architecture of a computer

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To provide a standardized way of transmitting data between devices on a network

**What this question is asking:** The TCP/IP model's main purpose.

**The one fact/formula you need:** TCP/IP = a simplified 4-layer framework that standardizes how data moves between devices on networks — the Internet's actual model.

**Steps:**
1. Like OSI, TCP/IP is a communication reference framework.
2. It is not about electrical specs (2) or computer architecture (4).
3. 'Reliability and accuracy' (3) is only the Transport layer's part — not the model's purpose.
4. Standardized transmission between devices → option 1.

**Trap:** Option 3 (reliability) — that is just ONE layer's job (Transport); the model's purpose is the whole standardized framework.

</details>

#### 18. How many layers does the TCP/IP model have?

1. 4 layers
2. 5 layers
3. 7 layers
4. 2 layers

<details>

<summary>Show me the answer</summary>

**Answer:** 1. 4 layers

**What this question is asking:** How many layers the TCP/IP model has.

**The one fact/formula you need:** TCP/IP = 4 layers: Network Access, Internet, Transport, Application.

**Steps:**
1. Count: Network Access (1), Internet (2), Transport (3), Application (4).
2. Four layers.
3. (OSI has 7 — a common swap.)

**Trap:** 7 (option 3) is the OSI count — the two models' layer numbers are the classic confusion.

</details>

#### 19. Which layer of the TCP/IP model is responsible for establishing, maintaining, and terminating connections between applications on different devices?

1. Network Access layer
2. Internet layer
3. Application layer
4. Transport layer

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Transport layer

**What this question is asking:** Which TCP/IP layer establishes, maintains and terminates connections between applications.

**The one fact/formula you need:** In TCP/IP, the Transport layer (TCP) owns connection setup and teardown — three-way handshake, sequence numbers, FIN.

**Steps:**
1. Connection management = TCP's handshake/termination machinery.
2. In TCP/IP that sits at the Transport layer (OSI splits it across Session + Transport).
3. Transport layer.

**Trap:** OSI would say Session for 'connections between applications' — but in the TCP/IP model, Transport (TCP) does it.

</details>

#### 20. Which layer of the TCP/IP model is responsible for transmitting data over a network?

1. Network Access layer
2. Internet layer
3. Application layer
4. Transport layer

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Network Access layer

**What this question is asking:** Which TCP/IP layer transmits data over a network.

**The one fact/formula you need:** The Network Access (link) layer = actual transmission: framing, MAC, putting bits on the wire.

**Steps:**
1. Physical transmission happens at the bottom of the stack.
2. TCP/IP's Network Access layer covers hardware + framing — the actual sending.
3. Network Access layer.

**Trap:** Internet layer (2) chooses ROUTES — but putting data on the wire is Network Access's job.

</details>

#### 21. Which layer of the TCP/IP model is responsible for ensuring the reliability and accuracy of data transmission over a network?

1. Network Access layer
2. Internet layer
3. Application layer
4. Transport layer

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Transport layer

**What this question is asking:** Which TCP/IP layer ensures reliability and accuracy.

**The one fact/formula you need:** Transport (TCP) = sequencing, acknowledgments, retransmission — reliable delivery.

**Steps:**
1. Reliability machinery = TCP at the Transport layer.
2. The Internet layer (IP) is best-effort — no delivery guarantees.
3. Transport layer.

**Trap:** 'Internet layer' (2) sounds like it should guarantee everything — IP is deliberately UNRELIABLE (best-effort).

</details>

#### 22. What is the main function of the Internet layer in the TCP/IP model?

1. To provide a standardized way of transmitting data between devices on a network
2. To control the flow of data between applications on different devices
3. To manage the routing of data between networks
4. To ensure the security of data transmission over a network

<details>

<summary>Show me the answer</summary>

**Answer:** 3. To manage the routing of data between networks

**What this question is asking:** The Internet layer's main function in TCP/IP.

**The one fact/formula you need:** Internet layer = IP: logical addressing + ROUTING packets between networks.

**Steps:**
1. The Internet layer's protocol is IP.
2. Its job: addressing and routing across network boundaries.
3. 'Manage the routing of data between networks'.

**Trap:** Option 1 (standardized transmission) is too broad — that describes the whole model; flow control (2) is Transport's job.

</details>

#### 23. What is the main function of a hub in a network?

1. To control the flow of data
2. To direct data to its destination
3. To connect multiple devices to a single network
4. To provide network security

<details>

<summary>Show me the answer</summary>

**Answer:** 3. To connect multiple devices to a single network

**What this question is asking:** A hub's main function (repeat).

**The one fact/formula you need:** Hub = multi-port repeater joining devices to one network, broadcasting to all ports.

**Steps:**
1. Same fact as the earlier hub question.
2. No flow control, no directing, no security — just connection.
3. Connects multiple devices to a single network.

**Trap:** Same trap — 'direct to destination' (2) is switch/router behavior; a hub repeats to everyone.

</details>

#### 24. What is the primary function of a bridge in a network?

1. To connect multiple networks together
2. To connect multiple devices to a single network
3. To control the flow of data between two or more networks
4. To provide network security

<details>

<summary>Show me the answer</summary>

**Answer:** 3. To control the flow of data between two or more networks

**What this question is asking:** A bridge's primary function (repeat).

**The one fact/formula you need:** Bridge = joins segments and filters traffic by MAC address.

**Steps:**
1. Same fact as the earlier bridge question.
2. It controls which frames cross between segments.
3. Control the flow of data between two or more segments.

**Trap:** Same trap — connecting devices to one network (2) is hub/switch territory.

</details>

#### 25. What is the difference between a switch and a router?

1. Switches are used to connect multiple devices to a single network, while routers are used to connect multiple networks together
2. Routers are used to connect multiple devices to a single network, while switches are used to connect multiple networks together
3. Switches are used to control the flow of data, while routers are used to direct data to its destination
4. Routers are used to control the flow of data, while switches are used to direct data to its destination

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Switches are used to connect multiple devices to a single network, while routers are used to connect multiple networks together

**What this question is asking:** Switch vs router difference (repeat).

**The one fact/formula you need:** Switch = devices within one network (L2, MAC). Router = different networks together (L3, IP).

**Steps:**
1. Same fact as the earlier switch/router question.
2. Option 1 states it correctly; option 2 swaps the devices.
3. Option 1.

**Trap:** Same trap — option 2 is the swapped version of option 1.

</details>

#### 26. What is the main function of a router in a network?

1. To connect multiple devices to a single network
2. To control the flow of data between two or more networks
3. To direct data to its destination based on its IP address
4. To provide network security

<details>

<summary>Show me the answer</summary>

**Answer:** 3. To direct data to its destination based on its IP address

**What this question is asking:** A router's main function.

**The one fact/formula you need:** Router = reads destination IP addresses and forwards packets toward the destination using routing tables.

**Steps:**
1. Routers work at layer 3 — they read IP addresses.
2. 'Connecting devices to a single network' (1) is switch/hub work; 'controlling flow between networks' (2) is vague firewall-ish language.
3. Directing data to its destination based on IP address.

**Trap:** Option 2 mentions networks — but a router's defining action is IP-based DIRECTING (routing), not flow control.

</details>

#### 27. What is the main difference between a hub and a switch?

1. Hubs connect multiple devices to a single network, while switches connect multiple networks together
2. Switches connect multiple devices to a single network, while hubs connect multiple networks together
3. Hubs broadcast data to all connected devices, while switches only transmit data to the intended recipient
4. Switches broadcast data to all connected devices, while hubs only transmit data to the intended recipient

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Hubs broadcast data to all connected devices, while switches only transmit data to the intended recipient

**What this question is asking:** The main difference between a hub and a switch.

**The one fact/formula you need:** Hub = repeats to ALL ports; switch = learns MAC addresses and sends only to the intended port.

**Steps:**
1. Hub: no intelligence — every incoming bit goes out every other port.
2. Switch: MAC address table — the frame goes only to the destination port.
3. Option 3 states exactly that.

**Trap:** Options 1-2 talk about 'connecting devices' vs 'connecting networks' — irrelevant here; BOTH hub and switch connect devices within one network.

</details>

#### 28. What is the main function of a hub in a network?

1. To control the flow of data
2. To direct data to its destination
3. To connect multiple devices to a single network
4. To provide network security

<details>

<summary>Show me the answer</summary>

**Answer:** 3. To connect multiple devices to a single network

**What this question is asking:** A hub's main function (repeat).

**The one fact/formula you need:** Hub = multi-port repeater joining devices to one network.

**Steps:**
1. Same fact as the earlier hub questions.
2. It connects devices and broadcasts everything.
3. Connects multiple devices to a single network.

**Trap:** Same trap — a hub provides no security (4) and directs nothing (2).

</details>

#### 29. How does a hub handle data transmission in a network?

1. It broadcasts data to all connected devices
2. It transmits data only to the intended recipient
3. It routes data to its destination based on its IP address
4. It provides network security

<details>

<summary>Show me the answer</summary>

**Answer:** 1. It broadcasts data to all connected devices

**What this question is asking:** How a hub handles data transmission.

**The one fact/formula you need:** Hub = multi-port repeater: signal in one port goes out ALL other ports.

**Steps:**
1. The hub has no addressing brain — it cannot pick a recipient.
2. Everything received is broadcast to all connected devices.
3. Broadcasts to all connected devices.

**Trap:** 'Routes based on IP' (3) — a hub is layer 1; it has no idea what an IP address is.

</details>

#### 30. What type of topology does a hub use in a network?

1. Star topology
2. Bus topology
3. Ring topology
4. Mesh topology

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Star topology

**What this question is asking:** The topology a hub uses.

**The one fact/formula you need:** All devices connect to one central hub = physical STAR.

**Steps:**
1. Every node has its own cable to the central hub.
2. Central device + spokes = star topology.
3. Star.

**Trap:** Traffic flows logically like a shared bus — but the PHYSICAL wiring around a hub is star.

</details>

#### 31. What is the main disadvantage of using a hub in a network?

1. It provides network security
2. It is slow and less efficient compared to other networking devices
3. It is expensive
4. It is only suitable for small networks

<details>

<summary>Show me the answer</summary>

**Answer:** 2. It is slow and less efficient compared to other networking devices

**What this question is asking:** The main disadvantage of a hub.

**The one fact/formula you need:** Hub broadcasts to everyone — wasted bandwidth, collisions, congestion, no privacy.

**Steps:**
1. Broadcasting to all ports wastes capacity and invites collisions.
2. All devices share one collision domain — slow and inefficient.
3. Hubs are actually CHEAP (3 wrong) and work at any size (4 wrong).

**Trap:** 'Expensive' (3) — hubs are the cheapest networking device; the drawback is efficiency, not price.

</details>

#### 32. What type of devices can be connected to a hub in a network?

1. Computers, printers, and other network devices
2. Only computers
3. Only printers
4. Only routers

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Computers, printers, and other network devices

**What this question is asking:** What devices can be connected to a hub.

**The one fact/formula you need:** A hub joins ANY networked devices — PCs, printers, servers, everything with a port.

**Steps:**
1. A hub is device-agnostic at layer 1 — it just repeats bits.
2. Any device with an NIC can join: computers, printers, other gear.
3. 'Only computers/printers/routers' are all too narrow.

**Trap:** 'Only routers' (4) sounds enterprise-ish — but a hub accepts anything that plugs into a port.

</details>

#### 33. What is the main function of a router in a network?

1. To connect multiple devices to a single network
2. To control the flow of data between two or more networks
3. To direct data to its destination based on its IP address
4. To provide network security

<details>

<summary>Show me the answer</summary>

**Answer:** 3. To direct data to its destination based on its IP address

**What this question is asking:** A router's main function (repeat).

**The one fact/formula you need:** Router = directs packets to their destination using IP addresses.

**Steps:**
1. Same fact as the earlier router question.
2. Routing tables + destination IPs = directed forwarding.
3. Directs data to its destination based on its IP address.

**Trap:** Same trap — connecting devices (1) is switch work; the router's job is IP-based directing.

</details>

#### 34. How does a router handle data transmission in a network?

1. It broadcasts data to all connected devices
2. It transmits data only to the intended recipient
3. It routes data to its destination based on its IP address
4. It provides network security

<details>

<summary>Show me the answer</summary>

**Answer:** 3. It routes data to its destination based on its IP address

**What this question is asking:** How a router handles data transmission.

**The one fact/formula you need:** Router = layer 3: uses IP addresses and routing tables to forward packets toward destinations.

**Steps:**
1. Routers read destination IPs and consult routing tables.
2. They don't broadcast everywhere (hub) and don't guarantee one recipient (switch's MAC job).
3. Routes data to its destination based on IP address.

**Trap:** 'Only to the intended recipient' (2) — that precision is a SWITCH's MAC behavior; routers make best-effort hop-by-hop decisions.

</details>

#### 35. What type of topology does a router use in a network?

1. Star topology
2. Bus topology
3. Ring topology
4. Mesh topology

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Mesh topology

**What this question is asking:** The topology a router uses.

**The one fact/formula you need:** The book's answer: routers often form MESH backbones — multiple paths exist between networks.

**Steps:**
1. Router interconnection allows redundant paths between networks.
2. Multiple paths = mesh — the book's pick for router topology.
3. Mesh.

**Trap:** Star (1) is what hubs/switches create — routers linking networks commonly form meshed, multi-path backbones.

</details>

#### 36. What is the main advantage of using a router in a network?

1. It provides network security
2. It is fast and efficient compared to other networking devices
3. It is expensive
4. It is only suitable for small networks

<details>

<summary>Show me the answer</summary>

**Answer:** 2. It is fast and efficient compared to other networking devices

**What this question is asking:** The main advantage of a router.

**The one fact/formula you need:** Routers direct packets precisely by IP — no pointless broadcasting, efficient path selection.

**Steps:**
1. Unlike hubs, routers send data only where it needs to go.
2. Routing tables pick good paths — efficient transmission.
3. 'Fast and efficient compared to other networking devices'.

**Trap:** 'Provides network security' (1) — routers have ACLs/firewall features, but the book's stated advantage is efficiency.

</details>

#### 37. What type of devices can be connected to a router in a network?

1. Computers, printers, and other network devices
2. Only computers
3. Only printers
4. Only hubs

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Computers, printers, and other network devices

**What this question is asking:** What devices can be connected to a router.

**The one fact/formula you need:** Routers connect diverse networked devices and networks — PCs, printers, servers, other routers.

**Steps:**
1. A router's ports accept any networked device or downstream network.
2. 'Only computers/printers/hubs' are all too narrow.
3. Computers, printers, and other network devices.

**Trap:** 'Only hubs' (4) — a hub is just one of many things you can hang off a router.

</details>

#### 38. What is the main function of a switch in a network?

1. To control the flow of data
2. To direct data to its destination
3. To connect multiple devices to a single network
4. To provide network security

<details>

<summary>Show me the answer</summary>

**Answer:** 3. To connect multiple devices to a single network

**What this question is asking:** A switch's main function.

**The one fact/formula you need:** Switch = multi-port bridge with a MAC table: connects devices within one LAN and forwards intelligently.

**Steps:**
1. The switch joins many devices into ONE network (a LAN).
2. It does more than a hub (MAC-based forwarding) but stays within one network.
3. Connects multiple devices to a single network.

**Trap:** 'Direct data to its destination' (2) is also true of a switch — but the book's 'main function' here is CONNECTING devices to one network; directing is HOW it does it.

</details>

#### 39. How does a switch handle data transmission in a network?

1. It broadcasts data to all connected devices
2. It transmits data only to the intended recipient
3. It routes data to its destination based on its IP address
4. It provides network security

<details>

<summary>Show me the answer</summary>

**Answer:** 2. It transmits data only to the intended recipient

**What this question is asking:** How a switch handles data transmission.

**The one fact/formula you need:** Switch learns MAC addresses per port — frames go only to the destination port.

**Steps:**
1. The switch builds a MAC address table by watching source addresses.
2. Frames for a known MAC exit only that port (flooded only when unknown).
3. Transmits only to the intended recipient.

**Trap:** 'Broadcasts to all' (1) is the HUB's behavior — the switch exists precisely to avoid that.

</details>

#### 40. What type of topology does a switch use in a network?

1. Star topology
2. Bus topology
3. Ring topology
4. Mesh topology

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Star topology

**What this question is asking:** The topology a switch uses.

**The one fact/formula you need:** Every device connects to one central switch = star.

**Steps:**
1. Each device has its own link to the switch.
2. Central device + spokes = star.
3. Star.

**Trap:** Same subtlety as the hub question — physically star, even though the switch forwards intelligently.

</details>

#### 41. What is the main advantage of using a switch in a network?

1. It provides network security
2. It is fast and efficient compared to other networking devices
3. It is expensive
4. It is only suitable for small networks

<details>

<summary>Show me the answer</summary>

**Answer:** 2. It is fast and efficient compared to other networking devices

**What this question is asking:** The main advantage of a switch.

**The one fact/formula you need:** MAC-based forwarding = targeted delivery, no broadcast waste, full-duplex per port.

**Steps:**
1. Switches send frames only to the destination port.
2. No shared-medium collisions like a hub — faster, more efficient.
3. 'Fast and efficient compared to other networking devices'.

**Trap:** 'Provides network security' (1) — port isolation helps a little, but the switch's headline advantage is efficiency.

</details>

#### 42. What type of devices can be connected to a switch in a network?

1. Computers, printers, and other network devices
2. Only computers
3. Only printers
4. Only routers

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Computers, printers, and other network devices

**What this question is asking:** What devices can be connected to a switch.

**The one fact/formula you need:** Switch ports accept any wired network device — PCs, printers, servers, access points, router uplinks.

**Steps:**
1. PCs, printers, servers, Wi-Fi access points — all fine.
2. 'Only computers/printers/routers' are too narrow.
3. Computers, printers, and other network devices.

**Trap:** 'Only routers' (4) — routers connect TO switches, but a switch serves far more device types.

</details>

#### 43. In which layer of the OSI model does a hub operate?

1. Physical layer
2. Data Link layer
3. Network layer
4. Transport layer

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Physical layer

**What this question is asking:** Which OSI layer a hub operates in.

**The one fact/formula you need:** Hub = layer 1 device: repeats bits/signals, no addressing intelligence.

**Steps:**
1. Hubs understand nothing but electrical signals on ports.
2. No frames, no addresses — pure Physical layer.
3. Physical layer.

**Trap:** 'Data Link' (2) is the switch/bridge layer — a hub predates addressing intelligence; it is pure L1.

</details>

#### 44. In which layer of the OSI model does a bridge operate?

1. Physical layer
2. Data Link layer
3. Network layer
4. Transport layer

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Data Link layer

**What this question is asking:** Which OSI layer a bridge operates in.

**The one fact/formula you need:** Bridge = layer 2: filters and forwards FRAMES using MAC addresses.

**Steps:**
1. Bridges read MAC addresses inside frames.
2. Frame-level processing = Data Link layer.
3. Data Link layer.

**Trap:** 'Network' (3) — bridges never look at IP addresses; that is router territory.

</details>

#### 45. In which layer of the OSI model does a switch operate?

1. Physical layer
2. Data Link layer
3. Network layer
4. Transport layer

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Data Link layer

**What this question is asking:** Which OSI layer a switch operates in.

**The one fact/formula you need:** Switch = layer 2 (a multi-port bridge): MAC-table-based frame forwarding.

**Steps:**
1. Switches forward frames by destination MAC.
2. That is Data Link layer work.
3. Data Link layer.

**Trap:** L3 switches exist in real life — but the classic exam answer is Data Link.

</details>

#### 46. In which layer of the OSI model does a router operate?

1. Physical layer
2. Data Link layer
3. Network layer
4. Transport layer

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Network layer

**What this question is asking:** Which OSI layer a router operates in.

**The one fact/formula you need:** Router = layer 3: IP addressing and routing between networks.

**Steps:**
1. Routers read IP addresses and choose paths.
2. That is the Network layer's definition.
3. Network layer.

**Trap:** Data Link (2) — routers go one layer HIGHER than bridges/switches; that is the whole point of L3.

</details>

#### 47. In which layer of the OSI model do transmission media (e.g., Ethernet cable, Wi-Fi, etc.) operate?

1. Physical layer
2. Data Link layer
3. Network layer
4. Transport layer

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Physical layer

**What this question is asking:** Which OSI layer transmission media (cables, Wi-Fi) belong to.

**The one fact/formula you need:** Media = layer 1: the physical signals and wires themselves.

**Steps:**
1. Cables, radio waves and their signaling are the Physical layer's domain.
2. Nothing above L1 deals with the medium itself.
3. Physical layer.

**Trap:** Wi-Fi FRAMING (L2) sits above the medium — the medium itself is L1.

</details>

#### 48. In which layer of the TCP/IP model does a hub operate?

1. Network Access layer
2. Internet layer
3. Application layer
4. Transport layer

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Network Access layer

**What this question is asking:** Which TCP/IP layer a hub operates in.

**The one fact/formula you need:** TCP/IP's Network Access layer covers hardware/physical transmission — hubs live there.

**Steps:**
1. TCP/IP's bottom layer (Network Access) includes the physical hardware.
2. Hubs are pure signal repeaters — Network Access.
3. Network Access layer.

**Trap:** OSI says 'Physical' — in TCP/IP's 4-layer naming, that territory is the Network Access layer.

</details>

#### 49. In which layer of the TCP/IP model does a router operate?

1. Network Access layer
2. Internet layer
3. Application layer
4. Transport layer

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Internet layer

**What this question is asking:** Which TCP/IP layer a router operates in.

**The one fact/formula you need:** Routers do IP routing = the Internet layer's job in TCP/IP.

**Steps:**
1. The Internet layer = IP addressing + routing.
2. Routers route by IP — Internet layer.
3. Internet layer.

**Trap:** OSI calls this the 'Network' layer — in TCP/IP's naming, the equivalent is the Internet layer.

</details>

#### 50. In which layer of the TCP/IP model does a switch operate?

1. Network Access layer
2. Internet layer
3. Application layer
4. Transport layer

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Network Access layer

**What this question is asking:** Which TCP/IP layer a switch operates in.

**The one fact/formula you need:** Switches do MAC/frame-level work = TCP/IP's Network Access layer.

**Steps:**
1. TCP/IP's Network Access layer covers framing + media access (OSI's Data Link + Physical).
2. Switches forward frames by MAC — Network Access.
3. Network Access layer.

**Trap:** OSI says 'Data Link' — but TCP/IP folds that into the Network Access layer.

</details>
