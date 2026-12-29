> Source: https://nec-license.gitbook.io/books/2.-digital-logic-and-microprocessor/mcqs/mcqs-on-digital-logic/set-2.md
> What: Computer book ch.2 — Digital logic MCQ set 2
> Date: unknown

> For the complete documentation index, see [llms.txt](https://nec-license.gitbook.io/books/llms.txt). Markdown versions of documentation pages are available by appending `.md` to page URLs; this page is available as [Markdown](https://nec-license.gitbook.io/books/2.-digital-logic-and-microprocessor/mcqs/mcqs-on-digital-logic/set-2.md). Agents can also search and read this documentation through its [MCP server](https://nec-license.gitbook.io/books/~gitbook/mcp).

# set-2

#### 51. The binary code of (73)10 is

1. 1010001
2. 1100101
3. 1000100
4. 1001001

<details>

<summary>Show me the answer</summary>

**Answer:** 4. 1001001

**What this question is asking:** The binary equivalent of decimal 73.

**The one fact/formula you need:** Binary = sums of powers of 2; find which powers add to 73.

**Steps:**
1. Largest power under 73: 64 (2⁶). Remainder: 73 − 64 = 9.
2. 9 = 8 + 1 (2³ + 2⁰).
3. So 73 = 64 + 8 + 1 → bits at positions 6, 3, 0: 1001001 → option 4.

**Trap:** Check by adding back: 64 + 8 + 1 = 73 ✓ — option 1 (1010001) is 64+16+1 = 81.

</details>

#### 52. An AND gate will function as OR if

1. All the inputs to the gates are "1"
2. All the inputs are "0"
3. Either of the inputs is "1"
4. All the inputs and outputs are complemented

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All the inputs and outputs are complemented

**What this question is asking:** How an AND gate can be made to behave like an OR gate.

**The one fact/formula you need:** De Morgan: complementing ALL inputs AND the output of an AND turns it into an OR (bubbled AND = bubbled OR).

**Steps:**
1. Complemented inputs: A̅ · B̅.
2. Complemented output: (A̅ · B̅)̅.
3. By De Morgan that equals A + B — an OR → option 4.

**Trap:** Complementing only the input or only the output does NOT give OR — both must be bubbled.

</details>

#### 53. An OR gate has 6 inputs. How many input words are in its truth table?

1. 64
2. 16
3. 32
4. 128

<details>

<summary>Show me the answer</summary>

**Answer:** 1. 64

**What this question is asking:** The truth-table row count for a 6-input gate.

**The one fact/formula you need:** n inputs → 2ⁿ input combinations, regardless of gate type.

**Steps:**
1. n = 6.
2. 2⁶ = 2 × 2 × 2 × 2 × 2 × 2 = 64.
3. Option 1.

**Trap:** The gate type (OR here) is irrelevant to row count — only the number of inputs matters.

</details>

#### 54. An OR gate has 6 inputs. What is the only input word that produces a 0 input?

1. 000000
2. 111000
3. 000111
4. 111111

<details>

<summary>Show me the answer</summary>

**Answer:** 1. 000000

**What this question is asking:** The single 6-bit input that makes an OR gate output 0.

**The one fact/formula you need:** OR outputs 0 ONLY when every input is 0.

**Steps:**
1. OR's low-output rule: all inputs low.
2. With 6 inputs that word is 000000.
3. Option 1.

**Trap:** Any word containing even one 1 forces a high output — only the all-zeros word gives 0.

</details>

#### 55. An AND gate has 7 inputs. How many input word are in its truth?

1. 64
2. 16
3. 32
4. 128

<details>

<summary>Show me the answer</summary>

**Answer:** 4. 128

**What this question is asking:** The truth-table row count for a 7-input gate.

**The one fact/formula you need:** n inputs → 2ⁿ rows.

**Steps:**
1. n = 7.
2. 2⁷ = 128.
3. Option 4.

**Trap:** Doubling from the 6-input case (64 × 2 = 128) is a fast check.

</details>

#### 56. An AND gate has 7 inputs, what is the only input word that produces a 1 output?

1. 0000000
2. 1110000
3. 0001111
4. 1111111

<details>

<summary>Show me the answer</summary>

**Answer:** 4. 1111111

**What this question is asking:** The single 7-bit input that makes an AND gate output 1.

**The one fact/formula you need:** AND outputs 1 ONLY when every input is 1.

**Steps:**
1. AND's high-output rule: all inputs high.
2. With 7 inputs: 1111111.
3. Option 4.

**Trap:** Mirror of the OR question — here the special word is ALL ones instead of all zeros.

</details>

#### 57. A NOR gate has or more input signals. All inputs must be … to get a high output

1. Low
2. Some low some high
3. High
4. 1's

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Low

**What this question is asking:** What all NOR inputs must be to get a high output.

**The one fact/formula you need:** NOR = NOT(OR): its output is high ONLY when every input is low.

**Steps:**
1. OR would be high if any input were high.
2. NOR inverts that: high output ⟺ all inputs 0.
3. All inputs must be Low → option 1.

**Trap:** One single high input anywhere kills the output — NOR recognizes only the all-zeros word.

</details>

#### 58. A NOR gate recognizes only the input word whose bits are…

1. 0's and 1's
2. 0's
3. 1's
4. 0's or 1's

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 0's

**What this question is asking:** Which input word a NOR gate recognizes.

**The one fact/formula you need:** "Recognizes" = outputs high; NOR is high only for all-0s.

**Steps:**
1. NOR's high condition: every input 0.
2. So the recognized word is all 0's.
3. Option 2.

**Trap:** Same idea as the previous question — NOR is the all-zeros detector (AND is the all-ones detector).

</details>

#### 59. The NOR gate is logically equivalent to an OR gate followed by an …

1. AND
2. XOR
3. XAND
4. Inverter

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Inverter

**What this question is asking:** What stage completes the OR gate to make a NOR.

**The one fact/formula you need:** NOR = OR + inversion (the "OR-Not" name says it).

**Steps:**
1. OR gate produces any-input-high output.
2. Adding an inverter (NOT) flips it.
3. Result = NOR → option 4.

**Trap:** AND/XOR after an OR would produce different gates entirely — NOR is just inverted OR.

</details>

#### 60. De Morgan's first theorem says that a NOR gate is equivalent to a bubbled … gate

1. AND
2. XOR
3. XAND
4. NOR

<details>

<summary>Show me the answer</summary>

**Answer:** 1. AND

**What this question is asking:** Which gate becomes a NOR when bubbled, per De Morgan.

**The one fact/formula you need:** De Morgan first: NOR = bubbled AND (bubbles on all inputs and output of an AND).

**Steps:**
1. De Morgan's first law: (A + B)̅ = A̅ · B̅.
2. The left side (A + B)̅ is exactly a NOR gate.
3. The right side is an AND with bubbles on its inputs — so a bubbled AND = NOR → option 1.

**Trap:** Pair them correctly: NOR ↔ bubbled AND, and NAND ↔ bubbled OR.

</details>

#### 61. A NAND gate is equivalent to an AND gate followed by an inverter. All inputs must be…to get a low output

1. Low
2. Some low and some high
3. High
4. 0's

<details>

<summary>Show me the answer</summary>

**Answer:** 3. High

**What this question is asking:** What all NAND inputs must be for the output to go low.

**The one fact/formula you need:** NAND = NOT(AND): output low ONLY when every input is high.

**Steps:**
1. AND is high only when all inputs are high.
2. The inverter flips that to low.
3. All inputs High → option 3.

**Trap:** Mirror of the NOR rule — NAND is the all-ones detector inverted; one low input forces high output.

</details>

#### 62. De Morgan's second theorem says that NAND gate is equivalent to a bubbled ……gate

1. AND
2. XOR
3. XAND
4. OR

<details>

<summary>Show me the answer</summary>

**Answer:** 4. OR

**What this question is asking:** Which gate becomes a NAND when bubbled, per De Morgan.

**The one fact/formula you need:** De Morgan second: NAND = bubbled OR.

**Steps:**
1. OR with complemented inputs: A̅ + B̅.
2. By De Morgan that equals (A · B)̅ = NAND.
3. So a bubbled OR = NAND → option 4.

**Trap:** The mirror pair again: NAND ↔ bubbled OR, NOR ↔ bubbled AND.

</details>

#### 63. An XOR gate recognizes only words with an ……number of 1's

1. Even
2. Different
3. Odd
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Odd

**What this question is asking:** How many 1s a word must have for an XOR gate to recognize it.

**The one fact/formula you need:** XOR of all bits = 1 exactly when the number of 1s is ODD.

**Steps:**
1. XOR counts 1s modulo 2.
2. Odd number of 1s → output 1 (recognized).
3. Option 3.

**Trap:** This is the parity rule again — XOR trees are the standard odd-parity detectors.

</details>

#### 64. The 2-input XOR gate has a high output only when the input bits are…

1. Even
2. Low
3. Different
4. High

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Different

**What this question is asking:** The 2-input condition for a high XOR output.

**The one fact/formula you need:** XOR: output 1 when inputs are DIFFERENT (0,1 or 1,0).

**Steps:**
1. Check the pairs: 0,0 → 0; 1,1 → 0; 0,1 → 1; 1,0 → 1.
2. The two high rows have mismatched bits.
3. Different → option 3.

**Trap:** XOR is called EXCLUSIVE-or precisely because it excludes the 1,1 case that plain OR would accept.

</details>

#### 65. The XOR gates are ideal for testing parity because even-parity words produce a …. Output and odd-parity words produce a ……output

1. Low, high
2. Odd, even
3. High, low
4. Even, odd

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Low, high

**What this question is asking:** The XOR outputs for even-parity and odd-parity words.

**The one fact/formula you need:** XOR of all bits = 1 for an ODD count of 1s, 0 for EVEN.

**Steps:**
1. Even-parity word (even number of 1s) → XOR result 0 → LOW.
2. Odd-parity word → XOR result 1 → HIGH.
3. "Low, high" → option 1.

**Trap:** Keep the order straight — the sentence asks about EVEN first, then ODD.

</details>

#### 66. An odd-parity generator produces an odd-parity bit to go along with the data. The parity of the transmitted data is ….. An XOR gate can test each received word for parity rejecting words with …. Parity

1. Odd, even
2. Low, high
3. High, low
4. Even, odd

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Odd, even

**What this question is asking:** What parity is transmitted and which parity gets rejected.

**The one fact/formula you need:** An odd-parity system TRANSMITS odd parity and REJECTS anything that arrives with even parity (an error).

**Steps:**
1. The generator adds a bit making the total number of 1s ODD.
2. At the receiver, a word with EVEN parity means a bit got flipped.
3. So: transmitted Odd, rejected even → option 1.

**Trap:** The receiver keeps odd words and discards even ones — don't reverse the two blanks.

</details>

#### 67. The EXCLUSIVE-NOR gate is equivalent to an ……gate followed by an inverter

1. OR
2. NAND
3. AND
4. XOR

<details>

<summary>Show me the answer</summary>

**Answer:** 4. XOR

**What this question is asking:** Which gate, inverted, becomes XNOR.

**The one fact/formula you need:** XNOR = NOT(XOR): XNOR is high when inputs are the SAME.

**Steps:**
1. XOR is high when inputs differ.
2. Inverting gives high-when-same = XNOR.
3. XOR followed by an inverter → option 4.

**Trap:** NOR also ends in an inverter — but NOR comes from OR, not XOR; read the base gate in the question.

</details>

#### 68. Small-scale integration, abbreviated ….. refers to fewer than 12 gates on the same chip. Medium-scale integration (MSD) means 12 to 100 gates per chip. And large-scale integration (LST) refers to more than ……gates per chip

1. SSI, 75
2. SSI, 1000
3. SSI, 100
4. SSI, 10000

<details>

<summary>Show me the answer</summary>

**Answer:** 3. SSI, 100

**What this question is asking:** The abbreviation for small-scale integration and the gate count where LSI begins.

**The one fact/formula you need:** SSI < 12 gates; MSI = 12–100; LSI > 100 gates per chip.

**Steps:**
1. Small-scale = SSI (first blank).
2. The book's scale ladder ends: LSI starts above 100 gates.
3. "SSI, 100" → option 3.

**Trap:** The question's own numbers (12, 100) give both blanks away — MSI's upper limit is LSI's threshold.

</details>

#### 69. The two basic technologies for digital ICs are bipolar and MOS. Bipolar technology is preferred for ...... and ...... whereas MOS technology is better suited to LSI

1. SSI, MSI
2. SSI, LSI
3. MSI, LSI
4. ECL, DTL

<details>

<summary>Show me the answer</summary>

**Answer:** 1. SSI, MSI

**What this question is asking:** Which integration scales favor bipolar technology.

**The one fact/formula you need:** Bipolar ICs are fast but power-hungry per gate — practical for SSI and MSI; MOS packs denser, so it wins for LSI.

**Steps:**
1. The sentence already assigns LSI to MOS.
2. Bipolar's niche: the smaller scales, SSI and MSI.
3. "SSI, MSI" → option 1.

**Trap:** Option 2 pairs bipolar with LSI — contradicting the sentence itself, which gives LSI to MOS.

</details>

#### 70. What is 1's complement of 0000 1111 0010 1101 number?

1. 1111 0000 0010 1101
2. 1111 0000 1101 0010
3. 1111 0000 0010 1101
4. 1111 1100 1010 1100

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 1111 0000 1101 0010

**What this question is asking:** The 1's complement of 0000 1111 0010 1101.

**The one fact/formula you need:** 1's complement = flip EVERY bit (0↔1). No addition needed.

**Steps:**
1. 0000 → 1111; 1111 → 0000.
2. 0010 → 1101; 1101 → 0010.
3. Result: 1111 0000 1101 0010 → option 2.

**Trap:** Options 1 and 3 are identical and only flipped the FIRST nibble — flip ALL four nibbles.

</details>

#### 71. .....has become the most widely used bipolar family

1. DTL
2. ECL
3. TTL
4. MOS

<details>

<summary>Show me the answer</summary>

**Answer:** 3. TTL

**What this question is asking:** The most widely used bipolar logic family.

**The one fact/formula you need:** TTL (Transistor-Transistor Logic) is the standard, most-used bipolar family.

**Steps:**
1. Bipolar families: DTL (old), TTL (standard), ECL (fast, power-hungry).
2. TTL's balance of speed, power and cost made it the workhorse.
3. TTL → option 3.

**Trap:** ECL is faster but burns more power; "most widely used" is TTL's title, not ECL's.

</details>

#### 72. .....is the fastest logic family' it's used in high-speed applications

1. DTL
2. ECL
3. TTL
4. MOS

<details>

<summary>Show me the answer</summary>

**Answer:** 2. ECL

**What this question is asking:** The fastest logic family.

**The one fact/formula you need:** ECL (Emitter-Coupled Logic) is the speed champion — its transistors never fully switch on/off.

**Steps:**
1. Speed comes from avoiding saturation delays.
2. ECL's design avoids saturation entirely → fastest family.
3. ECL → option 2.

**Trap:** ECL's speed costs power — it is NOT the "most widely used" family (that is TTL).

</details>

#### 73. .....dominates the LSI field and ....used extensively where lowest power consumption is necessary

1. NMOS, PMOS
2. NMOS, CMOS
3. PMOS, CMOS
4. MOSFET, PMOS

<details>

<summary>Show me the answer</summary>

**Answer:** 2. NMOS, CMOS

**What this question is asking:** Which MOS family dominates LSI and which minimizes power.

**The one fact/formula you need:** NMOS dominates dense LSI; CMOS draws almost no static power (transistors are never conducting in steady state).

**Steps:**
1. First blank: the LSI workhorse is NMOS.
2. Second blank: lowest power = CMOS.
3. "NMOS, CMOS" → option 2.

**Trap:** PMOS is older/slower; the modern low-power champion is CMOS — remember the C (complementary) pair.

</details>

#### 74. The 7400 series, also called standard TTL, contains a variety of SSI and ... chips that allow us to build all kinds of digital circuits and systems

1. LSI
2. MOS
3. MSI
4. MOSFET

<details>

<summary>Show me the answer</summary>

**Answer:** 3. MSI

**What this question is asking:** What integration level accompanies SSI in the 7400 TTL series.

**The one fact/formula you need:** The 7400 TTL series covers SSI chips (gates, flip-flops) and MSI chips (counters, decoders, multiplexers).

**Steps:**
1. 7400-series parts: 7400 (NAND), 7404 (inverters) = SSI.
2. 74153, 74161-style counters/decoders = MSI.
3. SSI + MSI → option 3.

**Trap:** LSI chips are not in the 7400 TTL family — the pair is SSI and MSI.

</details>

#### 75. Standard TTL has a multiple emitter input transistor and a ..... output

1. Totem-pole
2. Register
3. Bipolar
4. Transistor

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Totem-pole

**What this question is asking:** The output stage structure of standard TTL.

**The one fact/formula you need:** Standard TTL uses a TOTEM-POLE output (two transistors stacked: one pulls up, one pulls down).

**Steps:**
1. Input stage: multi-emitter transistor.
2. Output stage: stacked pair = totem pole.
3. Totem-pole → option 1.

**Trap:** "Register" and "Bipolar" are category words, not output-stage names.

</details>

#### 76. The 7400-series devices are guaranteed to work reliably over a temperature range of 0 to .... and over a voltage range of 4.75 to 5.25 V

1. 80°C
2. 100°C
3. 70°C
4. 90°C

<details>

<summary>Show me the answer</summary>

**Answer:** 3. 70°C

**What this question is asking:** The upper temperature limit guaranteed for 7400-series TTL.

**The one fact/formula you need:** Standard 7400 TTL spec: 0 to 70°C (commercial range), supply 4.75–5.25 V.

**Steps:**
1. The guaranteed commercial temperature range starts at 0°C.
2. Its upper limit for the 7400 series: 70°C.
3. Option 3.

**Trap:** 85/125°C ranges belong to military-grade parts — the standard 7400 series stops at 70°C.

</details>

#### 77. A ... TTL device can sink up to 16 mA and can source up to 400MA

1. Low-power
2. Standard
3. High-power
4. Schottky

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Standard

**What this question is asking:** Which TTL family sinks 16 mA and sources 400 mA.

**The one fact/formula you need:** STANDARD TTL: sink 16 mA, source 400 µA-class currents — the reference drive capability.

**Steps:**
1. The numbers in the question (16 mA sink) are the standard-TTL spec.
2. Low-power and high-power TTL are scaled versions with different limits.
3. Standard → option 2.

**Trap:** Schottky TTL is a SPEED variant, not defined by these current numbers.

</details>

#### 78. The maximum number of TTL loads that a TTL device can drive reliably over the specified temperature range is

1. Fanout
2. Chip
3. Bipolar
4. Universal logic circuit

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Fanout

**What this question is asking:** The name for the maximum number of standard loads a TTL output can drive.

**The one fact/formula you need:** FANOUT = how many input loads one gate's output can drive while staying within voltage specs (≈10 for standard TTL).

**Steps:**
1. Every TTL input draws current; driving many loads eventually violates voltage levels.
2. The maximum count under spec is the fanout.
3. Option 1.

**Trap:** The question asks for a TERM ("is called"), not a number — chip/bipolar are category words.

</details>

#### 79. Digital design often starts by constructing a ..... table?

1. Standard
2. Truth
3. Two-Stage
4. Two-dimensional

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Truth

**What this question is asking:** The table digital design starts from.

**The one fact/formula you need:** Design flow: truth table → Boolean expression → simplification → circuit.

**Steps:**
1. The truth table lists every input word and the wanted output.
2. It is the specification everything else is built from.
3. Truth table → option 2.

**Trap:** The other options (standard, two-stage) are not design tables at all.

</details>

#### 80. A preliminary guide for comparing the simplicity of logic circuits to count the number of input......leads

1. Wires
2. Transistors
3. Gates
4. Registers

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Transistors

**What this question is asking:** What to count as a rough measure of circuit simplicity.

**The one fact/formula you need:** The book's preliminary metric: fewer TRANSISTORS = simpler, cheaper circuit.

**Steps:**
1. Gate count is a modern proxy, but the source book's guide is transistor count.
2. Fewer transistors → lower cost and higher reliability.
3. Transistors → option 2.

**Trap:** "Gates" feels right but the item's keyed metric is transistors — the physical components.

</details>

#### 81. A bus is a group of .....carrying digitals signals

1. Wires
2. Transistors
3. Gates
4. Registers

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Wires

**What this question is asking:** What a bus is made of.

**The one fact/formula you need:** A bus = a group of WIRES (lines) carrying digital signals together.

**Steps:**
1. A bus carries multiple bits in parallel.
2. Physically that is a bundle of wires/traces.
3. Wires → option 1.

**Trap:** A bus is a connection, not a storage device — registers STORE, buses TRANSPORT.

</details>

#### 82. One way to simplicity the sum-of-products equation is to use Boolean algebra. Another way is the .....map

1. De Morgan
2. Schottky
3. Standard
4. Karnaugh

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Karnaugh

**What this question is asking:** The graphical method for simplifying Boolean expressions.

**The one fact/formula you need:** The Karnaugh map (K-map) simplifies sum-of-products expressions by eye — grouping adjacent 1s.

**Steps:**
1. Boolean algebra = the symbolic method.
2. The visual alternative is the Karnaugh map.
3. Karnaugh → option 4.

**Trap:** De Morgan is a THEOREM (used inside algebra), not a map; Schottky/standard are TTL families.

</details>

#### 83. What are the fundamental products for inputs words ABCD = 0010, ABCD = 1101 and ABCD = 1110?

1. ABCD, ABCD, ABCD
2. ABCD, ABCD, ABCD
3. ABCD, ABCD, ABCD
4. ABCD, ABCD, ABCD

<details>

<summary>Show me the answer</summary>

**Answer:** 3. ABCD, ABCD, ABCD

**What this question is asking:** The fundamental product (minterm) for each of three 4-bit input words.

**The one fact/formula you need:** Fundamental product for a word: AND all four variables, each COMPLEMENTED where the bit is 0 and plain where the bit is 1.

**Steps:**
1. 0010 → A̅ B̅ C D̅ (bits 0,1,3 complemented).
2. 1101 → A=1, B=1, C=0, D=1 → A B C̅ D (only C complemented).
3. 1110 → A=1, B=1, C=1, D=0 → A B C D̅. In the printed options the overbars were lost so all four options look identical — the concept to keep is the complement-where-zero rule.

**Trap:** The printed options are corrupted (bars missing) — learn the rule: 0 → complement, 1 → plain variable.

</details>

#### 84. The ALU carries out arithmetic and numbers rather than decimal numbers

1. Decimal
2. Binary
3. Hexadecimal
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Binary

**What this question is asking:** What number format the ALU computes with.

**The one fact/formula you need:** Computers store everything as 0/1 — the ALU does arithmetic on BINARY numbers.

**Steps:**
1. ALU = hardware adder/logic block built from gates.
2. Gates process high/low signals = binary.
3. Binary → option 2.

**Trap:** Hexadecimal and decimal are human conveniences — inside the ALU everything is binary.

</details>

#### 85. A half-adder adds....bits

1. 16
2. 19
3. 8
4. 2

<details>

<summary>Show me the answer</summary>

**Answer:** 4. 2

**What this question is asking:** How many bits a half-adder adds.

**The one fact/formula you need:** A half-adder adds TWO 1-bit numbers: it produces SUM and CARRY.

**Steps:**
1. Half-adder inputs: A and B (two bits).
2. Outputs: Sum = A⊕B, Carry = A·B.
3. Two bits → option 4.

**Trap:** "Half" because it ignores any carry-IN from a lower column — a full-adder handles 3 inputs.

</details>

#### 86. A full-adder adds ....bits and producing a SUM and a....

1. 8, SUBTRACTION
2. 16,DIVIDE
3. 3, CARRY
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. 3, CARRY

**What this question is asking:** How many bits a full-adder adds and its second output.

**The one fact/formula you need:** Full-adder: 3 inputs (A, B, carry-in) → SUM and CARRY-out.

**Steps:**
1. The third input is the carry from the previous column.
2. Outputs are always called Sum and Carry.
3. "3, CARRY" → option 3.

**Trap:** Subtraction and division are different circuits — adders only produce SUM and CARRY.

</details>

#### 87. A binary adder is a logic circuit that can add.....binary numbers at a time

1. Hundreds
2. One
3. Thousands
4. Two

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Two

**What this question is asking:** How many binary numbers a binary adder adds at once.

**The one fact/formula you need:** An adder takes TWO operands and produces their sum.

**Steps:**
1. Addition is a two-operand operation.
2. A binary adder adds two binary numbers per stage.
3. Two → option 4.

**Trap:** Chaining adders adds MORE columns of the SAME two numbers — still two operands at a time.

</details>

#### 88. The leading bit stands for the ...and the remaining bits for the ..., is known as signed binary numbers

1. Sign, remainder
2. Value, sign
3. Sign, magnitude
4. Variable, value

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Sign, magnitude

**What this question is asking:** The meaning of the two parts of a signed binary number.

**The one fact/formula you need:** Sign-magnitude format: leading bit = SIGN (0 positive, 1 negative); remaining bits = MAGNITUDE.

**Steps:**
1. The first bit only says which sign.
2. The rest of the bits give the size (magnitude).
3. "Sign, magnitude" → option 3.

**Trap:** "Remainder" and "value" are decoy words — the standard pair is sign + magnitude.

</details>

#### 89. Signed binary numbers requires too much hardware. This has led to the use of ... complements to represent negative numbers

1. 1's
2. 3's
3. 2's
4. No

<details>

<summary>Show me the answer</summary>

**Answer:** 3. 2's

**What this question is asking:** Which complement form computers use for negative numbers.

**The one fact/formula you need:** 2's COMPLEMENT is the standard: negative numbers fit into ordinary adders with no extra sign hardware.

**Steps:**
1. Sign-magnitude needs separate sign handling — more hardware.
2. 2's complement lets one adder handle + and − uniformly.
3. 2's → option 3.

**Trap:** 1's complement exists but has two zeros and needs end-around carry — 2's complement won.

</details>

#### 90. A 2's-complement adder-subtracter can add or subtract binary numbers. Sign-magnitude numbers represent.....decimal numbers and 2's complements stands for .... Decimal numbers

1. Hexa, sign
2. Positive, negative
3. Sign, hexa
4. Negative, positive

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Positive, negative

**What this question is asking:** What the sign-magnitude and 2's-complement forms represent in this item's framing.

**The one fact/formula you need:** The book's framing: sign-magnitude expresses the POSITIVE value with a separate sign bit; 2's complement encodes the NEGATIVE values.

**Steps:**
1. Sign-magnitude: magnitude bits give the positive number, sign bit gives the sign.
2. 2's complement: the pattern itself stands for the negative number.
3. "Positive, negative" → option 2.

**Trap:** Hexa (options 1, 3) is a display code, not a signed-number format.

</details>

#### 91. How many full and half-adders are required to add 16-bit numbers?

1. 8 half-adders, 8 full-adders
2. 16 half-adders, no full-adders
3. Half-adders, 15 full-adders
4. Half-adders, 12 full-address

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Half-adders, 15 full-adders

**What this question is asking:** The adder mix needed for a 16-bit ripple-carry adder.

**The one fact/formula you need:** Ripple-carry adder: ONE half-adder for the least-significant column (no carry-in exists) + (n−1) FULL-adders.

**Steps:**
1. 16 columns: the first column has nothing to carry in → half-adder.
2. The remaining 15 columns each receive a carry-in → full-adders.
3. 1 half-adder + 15 full-adders → option 3.

**Trap:** The printed option text is garbled ("Half-adders, 15 full-adders" with the 1 dropped) — the numbers to remember are 1 and 15 for n = 16.

</details>

#### 92. Express-7 as 16-bits signed binary numbers

1. 0000 0000 0000 0111
2. 0111 0000 0000 0000
3. 1000 0000 0000 0111
4. 0111 0000 0000 0000

<details>

<summary>Show me the answer</summary>

**Answer:** 3. 1000 0000 0000 0111

**What this question is asking:** −7 written as a 16-bit signed (sign-magnitude) binary number.

**The one fact/formula you need:** Sign-magnitude: leading bit 1 for negative; remaining 15 bits = binary of 7.

**Steps:**
1. Sign bit: 1 (negative).
2. Magnitude 7 = 000 0000 0000 0111 in 15 bits.
3. Combined: 1000 0000 0000 0111 → option 3.

**Trap:** In 2's complement −7 would be 1111 1111 1111 1001 — this item's series (Q88–Q93) uses sign-magnitude, so the sign bit is simply 1.

</details>

#### 93. Convert the 1000 0000 0000 1111 signed binary number to decimal number

1. +15
2. -30
3. -15
4. +30

<details>

<summary>Show me the answer</summary>

**Answer:** 3. -15

**What this question is asking:** The decimal value of the signed binary number 1000 0000 0000 1111.

**The one fact/formula you need:** Sign-magnitude: leading bit = sign (1 → negative); rest = magnitude.

**Steps:**
1. Leading bit 1 → negative.
2. Magnitude bits 000 0000 0000 1111 = 15.
3. Value = −15 → option 3.

**Trap:** Read as 2's complement this pattern would be −1 — the item's series is sign-magnitude, giving −15.

</details>

#### 94. What is the 2's complement of 0011 0101 1001 1100 number?

1. -1100 1001 1100 1011
2. 1100 1010 0110 0100
3. 1100 1010 0110 0011
4. 1100 1010 1111 1111

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 1100 1010 0110 0100

**What this question is asking:** The 2's complement of 0011 0101 1001 1100.

**The one fact/formula you need:** 2's complement = flip all bits (1's complement) THEN add 1.

