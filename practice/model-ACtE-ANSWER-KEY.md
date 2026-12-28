# Model Question ACtE (Computer Engineering) — ANSWER KEY

> **Source:** Official NEC model question PDF → `official-model-ACtE.md` (nec.gov.np)
> **Format:** 100 MCQ × 1 mark · 2 hours · pass 50% · no negative marking
> Answers cross-verified against: creotech NEC question bank (5,655 Qs), GitBook NEC model set, chapter MCQ sets in `mcq-sets/`, and authoritative docs (e.g., Microsoft UAC). Contested questions are adjudicated in **Notes on contested questions** at the bottom.

---

## 🎯 SCORE TRACKER

**Target ≥55/100; time yourself 120 min**

| Result | Verdict |
|---|---|
| < 50 | ❌ Fail — review weak chapters, retake |
| 50 – 54 | ✅ Pass (barely) |
| ≥ 55 | 🎯 Target met — exam-ready |

My score: ____ / 100 · Time taken: ____ min · Weakest chapters: ____

---

## HOW TO USE

1. Sit `official-model-ACtE.md` as a real exam: 120 min, no notes, no internet.
2. Mark your answers on a separate sheet, then check them here.
3. Read the one-line reason for **every** miss — that's where the learning is.
4. Re-do the missed questions' chapters from `mcq-sets/` before retaking.

---

## ANSWER KEY

**Q1 · Decibel relation for power gain**
a) 20log₁₀(V₂²/V₁²)+20log₁₀(Z₂/Z₁) · b) 10log₁₀(V₂²/V₁²)+10log₁₀(Z₁/Z₂) · c) 20log₁₀(V₂/V₁)+10log₁₀(Z₂/Z₁) · d) 10log₁₀(V₂/V₁)+10log₁₀(Z₂/Z₁)
**→ b** — P=V²/Z ⇒ 10log₁₀(P₂/P₁) = 10log₁₀(V₂²/V₁²) + 10log₁₀(Z₁/Z₂). *(Option letters reconstructed from PDF coordinates — see Notes.)*

**Q2 · Maximum power transferable from source to load**
a) 25% · b) 75% · c) 50% · d) 100%
**→ c** — Maximum power transfer theorem: at R_L = Z_source the efficiency is exactly 50%.

**Q3 · Power factor R/Z maximum value**
a) 0.0 · b) 0.5 · c) 1.0 · d) 1.5
**→ c** — pf = R/|Z| ≤ 1; equals 1.0 for a purely resistive load.

**Q4 · EEPROM drain–floating-gate gap**
a) 5 nm · b) 10 nm · c) 12 nm · d) 15 nm
**→ b** — Tunnel gap ≈ 10 nm (NEC model-set key).

**Q5 · Heisenberg principle of uncertainty says**
a) 10 Hz signal · b) 10 MHz signal · c) 100 MHz signal · d) band 100–105 MHz signal
**→ d** — Δf·Δt ≥ 1: a signal can only be generated within a narrow frequency band around the target frequency.

**Q6 · UHF frequency signal can be amplified using**
a) Class A · b) Class AB · c) Class C · d) Class B
**→ c** — Class C (conduction angle < 180°) is preferred for UHF/RF amplification: high efficiency at high frequency.

**Q7 · Two's complement of 00011011**
a) 11100100 · b) 11100101 · c) 11000101 · d) 11110001
**→ b** — Invert 00011011 → 11100100, add 1 → **11100101**. *(Model set's answer line says a — that's just the 1's complement; see Notes.)*

**Q8 · Elementary building block of combinational circuit**
a) Logic gate · b) Flip-flop · c) Both · d) Memory
**→ a** — Combinational circuits have no memory; logic gates are their building blocks (flip-flops belong to sequential circuits).

**Q9 · Synchronous circuit that changes state at specific clock signal**
a) Event driven · b) Clock driven · c) Pulse driven · d) Frequency driven
**→ b** — Synchronous circuits change state only on the active clock edge ⇒ clock driven.

