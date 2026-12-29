# 10 — Formula & Fact Sheet (ALL chapters) — last-minute drill

> **Day 6 evening: drill once top-to-bottom (15 min). Day 7 + exam morning: re-drill.** Every formula is re-derivable and dimension-checked (units left = units right); 🎯 = appeared in the official model paper; ⚡ = trap / exam trick.
> ⚡ **15-minute drill method:** read A→J; for every 🎯 row say the formula OUT LOUD before moving on. Anything you can't recall cold → star it, re-read only that section.

---

## A. Electrical / AC (Ch 1)

| Quantity | Formula | Notes |
|----------|---------|-------|
| Ohm's law | **V = I·R** | linear resistive |
| Power | **P = VI = I²R = V²/R** | DC |
| AC real power | **P = V_rms I_rms cosφ** | watt |
| Reactive power | Q = V_rms I_rms sinφ | VAR |
| Apparent power | S = V_rms I_rms = √(P²+Q²) | VA |
| **Power factor** | **pf = cosφ = P/S = R/\|Z\|** | use: any AC-power numerical; 🎯 max = **1.0** (purely resistive); trap: pf NEVER > 1 |
| RMS (sine) | **V_rms = V_peak/√2 ≈ 0.707 V_peak** | |
| Average (sine) | V_avg = 2V_peak/π ≈ 0.637 V_peak | |
| Form factor | V_rms/V_avg ≈ **1.11** | |
| Peak factor | V_peak/V_rms = √2 ≈ **1.414** | |
| Inductive reactance | **X_L = 2πfL = ωL** | ↑ with f |
| Capacitive reactance | **X_C = 1/(2πfC) = 1/(ωC)** | ↓ with f |
| Resonant frequency | **f_r = 1/(2π√(LC))** | use: L/C resonance numericals; at resonance X_L = X_C; series → Z minimum, I maximum |
| Q factor (series) | Q = f_r/BW = ωL/R | |
| Bandwidth | BW = f_r/Q | |
| Thevenin voltage | **V_th = open-circuit load voltage** 🎯 | |
| Thevenin resistance | R_th = sources zeroed; = V_oc/I_sc | |
| Norton current | I_N = short-circuit current = V_th/R_th | |
| **Maximum Power Transfer** | **R_L = R_th**; AC → **Z_L = Z_th\*** 🎯 | use: load matching; trap: efficiency = 50%, NOT 100% |
| Max power | **P_max = V_th²/(4R_th)** | |
| Efficiency at MPT | **50%** 🎯 | |
| dB (power) | **10 log₁₀(P₂/P₁)** | trap: 10·log for POWER, 20·log for VOLTAGE (P ∝ V²) |
| dB (voltage, same Z) | **20 log₁₀(V₂/V₁)** | anchors: +3 dB ≈ ×2 power, +10 dB = ×10 |
| **dB power gain (diff Z)** 🎯 | **20log(V₂/V₁) + 10log(Z₁/Z₂)** | Q1 |
| Series R | ΣR | |
| Parallel R | 1/Σ(1/R) | |
| Y→Δ (branch AB) | R₁₂ = R₁+R₂+R₁R₂/R₃ | |
| Δ→Y (node A) | R₁ = R₁₂R₃₁/(R₁₂+R₂₃+R₃₁) | |
| RL, R=X_L | phase **45° lagging** 🎯 | |

## B. Analog / Electronics (Ch 1)

| Quantity | Formula / value | Notes |
|----------|-----------------|-------|
| BJT current | **I_E = I_B + I_C; I_C = βI_B** | |
| α | **α = β/(β+1)** ≈ 0.98 | CB current gain |
| Barrier voltage | **Si 0.7 V, Ge 0.3 V** | |
| Class B push-pull efficiency | **≈ 78.5% (π/4)** 🎯 | Q64 |
| Class A max efficiency | ~25–50% | |
| Class C conduction angle | **< 180°** 🎯 (UHF amp) | Q6 |
| Crystal oscillator | **piezoelectric** effect 🎯 | Q61 |
| E-MOSFET ON condition | **V_GS > V_th** 🎯 (n-ch, V_th=5→V_GS>5) | Q64 |
| Negative-feedback gain | **A_f = A/(1+Aβ)** | gain↓, BW↑ |
| CB config | **in = Emitter, out = Collector** 🎯 | Q63 |
| Op-amp (ideal) | ∞ gain, ∞ Z_in, 0 Z_out | |
| Inverting amp gain | −R_f/R_in | |
| Non-inverting gain | 1 + R_f/R_in | |
| EEPROM tunnel oxide | **≈ 10 nm (100 Å)** 🎯 | Q4 (drain–FG gap) |
| Barkhausen | \|Aβ\| ≥ 1, phase 0°/360° | oscillator |

