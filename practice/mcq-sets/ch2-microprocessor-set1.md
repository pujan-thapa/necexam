> Source: https://nec-license.gitbook.io/books/2.-digital-logic-and-microprocessor/mcqs/mcqs-on-microprocessor/set-1.md
> What: Computer book ch.2 — Microprocessor MCQ set 1
> Date: unknown

> For the complete documentation index, see [llms.txt](https://nec-license.gitbook.io/books/llms.txt). Markdown versions of documentation pages are available by appending `.md` to page URLs; this page is available as [Markdown](https://nec-license.gitbook.io/books/2.-digital-logic-and-microprocessor/mcqs/mcqs-on-microprocessor/set-1.md). Agents can also search and read this documentation through its [MCP server](https://nec-license.gitbook.io/books/~gitbook/mcp).

# set-1

### 1. What is the purpose of an instruction register (IR) in a computer system?

1. To hold the address of the next instruction to be executed
2. To hold the current instruction being executed
3. To hold the data being processed by the ALU
4. To hold the results of ALU operations

<details>

<summary>Show me the answer</summary>

**Answer:** 2. To hold the current instruction being executed

**What this question is asking:** What the Instruction Register holds inside the CPU.

**The one fact/formula you need:** IR = Instruction Register: it holds the instruction currently being executed (fetched from memory, then decoded and executed).

**Steps:**
1. Fetch: the instruction travels from memory into the IR.
2. The control unit decodes it FROM the IR.
3. Execution happens on what sits in the IR → option 2.

**Trap:** The PC (program counter) holds the address of the NEXT instruction — the IR holds the CURRENT one. Do not mix them up.

</details>

### 2. What is a control unit in a computer system responsible for?

1. Performing arithmetic and logical operations
2. Storing and retrieving data
3. Coordinating the activities of other computer components
4. Processing data into useful information

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Coordinating the activities of other computer components

**What this question is asking:** The job of the Control Unit (CU).

**The one fact/formula you need:** The CU is the conductor: it decodes instructions and coordinates every other component (ALU, memory, I/O). It never computes anything itself.

**Steps:**
1. Doing arithmetic = the ALU's job (option 1, wrong).
2. Storing/retrieving data = memory's job (option 2, wrong).
3. Coordinating all components → option 3.

**Trap:** "Performing arithmetic" is the classic wrong pick — the CU directs, the ALU calculates.

</details>

### 3. What type of computer organization uses a Harvard architecture?

1. Von Neumann
2. Harvard
3. Princeton
4. RISC

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Harvard

**What this question is asking:** Which computer organization keeps instructions and data in separate memories.

**The one fact/formula you need:** Harvard architecture = physically SEPARATE storage and pathways for instructions and data. Von Neumann = shared memory for both.

**Steps:**
1. Von Neumann/Princeton = one shared memory (wrong here).
2. RISC is a design philosophy (simple instruction set), not a storage organization.
3. Harvard → option 2.

**Trap:** Harvard is used inside microcontrollers/DSPs precisely because split memories let instruction fetch and data access happen at the same time.

</details>

### 4. What is the purpose of a cache in a computer system?

1. To store frequently used data for quick access
2. To store data that is no longer needed
3. To store the results of arithmetic operations
4. To store the instructions being executed

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To store frequently used data for quick access

**What this question is asking:** Why a cache exists.

**The one fact/formula you need:** Cache = a small, very fast memory holding COPIES of frequently used data, so the CPU avoids slow trips to main memory.

**Steps:**
1. Fast memory is expensive and small → it can only hold the "hot" data.
2. Purpose: cut the average access time.
3. Store frequently used data for quick access → option 1.

**Trap:** Cache holds temporary copies, not permanent storage — the original data stays in RAM.

</details>

### 5. What is an embedded system?

1. A computer system designed for use in automobiles
2. A computer system designed for use in space missions
3. A computer system integrated into a device to perform specific tasks
4. A computer system designed for use in scientific experiments

<details>

<summary>Show me the answer</summary>

**Answer:** 3. A computer system integrated into a device to perform specific tasks

**What this question is asking:** The definition of an embedded system.

**The one fact/formula you need:** Embedded system = a computer built INTO a larger device to do one dedicated job (microwave controller, car ABS, thermostat).

**Steps:**
1. Options 1, 2, 4 describe narrow uses of general-purpose computers — not the definition.
2. "Embedded" means integrated into another device with a specific task.
3. Option 3.

**Trap:** Embedded is not about an industry (cars/space/science) — it is about being built into something else.

</details>

### 6. What is the purpose of a microcontroller in an embedded system?

1. To control the flow of data in the system
2. To perform arithmetic and logical operations
3. To coordinate the activities of other embedded system components
4. To process data into useful information

<details>

<summary>Show me the answer</summary>

**Answer:** 3. To coordinate the activities of other embedded system components

**What this question is asking:** The role of a microcontroller in an embedded system.

**The one fact/formula you need:** A microcontroller = CPU + RAM + ROM + I/O all on ONE chip; its purpose is to control and coordinate the device it lives in.

**Steps:**
1. It does contain an ALU, but that is an internal feature, not its purpose.
2. Its purpose is orchestrating the whole embedded system.
3. Coordinating other components → option 3.

**Trap:** "To perform arithmetic" describes the internal ALU — the microcontroller's job is being the system's brain.

</details>

### 7. What is the difference between an embedded system and a general-purpose computer?

1. An embedded system is designed for a specific task, while a general-purpose computer is not
2. A general-purpose computer has a larger memory than an embedded system
3. An embedded system has a faster processing speed than a general-purpose computer
4. A general-purpose computer has more input/output devices than an embedded system

<details>

<summary>Show me the answer</summary>

**Answer:** 1. An embedded system is designed for a specific task, while a general-purpose computer is not

**What this question is asking:** The defining difference between an embedded system and a general-purpose computer.

**The one fact/formula you need:** Embedded = designed for ONE specific task; general-purpose = designed to handle many different tasks.

**Steps:**
1. Memory size, speed and I/O count vary case by case — none is the defining line (options 2–4).
2. The real dividing line is PURPOSE: dedicated vs flexible.
3. Option 1.

**Trap:** Options 2–4 are "sometimes true" comparisons; the definition is task dedication.

</details>

### 8. What is the purpose of an interrupt in a computer system?

1. To stop the current instruction from being executed
2. To start the execution of a new instruction
3. To store the results of arithmetic operations
4. To store the instructions being executed

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To stop the current instruction from being executed

**What this question is asking:** What an interrupt does to the processor.

**The one fact/formula you need:** An interrupt is a signal that PAUSES the running program so an urgent event can be handled, then resumes it afterwards.

**Steps:**
1. An event needs immediate attention (e.g. key pressed).
2. The CPU stops the current instruction, saves its state, runs the handler.
3. After the handler, normal execution resumes → option 1.

**Trap:** An interrupt does NOT terminate the program — it pauses and resumes.

</details>

### 9. What is the difference between a hard real-time system and a soft real-time system?

1. A hard real-time system has more stringent timing requirements than a soft real-time system
2. A soft real-time system has more stringent timing requirements than a hard real-time system
3. A hard real-time system is used in embedded systems, while a soft real-time system is not
4. A soft real-time system is used in embedded systems, while a hard real-time system is not

<details>

<summary>Show me the answer</summary>

**Answer:** 1. A hard real-time system has more stringent timing requirements than a soft real-time system

**What this question is asking:** How hard and soft real-time systems differ.

**The one fact/formula you need:** Hard real-time: missing a deadline = catastrophic failure (airbag). Soft real-time: missing a deadline just degrades quality (video buffering).

**Steps:**
1. Hard = strict, deadlines must NEVER be missed.
2. Soft = occasional misses are tolerated.
3. Hard has more stringent timing → option 1.

**Trap:** BOTH are used in embedded systems (options 3–4 are false) — the difference is timing strictness, not application.

</details>

### 10. What is the purpose of a timer in an embedded system?

1. To measure the amount of time that has elapsed
2. To coordinate the activities of other embedded system components
3. To perform arithmetic and logical operations
4. To process data into useful information

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To measure the amount of time that has elapsed

**What this question is asking:** What a timer does in an embedded system.

**The one fact/formula you need:** A timer counts clock pulses to measure elapsed time, create exact delays, and trigger events at set times.

**Steps:**
1. Timing is its domain: measuring, delaying, scheduling.
2. Coordinating components = microcontroller's job; arithmetic = ALU's job.
3. Measure elapsed time → option 1.

**Trap:** The watchdog timer (next question) is built FROM a timer but adds crash recovery — a plain timer just measures time.

</details>

### 11. What is the difference between a microprocessor and a microcontroller?

1. A microprocessor is used in general-purpose computers, while a microcontroller is used in embedded systems
2. A microcontroller is used in general-purpose computers, while a microprocessor is used in embedded systems
3. A microprocessor has more processing power than a microcontroller
4. A microcontroller has more processing power than a microprocessor

<details>

<summary>Show me the answer</summary>

**Answer:** 1. A microprocessor is used in general-purpose computers, while a microcontroller is used in embedded systems

**What this question is asking:** The standard distinction between a microprocessor and a microcontroller.

**The one fact/formula you need:** Microprocessor = CPU only; needs external RAM, ROM and I/O chips (used in general-purpose computers). Microcontroller = CPU + memory + I/O on one chip (used in embedded systems).

**Steps:**
1. Microprocessor needs outside components → general-purpose machines.
2. Microcontroller is self-contained → dedicated control jobs.
3. Option 1.

**Trap:** Options 3–4 (which has more power) are not the defining difference — INTEGRATION is.

</details>

### 12. What is the purpose of a watchdog timer in an embedded system?

1. To monitor the performance of the system and reset it if necessary
2. To measure the amount of time that has elapsed
3. To coordinate the activities of other embedded system components
4. To process data into useful information

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To monitor the performance of the system and reset it if necessary

**What this question is asking:** What a watchdog timer does.

**The one fact/formula you need:** Watchdog = a countdown timer the program must keep "kicking"; if the program crashes or hangs, the countdown runs out and the watchdog resets the system.

**Steps:**
1. Healthy software resets the watchdog periodically.
2. Crash/hang → no reset → timer expires.
3. Watchdog reboots the system → monitor + recover → option 1.

**Trap:** It exists to rescue frozen systems — not to measure elapsed time (that is the plain timer, two questions back).

</details>

### 13. What is the purpose of an ADC (analog-to-digital converter) in an embedded system?

1. To convert analog signals into digital signals for processing by the system
2. To convert digital signals into analog signals for output by the system
3. To store the results of arithmetic operations
4. To store the instructions being executed

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To convert analog signals into digital signals for processing by the system

**What this question is asking:** What an analog-to-digital converter does.

**The one fact/formula you need:** ADC takes CONTINUOUS analog values (temperature, speed from sensors) and turns them into DIGITAL numbers the processor can use.

**Steps:**
1. The "A→D" in the name gives the direction: Analog in, Digital out.
2. Sensors produce analog; the CPU processes digital.
3. Option 1.

**Trap:** Option 2 is the DAC (Digital-to-Analog) — the exact reverse. Read the name's direction carefully.

</details>

### 14. What is the purpose of a DMA (direct memory access) controller in a computer system?

1. To allow direct transfer of data between memory and I/O devices
2. To monitor the performance of the system and reset it if necessary
3. To convert analog signals into digital signals for processing by the system
4. To store the results of arithmetic operations

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To allow direct transfer of data between memory and I/O devices

**What this question is asking:** Why a DMA controller exists.

**The one fact/formula you need:** DMA = hardware that moves large blocks of data between memory and I/O WITHOUT the CPU copying each item.

**Steps:**
1. Without DMA, the CPU copies every byte itself — wasted cycles.
2. DMA takes over the bus and copies data directly.
3. Direct memory↔I/O transfer → option 1.

**Trap:** DMA frees the CPU but the CPU still initiates the transfer — DMA assists, it does not replace.

</details>

### 15. What is the purpose of a bus in a computer system?

1. To provide a communication path between the different components of the system
2. To store the results of arithmetic operations
3. To store the instructions being executed
4. To monitor the performance of the system and reset it if necessary

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To provide a communication path between the different components of the system

**What this question is asking:** The role of a bus.

**The one fact/formula you need:** A bus = a group of wires (lines) that carries data, addresses and control signals between components.

**Steps:**
1. A bus is a PATH, not storage (options 2–4 are storage/monitoring jobs).
2. It connects CPU, memory and I/O.
3. Communication path → option 1.

**Trap:** Bus = the roads; registers/cache/RAM = the warehouses.

</details>

### 16. What is the difference between a serial bus and a parallel bus?

1. A serial bus transfers data one bit at a time, while a parallel bus transfers multiple bits at once
2. A parallel bus transfers data one bit at a time, while a serial bus transfers multiple bits at once
3. A serial bus is faster than a parallel bus
4. A parallel bus is faster than a serial bus

<details>

<summary>Show me the answer</summary>

**Answer:** 1. A serial bus transfers data one bit at a time, while a parallel bus transfers multiple bits at once

**What this question is asking:** The defining difference between serial and parallel buses.

**The one fact/formula you need:** Serial = one line, bits go ONE AT A TIME (USB). Parallel = multiple lines, several bits go AT ONCE.

**Steps:**
1. "Serial" = one after another.
2. "Parallel" = all together.
3. Option 1.

**Trap:** Option 2 swaps the two definitions; speed advantages depend on distance — the DEFINITION is bits-at-once vs one-at-a-time.

</details>

### 17. What is the purpose of a multiplexer (MUX) in a computer system?

1. To select one of multiple input signals for output
2. To monitor the performance of the system and reset it if necessary
3. To store the results of arithmetic operations
4. To store the instructions being executed

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To select one of multiple input signals for output

**What this question is asking:** What a multiplexer (MUX) does.

**The one fact/formula you need:** MUX = many inputs → ONE output; select lines choose which input gets through (like a gear selector).

**Steps:**
1. Inputs: several sources. Output: a single line.
2. A selector picks one input to forward.
3. Select one of multiple inputs → option 1.

**Trap:** The DEMUX (next question) runs the OPPOSITE way — one input to many outputs. "Multi-" = many in, one out.

</details>

### 18. What is the purpose of a demultiplexer (DEMUX) in a computer system?

1. To distribute a single input signal to multiple outputs
2. To monitor the performance of the system and reset it if necessary
3. To store the results of arithmetic operations
4. To store the instructions being executed

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To distribute a single input signal to multiple outputs

**What this question is asking:** What a demultiplexer (DEMUX) does.

**The one fact/formula you need:** DEMUX = ONE input routed to one of MANY outputs — the exact mirror of a MUX.

**Steps:**
1. Single input arrives.
2. Select lines direct it to one output line.
3. Distribute one input to multiple outputs → option 1.

**Trap:** The "de-" means reversal: MUX = many→one, DEMUX = one→many.

</details>

### 19. What is the purpose of a decoder in a computer system?

1. To translate binary code into a form that can be executed by the system
2. To monitor the performance of the system and reset it if necessary
3. To store the results of arithmetic operations
4. To store the instructions being executed

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To translate binary code into a form that can be executed by the system

**What this question is asking:** What a decoder does.

**The one fact/formula you need:** Decoder = converts an n-bit binary code into one active output line out of 2ⁿ (code translation), used for address decoding and instruction decoding.

**Steps:**
1. Input: binary code word. Output: exactly one line lights up.
2. It translates codes into usable forms.
3. Option 1.

**Trap:** A decoder STORES nothing (options 3–4 are storage) — it TRANSLATES.

</details>

### 20. What is the purpose of a ROM (read-only memory) in a computer system?

1. To store data that cannot be changed
2. To store data that can be changed
3. To store the results of arithmetic operations
4. To store the instructions being executed

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To store data that cannot be changed

**What this question is asking:** What read-only memory is for.

**The one fact/formula you need:** ROM = non-volatile memory whose contents are fixed at manufacture; it holds firmware/boot code (like the BIOS) that must never change.

**Steps:**
1. "Read-Only" = normal operation cannot write to it.
2. It survives power-off, so it keeps permanent startup code.
3. Store data that cannot be changed → option 1.

**Trap:** Option 2 describes RAM — changeable, volatile. ROM is written only during manufacturing (or by special procedures).

</details>

### 21. What is the function of an Arithmetic and Logic Unit (ALU)?

1. To perform arithmetic and logical operations on data
2. To store data
3. To process data into useful information
4. To coordinate the activities of other computer components

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To perform arithmetic and logical operations on data

**What this question is asking:** What the ALU does.

**The one fact/formula you need:** ALU = the CPU's calculation engine: arithmetic (+, −, ×, ÷) and logic (AND, OR, NOT, XOR) on binary data.

**Steps:**
1. Arithmetic operations → ALU.
2. Logical operations → ALU.
3. Option 1.

**Trap:** Storing = memory's job; coordinating = control unit's job; the ALU only CALCULATES.

</details>

### 22. What is an instruction format in a computer system?

1. The format in which instructions are stored in memory
2. The format in which data is stored in memory
3. The format in which results of arithmetic operations are stored in memory
4. The format in which addresses are stored in memory

<details>

<summary>Show me the answer</summary>

**Answer:** 1. The format in which instructions are stored in memory

**What this question is asking:** What "instruction format" means.

**The one fact/formula you need:** Instruction format = the bit layout of an instruction: an opcode field (what to do) plus operand field(s) (what to do it to).

**Steps:**
1. The subject is INSTRUCTIONS — not data, results, or addresses (options 2–4).
2. Format = how an instruction is encoded/stored in memory.
3. Option 1.

**Trap:** Every wrong option changes the SUBJECT word; only option 1 keeps "instructions".

</details>

### 23. What is an addressing mode in a computer system?

1. The way in which memory addresses are generated to access data
2. The way in which data is stored in memory
3. The way in which results of arithmetic operations are stored in memory
4. The way in which instructions are stored in memory

<details>

<summary>Show me the answer</summary>

**Answer:** 1. The way in which memory addresses are generated to access data

**What this question is asking:** What "addressing mode" means.

**The one fact/formula you need:** Addressing mode = the METHOD by which the CPU finds/calculates the operand's memory address (immediate, direct, indirect, register, indexed...).

**Steps:**
1. The subject is address GENERATION — not storing data or results.
2. Modes define how the effective address is produced.
3. Option 1.

**Trap:** An addressing mode answers "WHERE is the operand?", not "how is data kept?".

</details>

### 24. What is the purpose of a data transfer instruction in a computer system?

1. To transfer data from one location to another
2. To perform arithmetic and logical operations on data
3. To process data into useful information
4. To coordinate the activities of other computer components

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To transfer data from one location to another

**What this question is asking:** What data transfer instructions do.

**The one fact/formula you need:** Data transfer instructions (LOAD, STORE, MOV) MOVE data between registers, memory and I/O — values are not changed.

**Steps:**
1. "Transfer" = movement from place to place.
2. No arithmetic happens here.
3. Option 1.

**Trap:** Data MANIPULATION instructions (arithmetic/logic) are the other class — that is the next question.

</details>

### 25. What is the purpose of a data manipulation instruction in a computer system?

1. To manipulate data in memory
2. To transfer data from one location to another
3. To perform arithmetic and logical operations on data
4. To process data into useful information

<details>

<summary>Show me the answer</summary>

**Answer:** 3. To perform arithmetic and logical operations on data

**What this question is asking:** What data manipulation instructions do.

**The one fact/formula you need:** Data manipulation = arithmetic (ADD, SUB...) and logical (AND, OR, NOT...) operations performed on data values by the ALU.

**Steps:**
1. "Manipulate" means change/operate on the VALUE.
2. Arithmetic + logic operations.
3. Option 3.

**Trap:** Option 2 (transfer data) is the movement class — manipulation CHANGES values.

</details>

### 26. What is the difference between a load instruction and a store instruction in a computer system?

1. A load instruction transfers data from memory to a register, while a store instruction transfers data from a register to memory
2. A store instruction transfers data from memory to a register, while a load instruction transfers data from a register to memory
3. A load instruction performs arithmetic operations on data, while a store instruction does not
4. A store instruction performs arithmetic operations on data, while a load instruction does not

<details>

<summary>Show me the answer</summary>

**Answer:** 1. A load instruction transfers data from memory to a register, while a store instruction transfers data from a register to memory

**What this question is asking:** The directions of LOAD vs STORE.

**The one fact/formula you need:** LOAD = memory → register (bring data INTO the CPU). STORE = register → memory (send data OUT to memory).

**Steps:**
1. LOAD fetches a value from a memory address into a register.
2. STORE writes a register's value back into memory.
3. Option 1.

**Trap:** Option 2 swaps the directions — remember: you LOAD data into the computer, you STORE data away.

</details>

### 27. What is an immediate addressing mode?

1. The mode in which an immediate value is used as an operand
2. The mode in which a memory address is used as an operand
3. The mode in which a register is used as an operand
4. The mode in which a constant value is used as an operand

<details>

<summary>Show me the answer</summary>

**Answer:** 1. The mode in which an immediate value is used as an operand

**What this question is asking:** What immediate addressing mode means.

**The one fact/formula you need:** Immediate mode: the operand is written DIRECTLY inside the instruction (e.g. ADD #5) — no memory lookup needed.

**Steps:**
1. The value sits right in the instruction itself.
2. The CPU uses it as-is as the operand.
3. Option 1.

**Trap:** Option 4 sounds similar, but the mode's NAME is "immediate" and its definition is "operand inside the instruction"; options 2–3 describe direct/register modes.

</details>

### 28. What is a register indirect addressing mode?

1. The mode in which an immediate value is used as an operand
2. The mode in which a memory address is used as an operand
3. The mode in which a register is used to hold the memory address of the operand
4. The mode in which a constant value is used as an operand

<details>

<summary>Show me the answer</summary>

**Answer:** 3. The mode in which a register is used to hold the memory address of the operand

**What this question is asking:** What register indirect addressing means.

**The one fact/formula you need:** The register holds the ADDRESS (a pointer) of the operand — the CPU must read the register, then go to that address to get the data.

**Steps:**
1. Register contents = where the data lives, not the data itself.
2. "Indirect" = going through an intermediate location.
3. Register holds the memory address → option 3.

**Trap:** In plain register addressing the register's contents ARE the operand; here they are only a pointer.

</details>

### 29. What is a base relative addressing mode?

1. The mode in which a register is used as a base address and an offset is added to access the operand
2. The mode in which a memory address is used as a base address and an immediate value is added to access the operand
3. The mode in which a register is used as a base address and another register is used as an offset to access the operand
4. The mode in which an immediate value is used as a base address and another register is used as an offset to access the operand

<details>

<summary>Show me the answer</summary>

**Answer:** 1. The mode in which a register is used as a base address and an offset is added to access the operand

**What this question is asking:** What base-relative addressing means.

**The one fact/formula you need:** Effective address = base register + offset. The base register holds a starting address; the offset picks the item inside that region.

**Steps:**
1. Base register = the start of a data region.
2. Add the offset to reach the exact operand.
3. Option 1.

**Trap:** The offset here is ADDED to a register base — options 2–4 use memory addresses or immediates as the base, which is not this mode's definition.

</details>

### 30. What is an indexed addressing mode?

1. The mode in which a register is used as an index to access the operand in memory
2. The mode in which a memory address is used as an index to access the operand in memory
3. The mode in which an immediate value is used as an index to access the operand in memory
4. The mode in which a constant value is used as an index to access the operand in memory

<details>

<summary>Show me the answer</summary>

**Answer:** 1. The mode in which a register is used as an index to access the operand in memory

**What this question is asking:** What indexed addressing means.

**The one fact/formula you need:** An INDEX register supplies a number added to a base address — perfect for arrays: address = base + index × element size.

**Steps:**
1. The register acts as an index counter.
2. It is added to a base to locate the operand in memory.
3. Register as index → option 1.

**Trap:** The index is a REGISTER (option 1), not a memory address or constant (options 2–4).

</details>

### 31. What is a stack addressing mode?

1. The mode in which data is stored and retrieved from a stack in memory
2. The mode in which data is stored and retrieved from a queue in memory
3. The mode in which data is stored and retrieved from a linked list in memory
4. The mode in which data is stored and retrieved from a tree in memory

<details>

<summary>Show me the answer</summary>

**Answer:** 1. The mode in which data is stored and retrieved from a stack in memory

**What this question is asking:** What stack addressing means.

**The one fact/formula you need:** Stack addressing = LIFO (Last-In, First-Out) storage: PUSH adds, POP removes; the stack pointer (SP) always marks the top. Used for calls and local variables.

**Steps:**
1. The structure is a stack — LIFO.
2. SP tracks the top; push/pop move data.
3. Option 1.

**Trap:** Queue (FIFO), linked list and tree are different structures — stack addressing means LIFO only.

</details>

### 32. What is the purpose of a rotate instruction in a computer system?

1. To rotate the bits of a data value to the left or right
2. To perform arithmetic and logical operations on data
3. To transfer data from one location to another
4. To process data into useful information

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To rotate the bits of a data value to the left or right

**What this question is asking:** What a rotate instruction does.

**The one fact/formula you need:** Rotate = circular shift: bits pushed out one end re-enter at the OTHER end — no bit is ever lost.

**Steps:**
1. Bits move left or right, one position.
2. The bit shifted out wraps around to the opposite end.
3. Option 1.

**Trap:** Rotate KEEPS every bit (it wraps); a SHIFT loses bits — compare with the next question.

</details>

### 33. What is the purpose of a shift instruction in a computer system?

1. To shift the bits of a data value to the left or right
2. To perform arithmetic and logical operations on data
3. To transfer data from one location to another
4. To process data into useful information

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To shift the bits of a data value to the left or right

**What this question is asking:** What a shift instruction does.

**The one fact/formula you need:** Shift = move all bits left or right; the bit shifted out is DISCARDED and a 0 is shifted in. Left shift ≈ ×2, right shift ≈ ÷2.

**Steps:**
1. Bits move in one direction.
2. Lost bit replaced by 0.
3. Useful for ×2 / ÷2 by powers of two → option 1.

**Trap:** Shifting LOSES the shifted-out bit; rotating (previous question) wraps it back instead.

</details>

### 34. What is the purpose of a compare instruction in a computer system?

1. To compare two values and set flags accordingly
2. To perform arithmetic and logical operations on data
3. To transfer data from one location to another
4. To process data into useful information

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To compare two values and set flags accordingly

**What this question is asking:** What a COMPARE instruction does.

**The one fact/formula you need:** COMP compares two values by subtracting internally, then THROWS AWAY the result — it only updates the status flags (zero, carry, sign).

**Steps:**
1. Subtract internally to find the relationship.
2. Set condition flags from the outcome.
3. No stored result — flags only → option 1.

**Trap:** Compare changes NO data — the whole point is setting flags for a conditional branch that follows.

</details>

### 35. What is the purpose of a branch instruction in a computer system?

1. To change the flow of execution to a different instruction
2. To perform arithmetic and logical operations on data
3. To transfer data from one location to another
4. To process data into useful information

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To change the flow of execution to a different instruction

**What this question is asking:** What a branch instruction does.

**The one fact/formula you need:** A branch changes the program counter (PC) to jump elsewhere — conditional (jump only if flags say so) or unconditional.

**Steps:**
1. The PC decides which instruction runs next.
2. A branch rewrites that decision.
3. Change the flow of execution → option 1.

**Trap:** Branches build loops and if-statements — this is control flow, not data movement.

</details>

### 36. What is the purpose of a jump instruction in a computer system?

1. To change the flow of execution to a different instruction
2. To perform arithmetic and logical operations on data
3. To transfer data from one location to another
4. To process data into useful information

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To change the flow of execution to a different instruction

**What this question is asking:** What a jump instruction does.

**The one fact/formula you need:** Jump = unconditional transfer of control: PC ← target address; execution simply continues from there.

**Steps:**
1. The target address is loaded into the PC.
2. The next instruction fetched is the target.
3. Change the flow of execution → option 1.

**Trap:** Nearly identical to branch (previous question) — the difference is a jump ALWAYS happens, while a branch may check conditions first.

</details>

### 37. What is the purpose of a call instruction in a computer system?

1. To call a subroutine and save the return address
2. To perform arithmetic and logical operations on data
3. To transfer data from one location to another
4. To process data into useful information

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To call a subroutine and save the return address

**What this question is asking:** What a CALL instruction does.

**The one fact/formula you need:** CALL jumps to a subroutine AND pushes the return address (address of the next instruction after the call) onto the stack, so RET can find the way back.

**Steps:**
1. Save the return address (push to stack).
2. Jump to the subroutine's first instruction.
3. Option 1.

**Trap:** A jump just goes there and forgets; only a CALL remembers WHERE TO COME BACK.

</details>

### 38. What is the purpose of a return instruction in a computer system?

1. To return from a subroutine to the instruction after the call
2. To perform arithmetic and logical operations on data
3. To transfer data from one location to another
4. To process data into useful information

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To return from a subroutine to the instruction after the call

**What this question is asking:** What a RETURN instruction does.

**The one fact/formula you need:** RET pops the saved return address off the stack and loads it into the PC — resuming execution exactly after the CALL.

**Steps:**
1. Pop the return address saved by CALL.
2. PC ← that address.
3. Execution resumes after the call → option 1.

**Trap:** RETURN undoes a CALL — they are a pair; jumping to an arbitrary place is the jump instruction's job.

</details>

### 39. What is the purpose of a load effective address (LEA) instruction in a computer system?

1. To compute the effective address of an operand and store it in a register
2. To perform arithmetic and logical operations on data
3. To transfer data from one location to another
4. To process data into useful information

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To compute the effective address of an operand and store it in a register

**What this question is asking:** What the LEA instruction does.

**The one fact/formula you need:** LEA (Load Effective Address) computes the operand's ADDRESS from the addressing expression and puts that ADDRESS in a register — it never fetches the data itself.

**Steps:**
1. Work out the effective address (base + offset etc.).
2. Store the address value, not the data at it.
3. Option 1.

**Trap:** LEA stores WHERE the data lives; LOAD fetches the data itself — opposite jobs from similar names.

</details>

### 40. What is the purpose of a clear instruction in a computer system?

1. To clear the contents of a register or memory location
2. To perform arithmetic and logical operations on data
3. To transfer data from one location to another
4. To process data into useful information

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To clear the contents of a register or memory location

**What this question is asking:** What a CLEAR instruction does.

**The one fact/formula you need:** CLEAR (CLR) sets a register or memory location to ZERO — used to initialize variables and reset flags.

**Steps:**
1. Target: a register or memory location.
2. New contents: all 0s.
3. Option 1.

**Trap:** Clear ZEROES things out; it does not move, compare or calculate.

</details>

### 41. What is the purpose of a memory hierarchy?

1. To ensure that data is stored in a single location for easy retrieval
2. To provide a range of storage options to balance speed and cost
3. To limit the amount of data that can be stored at any one time
4. To prevent unauthorized access to data

<details>

<summary>Show me the answer</summary>

**Answer:** 2. To provide a range of storage options to balance speed and cost

**What this question is asking:** Why computers use a memory hierarchy.

**The one fact/formula you need:** Hierarchy = registers → cache → RAM → disk: small/fast/expensive at the top, big/slow/cheap at the bottom. Combining them gives "fast AND large" at a reasonable price.

**Steps:**
1. Fast memory is costly and small; slow memory is cheap and huge.
2. Each level keeps the hot data of the level below.
3. Balance speed and cost → option 2.

**Trap:** Data is NOT kept in a single location (option 1) — that is exactly what the hierarchy avoids.

</details>

### 42. Which of the following is an example of internal memory?

1. Hard disk
2. CD-ROM
3. RAM
4. USB flash drive

<details>

<summary>Show me the answer</summary>

**Answer:** 3. RAM

**What this question is asking:** Which option is internal (CPU-direct) memory.

**The one fact/formula you need:** Internal memory = directly accessible by the CPU: registers, cache, RAM. External = hard disk, CD-ROM, USB drive, tape.

**Steps:**
1. Hard disk, CD-ROM and USB flash drive = external storage (options 1, 2, 4).
2. RAM sits on the CPU's memory bus.
3. RAM → option 3.

**Trap:** "Internal" means on the CPU's memory bus — portable/secondary storage is always external.

</details>

### 43. Which of the following is an example of external memory?

1. Cache memory
2. Magnetic tape
3. Registers
4. Virtual memory

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Magnetic tape

**What this question is asking:** Which option is external memory.

**The one fact/formula you need:** External memory = secondary storage reached through I/O operations: tape, hard disks, CD-ROMs, USB drives.

**Steps:**
1. Cache and registers are internal (inside/at the CPU) — options 1, 3.
2. Virtual memory is a technique (using disk to extend RAM), not a physical device — option 4.
3. Magnetic tape = real secondary storage → option 2.

**Trap:** Virtual memory is the tricky option — it is an OS/hardware trick, not a storage device you can buy.

</details>

### 44. What is the purpose of cache memory?

1. To provide additional storage for the operating system
2. To store frequently accessed data for faster access
3. To protect data from unauthorized access
4. To provide backup storage in case of a system failure

<details>

<summary>Show me the answer</summary>

**Answer:** 2. To store frequently accessed data for faster access

**What this question is asking:** The purpose of cache memory.

**The one fact/formula you need:** Cache holds COPIES of frequently used data and instructions close to the CPU, so most accesses never wait for slow RAM.

**Steps:**
1. Small, fast memory near the CPU.
2. Keeps the "hot" data ready.
3. Faster access to frequent data → option 2.

**Trap:** Cache is not for OS storage, protection or backup — its only job is SPEED.

</details>

### 45. Which of the following is true about cache memory?

1. It is larger in size than RAM
2. It is slower than main memory
3. It is located closer to the CPU than main memory
4. It has a longer access time than main memory

<details>

<summary>Show me the answer</summary>

**Answer:** 3. It is located closer to the CPU than main memory

**What this question is asking:** Which statement about cache memory is true.

**The one fact/formula you need:** Cache is SMALLER than RAM, FASTER than RAM, and physically CLOSER to the CPU.

**Steps:**
1. "Larger than RAM"? False — cache is tiny.
2. "Slower than main memory"? False — cache is faster.
3. "Longer access time"? False — shorter. Closer to CPU? TRUE → option 3.

**Trap:** Three options are exact opposites of the truth — check each claim against small/fast/close.

</details>

### 46. Which type of cache memory is integrated into the CPU?

1. Level 1 (L1) cache
2. Level 2 (L2) cache
3. Level 3 (L3) cache
4. Virtual cache

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Level 1 (L1) cache

**What this question is asking:** Which cache level lives inside the CPU.

**The one fact/formula you need:** L1 = fastest, smallest, inside the CPU core; L2 and L3 are bigger and slower (L3 is often shared by all cores).

**Steps:**
1. Levels go L1 → L2 → L3: each bigger and slower.
2. The one integrated in the CPU itself is L1.
3. Option 1.

**Trap:** "Largest" is the opposite question (next one, answer L3) — the CPU-integrated one is the smallest, L1.

</details>

### 47. Which type of cache memory is the largest in size?

1. Level 1 (L1) cache
2. Level 2 (L2) cache
3. Level 3 (L3) cache
4. Virtual cache

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Level 3 (L3) cache

**What this question is asking:** Which cache level has the biggest capacity.

**The one fact/formula you need:** Cache sizes grow with level number: L1 < L2 < L3; L3 is the largest and usually shared between cores.

**Steps:**
1. Order by size: L1 smallest, L3 largest.
2. Largest = L3.
3. Option 3.

**Trap:** Mirror of the previous question — L1 is smallest/fastest, L3 is largest/slowest among caches.

</details>

### 48. Which type of memory is used to provide a bridge between main memory and secondary storage devices?

1. Virtual memory
2. Cache memory
3. Flash memory
4. Magnetic memory

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Virtual memory

**What this question is asking:** What makes RAM appear bigger by using disk storage.

**The one fact/formula you need:** Virtual memory = OS + hardware technique using secondary storage as an extension of RAM — pages of RAM swap to/from disk.

**Steps:**
1. The pair in the question: MAIN MEMORY ↔ SECONDARY STORAGE.
2. Cache bridges CPU ↔ RAM (different pair).
3. Virtual memory → option 1.

**Trap:** Match the pair: cache = CPU-RAM speed bridge; virtual memory = RAM-disk capacity bridge.

</details>

### 49. Which of the following is an advantage of using virtual memory?

1. It reduces the amount of main memory required
2. It improves the access time of data
3. It allows multiple programs to run simultaneously
4. It provides faster data transfer rates

<details>

<summary>Show me the answer</summary>

**Answer:** 3. It allows multiple programs to run simultaneously

**What this question is asking:** The advantage of virtual memory.

**The one fact/formula you need:** Each program gets its OWN virtual address space — programs are isolated from each other and can run at the same time (multitasking).

**Steps:**
1. "Improves access time"? False — disk backing is slower than RAM.
2. "Reduces main memory required"? Not the standard advantage.
3. Separate address spaces → several programs at once → option 3.

**Trap:** Virtual memory does not make anything faster — it enables isolation and multitasking.

</details>

### 50. What is the role of a memory controller?

1. To store data in the CPU cache
2. To manage the transfer of data between main memory and the CPU
3. To provide a backup of data in case of a system failure
4. To prevent unauthorized access to data

<details>

<summary>Show me the answer</summary>

**Answer:** 2. To manage the transfer of data between main memory and the CPU

**What this question is asking:** The job of the memory controller.

**The one fact/formula you need:** Memory controller = the traffic manager between CPU and RAM: it accepts memory requests, manages timing, and moves the data.

**Steps:**
1. It does not store data itself (option 1 wrong).
2. It manages the CPU ↔ main-memory transfer.
3. Option 2.

**Trap:** The memory controller manages TRAFFIC — the data actually lives in the RAM chips it talks to.

</details>
