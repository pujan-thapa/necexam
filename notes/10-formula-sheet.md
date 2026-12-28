# 10 — Formula & Fact Sheet (ALL chapters) — last-minute drill

> Revise this on Day 7 and exam morning. Every formula is re-derivable; 🎯 = appeared in the official model paper.

---

## A. Electrical / AC (Ch 1)

| Quantity | Formula | Notes |
|----------|---------|-------|
| Ohm's law | **V = I·R** | linear resistive |
| Power | **P = VI = I²R = V²/R** | DC |
| AC real power | **P = V_rms I_rms cosφ** | watt |
| Reactive power | Q = V_rms I_rms sinφ | VAR |
| Apparent power | S = V_rms I_rms = √(P²+Q²) | VA |
| **Power factor** | **pf = cosφ = P/S = R/\|Z\|** | 🎯 max = **1.0** |
| RMS (sine) | **V_rms = V_peak/√2 ≈ 0.707 V_peak** | |
| Average (sine) | V_avg = 2V_peak/π ≈ 0.637 V_peak | |
| Form factor | V_rms/V_avg ≈ **1.11** | |
| Peak factor | V_peak/V_rms = √2 ≈ **1.414** | |
| Inductive reactance | **X_L = 2πfL = ωL** | ↑ with f |
| Capacitive reactance | **X_C = 1/(2πfC) = 1/(ωC)** | ↓ with f |
| Resonant frequency | **f_r = 1/(2π√(LC))** | X_L = X_C |
| Q factor (series) | Q = f_r/BW = ωL/R | |
| Bandwidth | BW = f_r/Q | |
| Thevenin voltage | **V_th = open-circuit load voltage** 🎯 | |
| Thevenin resistance | R_th = sources zeroed; = V_oc/I_sc | |
| Norton current | I_N = short-circuit current = V_th/R_th | |
| **Maximum Power Transfer** | **R_L = R_th**; AC → **Z_L = Z_th\*** 🎯 | |
| Max power | **P_max = V_th²/(4R_th)** | |
| Efficiency at MPT | **50%** 🎯 | |
| dB (power) | **10 log₁₀(P₂/P₁)** | |
| dB (voltage, same Z) | **20 log₁₀(V₂/V₁)** | |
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
| ¬ in FOPL 🎯 | **negation** (Q98) |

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

## J. Project / Economics / Drawings (Ch 10)

| Quantity | Formula / fact |
|----------|----------------|
| Future value | **FV = PV(1+i)ⁿ** |
| Present value | **PV = FV/(1+i)ⁿ** |
| Compound interest | i_eff = (1+r/m)^m − 1 |
| **NPV** | Σ [CFₜ/(1+i)ᵗ]; accept if NPV > 0 |
| **IRR** | rate where **NPV = 0** |
| Payback period | time to recover initial cost |
| Break-even | BEP = Fixed / (Price − Variable) |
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

---

### Exam-day reminders
- **No negative marking** → attempt all 100; guess if unsure.
- Pass = **50%**; aim 70+ in mocks.
- 🎯 facts above = highest-yield (mirror the official model paper).
- Numeric: keep **units** consistent (bps, Hz, m, s, V, Ω).
- Derive don't-memorise formulas (dB gain, MPT, PERT te) from first principles shown here.
