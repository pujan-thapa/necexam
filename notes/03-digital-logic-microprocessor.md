# 03 — Digital Logic & Microprocessor (8085)  (Syllabus Ch 2)

> Covers: number systems, Boolean algebra, logic gates, combinational & sequential circuits, memory, 8085 µP, 8255 PPI, interrupts.
> 🎯 = NEC-favourite fact (appeared in official model paper).

---

## 1. Number Systems & Conversions

| Base | Digits | Subscript/example |
|------|--------|-------------------|
| Binary (B) | 0,1 | 1011₂ |
| Octal (O) | 0–7 | 17₈ |
| Decimal (D) | 0–9 | 19 |
| Hexadecimal (H) | 0–9,A–F | 1F₁₆ |

**Conversions:**
- Binary → decimal: sum of (bit × 2^position). e.g., 1011₂ = 8+0+2+1 = **11**.
- Decimal → binary: repeated ÷2, read remainders bottom-up. 11 → 1011.
- Hex ↔ binary: each hex digit = 4 bits. 1F₁₆ = 0001 1111₂ = **31**.
- Octal ↔ binary: each octal digit = 3 bits.
- Weights: 8-bit → 128 64 32 16 8 4 2 1.

### Range of an n-bit number
| Representation | Range (n bits) | n=8 |
|----------------|----------------|-----|
| **Unsigned** | 0 to 2ⁿ−1 | **0 to 255** |
| Signed magnitude | −(2ⁿ⁻¹−1) to +(2ⁿ⁻¹−1) | −127 to +127 |
| **1's complement** | −(2ⁿ⁻¹−1) to +(2ⁿ⁻¹−1) | −127 to +127 |
| **2's complement** | **−2ⁿ⁻¹ to +(2ⁿ⁻¹−1)** | **−128 to +127** |

> 🎯 **NEC Q67:** "Range of an unsigned 8-bit binary number?" → **0 to 255** (option b). (2⁸ = 256 values.)

## 2. Signed Number Representation  🎯

- **Sign-magnitude:** MSB = sign (0 pos, 1 neg), rest = magnitude. Has **two zeros** (+0, −0).
- **1's complement:** negative = invert all bits of positive. Two zeros.
- **2's complement:** negative = **invert all bits, then add 1**. **Single zero**; most used (why computers use it).

> 🎯 **NEC Q7:** "Two's complement of 00011011 is…" → **11100101** (option b).
> **Worked:** 00011011 → invert → 11100100 → **add 1** → **11100101**.
> Check: 00011011₂ = 27; 11100101₂ as signed = −(invert+1) = −(00011010+1) = −27. ✓

- **Overflow** in 2's complement: when result exceeds +127 or < −128 (8-bit); detect via carry into/out of MSB differing.
- To negate in 2's complement: invert + add 1 (same operation).

## 3. Boolean Algebra & Logic Gates

**Postulates/theorems (memorise the big ones):**
- Identity: A+0 = A, A·1 = A;  Complement: A+Ā = 1, A·Ā = 0.
- **De Morgan's (most tested):**  **(A+B)' = A'·B'**  and  **(A·B)' = A' + B'**  ("break the bar, change the sign").
- Absorption: A + AB = A;  A(A+B) = A.
- Duality: interchange + ↔ · and 0 ↔ 1.

**Logic gates:**
| Gate | Symbol | Output = 1 when | Universal? |
|------|--------|-----------------|-----------|
| **AND** | · | all inputs 1 | no |
| **OR** | + | any input 1 | no |
| **NOT** | ′ / bar | input 0 | no |
| **NAND** | — | NOT(all 1) | **YES** |
| **NOR** | — | NOT(any 1) | **YES** |
| **XOR** | ⊕ | odd # of 1s (inputs differ) | no |
| **XNOR** | ⊙ | even # of 1s (inputs equal) | no |

- **Universal gates: NAND and NOR** — any logic can be built from only NAND, or only NOR.
- XOR: A⊕B = A′B + AB′.  XNOR: A⊙B = (A⊕B)′ = AB + A′B′.

> 🎯 **NEC Q8:** "Elementary building block of a combinational circuit is…" → **Logic gate** (option a). (Flip-flops are building blocks of *sequential* circuits.)

> 🎯 **NEC Q65:** "How many NOR gates are needed to implement an AND gate?" → **3** (option c).
> **Derivation:** A′ = NOR(A,A); B′ = NOR(B,B); A·B = NOR(A′,B′) = (A′+B′)′ = A·B. → **3 NOR gates.**
> (Similarly: OR needs 3 NAND; NOT needs 1 of either; AND needs 3 of NOR.)

## 4. Combinational Circuits

Output depends **only on current inputs** (no memory). **Clock-driven?** No — purely combinational.

> 🎯 **NEC Q9:** "Synchronous circuit that changes its state at a specific clock signal is…" → **clock-driven** (option b). (Combinational = not clocked; synchronous/sequential = clock-driven.)