**Q10 · Bandwidth of microprocessor represents**
a) Clock speed · b) Width of internal bus · c) Number of bits processed/instruction · d) Number of bits processed/sec
**→ c** — In this exam's usage, processor bandwidth = bits processed per instruction. *(creotech DB keys d — contested; see Notes.)*

**Q11 · PPI 8255 internal bus size**
a) 4 bit · b) 8 bit · c) 16 bit · d) 32 bit
**→ b** — Intel 8255 is an 8-bit PPI with an 8-bit internal data bus.

**Q12 · Interrupt Service Route (ISR) executes**
a) Before current instructions · b) With pause of current instructions · c) After execution of current instructions · d) Without executing any instruction
**→ c** — The interrupt is acknowledged at an instruction boundary; the ISR runs after the current instruction completes.

**Q13 · Which is not a data type in C?**
a) int · b) float · c) String · d) char
**→ c** — C has no built-in `string` type (strings are char arrays; `std::string` is C++).

**Q14 · Size of a pointer in C**
a) 1 byte · b) 2 bytes · c) 4 bytes · d) Depends on system architecture
**→ d** — Pointer size equals the address/word size: 2 B (16-bit), 4 B (32-bit), 8 B (64-bit).

**Q15 · Access specifier for members accessible only within the same class**
a) public · b) private · c) protected · d) public and protected
**→ b** — `private` members are visible only inside their own class.

**Q16 · Operator overloading in C++**
a) Defining a new operator · b) Overriding an existing operator · c) Changing the behaviour of an existing operator · d) Changing the behaviour of a new operator
**→ c** — Overloading gives an *existing* operator class-specific meaning; no new operators are created.

**Q17 · Difference between ifstream and ofstream**
a) ifstream = input, ofstream = output · b) ofstream = input, ifstream = output · c) both input · d) both output
**→ a** — ifstream is a file *input* stream; ofstream is a file *output* stream.

**Q18 · Class template in C++**
a) A class that can create objects of different types · b) A function · c) A variable · d) A character
**→ a** — A class template parameterizes the type so one blueprint generates many typed classes.

**Q19 · Purpose of the control unit in a CPU**
a) Arithmetic/logical operations · b) Store/retrieve data from memory · c) Interpret instructions and control data flow · d) Print data
**→ c** — The CU decodes instructions and orchestrates the datapath; the ALU does the arithmetic.

**Q20 · Purpose of the cache replacement policy**
a) Which data to store · b) Which data to evict when space is needed · c) How many cache levels · d) Which data to store in RAM
**→ b** — Replacement policies (LRU, FIFO, LFU…) pick the victim block on a cache miss.

**Q21 · Which is NOT a DMA transfer mode?**
a) Burst mode · b) Cycle-stealing mode · c) Interrupt mode · d) Instruction mode
**→ d** — Standard DMA modes: burst, cycle-stealing, transparent/hidden — "instruction mode" is not one.

**Q22 · An instruction set refers to a set of**
a) Rules for writing code · b) Instructions a processor can execute · c) I/O operations · d) Printing commands
**→ b** — ISA = the set of machine-language instructions the CPU can execute.

**Q23 · What is a real-time kernel?**
a) Core component of a real-time OS · b) User interface · c) Hardware component · d) Core of a real-time pointer system
**→ a** — The RT kernel is the core of an RTOS: scheduling, synchronization, interrupt handling.

**Q24 · What is a signal in VHDL?**
a) A variable storing a value · b) A physical wire transmitting data · c) A function · d) A file
**→ b** — VHDL signals model the wires that connect structural entities/components.

**Q25 · Example of a physical layer protocol**
a) Ethernet · b) TCP · c) HTTP · d) ISP
**→ a** — Ethernet defines physical signaling/coding (its MAC sublayer sits at L2); TCP is transport, HTTP is application.
**Q26 · PPP of the OSI model operates at**
a) Physical · b) Data link · c) Network · d) Transport
**→ b** — PPP (Point-to-Point Protocol) is a data-link-layer protocol (framing, error control over a link).