## C. Digital / µP (Ch 2)

| Quantity | Formula / value | Notes |
|----------|-----------------|-------|
| n-bit unsigned range | **0 … 2ⁿ−1** | 8-bit → 🎯 **0–255** |
| 8-bit signed 2's-comp range | **−128 … +127** | |
| 2's complement | **invert + 1** 🎯 | 00011011→🎯**11100101** |
| 1's complement | invert all bits | |
| K-map cells | **2ⁿ** (n vars); cell = 🎯**minterm** | |
| Universal gates | **NAND, NOR** | AND needs **3 NOR** 🎯 |
| De Morgan | **(A+B)′=A′B′; (AB)′=A′+B′** | |
| XOR / XNOR | A⊕B = A′B+AB′; XNOR = (A⊕B)′ | |
| 8085 flags | 🎯**5 flags: S,Z,AC,P,CY** (D7,D6,D4,D2,D0) | D5,D3,D1 unused |
| 8085 address bus | **16-bit, unidirectional** 🎯 | "bidirectional" = FALSE |
| 8085 data bus | 8-bit, bidirectional | AD₀–AD₇ multiplexed |
| 8255 internal bus | 🎯**8 bit** (24 I/O, 3 ports) | Q11 |
| µP bandwidth | 🎯**bits processed / sec** | Q10 |
| CPI (ideal pipeline) | 🎯**1** | Q74 |
| Execution time | (total T-states) × clock period | |
| 8086 bus 🔴 | **20-bit address = 1 MB (2²⁰); 16-bit data bus** | trap: swap with 8085 (16-bit addr = 64 KB) |
| 8085 interrupt priority 🎯 | **TRAP > RST 7.5 > RST 6.5 > RST 5.5 > INTR** | order question |
| Mod-2ⁿ counter | needs **n flip-flops** | ⚡ mod-16 counter = 4 FFs |

## D. Computer Org / OS (Ch 4, 7)

| Quantity | Formula / value | Notes |
|----------|-----------------|-------|
| CPU time | **IC × CPI × clock period** | |
| MIPS | instructions/sec ÷ 10⁶ | |
| Avg access time | hit_time + miss_rate × miss_penalty | |
| Hit ratio | hits/accesses | |
| Speedup (Amdahl) | 1/[(1−f)+f/s] | |
| Pipeline ideal CPI | 🎯**1** | |
| DMA modes | 🎯burst, cycle-stealing, transparent | "instruction mode" NOT |
| Page fault | 🎯page not in memory | Q91 |
| Deadlock conditions | mutual exclusion, hold-wait, no-preempt, circular wait | need all 4 |
| Semaphore | wait(P)/signal(V) atomic | |
| No mutual exclusion | 🎯**race condition** | Q90 |
| CPU components 🔴 | **ALU (arithmetic) + CU (interpret/control) + registers** | trap: never swap ALU/CU jobs |
| CISC vs RISC 🔴 | CISC = many complex instructions; RISC = few simple, pipelined | swap-question favourite |
| Fetch–execute 🔴 | fetch (via PC) → decode (CU) → execute (ALU) → store | |
| Program/Process/Thread 🔴 | program = code on disk; process = in execution (own memory); thread = shares code/data inside a process | PCB = process's identity card |
| Memory hierarchy 🔴 | registers > L1 > L2 > L3 > RAM > SSD > disk | L1 = smallest, fastest, closest to core |
| DMA definition 🔴 | CPU bypassed — I/O ↔ memory directly | modes: burst, cycle-stealing, transparent |

## E. Networks (Ch 5)

