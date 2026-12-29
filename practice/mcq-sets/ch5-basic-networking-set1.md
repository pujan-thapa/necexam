> Source: https://nec-license.gitbook.io/books/5.-concept-of-computer-network-and-network-security-system/mcqs/basic-networking/set-1.md
> What: Computer book ch.5 — Basic networking MCQ set 1
> Date: unknown

> For the complete documentation index, see [llms.txt](https://nec-license.gitbook.io/books/llms.txt). Markdown versions of documentation pages are available by appending `.md` to page URLs; this page is available as [Markdown](https://nec-license.gitbook.io/books/5.-concept-of-computer-network-and-network-security-system/mcqs/basic-networking/set-1.md). Agents can also search and read this documentation through its [MCP server](https://nec-license.gitbook.io/books/~gitbook/mcp).

# set-1

#### 1. ______is not true in case of OSI and TCP/IP model.

1. The OSI Model is a logical and conceptual model that defines how communication needs to be done
2. TCP/IP model depends on standard protocols that assigns the network of hosts over the Internet.
3. Both OSI and TCP/IP models are protocol independent
4. None of these

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Both OSI and TCP/IP models are protocol independent

**What this question is asking:** Which statement about the OSI and TCP/IP models is NOT true.

**The one fact/formula you need:** OSI = a conceptual reference model, protocol-INDEPENDENT. TCP/IP = built on and depends on real protocols (TCP, IP), so it is protocol-DEPENDENT.

**Steps:**
1. Statement 1: OSI is a logical/conceptual model — TRUE, that is exactly what a reference model is.
2. Statement 2: TCP/IP depends on standard protocols — TRUE, the model IS the protocol suite.
3. Statement 3 claims BOTH are protocol-independent — false for TCP/IP, so this is the 'not true' statement.

**Trap:** 'None of these' (4) tempts if both statements look fine — but statement 3's word 'both' is the lie: TCP/IP is protocol-dependent.

</details>

#### 2. A computer has just been installed on the Ethernet LAN but it is not communicating with the network, then what should be done at first?

1. Update the NIC driver
2. Verify the IP address configuration on the workstation
3. Verify the connectivity on the computer’s network card
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Verify the IP address configuration on the workstation

**What this question is asking:** First troubleshooting step when a newly installed PC cannot communicate on the LAN.

**The one fact/formula you need:** New-install failures are usually configuration, not hardware — verify the IP address configuration (address, mask, gateway) before touching drivers or cables.

**Steps:**
1. A fresh install most often fails because the IP settings are missing or wrong (no static IP, no DHCP lease).
2. Verifying IP configuration is the cheapest, fastest check — if it is wrong, fix it and you are done.
3. Only escalate to NIC driver / cable checks if the configuration is correct.

**Trap:** 'All of the above' (4) is tempting — but the question asks for the FIRST action, and the book's order is IP config first, hardware later.

</details>

#### 3. Which of the following commands is not used in the troubleshooting of computer networks?

1. Ping
2. Tracert
3. Ipconfig
4. Chkdsk

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Chkdsk

**What this question is asking:** Which command is NOT used for network troubleshooting.

**The one fact/formula you need:** Ping, Tracert and Ipconfig are network tools; Chkdsk checks the DISK and file system for errors.

**Steps:**
1. Ping tests reachability; Tracert traces the path hop by hop; Ipconfig shows the IP configuration — all network diagnostics.
2. Chkdsk = 'check disk' — it repairs file-system errors and never touches the network stack.
3. So Chkdsk is the odd one out.

**Trap:** All four sound like system commands — but only Chkdsk works on storage, not on the network.

</details>

#### 4. In network troubleshooting, which of the following commands is used?

1. Netstat
2. Nslookup
3. Tracert
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Which commands are used in network troubleshooting.

**The one fact/formula you need:** Netstat (connections/ports), Nslookup (DNS lookups) and Tracert (path to destination) are all network diagnostics.

**Steps:**
1. Netstat displays active connections, routing tables and interfaces.
2. Nslookup queries DNS records — it verifies name resolution, a common failure point.
3. Tracert lists every router (hop) between you and the destination.
4. All three are standard troubleshooting commands.

**Trap:** 'Nslookup only does DNS' — wrong; DNS resolution failures ARE network problems, so Nslookup counts as a network tool.

</details>

#### 5. Which server maintains a directory of domain names and translate them to Internet Protocol (IP) addresses.

1. DNS Server
2. DHCP Server
3. Web Server
4. Database Server

<details>

<summary>Show me the answer</summary>

**Answer:** 1. DNS Server

**What this question is asking:** Which server maintains a directory that translates domain names into IP addresses.

**The one fact/formula you need:** DNS = the Internet's phone book: domain name → IP address.

**Steps:**
1. Humans type www.example.com; the network needs an IP such as 93.158.136.164.
2. The directory performing that name-to-IP translation is the DNS server.
3. DHCP assigns IPs, web servers host sites, database servers store data — none translate names.

**Trap:** DHCP (2) also handles IP addresses — but it ASSIGNS them dynamically; it does not translate NAMES to IPs.

</details>

#### 6. Which data link sub-layer carries out data link functions that depend upon the type of medium?

1. Logical link control
2. Media access control
3. Network interface control
4. Error Control

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Media access control

**What this question is asking:** Which data link sub-layer performs functions that depend on the type of medium.

**The one fact/formula you need:** The data link layer splits into LLC (medium-INDEPENDENT logic) and MAC (medium-DEPENDENT access to the physical medium).

**Steps:**
1. IEEE 802 splits layer 2 in two: LLC on top, MAC below.
2. MAC handles how devices actually access the medium — Ethernet and Wi-Fi have different MAC rules.
3. 'Depends upon the type of medium' = MAC.

**Trap:** LLC (1) is the opposite — it is deliberately designed to be INDEPENDENT of the medium.

</details>

#### 7. When connected to the Internet, the device used to perform modulation and demodulation is called

1. Trans receiver
2. Modem
3. Repeater
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Modem

**What this question is asking:** Device that performs modulation and demodulation for an Internet connection.

**The one fact/formula you need:** MODEM = MODulator-DEModulator: converts digital data to analog signals and back.

**Steps:**
1. Computers speak digital; telephone-line style transmission carries analog.
2. The modem MODULATES digital-to-analog for sending and DEMODULATES analog-to-digital for receiving.
3. Repeaters only regenerate signals; transceivers combine transmit+receive — neither modulates.

**Trap:** 'Trans receiver' (1) sounds technical, but the modem's name literally encodes its job: MO-DEM.

</details>

#### 8. An web-site is a collection of

1. Components of internet
2. Web-pages
3. Web links
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Web-pages

**What this question is asking:** A website is a collection of what.

**The one fact/formula you need:** A website = a collection of linked WEB PAGES hosted on a web server.

**Steps:**
1. Sites are built from HTML pages linked together under one domain.
2. 'Components of internet' is far too broad; 'web links' merely connect the pages.
3. The collection itself is made of web pages.

**Trap:** 'Web links' (3) — links connect pages, but a site is a collection of PAGES, not of links.

</details>

#### 9. In web applications, ______is the correct order to form URLs.

1. Protocol name, File name, DNS name
2. DNS name, Protocol name, File name
3. Protocol name, DNS name, File name
4. Protocol name, File name, DNS name

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Protocol name, DNS name, File name

**What this question is asking:** Correct order of the parts when building a URL.

**The one fact/formula you need:** URL structure = protocol :// DNS name (host) / file name — e.g., http://www.example.com/index.html.

**Steps:**
1. First the protocol name: http or https.
2. Then the DNS name of the server: www.example.com.
3. Finally the file name: index.html.
4. Protocol, then DNS name, then file name.

**Trap:** Options 1 and 4 are identical ('Protocol, File, DNS') — both put the file name before the host, which is backwards.

</details>

#### 10. In computer networking, MAN lies in between LAN and WAN in terms of

1. Area coverage
2. Data transfer rate
3. Both of the above
4. None of these

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Both of the above

**What this question is asking:** In what respects does a MAN lie between LAN and WAN.

**The one fact/formula you need:** LAN < MAN < WAN in area coverage, and LAN > MAN > WAN in typical data rate — MAN is 'in between' on both.

**Steps:**
1. Coverage: LAN (one building) < MAN (one city) < WAN (country/world) — yes, in between.
2. Speed: LAN is the fastest class, WAN the slowest per link; MAN sits between them.
3. Both area and rate place MAN in the middle.

**Trap:** 'Area coverage' (1) is the safe half-answer — the book counts the speed ordering too, so 'Both' is the key.

</details>

#### 11. Which type of network is an Internet?

1. LAN
2. MAN
3. WAN
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. WAN

**What this question is asking:** What type of network the Internet is.

**The one fact/formula you need:** WAN = network spanning large geographic areas; the Internet connects the whole world.

**Steps:**
1. LAN = one building/campus; MAN = one city.
2. The Internet spans continents with no size limit.
3. That is the definition of a WAN.

**Trap:** 'All of the above' (4) — LANs and MANs exist INSIDE the Internet, but as a whole it is classified as a WAN.

</details>

#### 12. The most commonly used network media for small local area network is ______.

1. Twisted pair cable
2. Co-axial cable
3. Optical fiber
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Twisted pair cable

**What this question is asking:** Most commonly used network medium for a small LAN.

**The one fact/formula you need:** Twisted pair (Cat5e/Cat6) is cheap, flexible and fast enough for LANs — the default choice.

**Steps:**
1. Coaxial cable and optical fiber cost more and are harder to install.
2. Twisted pair delivers 100 Mbps to 1 Gbps at the lowest cost.
3. Standard small-LAN cabling = twisted pair.

**Trap:** Optical fiber (3) is the FASTEST — but the question asks MOST COMMONLY USED, not best.

</details>

#### 13. In computer networking, a Network Interface Card (NIC) has

1. MAC address
2. IP address
3. Subnet mask
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. MAC address

**What this question is asking:** What address a Network Interface Card has.

**The one fact/formula you need:** Every NIC carries a burned-in MAC address (48-bit physical address); IP address and mask are assigned by software/network, not stored on the card.

**Steps:**
1. The NIC's hardware identity on the local link is its MAC address.
2. IP address and subnet mask come from configuration (DHCP or admin), not from the card.
3. So the NIC 'has' a MAC address.

**Trap:** 'All of the above' (4) — a working machine uses all three, but only the MAC address physically lives on the card.

</details>

#### 14. Which statement is true in case of IP address?

1. Every computer connected to the network must have an IP address to communicate.
2. Every computer connected to the Internet must have an IP address to communicate.
3. Both of the above
4. None of these

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Both of the above

**What this question is asking:** Whether computers on a network and on the Internet need IP addresses.

**The one fact/formula you need:** IP addressing is required for ANY communication on an IP network — local or global.

**Steps:**
1. On a LAN, devices address each other by IP — required.
2. On the Internet, every device needs a routable IP to be reached — required.
3. Both statements are true.

**Trap:** Thinking only Internet-connected computers need IPs — wrong; even a small LAN needs IPs for its devices.

</details>

#### 15. Which of the following statement is false in case of IP

1. IP is an Internet path
2. Every computer must have an IP address
3. IP is a unique address of a computer connected to the network
4. Both A and B

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Both A and B

**What this question is asking:** Which statements about IP are FALSE.

**The one fact/formula you need:** IP is an addressing scheme (not a 'path'), and an IP address is only needed when a device communicates on a network.

**Steps:**
1. Statement 1: 'IP is an Internet path' — false; IP is the Internet PROTOCOL/addressing, not a route.
2. Statement 2: 'Every computer must have an IP address' — false; a computer not communicating on a network needs none.
3. Both 1 and 2 are false, so 'Both A and B' is the answer.

**Trap:** Statement 3 (IP is a unique address) is the TRUE one — do not pick it; the question asks for the FALSE statements.

</details>

#### 16. In computer networking, the commonly used topology for LAN is ______.

1. Star topology
2. Ring topology
3. Bus topology
4. Tree topology

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Star topology

**What this question is asking:** Most commonly used topology for a LAN.

**The one fact/formula you need:** Modern LANs are physically STAR — every device connects to a central switch.

**Steps:**
1. Star: all nodes hang off one central device — easy to add, remove and troubleshoot a single link.
2. Bus, ring and tree are older or rarer designs in today's LANs.
3. Default LAN topology = star.

**Trap:** Bus (3) was common with old coaxial Ethernet — today the switch-based star dominates.

</details>

#### 17. In network security, which statement is true in case of IPS?

1. IPS is a network security technology that examines network traffic flows to detect and prevent vulnerability exploits.
2. If an attack is detected, IPS can stop the malicious traffic before it makes it to rest of the network.
3. Both of the above
4. None of these

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Both of the above

**What this question is asking:** Which statements about IPS are true.

**The one fact/formula you need:** IPS examines traffic flows to detect exploits AND actively blocks malicious traffic.

**Steps:**
1. Statement 1: IPS inspects flows to detect and prevent vulnerability exploits — true.
2. Statement 2: on detection, IPS stops the traffic before it reaches the rest of the network — true; that is its 'prevention' part.
3. Both true.

**Trap:** Do not confuse with IDS, which only ALERTS — IPS's defining feature is acting on what it finds.

</details>

#### 18. In network security, which statement is false in case of IPS and IDS?

1. IDS is a device or software application that monitors a network or systems for malicious activity or policy violations.
2. IPS controls access to IT networks in order to protect systems from attack and abuse.
3. IDS are designed to identify suspicious attacks and to take the corrective action to block them.
4. If an attack is detected, IPS can stop the malicious traffic before it makes it to rest of the network.

<details>

<summary>Show me the answer</summary>

**Answer:** 3. IDS are designed to identify suspicious attacks and to take the corrective action to block them.

**What this question is asking:** Which statement about IDS and IPS is FALSE.

**The one fact/formula you need:** IDS = detect + alert only. IPS = detect + BLOCK.

**Steps:**
1. Statement 1: IDS monitors for malicious activity or policy violations — true.
2. Statement 2: IPS controls access to protect systems — true.
3. Statement 3 claims IDS takes corrective action to BLOCK attacks — false; blocking is IPS's job, IDS only raises alerts.
4. Statement 4: IPS can stop malicious traffic — true. The false one is statement 3.

**Trap:** Statements 1, 2 and 4 are all standard IDS/IPS definitions — the trap is giving IDS blocking power it does not have.

</details>

#### 19. Which statement is false in case of peer-to-peer network?

1. In peer-to-peer networks all nodes are act as server as well as client.
2. Peer-to-peer network is easier to setup.
3. Peer-to-peer network is more expensive than client server network.
4. Each workstation on the network shares its files equally with the others.

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Peer-to-peer network is more expensive than client server network.

**What this question is asking:** Which statement about peer-to-peer networks is FALSE.

**The one fact/formula you need:** P2P networks are CHEAPER than client-server networks — no dedicated server hardware needed.

**Steps:**
1. Statement 1: every node acts as both server and client — true for P2P.
2. Statement 2: P2P is easier to set up — true, no server to install.
3. Statement 3 claims P2P is MORE expensive than client-server — false; client-server costs more (server + admin).
4. Statement 4: workstations share files equally — true in small P2P setups. The false one is 3.

**Trap:** 'Easier to setup' (2) feels suspicious in a 'false' question — but it is TRUE; P2P's cost advantage is the lie.

</details>

#### 20. In computer networking, most reliable network topology.

1. Bus topology
2. Mesh topology
3. Tree topology
4. None of these

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Mesh topology

**What this question is asking:** Most reliable network topology.

**The one fact/formula you need:** Mesh = multiple paths between nodes — if one link fails, traffic takes another route.

**Steps:**
1. Reliability comes from redundancy: extra paths keep data flowing after a failure.
2. Bus has one shared cable (one break kills everything); ring and tree have single points of failure.
3. Mesh offers the most redundancy.

**Trap:** Star (not even listed) is the most COMMON; mesh is the most RELIABLE — different questions.

</details>

#### 21. Which networking device can perform Network Address Translation (NAT)?

1. Bridge
2. Switch
3. Router
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Router

**What this question is asking:** Which networking device performs Network Address Translation (NAT).

**The one fact/formula you need:** NAT rewrites private IP addresses to a public IP as traffic leaves the LAN — done by routers.

**Steps:**
1. NAT works on IP addresses, at the network layer.
2. Bridges and switches operate on MAC addresses (layer 2) and cannot translate IPs.
3. Routers connect networks and perform NAT.

**Trap:** 'All of the above' (4) — switches/bridges never see enough IP context to translate; only routers do NAT.

</details>

#### 22. What is Data Encryption Standards (DES) used in network security?

1. It is symmetric key cryptography
2. It uses only one key for encryption and decryption
3. It is asymmetric key cryptography
4. Both A and B

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Both A and B

**What this question is asking:** What is true about DES (Data Encryption Standard).

**The one fact/formula you need:** DES = symmetric-key cryptography using ONE shared key for both encryption and decryption.

**Steps:**
1. Statement 1: DES is symmetric key cryptography — true.
2. Statement 2: it uses only one key for encryption and decryption — true (that is what 'symmetric' means).
3. Statement 3 (asymmetric) is false; statements 1 and 2 are both true.

**Trap:** Option 3 (asymmetric) is the classic swap — RSA is asymmetric; DES is symmetric.

</details>

#### 23. Which of the following statement is true in case of IP address and MAC address?

1. Every network device must have IP address and MAC address to communicate.
2. IP address is logical address and MAC address is physical address.
3. IP address can be changed but MAC address can never be changed.
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Which statement about IP and MAC addresses is true (per the book).

**The one fact/formula you need:** IP = logical (changeable) address; MAC = physical (burned-in) address; communicating devices need both.

**Steps:**
1. Statement 1: devices need an IP and a MAC to communicate on a network — the book treats this as true.
2. Statement 2: IP is logical, MAC is physical — true.
3. Statement 3: IP can change, MAC never changes — the book's textbook view (MAC is burned in at manufacture).
4. All three accepted.

**Trap:** In real life MAC addresses CAN be spoofed/changed — but for the exam the book's fixed-MAC view stands; pick 4.

</details>

#### 24. What type of communication media is used to develop internet backbone for a bigger and wider Information Highway in the country?

1. Wireless microwave link
2. Co-axial cable
3. Optical fiber
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Optical fiber

**What this question is asking:** Which medium is used for the Internet backbone (the information highway).

**The one fact/formula you need:** Optical fiber carries enormous bandwidth over long distances with minimal loss — the backbone medium.

**Steps:**
1. Backbones need extreme capacity: terabits per second over thousands of km.
2. Coax and microwave links cannot match fiber's capacity and distance.
3. Internet backbone = optical fiber.

**Trap:** Wireless microwave (1) IS used for some long-haul links — but the backbone's workhorse is fiber.

</details>

#### 25. In OSI reference mode, which layer takes care that the data is sent in such a way that the receiver will understand the data or information and will be able to use the data?

1. Transport layer
2. Session layer
3. Presentation layer
4. Application layer

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Presentation layer

**What this question is asking:** Which OSI layer makes data understandable and usable by the receiver.

**The one fact/formula you need:** Presentation layer (L6) = translation, encryption, compression — it formats data so the application can understand it.

**Steps:**
1. The question describes making data intelligible to the receiving software.
2. That formatting/translation job belongs to the Presentation layer.
3. Transport moves data reliably; session manages dialogues; application IS the consumer.

**Trap:** Application layer (4) is tempting — but it CONSUMES the data; the Presentation layer is what makes it understandable.

</details>

#### 26. Which protocol is preferred for the streaming applications that require constant data flow, bulk data and fastness than reliability?

1. TCP
2. UDP
3. FTP
4. ARP

<details>

<summary>Show me the answer</summary>

**Answer:** 2. UDP

**What this question is asking:** Which protocol suits streaming: constant flow, bulk data, speed over reliability.

**The one fact/formula you need:** TCP = reliable, connection-oriented (slow, retransmits). UDP = fast, no delivery guarantees.

**Steps:**
1. Streaming video tolerates lost frames — a dropped packet is better than a retransmission delay.
2. Speed and constant flow matter more than reliability, so UDP wins.
3. FTP is a file-transfer application; ARP maps IP to MAC — neither fits.

**Trap:** TCP (1) feels 'safer' because it is reliable — but for streaming, reliability's retransmission delays are exactly what you DON'T want.

</details>

#### 27. In HTTPS, the communication protocol is encrypted using......

1. Application layer security
2. Transport layer security
3. Network layer security
4. None of these

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Transport layer security

**What this question is asking:** Where HTTPS applies its encryption.

**The one fact/formula you need:** HTTPS = HTTP over TLS/SSL, which operates at the Transport layer.

**Steps:**
1. HTTPS wraps HTTP inside an encrypted TLS session.
2. TLS sits between the application data and the network — i.e., at the transport layer.
3. So HTTPS security = Transport layer security.

**Trap:** 'Application layer security' (1) — HTTP is an application protocol, but the ENCRYPTION (TLS) happens at the transport layer.

</details>

#### 28. A malware which attempts to obtain sensitive information for malicious reasons, by disguising as a trustworthy entity is called......

1. Trojan horse
2. Phishing
3. Logic bomb
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Phishing

**What this question is asking:** Attack that obtains sensitive information by disguising as a trustworthy entity.

**The one fact/formula you need:** Phishing = impersonating a trusted entity (bank, employer) via fake emails/sites to steal credentials.

**Steps:**
1. The disguise trick — 'I am your bank, confirm your password' — is phishing's signature move.
2. A Trojan is malicious SOFTWARE hidden in a good-looking program; a logic bomb waits for a trigger condition.
3. Disguising as trustworthy to extract information = phishing.

**Trap:** Trojan horse (1) also 'disguises' — but it disguises as desirable SOFTWARE to install; phishing disguises as a TRUSTED ENTITY to steal information.

</details>

#### 29. Which of the following malware do not reproduce or replicate itself but is still destructive?

1. Virus
2. Trojan
3. Worm
4. Both B and C

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Trojan

**What this question is asking:** Which malware does NOT replicate itself yet is still destructive.

**The one fact/formula you need:** Worms self-replicate across networks; viruses attach to hosts and spread; Trojans never replicate — they just do damage.

**Steps:**
1. Worm (3): replicates itself — excluded.
2. Virus (1): spreads by infecting files — the book treats it as self-replicating.
3. Trojan (2): hides inside useful-looking software, never copies itself, yet can steal data or open back doors.

**Trap:** 'Both B and C' (4) — worms DO replicate, so C cannot be part of the answer.

</details>

#### 30. A network security device that monitors incoming and outgoing network traffic and permits or blocks data packets based on a set of security rules is called

1. Router
2. Switch
3. Firewall
4. None of these

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Firewall

**What this question is asking:** Device that monitors traffic and permits/blocks packets based on security rules.

**The one fact/formula you need:** Firewall = filter between networks: every packet is checked against a rule set.

**Steps:**
1. The description — monitor in/out traffic, permit or block by rules — is the firewall definition.
2. Routers forward packets; switches connect devices within a LAN — neither filters by security policy.
3. Firewall.

**Trap:** Router (1) does connect networks and has basic ACLs — but 'permits or blocks based on a security rule set' is the firewall's defining job.

</details>

#### 31. In computer networks, ______is categorized in the computer related threats.

1. Phishing
2. Spyware
3. Trojan horse
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Which items count as computer-related threats.

**The one fact/formula you need:** Phishing, spyware and Trojan horses are all computer-related threat categories.

**Steps:**
1. Phishing: tricking users into revealing information.
2. Spyware: software that monitors users without consent.
3. Trojan horse: malicious code hidden in attractive software.
4. All three are threats.

**Trap:** If you only recall 'malware' meaning viruses/worms, you may doubt spyware — spyware IS a threat category.

</details>

#### 32. A universe of network-accessible information where web resources are identified by URLs and accessible via the Internet is called______.

1. Local Area Network (LAN)
2. Wide Area Network (WAN)
3. World Wide Web (WWW)
4. Storage Area Network (SAN)

<details>

<summary>Show me the answer</summary>

**Answer:** 3. World Wide Web (WWW)

**What this question is asking:** Universe of network-accessible information identified by URLs, accessed via the Internet.

**The one fact/formula you need:** World Wide Web (WWW) = interlinked hypertext documents accessed over the Internet.

**Steps:**
1. The keywords 'URLs' and 'web resources' point to the Web, not to a network type.
2. LAN/WAN/SAN are network or storage categories — none is a universe of information.
3. WWW.

**Trap:** Don't confuse WWW with the Internet — the Internet is the infrastructure; the Web is the information living on it.

</details>

#### 33. In computer networking, ______is not any network type.

1. Metropolitan Area Network
2. Public Area Network
3. Wireless Local Area Network
4. Personal Area Network

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Public Area Network

**What this question is asking:** Which option is NOT a real network type.

**The one fact/formula you need:** Real types: PAN, LAN, MAN, WAN — 'Public Area Network' does not exist.

**Steps:**
1. Metropolitan (MAN), Wireless LAN (WLAN) and Personal (PAN) are all standard types.
2. 'Public Area Network' appears in no textbook — it is a made-up name.
3. Not a network type.

**Trap:** Public networks DO exist (e.g., public Wi-Fi) — but 'Public Area Network' as a category name is the fake.

</details>

#### 34. A private enterprise network which is designed to support an organization’s employees to communicate, collaborate and perform their roles in a secure manner is called......

1. Email
2. Internet
3. Extranet
4. Intranet

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Intranet

**What this question is asking:** Private enterprise network for employees to communicate and collaborate securely.

**The one fact/formula you need:** Intranet = private internal network using Internet technologies, for an organization's own staff.

**Steps:**
1. Keywords: 'private enterprise', 'organization's employees', 'secure'.
2. Extranet extends access OUTSIDE to partners/customers — the opposite direction.
3. Private internal network = intranet.

**Trap:** Extranet (3) is one letter away — but it serves EXTERNAL partners, not internal employees.

</details>

#### 35. Which computer related threat attempts to obtain sensitive information by disguising as a trustworthy entity?

1. Virus
2. Trojan
3. Worms
4. Phishing

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Phishing

**What this question is asking:** Which threat obtains sensitive information by disguising as a trustworthy entity.

**The one fact/formula you need:** Phishing = impersonation of a trusted entity to steal information (social engineering).

**Steps:**
1. Virus, Trojan and worms are malicious CODE that runs on your machine.
2. This threat works by pretending to be trustworthy to get you to reveal information.
3. That is phishing.

**Trap:** Trojan (2) disguises as software — phishing disguises as a PERSON/organization. The stem says 'trustworthy entity'.

</details>

#### 36. In network communication, which medium has the highest data transmission speed?

1. Optical Fiber
2. Satellite
3. Coaxial Cable
4. Microwave Link

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Optical Fiber

**What this question is asking:** Which medium has the highest data transmission speed.

**The one fact/formula you need:** Optical fiber transmits with light — the highest speed and lowest loss of any listed medium.

**Steps:**
1. Fiber carries terabits per second with minimal attenuation.
2. Satellite and microwave suffer delay and weather/loss issues; coax is older and slower.
3. Highest speed = optical fiber.

**Trap:** Satellite (2) covers huge distances — but distance is not speed; fiber wins on raw throughput.

</details>

#### 37. Which statement is false in case of Digital Signature?

1. A digital signature is a mathematical algorithm routinely used to validate the authenticity and integrity of a message, software or digital document.
2. Digital signature provides far more inherent security than handwritten signature.
3. Just like a handwritten signature, a digital signature is unique for every document.
4. None of these

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Just like a handwritten signature, a digital signature is unique for every document.

**What this question is asking:** Which statement about digital signatures is FALSE.

**The one fact/formula you need:** A handwritten signature looks the SAME on every document; a digital signature is UNIQUE per document (it covers the document's hash).

**Steps:**
1. Statement 1: digital signatures validate authenticity and integrity — true.
2. Statement 2: far more secure than handwritten — true (cryptographic, not visual).
3. Statement 3 says 'JUST LIKE a handwritten signature' it is unique per document — the comparison is false: handwriting is identical across documents, while each digital signature differs per document.
4. Statements 1 and 2 true; the false comparison is statement 3.

**Trap:** The uniqueness claim itself is fine — the trap is the words 'just like a handwritten signature'; handwritten signatures are NOT unique per document.

</details>

#### 38. In web applications, which security is applied in HTTPS?

1. Application layer security
2. Transport layer security
3. Network layer security
4. None of these

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Transport layer security

**What this question is asking:** Which security is applied in HTTPS.

**The one fact/formula you need:** HTTPS = HTTP + TLS/SSL encryption at the Transport layer.

**Steps:**
1. Same fact as the earlier HTTPS question: the encryption layer is TLS.
2. TLS operates at the transport layer of the TCP/IP stack.
3. Transport layer security.

**Trap:** HTTP lives at the application layer — but HTTPS's SECURITY (TLS) is applied at the transport layer.

</details>

#### 39. In Nepal, the prevailing law which deals with the issues relating to cybercrime is......

1. Electronic Transaction Act, 2063
2. Criminal Act, 2074
3. Copyright Act, 2059
4. Right to-Information Act, 2064

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Electronic Transaction Act, 2063

**What this question is asking:** Which prevailing law in Nepal deals with cybercrime.

**The one fact/formula you need:** Nepal's cyber law = Electronic Transaction Act (ET Act), 2063 (2008 in the BS calendar).

**Steps:**
1. The Criminal Act (2074) covers general crimes; the Copyright Act (2059) covers intellectual property.
2. The Right to Information Act (2064) covers citizens' access to government information.
3. Cybercrime and electronic transactions = Electronic Transaction Act, 2063.

**Trap:** Right to Information Act (4) sounds related to 'information' — but it is about accessing government records, not cybercrime.

</details>

#### 40. In OSI reference mode, which layer takes care that the data is sent in such a way that the receiver will understand the data or information and will be able to use the data?

1. Transport layer
2. Session layer
3. Presentation layer
4. Application layer

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Presentation layer

**What this question is asking:** Which OSI layer ensures the receiver can understand and use the data.

**The one fact/formula you need:** Presentation layer (L6) formats, encrypts and compresses data so the application can use it.

**Steps:**
1. Understanding/using data = translation and formatting.
2. That is the Presentation layer's job in the OSI stack.
3. Option 3.

**Trap:** Transport (1) delivers data correctly — but 'understandable format' is Presentation's domain.

</details>

#### 41. An ______is a network security tool that continuously monitors a network for harmful activity and takes corrective action to block it.

1. Intrusion Detection System (IDS)
2. Intrusion Prevention System (IPS)
3. Both of the above
4. None of these

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Intrusion Prevention System (IPS)

**What this question is asking:** Security tool that monitors for harmful activity AND takes corrective action to block it.

**The one fact/formula you need:** IDS detects and alerts; IPS detects AND BLOCKS.

**Steps:**
1. The stem's key words: 'takes corrective action to block'.
2. IDS only warns — it has no blocking action.
3. Monitor + block = Intrusion Prevention System.

**Trap:** IDS (1) is the near-miss — 'detection' sounds right, but only IPS acts to stop traffic.

</details>

#### 42. Which of the following statements is false in case of Denial of Services (DoS) and Distributed Denial of Services (DDoS) attacks?

1. Both attacks overload a server, rendering a website or resource inaccessible to the intended users.
2. DDoS attack is a DoS attack that floods a targeted resource with several computers or machines.
3. DoS attack is faster as compared to DDoS.
4. None of these

<details>

<summary>Show me the answer</summary>

**Answer:** 3. DoS attack is faster as compared to DDoS.

**What this question is asking:** Which statement about DoS and DDoS attacks is FALSE.

**The one fact/formula you need:** DDoS = many machines attacking one target, so it is far MORE powerful than a single-machine DoS.

**Steps:**
1. Statement 1: both overload a server — true.
2. Statement 2: DDoS floods from several machines — true.
3. Statement 3 claims DoS is FASTER/more powerful than DDoS — false; many attackers overwhelm far more than one.
4. The false statement is 3.

**Trap:** 'None of these' (4) — statement 3 is plainly backwards; DDoS is the stronger attack.

</details>

#### 43. Which statement is false in case of Digital Signature?

1. A digital signature is a mathematical algorithm routinely used to validate the authenticity and integrity of a message, software or digital document.
2. Digital signature provides far more inherent security than handwritten signature.
3. Digital signature, like handwritten signature, becomes unique for each document.
4. None of these

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Digital signature, like handwritten signature, becomes unique for each document.

**What this question is asking:** Which digital-signature statement is FALSE.

**The one fact/formula you need:** Handwritten signatures repeat across documents; digital signatures are unique per document — so 'like a handwritten signature' is the false part.

**Steps:**
1. Statements 1 and 2 are standard true facts about digital signatures.
2. Statement 3's comparison to handwriting is wrong — handwriting is the SAME on every document.
3. False statement = 3.

**Trap:** Same trap as before: the uniqueness idea is true; the 'like handwritten' comparison is the lie.

</details>

#### 44. ______command can be used to check network connectivity between the host and the server/host when troubleshooting computer networks?

1. IPCONFIG
2. PING
3. TRACERT
4. Both B and C

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Both B and C

**What this question is asking:** Which command checks network connectivity between host and server.

**The one fact/formula you need:** PING tests reachability; TRACERT maps the path — both used for connectivity checks.

**Steps:**
1. PING sends echo requests and waits for replies — the basic connectivity test.
2. TRACERT shows each hop, revealing WHERE connectivity breaks.
3. IPCONFIG only displays local configuration — it tests nothing.
4. Both PING and TRACERT qualify.

**Trap:** IPCONFIG (1) shows your IP setup but does not TEST the connection to anything.

</details>

#### 45. An ______is a private network that provides controlled access to authorized customers, vendors, partners, or others outside the company.

1. Internet
2. Intranet
3. Extranet
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Extranet

**What this question is asking:** Private network giving controlled access to external customers, vendors or partners.

**The one fact/formula you need:** Extranet = intranet extended with controlled access for OUTSIDE authorized users.

**Steps:**
1. Intranet is internal-only — it excludes outsiders.
2. The Internet is public — no controlled company access.
3. Controlled external access = extranet.

**Trap:** Intranet (2) is the mirror image — internal employees; extranet is the external-partner version.

</details>

#### 46. A network in which two or more PCs are linked together to share files and get access to common devices like printers, scanners is called

1. Client – Server Network
2. Peer to Peer Network
3. Both of the above
4. None of these

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Peer to Peer Network

**What this question is asking:** Network where PCs link to share files and common devices like printers.

**The one fact/formula you need:** Peer-to-peer = devices share resources directly, no central server.

**Steps:**
1. The stem describes equal PCs sharing files and printers — no server mentioned.
2. Client-server requires a dedicated server managing resources.
3. Direct PC-to-PC sharing = peer-to-peer.

**Trap:** 'Both of the above' (3) — a client-server network CAN share printers too, but the stem's 'PCs linked together to share' describes P2P.

</details>

#### 47. Which of the following is not a network device?

1. Hub
2. Bridge
3. Router
4. Tape Drive

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Tape Drive

**What this question is asking:** Which is NOT a network device.

**The one fact/formula you need:** Hub, bridge and router move data between machines; a tape drive is STORAGE.

**Steps:**
1. Hub: repeats signals to all ports. Bridge: joins segments. Router: forwards between networks.
2. Tape drive: stores backups on magnetic tape — no networking role.
3. Not a network device.

**Trap:** Tape drives ARE used in network backup setups — but as STORAGE, not as a networking device.

</details>

#### 48. A type of malicious code .which disguises itself as a desirable code or software but can take control of your computer is

1. Virus
2. Worms
3. Trojan
4. Phishing

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Trojan

**What this question is asking:** Malicious code that disguises itself as desirable software but can take control of the computer.

**The one fact/formula you need:** Trojan = malware hidden inside attractive/useful-looking software; it does not replicate.

**Steps:**
1. Virus and worm spread by replicating/infecting — the stem says 'disguises as desirable code'.
2. Phishing is social engineering, not code on your machine.
3. Disguised malicious code = Trojan.

**Trap:** Virus (1) also hides in files — but a virus REPLICATES; a Trojan only waits to be installed and executed.

</details>

#### 49. A piece of code intentionally inserted into a software system that will cause malicious function when specified conditions are met is called

1. Worm
2. Torjan horse
3. Logic bomb
4. None of these

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Logic bomb

**What this question is asking:** Code inserted into a system that triggers a malicious function when conditions are met.

**The one fact/formula you need:** Logic bomb = dormant malicious code with a trigger condition (date, event).

**Steps:**
1. The stem's keywords: 'intentionally inserted', 'when specified conditions are met'.
2. Worms replicate automatically; Trojans disguise as software — neither waits for a trigger.
3. Condition-triggered malicious code = logic bomb.

**Trap:** Trojan horse (2, misspelled 'Torjan' in the options) runs its payload when EXECUTED — a logic bomb waits for a CONDITION like a date or file event.

</details>

#### 50. ______is not a valid subnet mask in computer networking.

1. 255.0.255.0
2. 255.255.255.248
3. 255.255.248.0
4. 255.0.0.0

<details>

<summary>Show me the answer</summary>

**Answer:** 1. 255.0.255.0

**What this question is asking:** Which is NOT a valid subnet mask.

**The one fact/formula you need:** A valid subnet mask = contiguous 1s followed by contiguous 0s in binary — no mixing.

**Steps:**
1. 255.0.255.0 = 11111111.00000000.11111111.00000000 — 1s and 0s ALTERNATE, not contiguous → invalid.
2. 255.255.255.248 = /29 (29 contiguous 1s) — valid.
3. 255.255.248.0 = /21 — valid; 255.0.0.0 = /8 — valid.
4. Only 255.0.255.0 breaks the contiguity rule.

**Trap:** 255.0.255.0 'looks patterned' (255, 0, 255, 0) — but valid masks must be one unbroken block of 1s; a 0 between 1s is illegal.

</details>
