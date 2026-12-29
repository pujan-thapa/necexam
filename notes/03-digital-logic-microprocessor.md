# 03 — Digital Logic & Microprocessor (8085)  (Syllabus Ch 2)

> Covers: number systems, Boolean algebra, logic gates, combinational & sequential circuits, memory, 8085 µP, 8086, 8255 PPI, interrupts.
> 🔴 = high-yield fact (very likely to appear). 🎯 = NEC-favourite fact (appeared in official model paper). ⚡ = exam trick one-liner.

---

## 🔴 TOP 10 MOST-TESTED FACTS IN THIS CHAPTER (memorise first!)

1. **Number conversions:** every bit has a weight that is a power of 2 (8-bit weights: 128, 64, 32, 16, 8, 4, 2, 1). 1 hex digit = 4 bits; 1 octal digit = 3 bits. 🔴 Unsigned 8-bit range = **0 to 255**.
2. **Gates, one line each:** AND = output 1 only if ALL inputs are 1; OR = output 1 if ANY input is 1; NOT = flips the input; NAND = NOT(AND); NOR = NOT(OR); XOR = inputs DIFFER; XNOR = inputs SAME.
3. **NAND and NOR are UNIVERSAL gates** — any circuit can be built from NANDs alone, or NORs alone. 🔴 AND = **3 NOR gates**; OR = **3 NAND gates**; NOT = 1 gate.
4. **De Morgan's laws:** (A+B)' = A'·B'  and  (A·B)' = A' + B'. Say it as "break the bar, change the sign".
5. **K-map rules:** group 1s ONLY in powers of 2 (1, 2, 4, 8…); make groups as BIG as possible; the map wraps around at the edges; fewest groups = simplest expression. 🔴 Each cell = **one minterm**; n variables = 2^n cells.
6. **Flip-flops = 1-bit memory cells:** SR (S=1 sets, R=1 resets, S=R=1 is **invalid**); JK (J=K=1 **toggles** — fixes SR's problem); D (Q follows D at the clock edge); T (T=1 toggles). ⚡ To count 2^n states you need **n flip-flops** (mod-16 counter = 4 FFs).
7. **8085:** 🔴 **8-bit** µP, 40 pins, **16-bit address bus (64 KB)** + **8-bit data bus**, multiplexed on **AD0–AD7**; **ALE** = "address is on these lines NOW". Address bus is **unidirectional**, data bus is **bidirectional**. Flag register = 8 bits with **5 flags: S, Z, AC, P, CY**. 5 machine cycles. Interrupt priority: **TRAP > RST 7.5 > RST 6.5 > RST 5.5 > INTR**.
8. **8086:** 🔴 **20-bit address bus = 1 MB** of memory (2^20), 16-bit data bus. Memory is split into **segments**; physical address = segment x 16 + offset.
9. **8255 PPI:** 🔴 **40 pins, 24 programmable I/O lines** = Ports A, B, C (8+8+8) **plus a control register**. 3 modes: **0 = simple I/O, 1 = strobed, 2 = bidirectional (Port A only)**. Internal bus = 8 bits.
10. **Addressing modes:** **Immediate** (data is inside the instruction: MVI A, 30H), **Register** (MOV A, B), **Direct** (full 16-bit address given: LDA 2050H), **Register indirect** (address sits in a register pair: LDAX B).

---

## 1. Number Systems & Conversions

**What is this, really?** Computers only understand 0s and 1s (switch OFF/ON). But writing long binary strings is painful for humans, so we also use decimal (our normal counting), octal (base 8, older machines), and hex (base 16, the shorthand engineers actually use). Converting between them is the single most common "easy marks" question in the exam.

| Base | Digits | Subscript/example (plain) |
|------|--------|---------------------------|
| Binary (B) | 0, 1 | 1011(2) |
| Octal (O) | 0–7 | 17(8) |
| Decimal (D) | 0–9 | 19 |
| Hexadecimal (H) | 0–9, A–F | 1F(16) |

> A = 10, B = 11, C = 12, D = 13, E = 14, F = 15 in decimal.

### 🔴 The weight idea (1 bit = 1 digit position, each position is worth a power of 2)

Each position in a binary number is worth 2^0, 2^1, 2^2, … counting from the RIGHT.

For 8 bits: **128, 64, 32, 16, 8, 4, 2, 1** — memorise this row.
For 4 bits: **8, 4, 2, 1**. For 2 bits: **2, 1**. For 16 bits: add 32768, 16384… on the left.

### Worked conversion: binary → decimal (digit by digit)

**1011(2) = ?** Write the weights under the digits (rightmost = 1):

```
  digit:   1    0    1    1
  weight:  8    4    2    1
  value:   1x8  0x4  1x2  1x1  =  8 + 0 + 2 + 1 = 11(10)
```

So 1011(2) = **11(10)**. And in hex, 11 = 1011(2) = **B(16)** (B means 11).
Another one: 1101(2) = 8 + 4 + 0 + 1 = **13(10) = D(16)**.

### Worked conversion: decimal → binary (repeated ÷ 2)

Divide by 2, keep the remainders, read them **bottom-up**:

```
11 / 2 = 5 remainder 1   <- last remainder is the FIRST (leftmost) bit
 5 / 2 = 2 remainder 1
 2 / 2 = 1 remainder 0
 1 / 2 = 0 remainder 1   <- first remainder is the LAST (rightmost) bit
Read bottom-up: 1011(2)   ✓
```

**25(10) to binary:** 25/2=12 r1; 12/2=6 r0; 6/2=3 r0; 3/2=1 r1; 1/2=0 r1 → read bottom-up → **11001(2)**. Check: 16+8+0+0+1 = 25 ✓.

### Hex ↔ binary (the fast way)

🔴 **Each hex digit = exactly 4 bits. Split the binary string into groups of 4.**

**31(10) to hex:** 31 = 16 + 15 → 16 is 1x16 and 15 is F → **1F(16)**.
Reverse: 1F(16) = 0001 1111(2) = 16 + 8 + 4 + 2 + 1 = **31(10)** ✓.

**A3(16) to binary:** A = 1010, 3 = 0011 → **10100011(2)**.
Reverse check: 128 + 32 + 2 + 1 = 163 = 10x16 + 3 ✓.

### Octal ↔ binary (the other fast way)

🔴 **Each octal digit = exactly 3 bits.** 17(8) = 001 111(2) = 15(10). 7(8) = 111(2).

### ⚡ Exam tricks

- Binary→hex: pad the left with zeros so the length is a multiple of 4, then convert each group of 4.
- If asked "how many bits for a hex digit?" → **4**. For an octal digit → **3**.
- n bits can represent **2^n** different values (0 to 2^n − 1 unsigned).

### Range of an n-bit number 🔴

| Representation | Range (n bits) | n = 8 |
|----------------|----------------|-------|
| **Unsigned** | 0 to 2^n − 1 | **0 to 255** |
| Signed magnitude | −(2^(n−1) − 1) to +(2^(n−1) − 1) | −127 to +127 |
| 1's complement | −(2^(n−1) − 1) to +(2^(n−1) − 1) | −127 to +127 |
| **2's complement** | **−2^(n−1) to +(2^(n−1) − 1)** | **−128 to +127** |

> 🎯 **NEC Q67:** "Range of an unsigned 8-bit binary number?" → **0 to 255** (option b). (2^8 = 256 values.)
> ⚡ Notice 2's complement has one extra negative value (−128) — that asymmetry is a favourite question.

## 2. Signed Number Representation  🎯

**What is this, really?** Binary has no minus sign. So we agree: the **leftmost bit (MSB)** means "is it negative?" The three common agreements are below. Computers use the third one.

- **Sign-magnitude:** MSB = sign (0 positive, 1 negative), rest = size. Problem: **two zeros** (+0 = 00000000 and −0 = 10000000).
- **1's complement:** negative = **invert every bit** of the positive number (0→1, 1→0). Still **two zeros**.
- **2's complement:** negative = **invert all bits, then add 1**. **Only ONE zero**; this is why every computer uses it. 🔴

> 🎯 **NEC Q7:** "Two's complement of 00011011 is…" → **11100101** (option b).
> **Worked step by step:** 00011011 → invert every bit → 11100100 → add 1 → **11100101**.
> Check: 00011011(2) = 16+8+2+1 = 27; read 11100101 as signed: invert+1 → 00011010+1 = 27, so it means −27. ✓

- **Overflow** in 2's complement (8-bit): result goes outside −128 … +127. Detect: carry into MSB ≠ carry out of MSB.
- To negate a 2's-complement number: invert + add 1 (same operation both ways).
- ⚡ Quick trick: 2's complement of 1000...0 (i.e., −2^(n−1)) is **itself** — that's why −128 exists in 8 bits but has no positive partner.

## 3. Boolean Algebra & Logic Gates

**What is this, really?** A **gate is a decision circuit**. It takes binary inputs (0/1) and produces one binary output based on a fixed rule. Everything in a computer — adders, memory, processors — is built from a handful of these tiny decision circuits. Boolean algebra is just the maths of those rules.

### Postulates / theorems (memorise the big ones)

- Identity: A + 0 = A,  A·1 = A
- Complement: A + A' = 1,  A·A' = 0   (A' means NOT A)
- **De Morgan's (most tested) 🔴:**  **(A + B)' = A'·B'**  and  **(A·B)' = A' + B'**
  - Say it: "break the bar, change the sign" — the bar over a whole expression disappears if you change + to · (or · to +) and invert every variable.
  - **Bubble-to-bubble picture:** if you move a NOT bubble from the output side to the input side of a gate, the gate itself flips shape (AND becomes OR, OR becomes AND). That is De Morgan's law drawn as a circuit.
- Absorption: A + A·B = A;  A·(A + B) = A
- Duality: swap + with ·, and 0 with 1 → every theorem has a "dual" that is also true.

### The 7 gates with full truth tables 🔴

**AND (A·B)** — "both must agree to say yes":

| A | B | A·B |
|---|---|-----|
| 0 | 0 | 0 |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 1 | 1 | **1** |

**OR (A+B)** — "any yes is enough":

| A | B | A+B |
|---|---|-----|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 1 |

**NOT (A')** — the inverter, only 1 input:

| A | A' |
|---|----|
| 0 | 1 |
| 1 | 0 |

**NAND** = AND followed by NOT (flip the AND table):

| A | B | (A·B)' |
|---|---|--------|
| 0 | 0 | **1** |
| 0 | 1 | **1** |
| 1 | 0 | **1** |
| 1 | 1 | 0 |

**NOR** = OR followed by NOT (flip the OR table):

| A | B | (A+B)' |
|---|---|--------|
| 0 | 0 | **1** |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 1 | 1 | 0 |

**XOR (A ⊕ B)** — "inputs differ":

| A | B | A ⊕ B |
|---|---|-------|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

**XNOR (A ⊙ B)** — "inputs same" (XOR flipped):

| A | B | A ⊙ B |
|---|---|-------|
| 0 | 0 | 1 |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 1 | 1 | 1 |

Summary table (same info as the big tables, for quick revision):

| Gate | Symbol | Output = 1 when | Universal? |
|------|--------|-----------------|-----------|
| **AND** | · | all inputs 1 | no |
| **OR** | + | any input 1 | no |
| **NOT** | ' | input 0 | no |
| **NAND** | — | NOT(all 1) | **YES** |
| **NOR** | — | NOT(any 1) | **YES** |
| **XOR** | ⊕ | odd # of 1s (inputs differ) | no |
| **XNOR** | ⊙ | even # of 1s (inputs equal) | no |

- **Universal gates: NAND and NOR 🔴** — any logic circuit can be built from only NANDs, or only NORs. (That's why factories make millions of one chip type, e.g. 7400 = quad NAND.)
- XOR: A ⊕ B = A'B + AB'.  XNOR: A ⊙ B = (A ⊕ B)' = AB + A'B'.

> 🎯 **NEC Q8:** "Elementary building block of a combinational circuit is…" → **Logic gate** (option a). (Flip-flops are building blocks of *sequential* circuits.)

> 🎯 **NEC Q65:** "How many NOR gates are needed to implement an AND gate?" → **3** (option c).
> **Derivation, step by step:**
> 1. A' = NOR(A, A)   (a NOR with both inputs tied = NOT)
> 2. B' = NOR(B, B)
> 3. A·B = NOR(A', B') = (A' + B')' = A·B   by De Morgan. → **3 NOR gates.**
> (Similarly: OR needs **3 NAND** gates; NOT needs **1** gate of either type.)

- ⚡ Exam trick: universal-gate questions almost always want **3** (AND from NOR, OR from NAND) or **1** (NOT). Memorise the pairing: NOT→AND→OR→NAND→NOR costs 1, 3, 3, 1, 1 gates in universal form.

## 4. Combinational Circuits

**What is this, really?** A circuit whose output depends **only on the inputs right now** — it has no memory, no clock. Same inputs in → same output out, always. (Think of a switch controlled by motion sensors: no "past", only "now".)

> 🎯 **NEC Q9:** "Synchronous circuit that changes its state at a specific clock signal is…" → **clock-driven** (option b). (Combinational = not clocked; synchronous/sequential = clock-driven.)

| Circuit | Function | Key idea (plain) |
|---------|----------|------------------|
| **Half adder** | adds 2 bits → Sum, Carry | S = A ⊕ B, C = A·B. "1+1 = sum 0, carry 1" |
| **Full adder** | adds 3 bits (A, B, Cin) → Sum, Cout | S = A ⊕ B ⊕ Cin, Cout = A·B + Cin·(A ⊕ B). Adds a bit AND a carry-in — chain them for multi-bit addition |
| **Multiplexer (MUX)** | **2^n → 1**: picks 1 of 2^n inputs | "data selector switch" with n select lines. 8:1 MUX = 8 inputs, 3 selects, 1 output |
| **Demultiplexer (DEMUX)** | 1 → 2^n: routes 1 input to one of 2^n outputs | the MUX in reverse — "one sender to many receivers" |
| **Encoder** | 2^n → n lines | many lines in, compact code out (keyboard → code) |
| **Decoder** | n → 2^n lines | compact code in, one line lights up (3→8 decoder, e.g. 74138) |
| **Comparator** | compares two numbers | outputs A=B, A>B, A<B |
| Code converter | BCD ↔ binary, etc. | |

> 🎯 **NEC Q68 (AExE-shared):** "Method of combinational-circuit implementation widely adopted with maximum output functions and minimum ICs?" → **Decoder method** (option b). A decoder + OR gates generates **many** functions of n variables with **few** ICs (all minterms are available at once).

### Karnaugh Map (K-map) 🔴

**What is this, really?** A picture of a truth table that lets you simplify a Boolean expression by eye instead of doing algebra. Each **cell = one minterm** (one combination of the variables), arranged so that **neighbouring cells differ in only ONE variable** (Gray-code order — the columns go 00, 01, 11, 10, NOT 00, 01, 10, 11).

> 🎯 **NEC Q67 (AExE-shared):** "What does each cell in a K-map represent?" → **a minterm** (a combination of variables) (option b).

**Rules (these are tested, learn them as a list):**
1. n variables → **2^n cells** (2 vars = 4 cells, 3 vars = 8 cells, 4 vars = 16 cells).
2. Group 1s only in **powers of 2**: groups of 1, 2, 4, 8, 16…
3. Make groups **as large as possible** — a group of 2^k cells deletes k variables from the term (fewer literals).
4. **Wrap around**: the leftmost and rightmost columns are neighbours; top and bottom rows are neighbours.
5. Overlapping groups are allowed (reuse a 1 if it helps make a bigger group).
6. Use as **few groups as possible**; every 1 must be covered.
7. "Don't-care" cells (X) may be treated as 0 or 1 — whichever helps.

### Worked K-map example 1: 2 variables 🔴

Simplify **F(A, B) = Σm(0, 2, 3)** (output is 1 for input combinations 00, 10, 11).

```
        B=0    B=1
      +------+------+
A=0 |  1(0)  |  0(1) |     <- m0 = A'B' = 1,  m1 = A'B = 0
      +------+------+
A=1 |  1(2)  |  1(3) |     <- m2 = AB' = 1,   m3 = AB  = 1
      +------+------+
```

Grouping:
- **Group of 2:** cells m2, m3 (bottom row). B changes (0→1), A stays 1 → term = **A**.
- **Group of 2:** cells m0, m2 (left column, wrapping is not needed here). A changes (0→1), B stays 0 → term = **B'**.

**Answer: F = A + B'.** Two groups of 2 → 2 terms, each with 1 literal. (Check: only m1 = 0 gives 0 — matches.)

### Worked K-map example 2: 3 variables 🔴

Simplify **F(A, B, C) = Σm(3, 5, 6, 7)** — this is the classic **majority function** (output 1 when at least two inputs are 1).

Cell order: rows = A (0, 1); columns = BC in Gray order 00, 01, 11, 10.

```
            BC=00  BC=01  BC=11  BC=10
          +-------+-------+-------+-------+
A=0       |  0    |  0    |  1    |  0    |   (m3 = 011 = 1)
          +-------+-------+-------+-------+
A=1       |  0    |  1    |  1    |  1    |   (m5=101, m7=111, m6=110 = 1)
          +-------+-------+-------+-------+
```

Grouping (all pairs of adjacent 1s):
- m3 + m7 (same column BC=11, rows differ): B=1, C=1 stay, A changes → term = **B·C**
- m5 + m7 (columns 01 and 11 are neighbours; C=1 stays): A=1, C=1 → term = **A·C**
- m6 + m7 (columns 11 and 10 are neighbours; B=1 stays): A=1, B=1 → term = **A·B**

**Answer: F = A·B + A·C + B·C.** Three pairs (2-cell groups in a 3-variable map) → each term keeps 2 literals. This is what a "vote of 3" circuit looks like.

- ⚡ Exam trick: a 4-cell group in a 3-variable map = **1 literal** (all variables but one die). In a 4-variable map, a 4-group = 2 literals, an 8-group = 1 literal.

## 5. Sequential Circuits & Flip-Flops

**What is this, really?** A **flip-flop is a 1-bit memory cell** — the smallest storage unit in any computer. Unlike combinational circuits, its output depends on current inputs **AND the past** (it remembers). It is "clocked": it only updates its memory on a clock edge, like a heartbeat that says "now save".

Output depends on current inputs **and past state** (has **memory**). Clocked.

### Latches vs Flip-flops

- **Latch:** level-triggered (changes whenever the enable line is active — asynchronous).
- **Flip-flop:** **edge-triggered** (changes only for an instant at a clock transition — synchronous). 🔴

### The four flip-flops you must know 🔴 (one line each)

| Flip-flop | What is it, really? | Behaviour (one line) |
|-----------|--------------------|----------------------|
| **SR** | simplest memory: "set me / reset me" | S=1 → set (Q=1); R=1 → reset (Q=0); **S=R=1 → INVALID** (both commands at once = forbidden) |
| **D** | "delay" / data latch | **Q follows D** at the clock edge (whatever D was, Q becomes it) |
| **JK** | SR with the bad case fixed | J=0,K=0 → hold; J=1,K=0 → set; J=0,K=1 → reset; **J=K=1 → TOGGLE** (Q flips) |
| **T** | "toggle" = the JK shortcut | **T=1 → toggles Q**; T=0 → holds Q (used to make counters / divide frequency) |

Memory behaviour detail:
- **SR:** it holds its last value when S=R=0. The S=R=1 case makes Q unpredictable → that's the "invalid" state.
- **JK:** does everything SR does, plus a useful toggle. Every SR can be wired from a JK.
- **D:** removes the invalid state entirely — Q simply copies D. Simplest safe memory; used in registers.
- **T:** no inputs to worry about, just "flip or hold". Perfect for counting.

> 🎯 **NEC Q66 (AExE-shared):** "BEST operation of a **negative-edge-triggered D flip-flop**?" → **"The logic level at D is transferred to Q on the Negative-Going Transition (NGT) of CLK"** (option a). D FF: Q ← D at the active edge; here the active edge is the falling (NGT) edge.

- **Edge-triggered:** positive-going transition (PGT, ↑, 0→1) or negative-going transition (NGT, ↓, 1→0). The flip-flop samples its inputs only in that instant.
- **Setup/hold time:** the data (D, J, K…) must be stable a little BEFORE and a little AFTER the clock edge, or the flip-flop gets confused.
- ⚡ Exam trick 🔴: **number of flip-flops needed to count 2^n states = n.** Mod-8 counter = 3 FFs; mod-16 = 4 FFs; divide-by-64 = 6 FFs. (General: n = log2 of the number of states, rounded up.)

### Registers, counters, shift registers

- **Register:** a group of flip-flops that stores n bits together (e.g. 8 FFs = 1-byte register). Inside the 8085, all the registers are built from flip-flops.
- **Counter:** counts clock pulses (async/ripple = each FF triggers the next, slow but simple; synchronous = all FFs share one clock, faster).
- **Shift register:** moves bits left or right; converts serial ↔ parallel: **SISO** (in-serial, out-serial), **SIPO** (in-serial, out-parallel), **PISO**, **PIPO**. Used to send data one wire at a time (like USB/UART internals).

## 6. Memory

**What is this, really?** Memory is where programs and data live while the computer works. Two questions define every memory chip: does it **forget when power goes off** (volatile?), and **who writes it** (you, the factory, or a special tool?).

| Type | Volatile? | Notes (plain) |
|------|-----------|---------------|
| **RAM** (Read-Write) | yes (loses data at power-off) | **SRAM** = 6-transistor flip-flop cell, very fast, no refresh, used for **cache**; **DRAM** = 1 transistor + capacitor cell, cheap and dense, needs **refresh** hundreds of times per second, used for main RAM |
| **ROM** | no (keeps data forever) | mask ROM — programmed at the factory, never changes |
| **PROM** | no | user-programmable **once** (then stuck) |
| **EPROM** | no | **UV-erasable** — erase by shining UV light through a window, then reprogram |
| **EEPROM** | no | **electrically erasable** — erase/reprogram with voltage, no UV light needed (floating gate, see note 02) |
| **Flash** | no | block-erasable EEPROM — this is what's in SSDs and phones |

- **Cache:** small, very fast memory sitting between CPU and RAM (L1/L2/L3) so the CPU rarely waits for slow RAM.
- **Memory size 🔴:** size = 2^n words x m bits, where **n = number of address lines**. More address lines = more locations you can point at.

**Worked example:** 8085 has 16 address lines → 2^16 = 65,536 locations = **64 KB**. 8086 has 20 address lines → 2^20 = 1,048,576 = **1 MB**. (You can ALWAYS rebuild these two numbers from the address-line count — a classic NEC question.)

- ⚡ Exam trick: "How many 1-bit cells / flip-flops in a 16x4 memory?" → 16 locations x 4 bits = **64 cells**. Address lines for 1 KB (1024 bytes) = **10** (2^10 = 1024).

## 7. Microprocessor 8085 🔴🔴 (the heart of this chapter)

**What is this, really?** The Intel 8085 is **a whole tiny computer on a single chip**: an ALU (the calculator), some registers (tiny scratchpad memory), a control unit (the boss that says "do this next"), and pins to talk to the outside world. Everything your PC does is this idea scaled up millions of times.

Basic facts to memorise:

- **8085 = 8-bit µP** (it handles data 8 bits at a time) 🔴
- **40 pins**, clock ~2–3 MHz (NEC often quotes **max 3 MHz**; the 8085A runs to 5 MHz)
- **16-bit address bus → can reach 64 KB of memory** 🔴 (2^16 = 65,536)
- **8-bit data bus** (bidirectional)

### Architecture blocks

- **ALU** — does all arithmetic (+, −) and logic (AND, OR, XOR, comparisons).
- **Timing & control unit** — generates the clock phases and control signals; it is the chip's conductor.
- **Interrupt control** — handles "stop and deal with this NOW" signals.
- **Serial I/O (SID/SOD)** — one bit at a time in/out.
- **Registers** — the chip's internal scratchpad:

| Register | What it's for (plain) |
|----------|----------------------|
| **Accumulator (A)** | THE main register — most arithmetic happens here; results land here |
| **B, C, D, E** | temporary storage; B-C and D-E can pair up as 16-bit BC and DE |
| **H & L** | 16-bit register **pair HL** — used as a memory pointer |
| **Program Counter (PC)** | holds the address of the NEXT instruction to execute (automatic) |
| **Stack Pointer (SP)** | points to the top of the stack (used for CALL/RET/PUSH/POP) |

### Buses and multiplexing 🔴🔴 (super high-yield)

**What is multiplexing, really?** The chip has only so many pins, so it **reuses** the same 8 pins for two jobs at different times: first they carry the ADDRESS, then they carry DATA. Like one road serving two purposes at different hours.

- **Address bus: 16 bits, UNIDIRECTIONAL** (CPU → memory/IO only; the CPU never receives addresses). Lines A8–A15 are dedicated; **AD0–AD7 are multiplexed address/data**. 🔴
- **Data bus: 8 bits, BIDIRECTIONAL** (data flows both ways — CPU writes out, CPU reads in). 🔴
- **Control bus:** read/write/interrupt signals.

**ALE (Address Latch Enable) 🔴:** during the first clock state (T1) of every machine cycle, AD0–AD7 carry the LOW BYTE of the address. The 8085 raises **ALE** for exactly that moment. An external **latch** chip watches ALE: when ALE = 1, it copies (latches) AD0–AD7 as address; after ALE drops, those same lines become the data bus. Without ALE, memory could never tell address from data.

> 🎯 **NEC Q69 (AExE-shared):** "Which is **NOT true** about the address bus?" → **"It is a bidirectional bus"** (option b). The **address bus is unidirectional** (CPU → memory/IO only). The data bus is bidirectional. (Address bus is 16-bit; AD0–AD7 are multiplexed address-data lines.)
> ⚡ So: address = 16-bit + one-way; data = 8-bit + two-way; AD0–AD7 = shared, tamed by ALE. Memorise that sentence.

### Flag register (8 bits) 🔴🎯 — VERIFIED: **5 status flags**

**What is this, really?** The flag register is the **report card of the last operation**. After every ADD/SUB/logic instruction, the 8085 writes a short report: "was the result zero? negative? did it overflow (carry)?" Later instructions (like JZ — jump if zero) READ that report to make decisions.

| Bit | Flag | Meaning (plain) |
|-----|------|-----------------|
| D7 | **S** (Sign) | set (1) if the result is negative (MSB = 1) |
| D6 | **Z** (Zero) | set (1) if the result = 0 |
| D5 | — | **unused** |
| D4 | **AC** (Aux Carry) | carry from bit D3 to bit D4 — used to fix BCD arithmetic |
| D3 | — | **unused** |
| D2 | **P** (Parity) | set (1) if the result has an EVEN number of 1s |
| D1 | — | **unused** |
| D0 | **CY** (Carry) | carry/borrow out of the MSB |

> 🎯 The 8085 flag register is **8 bits with 5 usable status flags: S, Z, AC, P, CY** (bits D5, D3, D1 unused). Do **not** say "4 flags" — it's **5**. 🔴
> ⚡ Worked check: 01000000 + 01000000 = 10000000(2) = 128 → S=1 (MSB is 1, "negative" in signed view), Z=0, CY=0 (no carry out of 8 bits — 128 fits). And 01111111 + 00000001 = 10000000 with... in unsigned view CY=0; parity of 10000000 = one 1 → odd → P=0.
> Mnemonic for positions: **S Z _ A C _ P _ CY** at bits D7 D6 D5 D4 D3 D2 D1 D0.

### Instruction set

> 🎯 **NEC Q22:** "An instruction set refers to a set of…" → **"instructions that a processor can execute"** (option b).

**What is an instruction, really?** One tiny command: "move this", "add that", "jump there". The 8085's full vocabulary is its instruction set. Every instruction = an **opcode** (the verb: ADD, MOV…) plus **operands** (the nouns: which register, which address).

- Instruction categories: **data transfer** (MOV, LDA, STA, LXI, MVI, PUSH, POP, XCHG), **arithmetic** (ADD, ADC, SUB, SBB, INR, DCR, INX, DCX), **logical** (ANA, XRA, ORA, CMP), **branch/control** (JMP, JZ, JNC, CALL, RET, COND), **machine control** (HLT, NOP), **I/O** (IN, OUT).
- **Opcode** = operation code; operands = data/addresses.
- **Assembly** (human-readable mnemonic) ↔ **machine code** (hex/binary the chip executes); an **assembler** translates.

### Addressing modes 🔴 (how the instruction says "where is the data?")

**What is this, really?** Every instruction needs its data from SOMEWHERE. The "addressing mode" is the answer to *where*. Four you must know:

| Mode | Where is the data? | Example | Bytes |
|------|--------------------|---------|-------|
| **Immediate** | the data is written INSIDE the instruction | `MVI A, 30H` (load value 30H into A) | 2 |
| **Register** | data is in another register | `MOV A, B` (copy B into A) | 1 |
| **Direct** | the FULL 16-bit memory address is in the instruction | `LDA 2050H` (load from memory address 2050H) | 3 |
| **Register indirect** | the memory address is kept in a register PAIR | `LDAX B` / `LDAX D` / `STAX B` / `STAX D` | 1 |

- Also exists: **implied** (operand is understood, e.g. CMA, RAL — no operand written).
- ⚡ Quick identification trick: value in the instruction = immediate; address in the instruction = direct; address hiding in BC/DE = register indirect; another register named = register.
- ⚡ Byte-count trick (NEC loves it): register = 1 byte, immediate = 2 bytes, direct/16-bit address = 3 bytes.

> 🎯 **NEC Q10:** "Bandwidth of a microprocessor represents…" → **"number of bits processed/sec"** (option d). Bandwidth = data rate (bits per second), not clock speed or bus width alone.

### Timing: T-states and machine cycles 🔴

**What is this, really?** The 8085 does everything in tiny time steps called **T-states** (one clock tick each). A **machine cycle** is a bundle of T-states needed for ONE complete job (fetch one opcode, or read one byte of memory). Bigger jobs = more T-states = more time.

- **Clock period** T = 1/f. **T-state** = smallest time unit = 1 clock period.
- **Machine cycle** = group of T-states for one operation. The 8085 has **5 machine cycles** 🔴:

| Machine cycle | What it does | T-states |
|---------------|--------------|----------|
| **Opcode fetch (OF)** | gets the next instruction byte from memory | 4–6 |
| **Memory read (MR)** | reads a data byte from memory | 3 |
| **Memory write (MW)** | writes a data byte to memory | 3 |
| **I/O read (IOR)** | reads from an I/O device | 3 |
| **I/O write (IOW)** | writes to an I/O device | 2 |

- Execution time = (total T-states) × clock period.
  - Worked: a 7-T-state instruction at 3 MHz (T = 1/3 µs) takes 7 × 0.33 µs ≈ **2.33 µs**.
- ⚡ If a question gives clock frequency, convert first: 3 MHz → T = 1/(3×10^6) s.

## 8. 8086 Microprocessor & 8085 vs 8086 🔴

**What is this, really?** The 8086 is the chip that started the x86 family (all modern PCs descend from it). It's the 8085's bigger brother: same job, wider buses, more memory, more pins doing more.

- **16-bit µP** (handles 16 bits of data at a time), 40 pins, clock 5/8/10 MHz depending on variant.
- **🔴 20-bit address bus (A0–A19) → 1 MB of memory** (2^20 = 1,048,576). That's 16x more than the 8085's 64 KB.
- **16-bit data bus**, multiplexed on AD0–AD15 (again tamed by ALE).
- **Flags: 16-bit register**, 9 used bits — the 8085's five (S, Z, AC, P, CY) PLUS **OF (Overflow)** and control flags TF, IF, DF.

### Segmentation (intro level) 🔴

**What is this, really?** The 8086's registers are only 16 bits, but memory is 20 bits wide (1 MB). Trick: split memory into **segments** (blocks up to 64 KB each) and give a 16-bit "segment register" + a 16-bit "offset" that together point anywhere:

**physical address = (segment) x 16 + (offset)**

- Four segment registers: **CS** (code), **DS** (data), **SS** (stack), **ES** (extra).
- Example: segment 2000H, offset 1000H → 2000H x 10H = 20000H, + 1000H = **21000H**.
- ⚡ You don't need deep detail for NEC — just know: **8086 = 20-bit address, 1 MB, segmented memory**.

### 8085 vs 8086 comparison 🔴 (table form — learn this row by row)

| Feature | 8085 | 8086 |
|---------|------|------|
| Data bus | **8-bit** | **16-bit** |
| Address bus | **16-bit** | **20-bit** |
| Memory reachable | **64 KB** | **1 MB** |
| Data bus direction | bidirectional | bidirectional |
| Address bus direction | unidirectional | unidirectional |
| Multiplexed lines | AD0–AD7 (with ALE) | AD0–AD15 (with ALE) |
| Status flags | **5** (S, Z, AC, P, CY) | **6** (adds OF: overflow) |
| Interrupts | 5 (TRAP, RST 7.5/6.5/5.5, INTR) | 2 (INTR, NMI) |
| Pins | 40 | 40 |
| Word size | 8-bit | 16-bit |

> ⚡ One-liner: "8086 = 16-bit data, 20-bit address, 1 MB, segmented." Almost every 8086 question reduces to these four facts.

## 9. Interrupts  🎯🔴

**What is this, really?** An **interrupt** is a "stop working on this NOW" signal — like a doorbell interrupting your reading. The CPU pauses the current program, runs a small **ISR (Interrupt Service Routine)** for the event, then politely resumes exactly where it left off.

- **Interrupt** = signal to pause the current program, service an event (ISR), then resume.
- 8085 interrupts, in **priority order (highest → lowest) 🔴**:

| Priority | Interrupt | Maskable? | Vector address |
|----------|-----------|-----------|----------------|
| 1 (highest) | **TRAP** | **NO — non-maskable** (cannot be ignored; e.g. power failure) | 0004H |
| 2 | **RST 7.5** | yes (via interrupt flip-flop) | 000CH |
| 3 | **RST 6.5** | yes | 0014H |
| 4 | **RST 5.5** | yes | 001CH |
| 5 (lowest) | **INTR** | yes (via Interrupt Enable flag) | needs an external device to supply the address |

- Memory trick: **TRAP first, then 7.5, 6.5, 5.5, INTR last** — "TRAP is boss; INTR is polite".
- **INTA (Interrupt Acknowledge)** = the signal the CPU sends back saying "yes, I'll handle it".
- On interrupt: CPU **finishes the current instruction**, saves PC, jumps to the ISR's vector address. 🔴
- **Maskable vs non-maskable 🔴:** maskable = software can say "ignore" (via EI/DI, SIM, interrupt-enable flip-flop); non-maskable (TRAP) = the CPU MUST respond, no exceptions.

> 🎯 **NEC Q12:** "The Interrupt Service Routine (ISR) executes…" → **"after execution of the current instruction"** (option c). The µP completes the instruction in progress before servicing the interrupt.

> 🎯 **NEC Q65 (AExE-shared):** "The INTR interrupt may be masked using the…" → **Interrupt flag** (option d). INTR is enabled/masked by the internal **Interrupt Enable (IE) flip-flop / interrupt flag**; also via SIM instruction / EI–DI.

> 🎯 **NEC Q68 (shared):** "Purpose of the interrupt flag in microcontrollers?" → **"to indicate an interrupt request has occurred"** (option a). The flag records that a request arrived; software/hardware checks it.

- **Vector table:** the map of addresses telling the CPU where each ISR lives.
- **Nested interrupts:** a higher-priority interrupt can interrupt a lower-priority ISR (the CPU saves state on a stack and comes back later).
- **Polling vs interrupt 🔴:** polling = CPU keeps ASKING "anything for you?" to every device (wastes time); interrupt = device TELLS the CPU only when needed (efficient). Interrupt-driven wins.
## 10. 8255 PPI (Programmable Peripheral Interface) 🔴

**What is this, really?** A microprocessor's pins can't directly connect to real devices (keyboards, motors, ADCs) — too many signals, wrong voltages, no timing control. The **8255 is the translator chip** plugged between the bus and the peripherals: it holds incoming/outgoing data safely, and — the "programmable" part — YOU decide via software what each of its 24 lines does (input? output? handshake?). No hardware rewiring needed; one control word reconfigures the whole chip.

- 🔴 **40-pin chip, 24 programmable I/O lines** in three 8-bit ports: **Port A, Port B, Port C**.
  - Port A: PA0–PA7 (8 lines); Port B: PB0–PB7 (8 lines); Port C: PC0–PC7 (8 lines).
  - **Port C can be split** into two 4-bit halves: upper (PC4–PC7) and lower (PC0–PC3) — used for handshaking and bit-level control.
  - Plus **one control register** → the chip has **4 internal registers** total (3 ports + control). 🔴
- **Internal bus = 8 bit** (matches the 8085's 8-bit data bus) 🎯.
- **3 operating modes 🔴** (chosen by the control word):

| Mode | Name | Plain meaning |
|------|------|---------------|
| **Mode 0** | Basic input/output | Simple I/O — lines are just inputs or outputs, no handshaking. Default, most-used. |
| **Mode 1** | Strobed | I/O WITH handshake lines (Port C supplies "data ready"/"acknowledge" signals) — safe transfer with slow devices. |
| **Mode 2** | Bidirectional | ONE port (Port A) both sends AND receives with full handshake; uses Port B/C lines for the handshakes. **Port A only.** 🔴 |

- Mode placement: **Group A** = Port A + upper Port C (can do Mode 1 or Mode 2); **Group B** = Port B + lower Port C (can do Mode 0 or Mode 1). So Mode 2 alone on Port A is the maximum. ⚡
- **Control word:** written to the control register by the CPU (D7 = 1 means "mode-set" word); it configures modes and input/output directions per port.
- **BSR (Bit Set/Reset):** a special mode that sets or resets individual bits of **Port C** only — handy for control flags.
- Interfacing with 8085: each port + control register gets an **I/O address** (set by address decoding); the CPU uses IN/OUT instructions.
- Related chips (know the one-liners): **8259** = interrupt controller, **8251** = USART (serial communications), **8253/8254** = timer/counter, **8255** = PPI. 🔴

> 🎯 **NEC Q11:** "PPI 8255 has internal bus of size…" → **8 bit** (option b). The 8255 is an **8-bit** peripheral I/O chip (matches the 8085 data bus).
> ⚡ 8255 numbers to memorise as a block: **40 pins, 24 I/O lines, 3 ports + 1 control register, 3 modes, Mode 2 = Port A only, 8-bit internal bus.** Any 8255 question is built from this block.

## 11. 🎯 NEC-Favourite Facts (Ch 2) — memorise

1. **Two's complement of 00011011 = 11100101** (invert + 1).
2. **Unsigned 8-bit range = 0 to 255**; signed 2's-complement 8-bit = −128 to +127.
3. **Combinational circuit building block = logic gate**; **synchronous circuit = clock-driven**.
4. **µP bandwidth = bits processed per second.**
5. **8255 internal bus = 8 bit** (24 I/O lines, 3 ports + control register, 3 modes, 40 pins; Mode 2 = Port A only).
6. **ISR executes AFTER the current instruction.**
7. **INTR is masked via the interrupt flag** (Interrupt Enable flip-flop); **interrupt flag indicates a request occurred**. Priority: **TRAP > RST 7.5 > RST 6.5 > RST 5.5 > INTR**.
8. **Address bus is 16-bit and UNIDIRECTIONAL** ("bidirectional" is the FALSE statement); data bus is 8-bit and bidirectional; AD0–AD7 multiplexed (tamed by **ALE**).
9. **8085 flag register = 8 bits, 5 status flags: S(D7), Z(D6), AC(D4), P(D2), CY(D0).**
10. **K-map cell = a minterm**; **decoder method** gives most functions with fewest ICs.
11. **NAND & NOR are universal gates; AND needs 3 NOR gates** (or 3 NAND for OR).
12. **De Morgan: (A+B)' = A'·B', (A·B)' = A' + B'.**
13. **Decoder method** for multiple outputs; **negative-edge D FF transfers D→Q on NGT**.
14. **Instruction set = instructions the processor can execute.**
15. **8086 = 20-bit address bus = 1 MB memory**, 16-bit data bus, segmented memory (physical = segment x 16 + offset).
16. **Addressing modes:** immediate (MVI A, 30H — 2 bytes), register (MOV A, B — 1 byte), direct (LDA 2050H — 3 bytes), register indirect (LDAX B — 1 byte). **8085 machine cycles = 5** (opcode fetch, memory read, memory write, I/O read, I/O write).

---

### Quick self-test before you move on (cover the answers!)

1. 1101(2) to decimal and hex? → 8+4+0+1 = **13(10) = D(16)**
2. How many NOR gates make an OR gate? → **3** (and 3 NANDs make an AND)
3. (A·B)' = ? → **A' + B'**
4. Flip-flops needed for a mod-32 counter? → **5** (2^5 = 32)
5. 8085: how many address lines, how much memory can it reach? → **16 lines, 64 KB**
6. Which signal separates address from data on AD0–AD7? → **ALE**
7. 8255: I/O lines, ports, modes? → **24 lines, Ports A/B/C (+1 control register), modes 0/1/2**
8. Highest-priority 8085 interrupt? → **TRAP** (non-maskable)
9. 8086 address bus width and memory size? → **20 bits, 1 MB**
10. LDA 2050H uses which addressing mode? → **Direct**