| Quantity | Formula / value | Notes |
|----------|-----------------|-------|
| **CSMA/CD min frame** 🎯 | **L_min = BW × 2 × T_p** | Q78 |
| Propagation delay | **T_p = distance / speed** | |
| Worked (Q78) | 1 Gbps, 1 km, 2×10⁸ m/s → **10,000 bits** | |
| Throughput | actual data rate ≤ bandwidth | |
| Nyquist (noiseless) | **C = 2B log₂L** (bps) | max signal rate |
| **Shannon** | **C = B log₂(1+SNR)** | channel capacity |
| SNR (dB) | 10 log₁₀(S/N) | |
| Port 25 | 🎯SMTP | Q80 |
| Ports | 21/20 FTP, 22 SSH, 23 Telnet, 53 DNS, 80 HTTP, 110 POP3, 443 HTTPS | |
| Routing algos | 🎯link-state, distance-vector, path-vector | Q27 |
| TCP vs UDP | 🎯TCP reliable/err-correct; UDP connectionless/unreliable | |
| Firewall types | 🎯packet-filter, stateful, proxy, circuit-level | "encryption" NOT |
| VPN | 🎯encrypted tunnel over public net | |
| ARP | IP→MAC; 🎯`arp -a` | Q79 |
| SSL/TLS | 🎯between app & transport (exam: Application) | Q82 |

## F. DSA / Complexity (Ch 7)

| Algorithm | Best | Avg | Worst | Space | Stable? |
|-----------|------|-----|-------|-------|---------|
| Bubble sort | O(n) | O(n²) | O(n²) | O(1) | ✅ |
| Insertion sort | O(n) | O(n²) | O(n²) | O(1) | ✅ |
| Selection sort | O(n²) | O(n²) | O(n²) | O(1) | ❌ |
| **Merge sort** | 🎯**O(n log n)** | O(n log n) | O(n log n) | O(n) | ✅ |
| Heap sort | O(n log n) | O(n log n) | O(n log n) | O(1) | ❌ |
| **Quick sort** | O(n log n) | O(n log n) | 🎯**O(n²)** | O(log n) | ❌ |
| **Binary search** | — | 🎯**O(log n)** | O(log n) | O(1) | — (sorted array) |
| Linear search | O(1) | O(n) | O(n) | O(1) | — |
| BST search (avg) | — | 🎯**O(log n)** | O(n) | — | — |
| Hash (avg, chaining) | — | **O(1)** | O(n) | O(n) | — |
| BFS | — | **O(V+E)** | O(V+E) | O(V) | — |
| DFS | — | **O(V+E)** | O(V+E) | O(V) | — |
| Dijkstra (heap) | — | O((V+E)log V) | — | O(V) | — |
| Kruskal (MST) | — | O(E log E) | — | — | — |
| Prim (MST) | — | O(E log V) | — | — | — |

| Hash / other | Formula |
|--------------|---------|
| **Division method** 🎯 | **h(k) = k mod m** (Q38) |
| Load factor | α = n/m (keys/slots); keep < ~0.75 |
| Collision: chaining | buckets of linked lists |
| Collision: open addressing | linear/quadratic probing, double hashing |
| Merge sort best case 🎯 | **O(n log n)** (Q89) |
| Circular DLL: first node's prev | 🎯**points to last node** (Q88) |
| Stable sort | keeps equal-key original order: bubble, insertion, merge |

## F2. DBMS quick facts (Ch 7)

| Item | Key fact |
|------|----------|
| **Keys** 🔴 | superkey ⊇ candidate key (minimal); **primary = chosen candidate (unique, NOT NULL)**; **foreign key = references another table's PK** |
| **Normalization ladder** 🔴 | 1NF atomic → 2NF no partial dep → 3NF no transitive dep → BCNF determinant-is-key; kills insert/update/delete anomalies 🎯 |
| **ACID** 🔴 | Atomicity, Consistency, Isolation, Durability. **Store the LOG before applying (WAL)** 🎯 (Q40) |
| **WHERE vs HAVING** 🔴 | WHERE filters ROWS (pre-group); HAVING filters GROUPS (post-aggregate) |
| **Joins** | INNER (both match), LEFT (all left rows), RIGHT, FULL, CROSS (product), SELF |
| **2PL / deadlock** | 2PL (grow→shrink locks) ⇒ serializability; deadlock = circular wait — break ANY Coffman condition |

## G. Theory of Computation / Graphics (Ch 6)