**Q27 · Routing algorithm used in the network layer**
a) Link-state · b) Distance-vector · c) Path-vector · d) All of the above
**→ d** — Link-state and distance-vector are network-layer routing families; all listed options are keyed as valid.

**Q28 · Protocol responsible for error detection and correction at the transport layer**
a) TCP · b) UDP · c) ICMP · d) ARP
**→ a** — TCP adds checksums, sequencing and retransmission (error recovery); UDP is unreliable.

**Q29 · Application layer protocol for sending/receiving emails**
a) HTTP · b) FTP · c) SMTP · d) POP
**→ c** — SMTP *sends* mail; POP/IMAP only retrieve it — SMTP is the send/receive protocol keyed here.

**Q30 · Which is not a common type of firewall?**
a) Packet-filtering · b) Stateful inspection · c) Proxy · d) Encryption firewall
**→ d** — "Encryption firewall" is not a recognized firewall category.

**Q31 · Basic limitation of a finite state machine**
a) Cannot remember grammar · b) Cannot remember arbitrarily large amounts of information · c) Cannot remember language generated from a grammar · d) Cannot remember state transitions
**→ b** — An FSM has finitely many states, so it cannot store unbounded information (e.g., counting).

**Q32 · Machine specific for context-free grammar**
a) Finite state automata · b) Push down automata · c) Linear bounded automata · d) Turing machine
**→ b** — A PDA (FSM + stack) recognizes exactly the context-free languages.

**Q33 · Turing machine is more powerful than FMS because**
a) Tape movement confined · b) No finite state · c) It can remember arbitrarily long sequences of input symbols · d) It has finite state
**→ c** — The TM's infinite tape gives unbounded memory, beyond any FSM.

**Q34 · Clustering technique that permits a convenient graphical display**
a) Agglomerative · b) Hierarchical · c) Probabilistic model-based · d) Partition-based
**→ b** — Hierarchical clustering outputs a dendrogram — the convenient graphical display.

**Q35 · Translation of a straight line segment**
a) P′=P+T · b) Dx and Dy · c) P′=P+P · d) Cy
**→ a** — Translation adds a translation vector T to each point: P′ = P + T.

**Q36 · Composite transformations means**
a) Done in sequence · b) Cannot be done in sequence · c) Done simultaneously · d) Cannot be done simultaneously
**→ a** — Composite transformation = concatenation of transformations applied one after another.

**Q37 · Level where the model becomes compatible and executable code**
a) Abstract · b) Application · c) Implementation · d) All of the above
**→ c** — At the implementation level, the design is turned into runnable, compatible code.

**Q38 · Hash function used in the division method**
a) h(k)=k/m · b) h(k)=k mod m · c) h(k)=m/k · d) h(k)=m mod k
**→ b** — Division method: h(k) = k mod m (m = table size).

**Q39 · Redundancy is reduced in a database table by using the ____ form**
a) Abnormal · b) Normal · c) Special · d) Exactly
**→ b** — Normalization (1NF→BCNF) decomposes tables to remove redundancy.

**Q40 · Store the ____ before applying the actual transaction to the database**
a) Data · b) Logs · c) Receive · d) Record
**→ b** — Write-ahead logging: logs are stored *before* the transaction is applied, enabling recovery.

**Q41 · enter-critical / exit-critical enforce ____**
a) Mutual exclusion · b) Synchronization · c) Deadlock · d) Starvation
**→ a** — Critical-section entry/exit primitives enforce mutual exclusion on a contended resource.

**Q42 · Require a user to enter an Administrator password for admin tasks — which account?**
a) Administrator User account · b) Standard User account · c) Power User account · d) Authenticated User account
**→ b** — Under Windows UAC a *standard* account is prompted for an admin password; an admin account only gets a consent click. *(GitBook model set keys a — contested; see Notes.)*

**Q43 · Gathering requirements from client, analyzing and documenting them**
a) Feasibility study · b) Requirement gathering · c) Requirement engineering · d) SRS
**→ c** — Requirement engineering covers elicitation, analysis, documentation and validation (gathering is just one phase).

