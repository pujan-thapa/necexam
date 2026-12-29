> Source: https://nec-license.gitbook.io/books/4.-computer-organization-and-embedded-system/mcqs/set-1.md
> What: Computer book ch.4 — Computer organization MCQ set 1
> Date: unknown

> For the complete documentation index, see [llms.txt](https://nec-license.gitbook.io/books/llms.txt). Markdown versions of documentation pages are available by appending `.md` to page URLs; this page is available as [Markdown](https://nec-license.gitbook.io/books/4.-computer-organization-and-embedded-system/mcqs/set-1.md). Agents can also search and read this documentation through its [MCP server](https://nec-license.gitbook.io/books/~gitbook/mcp).

# set-1

#### 1. A time-sharing system implies:

1. More than one processor in the memory
2. More than one program in the memory
3. More than one memory in the system
4. None of above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. More than one program in the memory

**What this question is asking:** What a time-sharing system means.

**The one fact/formula you need:** Time-sharing = several programs sit in memory at once and the CPU switches between them rapidly, giving each a slice of time.

**Steps:**
1. Multiple programs reside in memory simultaneously.
2. The CPU juggles between them in millisecond slices.
3. Each user feels like they own the machine → option 2.

**Trap:** It is about more than one PROGRAM in memory — not multiple processors or multiple memories.

</details>

#### 2. A multiprocessor computer is of the type:

1. SISD
2. MIMD
3. SIMD
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. MIMD

**What this question is asking:** Which computer class (Flynn's taxonomy) a multiprocessor computer belongs to.

**The one fact/formula you need:** MIMD = Multiple Instruction, Multiple Data — several processors each run their OWN instruction stream on their OWN data.

**Steps:**
1. SISD = one processor, one instruction at a time.
2. SIMD = one instruction broadcast to many processors working on different data.
3. A true multiprocessor runs different instructions on different processors → MIMD → option 2.

**Trap:** SIMD also has many processors but only ONE instruction stream — independent processors executing independently is MIMD.

</details>

#### 3. Microprocessor is a device which has at least:

1. Memory
2. Registers
3. I/O devices
4. CPU

<details>

<summary>Show me the answer</summary>

**Answer:** 4. CPU

**What this question is asking:** The minimum thing a microprocessor contains.

**The one fact/formula you need:** A microprocessor IS a CPU — the whole central processing unit integrated on a single chip.

**Steps:**
1. "Micro" (small-scale) + "processor" = the processing unit itself.
2. Memory and I/O devices live OUTSIDE the chip — they are separate components.
3. So at minimum it has a CPU → option 4.

**Trap:** Registers sit inside the CPU, but the question asks what the DEVICE is: a CPU on a chip.

</details>

#### 4. A supercomputer has the capabilities of execution:

1. Pipeline instruction
2. Floating point arithmetic operation
3. Vector instruction
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** What capabilities a supercomputer has.

**The one fact/formula you need:** Supercomputers combine ALL THREE speed technologies: pipelining, floating-point arithmetic, and vector instructions.

**Steps:**
1. Pipelining overlaps the stages of different instructions.
2. Floating-point hardware handles scientific decimals at speed.
3. Vector instructions operate on whole arrays in one go.
4. All three are supercomputer hallmarks → option 4.

**Trap:** Don't pick just "vector instruction" — the exam answer is the COMBINATION of all three.

</details>

#### 5. The maximum stages in pipelining architecture are:

1. 4
2. 6
3. 2
4. 5

<details>

<summary>Show me the answer</summary>

**Answer:** 4. 5

**What this question is asking:** The standard/maximum number of stages in a pipelined architecture.

**The one fact/formula you need:** The classic instruction pipeline has 5 stages: Fetch, Decode, Execute, Memory access, Write-back (the same 5 the Intel 80486 uses — see Q48).

**Steps:**
1. FI → DI → EX → MEM → WB — five stations on the assembly line.
2. That is the number textbooks quote for pipelining.
3. → option 4.

**Trap:** In theory pipelines can have more stages, but the exam's expected answer is 5 — the standard five-stage pipeline.

</details>

#### 6. Instruction pipelining has minimum stages:

1. 4
2. 6
3. 2
4. 3

<details>

<summary>Show me the answer</summary>

**Answer:** 3. 2

**What this question is asking:** The minimum number of stages a pipeline needs.

**The one fact/formula you need:** At least 2 — one stage to fetch the NEXT instruction while another stage works on the CURRENT one; with one stage there is no overlap at all.

**Steps:**
1. One stage alone = no overlap = not a pipeline.
2. Two stages let fetching and executing happen at the same time.
3. Minimum = 2 → option 3.

**Trap:** The answer VALUE is 2 but it hides behind option 3 — match the value, not the option number.

</details>

#### 7. Systems do not have parallel processing capabilities are:

1. SISD
2. MIMD
3. SIMD
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. SISD

**What this question is asking:** Which system has NO parallel processing capability.

**The one fact/formula you need:** SISD = Single Instruction, Single Data — one processor doing one thing at a time; nothing runs in parallel.

**Steps:**
1. MIMD: many processors, many instruction streams — parallel.
2. SIMD: many processors under one instruction — parallel across data.
3. SISD: the classic single-processor machine → option 1.

**Trap:** SISD is the baseline computer — the only one of the four with zero parallelism.

</details>

#### 8. Memory access in RISC architecture is limited to instructions:

1. CALL & RET
2. STA & LDA
3. PUSH & POP
4. MOV & JMP

<details>

<summary>Show me the answer</summary>

**Answer:** 2. STA & LDA

**What this question is asking:** Which instructions are allowed to touch memory in a RISC architecture.

**The one fact/formula you need:** RISC is a LOAD/STORE architecture: only LOAD (LDA) and STORE (STA) may access memory — every other operation works on registers.

**Steps:**
1. LDA loads data from memory into a register.
2. STA stores a register's value back into memory.
3. Arithmetic, CALL, PUSH/POP and MOV all stay inside registers → option 2.

**Trap:** This load/store rule is the DEFINING feature of RISC — simple instructions, memory only at the edges.

</details>

#### 9. Interrupt which are initiated by an I/O device are:

1. Internal
2. Software
3. External
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. External

**What this question is asking:** What interrupts started by an I/O device are called.

**The one fact/formula you need:** They originate OUTSIDE the CPU (keyboard, timer, disk...), so they are EXTERNAL interrupts.

**Steps:**
1. I/O devices are external hardware, not part of the CPU.
2. A signal coming from outside = external interrupt → option 3.

**Trap:** Software interrupts come from program INSTRUCTIONS (next question) — match the interrupt to its source.

</details>

#### 10. Interrupt which are initiated by an instruction are:

1. Hardware
2. Internal
3. External
4. Software

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Software

**What this question is asking:** What interrupts triggered by a program instruction are called.

**The one fact/formula you need:** SOFTWARE interrupts — special instructions (system calls, traps, breakpoints) deliberately raise them from inside the running program.

**Steps:**
1. The source is the program's own code, not external hardware.
2. Examples: system calls and trap instructions like INT.
3. → option 4.

**Trap:** "Internal" tempts you because it happens inside the CPU — but the book's term for instruction-caused interrupts is SOFTWARE.

</details>

#### 11. States bit of the CPU are stored in a flag:

1. Carry
2. Zero
3. Sign
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Where the CPU's status bits (Carry, Zero, Sign) live.

**The one fact/formula you need:** They are all stored in the FLAG register — one bit per condition of the last operation.

**Steps:**
1. Carry — did the arithmetic overflow past the top bit?
2. Zero — is the result zero?
3. Sign — is the result negative?
4. All three are flag-register bits → option 4.

**Trap:** None — Carry, Zero and Sign live together in the same flag register; don't pick just one.

</details>

#### 12. The effective address is the address of the operand in an instruction of type:

1. Immediate
2. Register
3. Indirect
4. Computational

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Computational

**What this question is asking:** The instruction type whose operand address (effective address) is the subject.

**The one fact/formula you need:** The effective address = the operand's REAL memory address, and in this book's framing it is worked out COMPUTATIONALLY — calculated while the instruction executes.

**Steps:**
1. Immediate addressing: the operand IS the value — no address to compute.
2. Register addressing: the operand sits in a register — no memory address involved.
3. The effective address matters when the instruction COMPUTES it during execution → option 4.

**Trap:** "Indirect" also involves address work — but the key pairs effective address with COMPUTATIONAL: the address is calculated, not copied.

</details>

#### 13. Program counter of a CPU stores the address of the instruction:

1. Currently executed
2. Just executed
3. To be executed next
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. To be executed next

**What this question is asking:** What the program counter (PC) stores.

**The one fact/formula you need:** The PC holds the address of the NEXT instruction to be executed — it is always one step ahead.

**Steps:**
1. The CURRENT instruction moves into the instruction register after fetching.
2. Meanwhile the PC already points at what comes next.
3. → option 3.

**Trap:** "Currently executed" is the instruction register's job — the PC points forward, never backward.

</details>

#### 14. A stack-organized computer has:

1. Three-address instruction
2. One-address instruction
3. Two-address instruction
4. Zero-address instruction

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Zero-address instruction

**What this question is asking:** The instruction format of a stack-organized computer.

**The one fact/formula you need:** The stack supplies all operands implicitly, so instructions need NO operand addresses — ZERO-address instructions.

**Steps:**
1. PUSH/POP move operands on and off the stack.
2. An ADD pops the top two values and pushes the result — nothing to name.
3. No addresses in the instruction → zero-address → option 4.

**Trap:** One-address describes an accumulator machine — the stack machine goes one step further: zero addresses.

</details>

#### 15. The operation performed on stack are:

1. IN & OUT
2. PUSH & POP
3. CALL & RET
4. POP & OUT

<details>

<summary>Show me the answer</summary>

**Answer:** 2. PUSH & POP

**What this question is asking:** The two fundamental operations on a stack.

**The one fact/formula you need:** PUSH (put on top) and POP (take from top).

**Steps:**
1. PUSH adds data to the stack's top.
2. POP removes the most recently pushed data.
3. CALL/RET USE the stack but are not stack operations themselves → option 2.

**Trap:** IN and OUT are I/O instructions — they have nothing to do with the stack.

</details>

#### 16. The stack is the list of type:

1. LIFO
2. FILO
3. LILO
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. LIFO

**What this question is asking:** The ordering principle of a stack.

**The one fact/formula you need:** LIFO — Last In, First Out: the item pushed most recently is the first to come off.

**Steps:**
1. Picture a stack of plates — you always take the TOP one.
2. The last plate added is the first plate removed.
3. → option 1.

**Trap:** FILO and LILO describe the same ordering from the other end — but the standard term (and the book's key) is LIFO.

</details>

#### 17. A microprocessor consists of:

1. Control unit
2. ALU
3. Program counter
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** What parts a microprocessor contains.

**The one fact/formula you need:** Control unit (directs), ALU (calculates), and registers including the program counter — all on one chip.

**Steps:**
1. CU — decodes instructions and times every operation.
2. ALU — does the arithmetic and logic.
3. PC and registers — hold addresses and temporary data.
4. All listed parts are inside → option 4.

**Trap:** None — each listed part is a genuine microprocessor component; "All of the above" is right.

</details>

#### 18. A microprocessor sequencer performs the operation:

1. Read
2. Execute
3. Write
4. Read and execute

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Read and execute

**What this question is asking:** What the microprocessor's sequencer does.

**The one fact/formula you need:** The sequencer controls the ORDER of operations — it makes the CPU read an instruction and then execute it, in sequence.

**Steps:**
1. Read — fetch the next instruction/microinstruction.
2. Execute — orchestrate its execution in the right order.
3. Both together → option 4.

**Trap:** The sequencer never does the arithmetic itself (ALU's job) — it manages the read-then-execute rhythm.

</details>

#### 19. A microprogram written as a string of 0's and 1's is a:

1. Symbolic microinstruction
2. Binary microprogram
3. Binary microinstruction
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Binary microprogram

**What this question is asking:** What a microprogram written as strings of 0's and 1's is called.

**The one fact/formula you need:** BINARY microprogram — the machine-readable 0/1 form of a whole sequence of microinstructions (as opposed to symbolic/mnemonic form).

**Steps:**
1. Strings of 0s and 1s = binary.
2. It is a complete PROGRAM (a sequence), not a single instruction.
3. → option 2.

**Trap:** "Binary microinstruction" would be ONE 0/1 line — the question describes a string = a whole program.

</details>

#### 20. The branch logic that provides decision-making capabilities in the control unit is known as:

1. Controlled transfer
2. Unconditional transfer
3. Conditional transfer
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Conditional transfer

**What this question is asking:** The name of the control unit's decision-making branch logic.

**The one fact/formula you need:** CONDITIONAL transfer — the branch happens only IF a condition (flag state) is satisfied; unconditional always jumps.

**Steps:**
1. Decision-making means checking a condition first.
2. Conditional transfer branches based on that check (e.g. jump if Zero flag is set).
3. → option 3.

**Trap:** Unconditional transfer jumps every single time — no decision is involved at all.

</details>

#### 21. A control unit whose binary control variables are stored in memory is known as:

1. Hardwired control unit
2. Software control unit
3. Micro-programmed control unit
4. Hardware control unit

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Micro-programmed control unit

**What this question is asking:** The control unit whose control signals are stored in memory.

**The one fact/formula you need:** MICRO-PROGRAMMED control unit — control information exists as microinstructions in memory (versus hardwired logic gates).

**Steps:**
1. Hardwired CU: signals built from gates — fast but fixed.
2. Micro-programmed CU: signals READ from memory — flexible but slower.
3. "Stored in memory" is the micro-programmed definition → option 3.

**Trap:** "Software control unit" sounds plausible but is not the term — the memory-stored version is micro-programmed.

</details>

#### 22. During execution, subroutine return address is stored in:

1. Control address register
2. Stack pointer
3. Subroutine address
4. Memory location

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Stack pointer

**What this question is asking:** Where the subroutine return address is kept during execution.

**The one fact/formula you need:** CALL pushes the return address onto the STACK, and the STACK POINTER (SP) register tracks the top of the stack — the book keys this to the SP.

**Steps:**
1. The return address (where to go back to) is pushed onto the stack.
2. The SP register always points at the current top of the stack.
3. The book's key names the stack pointer → option 2.

**Trap:** Strictly, the BYTES sit in stack memory and SP only POINTS at them — note Q28 keys the same idea as "Stack"; follow each question's own key.

</details>

#### 23. The next address generator is sometimes called a:

1. Instruction sequence
2. Micro program sequence
3. Program sequence
4. Translator

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Program sequence

**What this question is asking:** The other name of the next-address generator.

**The one fact/formula you need:** PROGRAM sequence — it decides which address/instruction comes next, i.e. it generates the sequence.

**Steps:**
1. Its job: produce the address of the next instruction to run.
2. That sequencing role is called program sequence → option 3.

**Trap:** "Micro program sequence" narrows it to microcode only — the general term the key wants is program sequence.

</details>

#### 24. The control data register holds the present microinstruction and is sometimes called:

1. Instruction register
2. Sequence register
3. Microinstruction register
4. Pipeline register

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Microinstruction register

**What this question is asking:** The name of the register holding the present microinstruction.

**The one fact/formula you need:** MICROINSTRUCTION register — it holds the microinstruction being executed right now (the sequence register holds the NEXT one).

**Steps:**
1. Control data register = the present-microinstruction holder.
2. Present + microinstruction → microinstruction register → option 3.

**Trap:** Don't confuse it with the instruction register — that one holds machine instructions; this holds MICROinstructions.

</details>

#### 25. A memory that is a part of a control unit is referred to as:

1. External memory
2. Cache memory
3. Internal memory
4. Control memory

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Control memory

**What this question is asking:** The name of the memory that is part of the control unit.

**The one fact/formula you need:** CONTROL memory — it stores the microinstructions that drive the CU.

**Steps:**
1. It sits INSIDE the control unit, not in main RAM.
2. Its contents = the microprogram.
3. → option 4.

**Trap:** Cache, external and internal memory all refer to the SYSTEM's memory hierarchy — this one belongs specifically to the control unit.

</details>

#### 26. Whenever POP H instruction is executed:

1. Data byte in the HL pair are stored on the stack
2. Two data bytes at the top of the stack are transferred to the HP register pair
3. Two data bytes at the top of the stack are transferred to the program counter
4. Two data bytes from the HL register that were previously stored on the stack are transferred back to the HL pointer

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Two data bytes from the HL register that were previously stored on the stack are transferred back to the HL pointer

**What this question is asking:** What the 8085 instruction POP H does.

**The one fact/formula you need:** POP H takes the top TWO bytes OFF the stack and puts them back into the HL register pair — the exact reverse of PUSH H.

**Steps:**
1. Earlier, PUSH H had stored HL's two bytes on the stack.
2. POP H reads those two bytes from the top of the stack.
3. They land back in H and L → option 4.

**Trap:** Direction matters — POP takes OFF the stack (PUSH puts ON); also option 2 says "HP register", which is not a real register pair.

</details>

#### 27. When the RET instruction at the end of a subroutine is executed:

1. The information where the stack is initialized is transferred to the stack pointer
2. The memory address of the RET instructions is transferred to the program counter
3. Two data bytes stored in the top two locations of the stack are transferred to the program counter
4. Two data bytes stored in the top two locations of the stack are transferred to the stack pointer

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Two data bytes stored in the top two locations of the stack are transferred to the program counter

**What this question is asking:** What happens when the subroutine's RET instruction executes.

**The one fact/formula you need:** RET pops the two return-address bytes from the TOP of the stack into the PROGRAM COUNTER — sending execution back to the caller.

**Steps:**
1. The top two stack locations hold the saved return address.
2. RET copies them into the PC.
3. The PC then fetches from there → the main program resumes → option 3.

**Trap:** The bytes go to the PC (where to go next), NOT to the stack pointer — SP only adjusts downward after the pop.

</details>

#### 28. When a subroutine is called, the address of the instruction following the CALL is stored in/on the:

1. Stack pointer
2. Program counter
3. Accumulator
4. Stack

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Stack

**What this question is asking:** Where the address of the instruction AFTER the CALL is stored when a subroutine is called.

**The one fact/formula you need:** On the STACK — CALL pushes the return address so that RET can find it later.

**Steps:**
1. The instruction right after CALL = where the program must resume.
2. CALL pushes that address onto the stack (the SP points at the top).
3. → option 4.

**Trap:** The PC is not the storage place here — the PC temporarily holds the SUBROUTINE's first address; the resume address is saved on the stack.

</details>

#### 29. A stack pointer is:

1. A 16-bit register in the microprocessor that indicates the beginning of the stack memory
2. A register that decodes and executes 16-bit arithmetic expressions
3. The first memory locations where a subroutine address is stored
4. A register in which flag bits are stored

<details>

<summary>Show me the answer</summary>

**Answer:** 1. A 16-bit register in the microprocessor that indicates the beginning of the stack memory

**What this question is asking:** What a stack pointer is.

**The one fact/formula you need:** SP is a 16-BIT REGISTER inside the microprocessor that always indicates the top (beginning) of the stack in memory.

**Steps:**
1. It is a REGISTER in the CPU — not a memory location.
2. 16 bits wide, so it can point anywhere in the 64K address space.
3. Its job: indicate where the stack currently is → option 1.

**Trap:** SP points — it does not decode (control unit) and does not hold flags (flag register).

</details>

#### 30. A stack is:

1. An 8-bit register in the microprocessor
2. A set of memory locations in R/WM reserved for storing information temporarily during the execution of a program
3. A 16-bit memory address stored in the program counter
4. A 16-bit register in the microprocessor

<details>

<summary>Show me the answer</summary>

**Answer:** 2. A set of memory locations in R/WM reserved for storing information temporarily during the execution of a program

**What this question is asking:** What a stack IS.

**The one fact/formula you need:** A set of MEMORY locations in R/W memory reserved for temporarily storing information during program execution.

**Steps:**
1. A stack is MEMORY — not a register (options 1, 3 and 4 all describe registers).
2. It temporarily holds return addresses, saved registers, local data.
3. → option 2.

**Trap:** Three of the four options describe registers — spot that a stack is a region of memory and the answer is obvious.

</details>

#### 31. A third and last component of CPU is:

1. ALU
2. Supervisor – control unit
3. Input device
4. Register unit

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Supervisor – control unit

**What this question is asking:** The third component of the CPU per the book's list.

**The one fact/formula you need:** The SUPERVISOR — control unit — the part that manages and coordinates all CPU operations.

**Steps:**
1. The ALU calculates; the register unit holds data briefly.
2. The third part directs everything: the control unit ("supervisor").
3. → option 2.

**Trap:** Input devices live OUTSIDE the CPU — they are a computer component, not a CPU component.

</details>

#### 32. The section of the CPU that selects, interprets, and sees to the execution of program instructions is:

1. Memory
2. Control unit
3. Register unit
4. ALU

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Control unit

**What this question is asking:** Which CPU section selects, interprets and oversees execution of program instructions.

**The one fact/formula you need:** The CONTROL UNIT — it fetches (selects), decodes (interprets) and orchestrates the execution of every instruction.

**Steps:**
1. Selecting = fetching instructions from memory.
2. Interpreting = decoding what they mean.
3. Seeing to execution = sending the right control signals → option 2.

**Trap:** The ALU DOES the computing — the CU only directs; memory only stores.

</details>

#### 33. A device used to bring information into a computer is:

1. ALU
2. Control unit
3. Input device
4. Output device

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Input device

**What this question is asking:** The device that brings information INTO a computer.

**The one fact/formula you need:** An INPUT device — keyboard, mouse, sensors feed data in.

**Steps:**
1. Data flow direction: into the machine = input.
2. Keyboard and mouse are the classic examples.
3. → option 3.

**Trap:** Output devices do the opposite — they carry information OUT (monitor, printer).

</details>

#### 34. A microprocessor is a..... on a chip:

1. Computer
2. ALU
3. CPU
4. Control unit

<details>

<summary>Show me the answer</summary>

**Answer:** 3. CPU

**What this question is asking:** What a microprocessor is, in one word, on a chip.

**The one fact/formula you need:** A CPU — the entire central processing unit (ALU + control unit + registers) integrated on a single chip.

**Steps:**
1. "Micro" = small-scale, "processor" = the processing unit.
2. One chip integrates what used to be a boardful of CPU circuitry.
3. → option 3.

**Trap:** ALU and control unit are only PARTS of it — the chip holds the whole CPU.

</details>

#### 35. Part of the computer where the data and instructions are held is:

1. Register unit
2. Memory unit
3. Accumulator
4. CPU

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Memory unit

**What this question is asking:** Where the computer holds data and instructions.

**The one fact/formula you need:** The MEMORY unit — both programs (instructions) and data live in memory while the computer runs.

**Steps:**
1. Instructions are fetched from memory; data is read and written there too.
2. Registers are tiny, fast stores INSIDE the CPU — the question asks for the holding place.
3. → option 2.

**Trap:** The CPU processes; the memory unit is the warehouse that holds everything.

</details>

#### 36. Backing storage is so named because:

1. It is always kept at the back of the CPU
2. It backs up the computer's main memory
3. It lags behind the main memory
4. It is slow and backward

<details>

<summary>Show me the answer</summary>

**Answer:** 2. It backs up the computer's main memory

**What this question is asking:** Why backing storage got its name.

**The one fact/formula you need:** It BACKS UP (and extends) main memory — hard drives/SSDs hold everything RAM cannot keep permanently.

**Steps:**
1. Main memory (RAM) is small and loses its content when power goes off.
2. Backing storage sits behind it, holding data permanently and extending capacity.
3. → option 2.

**Trap:** "At the back of the CPU" and "lags behind" are word-play — the name comes from its role of backing up memory.

</details>

#### 37. The ALU and control unit of most of the microcomputers are combined and manufactured on a single silicon chip. What is it called?

1. Monochip
2. ALU
3. Microprocessor
4. Control unit

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Microprocessor

**What this question is asking:** The name for a chip combining the ALU and control unit.

**The one fact/formula you need:** MICROPROCESSOR — the classic one-chip-CPU definition.

**Steps:**
1. ALU computes; CU coordinates — both on one silicon chip.
2. That integrated chip is the microprocessor → option 3.

**Trap:** "Monochip" is word-play on the name, not the term; ALU and control unit alone are just parts.

</details>

#### 38. Which of the following code used in present-day computing was developed by IBM corporation?

1. ASCII
2. Baudot code
3. Hollerith code
4. EBCDIC CODE

<details>

<summary>Show me the answer</summary>

**Answer:** 4. EBCDIC CODE

**What this question is asking:** Which character code IBM developed.

**The one fact/formula you need:** EBCDIC (Extended Binary Coded Decimal Interchange Code) — IBM's own 8-bit code for its mainframe computers.

**Steps:**
1. ASCII = the universal PC/internet code — not IBM-specific.
2. Baudot = the older teleprinter code.
3. Hollerith = the punch-card era code.
4. EBCDIC = IBM's → option 4.

**Trap:** Don't grab ASCII just because it is familiar — the question asks for IBM's own code.

</details>

#### 39. Which parts of the computer are used for calculating and comparing?

1. Disk unit
2. ALU
3. Control unit
4. Modem

<details>

<summary>Show me the answer</summary>

**Answer:** 2. ALU

**What this question is asking:** Which part calculates and compares.

**The one fact/formula you need:** The ALU — Arithmetic Logic Unit: arithmetic (+, −, ×, ÷) plus logic and comparisons (<, =, >, AND, OR).

**Steps:**
1. Arithmetic part = calculations.
2. Logic part = comparisons and bit operations.
3. → option 2.

**Trap:** The control unit DECIDES which operation to run — the ALU is where the actual math happens.

</details>

#### 40. Instruction LXI in 8085 loads:

1. Stack pointer
2. None of the above
3. Register pair
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** What the 8085 LXI instruction loads.

**The one fact/formula you need:** LXI loads a 16-bit immediate value into a REGISTER PAIR (LXI B, LXI D, LXI H) — or into the STACK POINTER (LXI SP).

**Steps:**
1. LXI B/D/H — load a 16-bit value into a register pair ✓.
2. LXI SP — load the stack pointer ✓.
3. Both listed targets apply → option 4.

**Trap:** LXI is specifically for 16-BIT loads — single-byte loading uses MVI instead.

</details>

#### 41. A CALL instruction is always encountered by instructions:

1. IN
2. OUT
3. RET
4. INTR

<details>

<summary>Show me the answer</summary>

**Answer:** 3. RET

**What this question is asking:** Which instruction every CALL eventually meets.

**The one fact/formula you need:** RET — a subroutine called by CALL must end with RET so execution returns to the caller.

**Steps:**
1. CALL jumps to the subroutine and saves the resume address on the stack.
2. The subroutine finishes with RET, which pops that address and jumps back.
3. Every CALL is paired with a RET → option 3.

**Trap:** IN, OUT and INTR are I/O-related — they have nothing to do with subroutine pairing.

</details>

#### 42. In I/O mapped I/O 8085 duplicates the I/O address on:

1. Address and data line
2. Lower byte of address and control line
3. Lower and higher byte of address
4. Higher byte of address and data line

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Lower and higher byte of address

**What this question is asking:** Where the 8085 duplicates the I/O address in I/O-mapped I/O.

**The one fact/formula you need:** The 8-bit I/O device address is duplicated onto BOTH halves of the 16-bit address bus — lower byte (A0–A7) and higher byte (A8–A15).

**Steps:**
1. I/O ports use only 8-bit addresses.
2. The 8085's address bus is 16 bits wide, so the byte is mirrored on both halves.
3. → option 3.

**Trap:** The duplication happens on the ADDRESS bus (both bytes) — not on the data lines.

</details>

#### 43. Address and data line in 8085 are:

1. Separate lines
2. Only lower byte of address is multiplexed
3. Common line
4. Shared line

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Only lower byte of address is multiplexed

**What this question is asking:** How the 8085's address and data lines are arranged.

**The one fact/formula you need:** AD0–AD7 are MULTIPLEXED — the lower 8 address bits and the data share the same pins (address first, then data); A8–A15 are dedicated address lines.

**Steps:**
1. The shared pins first carry the lower address byte, then carry data — that is multiplexing.
2. The upper address byte has its own dedicated pins.
3. → option 2.

**Trap:** "Separate", "common" and "shared" are vague — the precise fact: only the LOWER byte is multiplexed.

</details>

#### 44. The 16-bit register in 8085 is:

1. General purpose register
2. Stack pointer and program counter
3. Accumulator
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Stack pointer and program counter

**What this question is asking:** Which 8085 registers are 16 bits wide.

**The one fact/formula you need:** The STACK POINTER and the PROGRAM COUNTER — both hold 16-bit addresses (the 64K memory space needs 16 bits).

**Steps:**
1. General-purpose registers (B, C, D, E, H, L) are 8-bit.
2. The accumulator is 8-bit too.
3. SP and PC are the 16-bit ones → option 2.

**Trap:** The accumulator tempts you because it is "special" — but it is still only 8 bits wide.

</details>

#### 45. Microprocessor 8085 can address location up to:

1. 32K
2. 64K
3. 128K
4. 1M

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 64K

**What this question is asking:** How much memory the 8085 can address.

**The one fact/formula you need:** 16 address lines → 2^16 = 65,536 = 64K locations.

**Steps:**
1. The 8085 has a 16-bit address bus.
2. 2^16 = 65,536 unique addresses.
3. 65,536 bytes = 64K → option 2.

**Trap:** 32K would need 15 lines and 1M would need 20 — the 8085 has exactly 16.

</details>

#### 46. Pipeline processing implements:

1. Fetch instructions
2. Fetch operand
3. Decode instruction
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** What pipeline processing implements.

**The one fact/formula you need:** Pipelining overlaps the instruction-handling stages — fetch instruction, fetch operand, decode — like stations on an assembly line.

**Steps:**
1. Fetch instructions — the first station.
2. Fetch operands — the next station.
3. Decode — the station after that.
4. All stations work on DIFFERENT instructions at the same time → option 4.

**Trap:** The point is OVERLAP — while one instruction decodes, the next is already being fetched.

</details>

#### 47. Pipeline strategy is called implement:

1. Instruction execution
2. Instruction decoding
3. Instruction pre-fetch
4. Instruction manipulation

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Instruction pre-fetch

**What this question is asking:** The strategy pipelining implements.

**The one fact/formula you need:** INSTRUCTION PRE-FETCH — grabbing the next instruction BEFORE the current one finishes, so no stage sits idle.

**Steps:**
1. Pre-fetch pulls the next instruction into the pipeline early.
2. That overlap is the entire speed advantage of pipelining.
3. → option 3.

**Trap:** Execution and decoding are what the pipeline DOES — the strategy it adds is pre-fetching.

</details>

#### 48. Intel 80486 pipelining implements stages:

1. 6
2. 5
3. 4
4. 3

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 5

**What this question is asking:** How many pipeline stages the Intel 80486 implements.

**The one fact/formula you need:** 5 — Fetch, Decode, Execute, Memory access, Write-back (the classic five-stage pipeline).

**Steps:**
1. The 486's pipeline: F → D → E → M → WB.
2. Count the stations: 5.
3. → option 2.

**Trap:** Don't say 6 — the standard count for the 486's pipeline is 5 stages.

</details>

#### 49. Pipeline processing uses the technique:

1. Sharing the memory
2. Pre-fetching
3. Bit slicing
4. Parallel processing

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Pre-fetching

**What this question is asking:** The technique pipeline processing uses.

**The one fact/formula you need:** PRE-FETCHING — the next instruction is fetched while the current one is still being processed.

**Steps:**
1. Overlap requires the next work item ready early.
2. Pre-fetching supplies exactly that.
3. → option 2.

**Trap:** "Parallel processing" is the general idea, but the specific TECHNIQUE named here is pre-fetching (Q47 asked the same fact).

</details>

#### 50. Micro instructions are stored in:

1. Computer memory
2. Secondary storage
3. Primary memory
4. Control memory

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Control memory

**What this question is asking:** Where micro instructions are stored.

**The one fact/formula you need:** CONTROL memory — the control unit's own memory inside a micro-programmed CPU.

**Steps:**
1. Microinstructions are the CU's internal code.
2. They live in control memory, not in main or secondary RAM.
3. → option 4.

**Trap:** Primary, secondary and "computer" memory all refer to SYSTEM memory — microcode has its own dedicated memory inside the control unit.

</details>