**Steps:**
1. Flip: 0011 0101 1001 1100 → 1100 1010 0110 0011.
2. Add 1: ...0011 + 1 = ...0100.
3. Result: 1100 1010 0110 0100 → option 2.

**Trap:** Forgetting the +1 leaves the 1's complement (option 3) — the most common mistake on this item.

</details>

#### 95. What is the 2's-complement presentation of -24 in a 16-bit microcomputer?

1. 0000 0000 0001 1000
2. 1111 1111 1110 1000
3. 1111 1111 1110 0111
4. 0001 0001 1111 0011

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 1111 1111 1110 1000

**What this question is asking:** −24 in 16-bit 2's complement.

**The one fact/formula you need:** For −N: write +N in binary, flip all bits, add 1.

**Steps:**
1. +24 = 0000 0000 0001 1000.
2. Flip: 1111 1111 1110 0111; add 1: 1111 1111 1110 1000.
3. Option 2. Check: 1111 1111 1110 1000 flipped + 1 = 24 ✓.

**Trap:** Option 3 is the 1's complement (flip, no add-1) — the same trap as the previous question.

</details>

#### 96. A flip-flop is a ...element that stores a binary digit as a low or high voltage

1. Chip
2. I/O
3. Bus
4. Memory

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Memory

**What this question is asking:** What kind of element a flip-flop is.