**Q44 · What is reference architecture?**
a) Reference model mapped onto software components · b) Provides data flow with comments · c) Provides data flow with pieces · d) Reference model mapped onto software components & data flow with comments
**→ d** — The fullest definition is keyed: mapped components **plus** data flow with comments. *(creotech DB keys a — contested; see Notes.)*

**Q45 · Testing sometime called acceptance testing**
a) White-box · b) Grey-box · c) Alpha · d) Beta
**→ d** — Beta testing is performed by end customers in the real environment = acceptance testing.

**Q46 · Purpose of representing system behaviour in OOAD**
a) Document architecture · b) Identify risks · c) Understand and model the dynamic aspects · d) Create user interfaces
**→ c** — Behavioural models capture the dynamic/runtime aspects (states, interactions) of the system.

**Q47 · In object-oriented design, visibility refers to**
a) Physical appearance · b) Accessibility of class members from other parts of the program · c) Creating instances · d) Relationship between classes
**→ b** — Visibility = which parts of the program may access a member (public/private/protected).

**Q48 · Relationships between classes when mapping design to code**
a) Through inheritance and implementation of interfaces · b) Through composition and aggregation · c) Static method calls and global variables · d) Conditional statements and loops
**→ a** — Generalization/realization map to inheritance + interface implementation in code.

**Q49 · Next state completely determined by current state and agent's action**
a) Observable · b) Deterministic · c) Episodic · d) Static
**→ b** — Fully deterministic environment: state_{t+1} = f(state_t, action) with no randomness.

**Q50 · Search guaranteed to find the optimal solution (no path costs)**
a) DFS · b) BFS · c) Hill climbing · d) A*
**→ b** — BFS explores level by level, so with unit/no path costs the first goal found is optimal.

**Q51 · Main goal of the resolution algorithm in inference**
a) Derive new axioms · b) Simplify expressions · c) Prove satisfiability/un-satisfiability · d) Find contradictions in the KB
**→ c** — Resolution is refutation-complete: it decides whether a set of statements is satisfiable or not.

**Q52 · Main goal of natural language understanding (NLU)**
a) Translating text · b) Generating responses · c) Analyzing and interpreting the meaning of text · d) Extracting entities
**→ c** — NLU's goal is meaning: parse and interpret what natural-language text says.

**Q53 · Fuzzy learning in machine learning**
a) Learning using fuzzy logic to handle uncertain/imprecise data · b) Training NNs with fuzzy inputs · c) Fuzzy inference on labelled data · d) Fuzzy clustering emphasis
**→ a** — Fuzzy learning applies fuzzy logic/sets so models can cope with vague, imprecise data.

**Q54 · Architecture for sequential data (time series, language)**
a) FNN · b) SOM · c) RBFN · d) RNN
**→ d** — RNNs keep recurrent connections that carry temporal state across steps.

**Q55 · Standard dimensions of A3 drawing sheet (mm)**
a) 11.69×16.54 · b) 29.7×42 · c) 297×420 · d) 420×280
**→ c** — ISO 216: A3 = 297 × 420 mm (A4 = 210 × 297; A3 is two A4s).

**Q56 · Depreciation method with INCREASING charge as asset ages**
a) Sum-of-year digit · b) Sinking fund · c) Diminishing balance · d) Straight line
**→ b** — Sinking-fund method: the annual charge grows with age (SYD & diminishing balance *decrease*; straight line is constant). *(Model set keys c — contradicts itself; see Notes.)*

**Q57 · Optimizing limited resources WITHOUT extending project duration**
a) Project crashing · b) Resource levelling · c) Resource smoothing · d) Networking
**→ c** — Resource smoothing adjusts resource usage within the schedule; levelling may extend duration, crashing shortens it.

**Q58 · Composing/raising fund from equity, preferred stock, bond, debenture**
a) Capital structure planning · b) Project financing · c) Capital budgeting · d) Deducing EPS
**→ b** — Raising project funds from mixed sources is project financing.

**Q59 · Society existing on growing plants for their cattle/domestic animals**
a) Pastoral society · b) Tribal · c) Horticultural · d) Agricultural
**→ a** — Pastoral society is based on rearing livestock (growing feed for cattle). *(Model set keys c — see Notes.)*