| Circuit | Function | Key idea |
|---------|----------|----------|
| **Half adder** | adds 2 bits → Sum, Carry | S = A⊕B, C = AB |
| **Full adder** | adds 3 bits (A,B,Cin) → Sum, Cout | S = A⊕B⊕Cin, Cout = AB+Cin(A⊕B) |
| **Multiplexer (MUX)** | **2ⁿ→1**: selects 1 of 2ⁿ inputs | "data selector"; n select lines |
| **Demultiplexer (DEMUX)** | 1→2ⁿ: routes 1 input to one of 2ⁿ | "distribution" |
| **Encoder** | 2ⁿ→n lines | e.g., keyboard → code |
| **Decoder** | n→2ⁿ lines | activates one output (e.g., 3→8, 74138) |
| **Comparator** | compares two numbers | A=B, A>B, A<B |
| Code converter | BCD↔binary, etc. | |

> 🎯 **NEC Q68 (AExE-shared):** "Method of combinational-circuit implementation widely adopted with maximum output functions and minimum ICs?" → **Decoder method** (option b). A decoder + OR gates generates **many** functions of n variables with **few** ICs (all minterms available at once).

- **Karnaugh Map (K-map):** graphical minimisation of Boolean expressions.

> 🎯 **NEC Q67 (AExE-shared):** "What does each cell in a K-map represent?" → **a minterm** (a combination of variables) (option b).

- **K-map rules:** group 1s in powers of 2 (1,2,4,8,16); groups as large as possible; **don't-care** cells (X) can be 0 or 1 to help; wrap around edges; number of groups minimized → fewest terms.
- n variables → 2ⁿ cells.

## 5. Sequential Circuits & Flip-Flops

Output depends on current inputs **and past state** (has **memory**). Clocked.

### Latches vs Flip-flops
- **Latch:** level-triggered (async); **flip-flop:** edge-triggered (sync).

| Flip-flop | Characteristic | Truth/behaviour |
|-----------|----------------|-----------------|
| **SR** | Set–Reset | S=1→set(Q=1); R=1→reset(Q=0); S=R=1 → **invalid** |
| **D** | Delay | **Q follows D** on clock edge |
| **JK** | toggle-capable | J=K=1 → **toggle** (fixes SR invalid) |
| **T** | Toggle | T=1 → toggles Q |

> 🎯 **NEC Q66 (AExE-shared):** "BEST operation of a **negative-edge-triggered D flip-flop**?" → **"The logic level at D is transferred to Q on the Negative-Going Transition (NGT) of CLK"** (option a). D FF: Q ← D at the active edge; here the active edge is the falling (NGT) edge.

- **Edge-triggered:** positive-going (PGT, ↑) or negative-going (NGT, ↓) transition.
- **Setup/hold time:** data must be stable around the clock edge.
- **Register:** group of flip-flops to store n bits. **Counter:** counts clock pulses (async/ripple vs synchronous). **Shift register:** serial↔parallel (SISO, SIPO, PISO, PIPO).

## 6. Memory

| Type | Volatile? | Notes |
|------|-----------|-------|
| **RAM** (Read-Write) | yes | **SRAM** (6T flip-flop, fast, cache), **DRAM** (1T+cap, needs refresh, dense) |
| **ROM** | no | mask ROM (factory-programmed) |
| **PROM** | no | programmable once |
| **EPROM** | no | UV-erasable (needs UV light) |
| **EEPROM** | no | electrically erasable (floating gate, see note 02) |
| **Flash** | no | block-erasable EEPROM |

- **Cache:** small fast memory between CPU & RAM (L1/L2/L3).
- **Memory size** = 2ⁿ words × m bits; address lines n determine addressable locations.

## 7. Microprocessor 8085

The Intel 8085: **8-bit** µP, 40-pin, ~3 MHz (or 2 MHz) clock, 16-bit address bus (**64 KB**), 8-bit data bus.

### Architecture blocks
- **ALU** (arithmetic/logic), **Timing & control**, **Interrupt control**, **Serial I/O**, registers.
- **Registers:** Accumulator (A), temporary B/C/D/E, **H & L** (16-bit register pair HL), **Program Counter (PC)**, **Stack Pointer (SP)**.
- **Buses:** address bus (**16-bit, unidirectional**, AD₀–AD₁₅; AD₀–AD₇ multiplexed with data via ALE), data bus (8-bit, bidirectional), control bus.

> 🎯 **NEC Q69 (AExE-shared):** "Which is **NOT true** about the address bus?" → **"It is a bidirectional bus"** (option b). The **address bus is unidirectional** (CPU → memory/IO only). The data bus is bidirectional. (Address bus is 16-bit; AD₀–AD₇ are multiplexed/address-data lines.)

### Flag register (8 bits)  🎯 — VERIFIED: **5 status flags**
| Bit | Flag | Meaning |
|-----|------|---------|
| D7 | **S** (Sign) | set if result negative (MSB=1) |
| D6 | **Z** (Zero) | set if result = 0 |
| D5 | — | **unused** |
| D4 | **AC** (Aux Carry) | carry from D3→D4 (for BCD) |
| D3 | — | **unused** |
| D2 | **P** (Parity) | set if even # of 1s in result |
| D1 | — | **unused** |
| D0 | **CY** (Carry) | carry/borrow out of MSB |