**The one fact/formula you need:** A flip-flop is a 1-BIT MEMORY element: two stable voltage states = 0 or 1.

**Steps:**
1. Its job is storing one bit (low or high).
2. Storing = memory; that is its category.
3. Memory element → option 4.

**Trap:** Flip-flops are the building blocks of registers — memory elements, not wires or buses.

</details>

#### 97. With an RS latch a high S and low R sets the output to ...,; a low S and a high R....the output to low

1. No change, set
2. High, reset
3. Race, high
4. Set. Reset

<details>

<summary>Show me the answer</summary>

**Answer:** 2. High, reset

**What this question is asking:** What an RS latch does for S=1,R=0 and for S=0,R=1.

**The one fact/formula you need:** RS latch rules: S high → SET (output HIGH); R high → RESET (output LOW).

**Steps:**
1. High S, low R → the latch is SET → output High.
2. Low S, high R → the latch is RESET → output driven to low.
3. "High, reset" → option 2.

**Trap:** S and R are easy to swap — remember S = Set = high output.

</details>

#### 98. With a NAND latch a low R and a low S produce a:.....condition

1. Race
2. Reset
3. Set
4. No change

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Race

**What this question is asking:** What happens in a NAND latch when both inputs are low.

**The one fact/formula you need:** NAND latches are active-LOW: both inputs low tries to SET and RESET at once — an invalid RACE condition.