**Q60 · NEC Act 2055 (Revised 2079): institutions shall be ____ in the Council**
a) Affiliated · b) United · c) Recognized · d) Associated
**→ c** — All engineering academic institutions must be *recognized* by the Council.

**Q61 · Passive circuit element**
a) Transistor · b) Diode · c) Resistor · d) Op-Amp
**→ c** — Passive elements (R, L, C) dissipate/store energy without gain; the others are active.

**Q62 · Thevenin's equivalent voltage**
a) Voltage across open-circuited load terminals · b) Short-circuit current · c) Power across load · d) Voltage across entire network
**→ a** — V_th = the open-circuit voltage at the load terminals.

**Q63 · Common Base: input and output terminals**
a) Base and Collector · b) Emitter and Collector · c) Base and Emitter · d) Emitter and Base
**→ b** — CB: input at emitter–base junction, output taken at collector–base junction.

**Q64 · Efficiency of Class B push-pull amplifier**
a) 25% · b) 50% · c) 78.5% · d) 100%
**→ c** — Ideal max efficiency = π/4 ≈ 78.5%.

**Q65 · NOR gates needed to implement an AND gate**
a) 1 · b) 2 · c) 3 · d) 4
**→ c** — AND = three NOR gates (two as inverters, one combining).

**Q66 · During a DMA transfer, the CPU is**
a) Shut down · b) Actively involved · c) Bypassed or put on hold · d) Reset
**→ c** — The DMAC takes over the bus; the CPU is bypassed/held (burst) or shares cycles.

**Q67 · Range of unsigned 8-bit binary number**
a) −128..127 · b) 0..255 · c) −255..255 · d) −127..128
**→ b** — Unsigned: 0 to 2⁸−1 = 0…255.

**Q68 · Purpose of the interrupt flag in microcontrollers**
a) Indicates an interrupt request has occurred · b) Disables all interrupts · c) Resets the CPU · d) Increases CPU speed
**→ a** — Hardware sets the flag when an interrupt is pending/latched, until serviced.

**Q69 · Example of indirect recursion**
a) X calls itself directly · b) X calls Y, which calls X · c) X calls X twice · d) X calls nothing
**→ b** — Indirect (mutual) recursion: X→Y→X.

**Q70 · Friend function declared inside a class**
a) Using keyword `friend` before the declaration · b) Defined inside without friend · c) As public · d) As private
**→ a** — `friend` grants a non-member function access to private/protected members.

**Q71 · Derived class overrides a base class method**
a) Base method is called · b) Derived method replaces base method · c) Both run · d) Error
**→ b** — Overriding replaces the base version for derived-type objects.

**Q72 · Declare a virtual function in C++**
a) `virtual void func();` · b) `void virtual func();` · c) `void func() virtual;` · d) `void func();`
**→ a** — `virtual` precedes the return type.

**Q73 · Exception thrown but not caught**
a) Continues normally · b) Ignored · c) Program crashes/terminates · d) Logged and ignored
**→ c** — An uncaught exception triggers std::terminate → crash.

**Q74 · CPI in an ideal pipeline**
a) 0 · b) 1 · c) n · d) Depends on clock speed
**→ b** — Ideal pipeline completes one instruction per cycle ⇒ CPI = 1.

**Q75 · Increasing cache size generally**
a) Always improves performance · b) Improves hit ratio but may increase access time · c) Reduces both · d) No effect
**→ b** — Bigger caches raise hit rate, but larger/associative arrays can add latency.

**Q76 · In DMA, data transfer is directly between**
a) CPU and memory · b) CPU and I/O · c) I/O device and memory · d) Cache and registers
**→ c** — DMA moves data between the I/O device and main memory without CPU involvement.

**Q77 · Which is NOT a VHDL modeling style?**
a) Behavioral · b) Structural · c) Dataflow · d) Algorithmic
**→ d** — VHDL styles: behavioral, dataflow, structural — "algorithmic" is not one.