| Item | Key fact |
|------|----------|
| Chomsky Type 3 | Regular ← **Finite Automaton** |
| Chomsky Type 2 | Context-free ← **Pushdown Automaton** 🎯 (Q32) |
| Chomsky Type 1 | Context-sensitive ← Linear-bounded automaton |
| Chomsky Type 0 | Recursively enumerable ← **Turing Machine** |
| FSM limitation 🎯 | **cannot remember arbitrarily large info** (Q31) |
| TM power 🎯 | can remember **arbitrarily long sequences** (Q33) |
| Halting problem 🎯 | **undecidable** (Q85) |
| ε in CFG 🎯 | **empty string** (Q84) |
| FSM initial state 🎯 | **start state** (Q83) |
| DFA vs NFA | equivalent (every NFA ↔ a DFA) |
| Translation 🎯 | **P′ = P + T** (Q35) |
| Composite transforms 🎯 | applied **in sequence** (order matters) (Q36) |
| Shear preserves | parallelism, area, collinearity — 🎯**NOT angles** (Q87) |
| Vector display 🎯 | controls **electron-beam position** (Q86) |
| Rotation about point (x₀,y₀) | translate to origin → rotate → translate back |
| A* | **f = g + h** 🎯 |
| DDA line | steps = max(\|dx\|,\|dy\|) |
| Bresenham | integer **decision parameter** (midpoint) |

## H. AI / Search (Ch 9)

| Item | Formula / fact |
|------|----------------|
| **A\*** 🎯 | **f(n) = g(n) + h(n)**; optimal if **h admissible** (h ≤ true cost) |
| A* = 🎯 | **Dijkstra + Greedy Best-First** (Q97) |
| g(n) | cost from start → n |
| h(n) | heuristic estimate n → goal |
| BFS | complete & optimal (**unit cost**) 🎯 (Q50); O(b^d) |
| DFS | **incomplete** (can loop); O(b^m) |
| IDS | DFS + iterative deepening (BFS-like optimality, low memory) |
| Agent types | simple-reflex → model-based → goal-based → **utility-based** |
| PEAS | Performance, Environment, Actuators, Sensors |
| Deterministic env 🎯 | next state = f(current state, action) (Q49) |
| Perceptron limit | cannot learn **XOR** (linearly inseparable) |
| Activation | sigmoid, tanh, **ReLU**, step, softmax |
| Learning 🎯 | low LR → 🎯**converges very slowly** (Q100) |
| Backprop | gradient descent on error (MLP) |
| RNN 🎯 | **sequential data** (Q54); CNN → images/vision |
| NLU 🎯 | interpret **meaning** (Q52); sentiment → emotion/opinion (Q99) |
| Resolution 🎯 | prove satisfiability/unsatisfiability (Q51) |
| ¬ in FOPL 🎯 | **negation** (Q98); **∀ = for all, ∃ = exists** |
| Turing test 🎯 | human can't reliably distinguish machine from human (TEXT) → intelligence judged by **BEHAVIOUR** |
| AI history ⚡ | Turing **1950**; **Dartmouth 1956** coined "AI"; expert systems 1970s–80s; DL revival 2010s |
| Expert system 🎯 | = **Knowledge Base + Inference Engine** (+ explanation facility); MYCIN = medical diagnosis |
| Learning types 🎯 | **supervised = labelled** (classification/regression); **unsupervised = unlabelled** (clustering; hierarchical → **dendrogram** 🎯 Q34); **reinforcement = reward** |
| Hill climbing ⚡ | greedy; stuck at **local maxima**/plateaus/ridges; escape = random restart / simulated annealing |
| Epoch / overfitting ⚡ | epoch = ONE full pass; overfit = **excellent train / poor test** (memorised noise) |
| Fuzzy 🎯 | degrees of membership 0–1; handles imprecise data (Q53) |
| XOR trap 🔴 | single-layer perceptron CANNOT do XOR (not linearly separable) → MLP + hidden layer |

## I. Software Eng / OOAD (Ch 8)