**Steps:**
1. In a NAND latch, a LOW input is the "active" command.
2. Low R AND low S = both commands active simultaneously.
3. The output becomes unpredictable → race condition → option 1.

**Trap:** In an NOR latch the forbidden pair is both HIGH — polarity decides which latch races.

</details>

#### 99. Computers use thousands of flip-flops. To coordinate the overall action, a common signal called the ...is sent to each flip-flop

1. Latch
2. Master
3. Clock
4. Slave

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Clock

**What this question is asking:** The signal that synchronizes thousands of flip-flops.

**The one fact/formula you need:** The CLOCK: a common timing pulse sent to every flip-flop so they change state in step.

**Steps:**
1. Without coordination, flip-flops would update chaotically.
2. A shared periodic pulse (the clock) synchronizes all of them.
3. Clock → option 3.

**Trap:** Master/slave/latch describe flip-flop INTERNALS — the coordinating signal is the clock.

</details>

#### 100. With positive clocking the clock signal must be.....for the flip-flop to respond

1. High
2. Set
3. Low
4. Race

<details>

<summary>Show me the answer</summary>

**Answer:** 1. High

**What this question is asking:** The clock level a positive-clocking flip-flop needs to act.

**The one fact/formula you need:** "Positive" clocking = the flip-flop responds while the clock is HIGH.

**Steps:**
1. Positive (level) clocking: respond on HIGH.
2. Negative clocking would respond on LOW.
3. High → option 1.

**Trap:** Don't confuse "positive edge" with "positive level" — this item's wording is level-triggered: respond while HIGH.

</details>