**Q78 · Protocol providing connectionless, unreliable service**
a) TCP · b) UDP · c) ICMP · d) HTTP
**→ b** — UDP: no handshake, no retransmission, no ordering.

**Q79 · Windows command to view the ARP cache**
a) ipconfig · b) arp -a · c) ping · d) netstat
**→ b** — `arp -a` lists all ARP cache entries.

**Q80 · Port number 25 is associated with**
a) HTTP · b) FTP · c) SMTP · d) Telnet
**→ c** — 25 = SMTP (80 HTTP, 21 FTP, 23 Telnet).

**Q81 · FTP stands for**
a) File Transfer Protocol · b) Fast Transfer Protocol · c) File Transmission Process · d) File Transfer Program
**→ a** — FTP = File Transfer Protocol.

**Q82 · Which OSI layer does SSL operate on?**
a) Application · b) Transport · c) Network · d) Data Link
**→ b** — SSL/TLS runs directly atop the transport layer (TCP) for end-to-end encryption. *(Some books loosely say "between application and transport" — see Notes.)*

**Q83 · In FSM, the initial state is also called**
a) Final · b) Start · c) Idle · d) Temporary
**→ b** — The initial state is the start state.

**Q84 · In CFG, ε represents**
a) Terminal · b) Non-terminal · c) Empty string · d) Start symbol
**→ c** — ε = the empty string (a production may derive nothing).

**Q85 · Halting Problem for Turing Machines**
a) Decidable · b) Undecidable · c) Always halts · d) Only for deterministic TMs
**→ b** — Undecidable (Turing, 1936): no algorithm can decide it for all TM/input pairs.

**Q86 · Vector displays directly control the**
a) Brightness of each pixel · b) Position of the electron beam · c) Colour of pixels only · d) Refresh rate
**→ b** — Vector (calligraphic) displays steer the electron beam to draw lines directly.

**Q87 · Property NOT preserved under shear**
a) Parallelism · b) Area · c) Angles · d) Collinearity
**→ c** — Shear preserves area, parallelism and collinearity, but changes angles.

**Q88 · Circular doubly linked list: previous pointer of the first node points to**
a) Null · b) Last node · c) Second node · d) Itself
**→ b** — Circularity wraps first.prev → last node.

**Q89 · Time complexity of Merge Sort (best case)**
a) O(n) · b) O(n log n) · c) O(n²) · d) O(log n)
**→ b** — Merge sort is Θ(n log n) in every case (best, average, worst).

**Q90 · If mutual exclusion is not enforced, what can occur?**
a) Starvation · b) Semaphore overflow · c) Deadlock · d) Race condition
**→ d** — Concurrent uncontrolled access to shared state = race condition.

**Q91 · A page fault occurs when**
a) CPU is idle · b) Page already in memory · c) Process accesses a page not in memory · d) Memory is full
**→ c** — The referenced page is not resident; the OS must fetch it from disk.

**Q92 · Agile model is most suitable for**
a) Fixed requirements · b) Changing requirements · c) Small low-risk projects only · d) No customer interaction
**→ b** — Agile embraces changing requirements via iterative, incremental delivery.

**Q93 · Testing after fixing defects to ensure previous functionality still works**
a) Unit · b) Smoke · c) Acceptance · d) Regression
**→ d** — Regression testing re-verifies existing functionality after changes.

**Q94 · UML diagram showing system functionality from a user perspective**
a) Class · b) Deployment · c) Sequence · d) Use Case
**→ d** — Use case diagrams capture what users (actors) can do with the system.

**Q95 · OOD principle that promotes code reusability**
a) Encapsulation · b) Inheritance · c) Abstraction · d) Polymorphism
**→ b** — Inheritance lets new classes reuse and extend existing class code.

**Q96 · AI application that helps in self-driving cars**
a) NLP · b) Expert systems · c) Computer vision · d) Machine learning
**→ c** — Self-driving cars perceive the road (lanes, signs, obstacles) via computer vision.

**Q97 · A* search combines features of**
a) DFS and BFS · b) Dijkstra's algorithm and Greedy Best-First · c) Bubble and Quick sort · d) Prim's and Kruskal's
**→ b** — A* = uniform-cost search (Dijkstra) + heuristic guidance (greedy best-first): f = g + h.