| Item | Key fact |
|------|----------|
| SDLC models | waterfall, incremental, **spiral (risk-driven)**, agile |
| Agile 🎯 | for **changing requirements** (Q92) |
| **Cohesion** | 🎯**HIGH preferred** (single purpose) |
| **Coupling** | 🎯**LOW preferred** (independent modules) |
| Beta testing 🎯 | = **acceptance testing** (Q45) |
| Regression testing 🎯 | after fixes, re-verify old features (Q93) |
| White-box | statement/branch/path coverage (logic) |
| Black-box | equivalence class, boundary value (spec) |
| COCOMO | effort = a·(KLOC)^b (basic/intermediate/detailed) |
| Function points | user-facing feature count |
| Use-case diagram 🎯 | user-perspective functionality (Q94) |
| OOD reuse 🎯 | **inheritance** (Q95) |
| Visibility 🎯 | accessibility of members (Q47) |
| SOLID | SRP, OCP, LSP, ISP, DIP |
| Patterns | singleton, factory, observer, strategy |
| CRC cards | Class–Responsibility–Collaborator |
| Maintenance types 🔴 | corrective (fix bugs), adaptive (new environment), perfective (improve/add features), preventive (avoid future problems) |
| Functional vs non-functional 🔴 | functional = **WHAT** the system does (features); non-functional = **HOW WELL** (performance, security, usability) |
| Verification vs validation ⚡ | verification = building the product **RIGHT** (no execution); validation = building the **RIGHT** product (execution/testing) |
| Software = 🔴 | **program + documentation + data** |

## J. Project / Economics / Drawings (Ch 10)

| Quantity | Formula / fact |
|----------|----------------|
| Future value | **FV = PV(1+i)ⁿ** |
| Present value | **PV = FV/(1+i)ⁿ** |
| Compound interest | i_eff = (1+r/m)^m − 1 |
| **NPV** | Σ [CFₜ/(1+i)ᵗ]; accept if NPV > 0 |
| **IRR** | rate where **NPV = 0** |
| Payback period | time to recover initial cost |
| Break-even | BEP = Fixed / (Price − Variable) | trap: undefined if Price ≤ Variable; at BEP, TR = TC, profit = 0 |
| **Sinking fund** 🎯 | depreciation **increases with age** (Q56) |
| Straight-line depreciation | (Cost − Salvage)/Life (constant/yr) |
| Diminishing balance | rate × book value (decreases with age) |
| **PERT expected time** 🎯 | **te = (o + 4m + p)/6** |
| **PERT variance** 🎯 | **σ² = ((p − o)/6)²** |
| Project variance | Σ variances on critical path |
| **Critical path (CPM)** | **longest path = zero slack** |
| Slack/float | LS − ES (= LF − EF) |
| **A3 sheet** 🎯 | **297 × 420 mm** (Q55) |
| A-series | each halves the prior (A0 841×1189 … A4 210×297) |
| First-angle | object between observer & plane (EU/Asia) |
| Third-angle | plane between observer & object (US) |
| **Resource smoothing** 🎯 | optimise resources, keep duration (Q57) |
| Capital structure 🎯 | raising funds: equity/preferred/bond/debenture (Q58) |
| NEC Act 🎯 | institutions **"recognized"** (Q60) |
| Regulators | **NEC** (engineers, Nepal), **NTA** (telecom, Nepal), ITU, ISO, IEEE, ANSI |
| Feasibility (5) ⚡ | technical, economic, legal, behavioral/operational, schedule — one question each |
| Project lifecycle 🔴 | initiation → planning → execution → monitoring/control → closure |
| Opportunity cost ⚡ | value of the **best alternative forgone** (MCQ favourite) |
| Fixed vs variable cost ⚡ | fixed = output-independent (rent, salary); variable = scales with output (materials) |
| WBS / Gantt / milestone | WBS = decompose into task tree; Gantt = task-vs-time bar chart; milestone = zero-duration checkpoint |
| CPM vs PERT ⚡ | CPM = deterministic times (construction); PERT = 3 estimates (R&D); smoothing keeps duration 🎯, leveling may extend |

---

### Exam-day reminders
- **No negative marking** → attempt all 100; guess if unsure.
- Pass = **50%**; aim 70+ in mocks.
- 🎯 facts above = highest-yield (mirror the official model paper).
- Numeric: keep **units** consistent (bps, Hz, m, s, V, Ω).
- Derive don't-memorise formulas (dB gain, MPT, PERT te) from first principles shown here.
- **15-minute drill (Day 6 evening + exam morning):** A→J top-to-bottom; every 🎯 row recalled OUT LOUD cold; star anything fuzzy and re-read only that section.
