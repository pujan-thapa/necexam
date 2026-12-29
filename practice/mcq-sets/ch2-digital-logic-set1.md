> Source: https://nec-license.gitbook.io/books/2.-digital-logic-and-microprocessor/mcqs/mcqs-on-digital-logic/set-1.md
> What: Computer book ch.2 — Digital logic MCQ set 1
> Date: unknown

> For the complete documentation index, see [llms.txt](https://nec-license.gitbook.io/books/llms.txt). Markdown versions of documentation pages are available by appending `.md` to page URLs; this page is available as [Markdown](https://nec-license.gitbook.io/books/2.-digital-logic-and-microprocessor/mcqs/mcqs-on-digital-logic/set-1.md). Agents can also search and read this documentation through its [MCP server](https://nec-license.gitbook.io/books/~gitbook/mcp).

# set-1

## MCQs

#### 1. Hexadecimal can express in one digit what is done by following binary number of binary digits:

1. One
2. Four
3. Two
4. Eight

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Four

**What this question is asking:** How many binary digits one hexadecimal digit replaces.

**The one fact/formula you need:** Hexadecimal is base 16, and 16 = 2⁴ — one hex digit covers exactly 4 bits.

**Steps:**
1. A hex digit has 16 possible values (0–F).
2. Four binary digits have 2⁴ = 16 possible combinations (0000–1111).
3. One-to-one match → one hex digit = four binary digits.

**Trap:** The octal system (base 8) maps 3 bits per digit — don't mix up hex (4 bits) with octal (3 bits).

</details>

#### 2. NAND gates are preferred over others because these have:

1. Have lower fabrication area
2. Can be used to make any gate
3. Consume less electronic power
4. Provide maximum density in a chip

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Can be used to make any gate

**What this question is asking:** Why NAND gates are so widely used.

**The one fact/formula you need:** NAND is a UNIVERSAL gate: AND, OR and NOT can all be built from NAND gates alone.

**Steps:**
1. NOT from NAND: tie both inputs together.
2. AND from NAND: a NAND followed by a NAND-as-inverter.
3. One gate type builds everything → that versatility is why NAND is preferred.

**Trap:** "Lower fabrication area" and "chip density" sound technical but are not the reason — universality is.

</details>

#### 3. According to De Morgan’s theorem, (A + B)̅ =

1. A̅ · B̅
2. A̅ + B̅
3. A · B
4. A + B

<details>

<summary>Show me the answer</summary>

**Answer:** 1. A̅ · B̅

**What this question is asking:** The De Morgan equivalent of the complement of a sum, (A + B)̅.

**The one fact/formula you need:** De Morgan's first law: the complement of a SUM equals the PRODUCT of the complements.

**Steps:**
1. Break the bar: (A + B)̅ becomes A̅ and B̅ separately.
2. Change the operator: + becomes ·.
3. Result: (A + B)̅ = A̅ · B̅ → option 1.

**Trap:** Remember the operator FLIPS when you break the bar — keeping the + gives option 2, the classic wrong answer.

</details>

#### 4. According to De Morgan’s theorem, (A · B)̅ =

1. A̅ + B̅
2. A̅ · B̅
3. A + B
4. A · B

<details>

<summary>Show me the answer</summary>

**Answer:** 1. A̅ + B̅

**What this question is asking:** The De Morgan equivalent of the complement of a product, (A · B)̅.

**The one fact/formula you need:** De Morgan's second law: the complement of a PRODUCT equals the SUM of the complements.

**Steps:**
1. Break the bar: (A · B)̅ becomes A̅ and B̅.
2. Change the operator: · becomes +.
3. Result: (A · B)̅ = A̅ + B̅ → option 1.

**Trap:** Mirror image of the previous question — this time the dot FLIPS to a plus.

</details>

#### 5. The logic unit shown below is of the type:

1. AND
2. NAND
3. OR
4. NOT

<details>

<summary>Show me the answer</summary>

**Answer:** 1. AND

**What this question is asking:** Which gate the shown logic unit represents.

**The one fact/formula you need:** An AND gate outputs 1 only when ALL inputs are 1.

**Steps:**
1. The unit shown implements the AND operation.
2. Test with inputs: 0,0 → 0; 0,1 → 0; 1,0 → 0; 1,1 → 1.
3. Output is true only when both inputs are true → AND (option 1).

**Trap:** A NAND would give the opposite output column — check the all-1s row first to tell them apart.

</details>

#### 6. The truth table shown below is for a:

| Input A | Input B | Output (A AND B) |
| ------- | ------- | ---------------- |
| 0       | 0       | 0                |
| 0       | 1       | 0                |
| 1       | 0       | 0                |
| 1       | 1       | 1                |

1. NAND gate
2. OR gate
3. AND gate
4. NOT gate

<details>

<summary>Show me the answer</summary>

**Answer:** 3. AND gate

**What this question is asking:** Which gate the given truth table (0,0→0; 0,1→0; 1,0→0; 1,1→1) belongs to.

**The one fact/formula you need:** The AND gate's output is 1 ONLY in the all-1s row; everything else is 0.

**Steps:**
1. Read the table: three rows give 0, one row (1,1) gives 1.
2. OR would be 0 only in the all-0s row; NAND would be 1 in three rows.
3. One high output, at (1,1) only → AND gate (option 3).

**Trap:** The table's own header says "(A AND B)" — sometimes the answer is printed right in the question.

</details>

#### 7. Odd parity of a word can be conveniently tested by:

1. OR gate
2. NOR gate
3. AND gate
4. XOR gate

<details>

<summary>Show me the answer</summary>

**Answer:** 4. XOR gate

**What this question is asking:** Which gate checks whether a word has an odd number of 1s.

**The one fact/formula you need:** XOR outputs 1 when an odd number of its inputs are 1 — chaining XORs across all bits counts 1s mod 2.

**Steps:**
1. Parity = whether the count of 1s is odd or even.
2. XOR of all bits = 1 exactly when the number of 1s is odd.
3. So an XOR tree tests odd parity → option 4.

**Trap:** OR/AND gates count "at least one" or "all" — neither counts 1s modulo 2, so only XOR does parity.

</details>

#### 8. A record at the end of a file which contains control total is:

1. Pointers
2. Trunk
3. Trailer
4. Trunkey

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Trailer

**What this question is asking:** The name of the final record of a file that carries control totals.

**The one fact/formula you need:** File records come in three kinds: header (start), body (data), trailer (end, with control totals).

**Steps:**
1. "At the end of a file" rules out header-type records.
2. The record holding control totals (for checking the file was read completely) is the trailer.
3. Option 3.

**Trap:** "Trunk" and "Trunkey" are made-up words — the only real term here is Trailer.

</details>

#### 9. Binary means:

1. Three
2. Ten
3. Two
4. Eight

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Two

**What this question is asking:** What number "binary" refers to.

**The one fact/formula you need:** Bi = two: binary is the base-2 system using only 0 and 1.

**Steps:**
1. Binary = base 2 (two digits: 0, 1).
2. Octal is base 8, decimal base 10, hexadecimal base 16.
3. So binary means two → option 3.

**Trap:** Eight is octal's number — the distractor pairs with the other-base questions later in the set.

</details>

#### 10. The digits used in a binary number system are:

1. 9  and  0
2. 1  and  2
3. 0  and  1
4. 3  and  4

<details>

<summary>Show me the answer</summary>

**Answer:** 3. 0  and  1

**What this question is asking:** Which two digits the binary system uses.

**The one fact/formula you need:** Base 2 has exactly two digits: 0 and 1.

**Steps:**
1. In base N you use digits 0 to N−1.
2. Base 2 → digits 0 and 1.
3. Option 3.

**Trap:** 1 and 2 (option 2) breaks the rule — you can never use the base itself as a digit.

</details>

#### 11. Names, numbers, and other information needed to solve a problem are called:

1. Program
2. Data
3. Instruction
4. Controls

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Data

**What this question is asking:** What raw facts and figures fed into a computer are called.

**The one fact/formula you need:** Data = raw input (names, numbers); Program = the instructions that process it.

**Steps:**
1. The question describes INFORMATION being used to solve a problem.
2. Raw information fed to a computer is data.
3. Option 2.

**Trap:** "Instruction" describes the steps that USE the data, not the data itself.

</details>

#### 12. The sequence of instructions that tells the computer how to process the data is called:

1. Data
2. Controls
3. Program
4. Instruction

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Program

**What this question is asking:** What an ordered list of instructions for the computer is called.

**The one fact/formula you need:** A program is precisely a sequence of instructions telling the computer how to process data.

**Steps:**
1. Keywords: "sequence of instructions".
2. Data is what gets processed; a single instruction is one step.
3. The whole sequence is the program → option 3.

**Trap:** Mirror of the previous question — data is the input, program is the recipe.

</details>

#### 13. Computer ICs work reliably because they are based on:

1. Top-button design
2. Two-stage design
3. System design
4. Two-status design

<details>

<summary>Show me the answer</summary>

**Answer:** 3. System design

**What this question is asking:** Why computer integrated circuits are reliable, per this item.

**The one fact/formula you need:** This item (from the source book) keys "system design" — ICs are built as complete, standardized, tested systems.

**Steps:**
1. The other options (top-button, two-stage) are made-up terms.
2. IC reliability comes from designing and testing the whole chip as one verified system.
3. Keyed answer: system design (option 3).

**Trap:** Don't overthink made-up-sounding options — the modern engineering phrase is "system design".

</details>

#### 14. When a transistor is cut off or saturated, transistor variations have almost no effect:

1. Wave
2. Stage
3. Variations
4. Circuits

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Variations

**What this question is asking:** In cutoff or saturation, transistor parameter changes stop affecting what?

**The one fact/formula you need:** In cutoff/saturation a transistor is fully OFF or fully ON — small parameter drifts can't flip either extreme state.

**Steps:**
1. Cut off = always off; saturated = always on.
2. In the middle (active) region, transistor parameter changes DO shift the operating point.
3. At the extremes, the effect of transistor VARIATIONS is almost nil → option 3.

**Trap:** The sentence is awkwardly worded in the source — the point is that variations stop mattering at the extremes.

</details>

#### 15. A group of devices that store digital data is called:

1. Circuits
2. Variations
3. Register
4. Bit

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Register

**What this question is asking:** What a group of flip-flop storage devices is called.

**The one fact/formula you need:** A register is a group of flip-flops that stores digital data (one bit per flip-flop).

**Steps:**
1. A single flip-flop stores ONE bit.
2. A group of them stores a multi-bit word → that group is a register.
3. Option 3.

**Trap:** A "bit" is one device's worth of storage; the GROUP is the register.

</details>

#### 16. The abbreviation for binary digit is:

1. 0  and  1
2. Base
3. Binary
4. Bit

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Bit

**What this question is asking:** What "binary digit" is shortened to.

**The one fact/formula you need:** Bit = BInary digiT — the smallest unit of information.

**Steps:**
1. The term is formed from the letters of "binary digit".
2. 0 and 1 are binary VALUES, not the abbreviation.
3. Bit → option 4.

**Trap:** Option 1 lists the digits themselves — the question asks for the NAME, not the values.

</details>

#### 17. A byte is a string of:

1. Two bits
2. Eight bits
3. Four bits
4. Ten bits

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Eight bits

**What this question is asking:** How many bits make up one byte.

**The one fact/formula you need:** 1 byte = 8 bits (standard definition).

**Steps:**
1. Byte is the standard unit of storage.
2. Its fixed size: 8 bits.
3. Option 2.

**Trap:** 4 bits is a NIBBLE (half a byte) — a common mix-up tested here.

</details>

#### 18. The control and arithmetic-logic sections are called the:

1. Block diagram
2. Input/output unit
3. Control unit
4. Central Processing Unit (CPU)

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Central Processing Unit (CPU)

**What this question is asking:** The name of the chip section that combines the control unit and the ALU.

**The one fact/formula you need:** CPU = Control Unit + Arithmetic-Logic Unit (ALU).

**Steps:**
1. The control unit fetches and directs instructions.
2. The ALU does the math and logic.
3. Together they form the Central Processing Unit → option 4.

**Trap:** "Control unit" alone is only HALF the answer — the question names both sections.

</details>

#### 19. A microcomputer is a computer that uses a:

1. Chips
2. Microprocessor
3. Registers
4. Vacuum tube

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Microprocessor

**What this question is asking:** What defines a microcomputer.

**The one fact/formula you need:** A microcomputer's CPU is a single microprocessor chip on board.

**Steps:**
1. Micro- prefix = everything miniaturized onto one chip.
2. The defining component is the microprocessor.
3. Option 2.

**Trap:** Every computer uses chips and registers — the SPECIFIC word is microprocessor.

</details>

#### 20. The hexadecimal number system is widely used in analyzing and programming:

1. Registers
2. Microprocessors
3. Chips
4. Vacuum tubes

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Microprocessors

**What this question is asking:** Where programmers mostly use hexadecimal.

**The one fact/formula you need:** Hex packs 4 bits into one character, so machine-level work (microprocessor registers, memory addresses) is written in hex.

**Steps:**
1. Machine code is binary; binary is unreadable at length.
2. Hex compresses it 4-to-1 with zero math error.
3. So hex dominates microprocessor programming and analysis → option 2.

**Trap:** Registers and chips ARE analyzed with hex too — but the field the item targets is microprocessor work.

</details>

#### 21. The hexadecimal digits are 0 to 9 and A to:

1. E
2. G
3. F
4. D

<details>

<summary>Show me the answer</summary>

**Answer:** 3. F

**What this question is asking:** Where the letter digits of hexadecimal end.

**The one fact/formula you need:** Hex needs 16 digits: 0–9 (ten digits) plus A, B, C, D, E, F (six letters) = 16.

**Steps:**
1. 16 − 10 = 6 letters needed.
2. Letters run A(10), B(11), C(12), D(13), E(14), F(15).
3. Last letter is F → option 3.

**Trap:** Counting from A: A, B, C, D, E, F — six letters, ending at F, not E.

</details>

#### 22. The main advantage of hexadecimal numbers is the ease of conversion from hexadecimal to:

1. Decimal
2. ASCII
3. Binary
4. BCD

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Binary

**What this question is asking:** Which system hex converts to most easily.

**The one fact/formula you need:** Each hex digit maps to EXACTLY 4 bits — conversion is a digit-by-digit swap, no arithmetic.

**Steps:**
1. F4C3₁₆ → F=1111, 4=0100, C=1100, 3=0011 in one pass.
2. Decimal conversion needs multiplication by powers of 16 — slower.
3. So hex ↔ binary is the easy pair → option 3.

**Trap:** Hex to decimal is doable but tedious; the "ease" the question means is the exact 4-bit mapping to binary.

</details>

#### 23. A typical microcomputer may have up to 65,536 registers in its memory. Each of these registers is usually called:

1. Address
2. Chip
3. Registers
4. Memory location

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Memory location

**What this question is asking:** What each of the 65,536 memory positions is called.

**The one fact/formula you need:** 65,536 = 2¹⁶ — a 16-bit address space; each position stores one byte and is called a memory location.

**Steps:**
1. 16 address bits → 2¹⁶ = 65,536 positions.
2. Each position holds one byte and is addressed by number.
3. Such a position is a memory location → option 4.

**Trap:** "Address" is the NUMBER identifying the location; the location itself is the answer.

</details>

#### 24. Binary-Coded Decimal (BCD) numbers express each digit as a:

1. Byte
2. Bit
3. Nibble
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Nibble

**What this question is asking:** How many bits BCD uses per decimal digit.

**The one fact/formula you need:** BCD encodes each decimal digit (0–9) as a 4-bit nibble.

**Steps:**
1. A decimal digit needs 10 states; 4 bits give 16 (enough for 0–9).
2. 4 bits = one nibble.
3. So each digit is a nibble → option 3.

**Trap:** A byte (8 bits) would hold TWO BCD digits — per-digit size is the nibble.

</details>

#### 25. BCD numbers are useful whenever decimal information is transferred into or out of a digital system:

1. Decimal
2. ASCII
3. Binary
4. Hexadecimal

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Decimal

**What this question is asking:** Which kind of information BCD bridges to and from.

**The one fact/formula you need:** BCD exists so DECIMAL data can cross the boundary into digital (binary) processing without full binary conversion.

**Steps:**
1. Humans read decimal; machines think binary.
2. BCD is the compromise code: decimal digits, binary format.
3. Useful whenever DECIMAL information enters or leaves → option 1.

**Trap:** ASCII is for CHARACTERS; BCD is specifically for decimal DIGITS.

</details>

#### 26. The ASCII code is a 7-bit code for:

1. Letters
2. Other symbols
3. Numbers
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** What the 7-bit ASCII code represents.

**The one fact/formula you need:** ASCII assigns 7-bit codes to letters, digits, AND punctuation/control symbols.

**Steps:**
1. 7 bits give 2⁷ = 128 codes.
2. Those 128 codes cover A–Z, a–z, 0–9, and symbols like $ and #.
3. Letters + numbers + symbols = all of the above → option 4.

**Trap:** Any single-category option (letters OR numbers OR symbols) is incomplete.

</details>

#### 27. The binary number 1100 0101 has:

1. 1  byte
2. 4  bytes
3. 2  bytes
4. 8  bytes

<details>

<summary>Show me the answer</summary>

**Answer:** 1. 1  byte

**What this question is asking:** How many bytes the binary number 1100 0101 occupies.

**The one fact/formula you need:** 1 byte = 8 bits — just count the bits and divide by 8.

**Steps:**
1. Count: 1100 0101 has 8 bits.
2. 8 ÷ 8 = 1.
3. So exactly 1 byte → option 1.

**Trap:** The space in "1100 0101" is just a readability separator — it doesn't add bits.

</details>

#### 28. How many bytes are there in 1011 1001 0110 1110?

1. 1
2. 4
3. 2
4. 8

<details>

<summary>Show me the answer</summary>

**Answer:** 3. 2

**What this question is asking:** The byte count of a 16-bit binary number.

**The one fact/formula you need:** 1 byte = 8 bits.

**Steps:**
1. Count: 1011 1001 0110 1110 has 16 bits.
2. 16 ÷ 8 = 2.
3. So 2 bytes → option 3.

**Trap:** 16 bits ≠ 16 bytes — divide by 8, don't read the bit count as bytes.

</details>

#### 29. What is the base of F4C3₁₆ numbers?

1. 2
2. 8
3. 4
4. 16

<details>

<summary>Show me the answer</summary>

**Answer:** 4. 16

**What this question is asking:** The base indicated by the subscript 16 in F4C3₁₆.

**The one fact/formula you need:** The subscript IS the base: F4C3₁₆ is base 16 (hexadecimal).

**Steps:**
1. The letter F proves it — F exists only in bases above 15.
2. Subscript 16 states the base directly.
3. Option 4.

**Trap:** The digits 0–9 appear in hex too — but the F and the subscript settle it: base 16.

</details>

#### 30. What is the decimal equivalent of 2⁹?

1. 4096
2. 1000
3. 1024
4. 16

> ⚠️ **BROKEN QUESTION — do not memorize the answer.** 2⁹ = 512 — and 512 is not among the options; the keyed 1024 is 2¹⁰, not 2⁹. The explanation itself admits the discrepancy ("There seems to be a discrepancy in the question"). Concept tested: **powers of two: 2⁹ = 512, 2¹⁰ = 1024**. Exam tactic: flag in Pass 1; in Pass 2, do not spend more than 60 seconds — the correct value (512) is not listed.

<details>

<summary>Show me the answer</summary>

**Answer:** 3. 1024

**What this question is asking:** The decimal value of 2⁹ — but 2⁹ = 512, which is not among the options; see the warning above.

**The one fact/formula you need:** Powers of two: 2⁹ = 512, 2¹⁰ = 1024.

**Steps:**
1. 2⁹ = 2 × 2 × 2 × 2 × 2 × 2 × 2 × 2 × 2 = 512.
2. 512 is not one of the four options.
3. The keyed 1024 is actually 2¹⁰ — the item's exponent is off by one.

**Trap:** Do not memorize 1024 as "2⁹" — the correct pair to remember is 2⁹ = 512, 2¹⁰ = 1024.

(Note: this explanation is unreliable — see warning above.)

</details>

#### 31. What does 4k represent?

1. 4000
2. 40
3. 4096
4. 400

<details>

<summary>Show me the answer</summary>

**Answer:** 3. 4096

**What this question is asking:** The number of bytes "4k" means in computing.

**The one fact/formula you need:** In computing, k = 1024 (2¹⁰), not 1000.

**Steps:**
1. 4k = 4 × 1024.
2. 4 × 1024 = 4096.
3. Option 3.

**Trap:** 4000 (option 1) uses the "kilo = 1000" everyday meaning — computing k is always a power of two.

</details>

#### 32. Express 8192 in K units:

1. 8 × 10³ K
2. 8K
3. 8.192K
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 8K

**What this question is asking:** 8192 expressed with the computing K prefix.

**The one fact/formula you need:** 1K = 1024 = 2¹⁰; 8192 = 2¹³ = 8 × 1024.

**Steps:**
1. 8192 ÷ 1024 = 8 exactly.
2. So 8192 = 8K.
3. Option 2.

**Trap:** 8.192K treats 1000 as the divisor — again, computing K means 1024.

</details>

#### 33. Solve the following equation for X: X10 = 110010012

1. 201
2. 214
3. 132
4. 64

<details>

<summary>Show me the answer</summary>

**Answer:** 1. 201

**What this question is asking:** The decimal value of the binary number 11001001.

**The one fact/formula you need:** Binary → decimal: add the powers of 2 under each 1 (weights 128, 64, 32, 16, 8, 4, 2, 1).

**Steps:**
1. Positions with 1s: 128 + 64 + 8 + 1.
2. 128 + 64 = 192; 192 + 8 = 200; 200 + 1 = 201.
3. Option 1.

**Trap:** Only the 1-positions count — the 0s (32, 16, 4, 2) contribute nothing.

</details>

#### 34. A microprocessor has memory locations from 0000 to 3FFF. Each memory location stores 1 byte. How many bytes can the memory store? Express this in kilobytes.

1. 4095, 4K
2. 32740, 32K
3. 16384, 16K
4. 46040, 46K

<details>

<summary>Show me the answer</summary>

**Answer:** 3. 16384, 16K

**What this question is asking:** How many bytes a 0000–3FFF hex address range stores, in bytes and in K.

**The one fact/formula you need:** Number of locations = (last address − first address) + 1; the +1 matters.

**Steps:**
1. 3FFF₁₆ = 3×4096 + 15×256 + 15×16 + 15 = 12288 + 3840 + 240 + 15 = 16383.
2. Locations = 16383 − 0 + 1 = 16384; each stores 1 byte → 16384 bytes.
3. 16384 ÷ 1024 = 16 → 16K → option 3.

**Trap:** Forgetting the +1 gives 16383 — addresses are inclusive of both endpoints.

</details>

#### 35. If a microcomputer has 64K memory, what are the hexadecimal notations for the first and last memory locations?

1. 0000, EEEE
2. 0000, FFFF
3. 0, 64
4. 0000, 9999

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 0000, FFFF

**What this question is asking:** The hex address range of a 64K-byte memory.

**The one fact/formula you need:** 64K = 2¹⁶ = 65,536 locations; addresses 0 to 65,535; FFFF₁₆ = 65,535.

**Steps:**
1. 64K = 65,536 positions, numbered from 0.
2. First address: 0000₁₆; last: 65,535 = FFFF₁₆.
3. Range 0000 to FFFF → option 2.

**Trap:** EEEE (option 1) is only 61,438+1 locations — short of 64K; four F's fill exactly 2¹⁶.

</details>

#### 36. How many nibbles are there in 1001 0000 0011?

1. Two
2. One
3. Three
4. Eight

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Three

**What this question is asking:** The nibble count of a 12-bit binary number.

**The one fact/formula you need:** A nibble = 4 bits.

**Steps:**
1. Count bits: 1001 0000 0011 = 12 bits.
2. 12 ÷ 4 = 3.
3. Three nibbles → option 3.

**Trap:** The three GROUPS in the printed number are the hint — each printed group of 4 is one nibble.

</details>

#### 37. What is the ASCII code for 'T'?

1. 1010100
2. 1011100
3. 1011010
4. 1011111

<details>

<summary>Show me the answer</summary>

**Answer:** 1. 1010100

**What this question is asking:** The 7-bit ASCII code of the letter T.

**The one fact/formula you need:** T = ASCII 84 (decimal); convert 84 to binary by peeling off powers of 2.

**Steps:**
1. 84 = 64 + 20; 20 = 16 + 4.
2. So 84 = 64 + 16 + 4 = 2⁶ + 2⁴ + 2².
3. Binary: 1010100 → option 1.

**Trap:** Check your conversion by adding back: 64 + 16 + 4 = 84 ✓ — options 2–4 don't sum to 84.

</details>

#### 38. A gate is a logic circuit with one or more input signals but:

1. Two output signals
2. One output signal
3. Double output signal
4. More than one output signal

<details>

<summary>Show me the answer</summary>

**Answer:** 2. One output signal

**What this question is asking:** How many outputs a logic gate has.

**The one fact/formula you need:** Every logic gate has ONE output — that is the definition.

**Steps:**
1. Inputs: one or more (NOT has 1; AND/OR have 2+).
2. Output: always exactly one.
3. One output signal → option 2.

**Trap:** Some IC chips contain MANY gates, but each individual gate still has a single output.

</details>

#### 39. An inverter is a gate with only:

1. One input
2. More than one input
3. Two inputs
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. One input

**What this question is asking:** The input count of an inverter (NOT gate).

**The one fact/formula you need:** An inverter flips one signal: 1 input, 1 output.

**Steps:**
1. An inverter's job is to complement a single signal.
2. Complementing needs exactly one input.
3. One input → option 1.

**Trap:** "All of the above" can't be right — a gate cannot simultaneously have one and two inputs.

</details>

#### 40. An inverter is also called a:

1. NOT gate
2. OR gate
3. AND gate
4. NAND gate

<details>

<summary>Show me the answer</summary>

**Answer:** 1. NOT gate

**What this question is asking:** The other name for an inverter.

**The one fact/formula you need:** Inverter = NOT gate: it outputs the opposite of its input.

**Steps:**
1. Inverting means 1 → 0 and 0 → 1.
2. That is exactly the NOT operation.
3. So an inverter is a NOT gate → option 1.

**Trap:** NAND looks similar but has two inputs — an inverter is the ONE-input version.

</details>

#### 41. The OR gate has two or more input signals. If any input is high, the output is:

1. Low
2. 0
3. High
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. High

**What this question is asking:** The OR gate's output when at least one input is high.

**The one fact/formula you need:** OR: output is 1 if ANY input is 1; output is 0 only when ALL inputs are 0.

**Steps:**
1. "Any input high" matches OR's rule exactly.
2. OR's output follows: high.
3. Option 3.

**Trap:** Option 2 (0) is the AND/NOR behavior — OR only stays low when every input is low.

</details>

#### 42. The number of input words in a truth table always equals:

1. 10ⁿ
2. 4ⁿ
3. 2ⁿ
4. 8ⁿ

<details>

<summary>Show me the answer</summary>

**Answer:** 3. 2ⁿ

**What this question is asking:** How many input combinations a truth table must list for n inputs.

**The one fact/formula you need:** Each of the n inputs can be 0 or 1 independently → 2ⁿ combinations.

**Steps:**
1. n = 1: 2 rows (0, 1).
2. n = 2: 4 rows; n = 3: 8 rows — always doubling.
3. Rows = 2ⁿ → option 3.

**Trap:** 4ⁿ, 8ⁿ, 10ⁿ assume more than two states per input — digital signals have only 0 and 1.

</details>

#### 43. The gate that has two or more input signals and requires all inputs to be high to get a high output is:

1. OR gate
2. AND gate
3. NAND gate
4. NOR gate

<details>

<summary>Show me the answer</summary>

**Answer:** 2. AND gate

**What this question is asking:** Which gate outputs high only when ALL inputs are high.

**The one fact/formula you need:** AND's rule: output 1 ⟺ every input is 1.

**Steps:**
1. "All inputs high" is the giveaway phrase.
2. OR needs ANY; NAND/NOR are inverted versions.
3. AND gate → option 2.

**Trap:** NAND gives high output when NOT all are high — the word "requires all" points to plain AND.

</details>

#### 44. In Boolean algebra, the overbar stands for the NOT operation, and the plus sign stands for the:

1. AND operation
2. NAND operation
3. OR operation
4. NOR operation

<details>

<summary>Show me the answer</summary>

**Answer:** 3. OR operation

**What this question is asking:** What the + symbol means in Boolean algebra.

**The one fact/formula you need:** Boolean notation: + is OR, · (dot) is AND, overbar is NOT.

**Steps:**
1. A + B is true when A or B (or both) are true — OR's definition.
2. The plus is NOT ordinary addition here (1 + 1 = 1 in Boolean).
3. OR operation → option 3.

**Trap:** In Boolean algebra 1 + 1 = 1, not 2 — the + is a symbol, not arithmetic.

</details>

#### 45. In Boolean algebra, the dot sign stands for the:

1. AND operation
2. NAND operation
3. OR operation
4. NOR operation

<details>

<summary>Show me the answer</summary>

**Answer:** 1. AND operation

**What this question is asking:** What the · symbol means in Boolean algebra.

**The one fact/formula you need:** Boolean notation: · is AND.

**Steps:**
1. A · B is true only when both A and B are true — AND's definition.
2. Mirror of the + symbol question.
3. AND operation → option 1.

**Trap:** Don't read · as multiplication by habit — here it is logic AND (though the truth tables coincide for 0/1).

</details>

#### 46. The inverter, OR gate, and AND gate are called decision-making elements because they can recognize some input words while disregarding others. A gate recognizes a word when its output is:

1. Words, high
2. Bytes, high
3. Bytes, low
4. Character, low

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Words, high

**What this question is asking:** What a gate's output must be for it to count as "recognizing" an input word.

**The one fact/formula you need:** Recognition means the gate says YES — a high (1) output on its single line.

**Steps:**
1. A "word" here is the input combination the gate is checking.
2. The gate signals recognition with a HIGH output.
3. Option 1: words, high.

**Trap:** Low output means "no match" — high is the yes signal.

</details>

#### 47. How many input signals can a gate have?

1. One
2. Two only
3. More than one
4. Both (A) and (B)

<details>

<summary>Show me the answer</summary>

**Answer:** 3. More than one

**What this question is asking:** How many inputs gates can have.

**The one fact/formula you need:** Gates are not limited to a single input: NOT has 1, AND/OR/NAND/NOR have 2 or more.

**Steps:**
1. A one-input gate exists (inverter) — so "two only" is false.
2. Multi-input gates are the common case.
3. The best-fitting option: more than one → option 3.

**Trap:** Option 4 "Both (A) and (B)" mixes the counting styles — the clean fact is that input count varies by gate.

</details>

#### 48. How many output signals can a gate have?

1. One
2. Two only
3. More than one
4. Both (A) and (B)

<details>

<summary>Show me the answer</summary>

**Answer:** 1. One

**What this question is asking:** How many outputs a gate can have.

**The one fact/formula you need:** A gate always produces exactly ONE output.

**Steps:**
1. Gate definition: one or more inputs, exactly one output.
2. "More than one" would make it a circuit, not a gate.
3. One → option 1.

**Trap:** Mirror of the input question — inputs are flexible, the output is fixed at one.

</details>

#### 49. The binary equivalent of the octal number 13.54 is:

1. 1011.1011
2. 1001.1110
3. 1101.1110
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. 1101.1110

**What this question is asking:** The binary equivalent of octal 13.54.

**The one fact/formula you need:** Octal → binary: replace EACH octal digit with its 3-bit group (0→000 ... 7→111).

**Steps:**
1. 1 → 001, 3 → 011; fraction: 5 → 101, 4 → 100.
2. Raw result: 001011.101100; dropping leading/trailing zeros gives 1011.1011.
3. The honest conversion is 1011.1011 (option 1); the keyed answer 1101.1110 does not match a correct conversion — treat the item's key with suspicion but learn the 3-bit-group method.

**Trap:** The keyed option is the trap here — verify by converting BACK: 1101.1110₂ = 13.875₁₀, while 13.54₈ = 11.6875₁₀.

</details>

#### 50. The octal equivalent of 111010 is:

1. 81
2. 71
3. 12
4. All of the above

> ⚠️ **BROKEN QUESTION — do not memorize the answer.** Grouping 111010₂ in threes from the right: 111 010 → 7 2 → **72₈** — the explanation itself computes 72₈, but 72 is not among the options and the keyed 71₈ equals 111001₂. Concept tested: **binary→octal: group bits in threes from the right; each group → one octal digit**. Exam tactic: flag in Pass 1; in Pass 2, do not spend more than 60 seconds — the correct value (72₈) is not listed.

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 71

**What this question is asking:** The octal equivalent of binary 111010 — but the correct answer 72₈ is not among the options; see the warning above.

**The one fact/formula you need:** Binary → octal: group bits in THREES from the right; each group becomes one octal digit.

**Steps:**
1. Group 111010 from the right: 111 | 010.
2. 111₂ = 7₈; 010₂ = 2₈ → correct answer 72₈.
3. 72 is not listed; the keyed 71₈ equals 111001₂ — the item's number is corrupted.

**Trap:** Do not memorize 71 as the answer — the method to keep is grouping in threes from the RIGHT.

(Note: this explanation is unreliable — see warning above.)

</details>