**Q98 · Symbol used for negation in FOPL**
a) ∧ · b) ∨ · c) ¬ · d) →
**→ c** — ¬ = negation (∧ and, ∨ or, → implies).

**Q99 · Sentiment analysis determines**
a) Grammar · b) Named entities · c) Topic · d) Emotion or opinion expressed in text
**→ d** — Sentiment analysis classifies the emotion/opinion (positive/negative/neutral) in text.

**Q100 · If the learning rate is too low**
a) Converges quickly · b) Diverges · c) Converges very slowly · d) Always overfits
**→ c** — Tiny updates per step ⇒ painfully slow convergence (too *high* a rate diverges).

---

## 📋 QUICK-REFERENCE GRID (Q1→Q100)

| Q1–10 | Q11–20 | Q21–30 | Q31–40 | Q41–50 |
|---|---|---|---|---|
| b c c b d c b a b c | b c c d b c a a c b | d b a b a b d a c d | b b c b a a c b b b | a b c d d c b a b b |

| Q51–60 | Q61–70 | Q71–80 | Q81–90 | Q91–100 |
|---|---|---|---|---|
| c c a d c b c b a c | c a b c c c b a b a | b a c b b c d b b c | a b b c b b c b b d | c b d d b c b c d c |

---

## ⚠️ NOTES ON CONTESTED QUESTIONS

Third-party keys disagree on 8 questions. Each was adjudicated from the question's own logic/authoritative sources; the key above reflects the adjudicated answer.

- **Q1 (decibel formula) → b.** The PDF's fraction layout is garbled by text extraction, so option letters were reconstructed from PDF *coordinates* (subscript/superscript y-offsets). Only b, `10log₁₀(V₂²/V₁²)+10log₁₀(Z₁/Z₂)`, equals the correct 10log₁₀(P₂/P₁). creotech's answer field (c) and the GitBook model set's answer (d) both **contradict their own explanations**.
- **Q7 (two's complement) → b.** 00011011 → invert 11100100 → +1 = **11100101**. The GitBook model set's answer line prints 11100100 (option a), which is merely the 1's complement; creotech's DB confirms b with a matching explanation.
- **Q10 (µP bandwidth) → c.** Official-paper usage and the GitBook model set key "bits processed/instruction"; creotech's DB keys d (bits/sec, the networking sense of bandwidth). Genuinely ambiguous — learn both, answer **c** in this exam.
- **Q42 (admin-password prompt) → b.** Windows UAC documentation and the Quizlet source course both key **Standard User account**: standard users are *prompted to enter* an admin password, while admin accounts only get a consent click. The GitBook model set keys a ("Administrator account"), ignoring the question's actual wording; creotech's DB agrees with b.
- **Q44 (reference architecture) → d.** The complete definition ("reference model mapped onto software components **&** data flow with comments") is keyed in the GitBook ch8 set and matches standard SE texts; creotech's DB stores the truncated option a. Answer the fullest option.
- **Q56 (depreciation) → b.** Sinking-fund charges **increase** with asset age; diminishing balance and SYD *decrease*, straight line is constant. The GitBook model set answers "Diminishing balance" (c), which is the opposite of what the question asks; creotech's DB confirms b.
- **Q59 (society) → a.** Pastoral society = livestock rearing, matching the NEC explanation wording ("growing plants for their cattle"); the GitBook model set keys c (horticultural = growing crops for people). creotech's DB confirms a.
- **Q82 (SSL layer) → b.** SSL/TLS runs on top of the transport layer (TCP). Some textbooks loosely place it "between application and transport"; for a layer-choice MCQ the keyed answer is **Transport** (creotech DB + ch5 networking set agree).

---

*Key compiled Dec 2026 from official NEC PDF + creotech DB (5,655 Qs) + GitBook model set + chapter MCQ sets. Report any further discrepancies in `DOWNLOAD-LOG.md`-style notes; re-verify against `official-model-ACtE.md` before relying on contested entries.*