> 🎯 The 8085 flag register is **8 bits with 5 usable status flags: S, Z, AC, P, CY** (bits D5, D3, D1 unused). Do **not** say "4 flags" — it's **5**.

### Instruction set
> 🎯 **NEC Q22:** "An instruction set refers to a set of…" → **"instructions that a processor can execute"** (option b).

- Instruction categories: **data transfer** (MOV, LDA, STA, LXI, MVI, PUSH, POP, XCHG), **arithmetic** (ADD, ADC, SUB, SBB, INR, DCR, INX, DCX), **logical** (ANA, XRA, ORA, CMP), **branch/control** (JMP, JZ, JNC, CALL, RET, COND), **machine control** (HLT, NOP), **I/O** (IN, OUT).
- **Opcode** = operation code; operands = data/addresses.
- **Assembly** (mnemonic) ↔ **machine code** (hex/binary); assembler translates.

> 🎯 **NEC Q10:** "Bandwidth of a microprocessor represents…" → **"number of bits processed/sec"** (option d). Bandwidth = data rate (bits per second), not clock speed or bus width alone.

### Timing
- **Clock period** T = 1/f. **Machine cycle** = group of T-states for one operation (e.g., opcode fetch, memory read/write). **T-state** = smallest unit (1 clock period).
- Execution time = (total T-states) × T.

## 8. Interrupts  🎯

- An **interrupt** = signal to pause the current program, service an event (ISR), then resume.
- 8085 interrupts: **INTR** (maskable, lowest priority), **INTA**, plus **RST 7.5, 6.5, 5.5** (maskable via interrupt enable flag) and **TRAP** (non-maskable, highest priority).
- On interrupt: CPU **finishes the current instruction**, saves PC, jumps to the ISR's vector address.

> 🎯 **NEC Q12:** "The Interrupt Service Routine (ISR) executes…" → **"after execution of the current instruction"** (option c). The µP completes the instruction in progress before servicing the interrupt.

> 🎯 **NEC Q65 (AExE-shared):** "The INTR interrupt may be masked using the…" → **Interrupt flag** (option d). INTR is enabled/masked by the internal **Interrupt Enable (IE) flip-flop / interrupt flag**; also via SIM instruction / EI–DI.

> 🎯 **NEC Q68 (shared):** "Purpose of the interrupt flag in microcontrollers?" → **"to indicate an interrupt request has occurred"** (option a). The flag records that a request arrived; software/hardware checks it.

- **Vector table:** location of each ISR. **Nested interrupts:** higher-priority can interrupt lower ISR.
- **Polling vs interrupt:** polling = CPU checks devices; interrupt = device signals CPU.

## 9. 8255 PPI (Programmable Peripheral Interface)

> 🎯 **NEC Q11:** "PPI 8255 has internal bus of size…" → **8 bit** (option b). The 8255 is an **8-bit** peripheral I/O chip (matches the 8085 data bus).

- **40-pin**, **24 I/O lines** in three 8-bit ports: **Port A, Port B, Port C** (PC split into PC₀–PC₃ upper, PC₄–PC₇ lower).
- **3 modes:** Mode 0 (basic input/output), Mode 1 (strobed), Mode 2 (bidirectional, Port A only).
- Controlled by a **control word** (written to the control register): configures modes/directions.
- Interfacing: Port A/B/C mapped to I/O addresses; control register for mode setup.
- Related chips: 8259 (interrupt controller), 8251 (USART), 8253/8254 (timer), 8255 (PPI).

## 10. 🎯 NEC-Favourite Facts (Ch 2) — memorise

1. **Two's complement of 00011011 = 11100101** (invert + 1).
2. **Unsigned 8-bit range = 0 to 255**; signed 2's-complement 8-bit = −128 to +127.
3. **Combinational circuit building block = logic gate**; **synchronous circuit = clock-driven**.
4. **µP bandwidth = bits processed per second.**
5. **8255 internal bus = 8 bit** (24 I/O lines, 3 ports, 3 modes).
6. **ISR executes AFTER the current instruction.**
7. **INTR is masked via the interrupt flag** (Interrupt Enable flip-flop); **interrupt flag indicates a request occurred.**
8. **Address bus is 16-bit and UNIDIRECTIONAL** ("bidirectional" is the FALSE statement); data bus is bidirectional; AD₀–AD₇ multiplexed.
9. **8085 flag register = 8 bits, 5 status flags: S(D7), Z(D6), AC(D4), P(D2), CY(D0).**
10. **K-map cell = a minterm**; **decoder method** gives most functions with fewest ICs.
11. **NAND & NOR are universal gates; AND needs 3 NOR gates** (or 3 NAND for OR).
12. **De Morgan: (A+B)′ = A′B′, (AB)′ = A′+B′.**
13. **Decoder method** for multiple outputs; **negative-edge D FF transfers D→Q on NGT.**
14. **Instruction set = instructions the processor can execute.**
