> Source: https://nec-license.gitbook.io/books/4.-computer-organization-and-embedded-system/mcqs/set-2.md
> What: Computer book ch.4 — Computer organization MCQ set 2
> Date: unknown

> For the complete documentation index, see [llms.txt](https://nec-license.gitbook.io/books/llms.txt). Markdown versions of documentation pages are available by appending `.md` to page URLs; this page is available as [Markdown](https://nec-license.gitbook.io/books/4.-computer-organization-and-embedded-system/mcqs/set-2.md). Agents can also search and read this documentation through its [MCP server](https://nec-license.gitbook.io/books/~gitbook/mcp).

# set-2

#### 51. Hardwired control unit is implemented by:

1. Software routines
2. Stacks
3. Logic circuits
4. Registers

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Logic circuits

**What this question is asking:** How a hardwired control unit is built.

**The one fact/formula you need:** Hardwired control = control signals generated directly by LOGIC CIRCUITS (gates), as opposed to micro-programmed control which reads microinstructions from memory.

**Steps:**
1. The signals come from fixed electronic circuitry, not from stored software.
2. That makes hardwired control fast but inflexible.
3. Logic circuits → option 3.

**Trap:** Software routines describe the MICRO-programmed unit — two opposite designs; match the design to its implementation.

</details>

#### 52. Control unit operation is performed:

1. Hardwired control only
2. Micro program control only
3. Hardwired or micro program control
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Hardwired or micro program control

**What this question is asking:** Which implementation(s) can realize a control unit.

**The one fact/formula you need:** A control unit can be built EITHER hardwired (logic circuits) OR micro-programmed (microinstructions in control memory).

**Steps:**
1. Hardwired: fast, fixed — built from gates.
2. Micro-programmed: flexible, slower — read from memory.
3. Both are valid designs → option 3.

**Trap:** Neither one alone is the answer — the exam point is that both approaches exist.

</details>

#### 53. Micro instructions are stored in the:

1. Internal storage
2. Cache
3. External storage
4. Control memory

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Control memory

**What this question is asking:** Where microinstructions are stored.

**The one fact/formula you need:** Control memory — the control unit's own private memory that holds the microprogram.

**Steps:**
1. Microinstructions are the CU's internal code, not user programs.
2. They live in control memory inside the control unit → option 4.

**Trap:** Cache and external storage belong to the SYSTEM memory hierarchy — this memory belongs to the control unit itself.

</details>

#### 54. The registers are essential to instruction execution:

1. Program counter
2. Memory buffer register
3. Instruction register
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Which registers matter for instruction execution.

**The one fact/formula you need:** PC (address of next instruction), MBR (buffers data going to/from memory) and IR (holds the current instruction) are ALL essential.

**Steps:**
1. PC keeps the pipeline of addresses moving.
2. MBR shuttles data between bus and CPU.
3. IR holds the instruction being executed.
4. All three are indispensable → option 4.

**Trap:** Don't pick just the program counter — the fetch-execute cycle needs all three registers.

</details>

#### 55. In immediate addressing the operand is placed:

1. In the CPU register
2. After op-code in the instruction
3. In the memory
4. In the stack

<details>

<summary>Show me the answer</summary>

**Answer:** 2. After op-code in the instruction

**What this question is asking:** Where the operand lives in immediate addressing.

**The one fact/formula you need:** Immediate addressing embeds the operand INSIDE the instruction, right after the op-code — no memory access needed.

**Steps:**
1. The instruction looks like: OPCODE OPERAND.
2. "Immediate" literally means the value comes immediately after the op-code.
3. → option 2.

**Trap:** The operand never goes to memory or a register in this mode — it travels inside the instruction itself.

</details>

#### 56. The most common addressing technique employed by a CPU is:

1. Immediate
2. Indirect
3. Direct
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Which addressing technique a CPU uses most commonly, per the book's key.

**The one fact/formula you need:** CPUs mix several addressing modes — immediate, direct and indirect are all used routinely depending on the instruction.

**Steps:**
1. Immediate: constants ride inside the instruction.
2. Direct: instruction names a memory address.
3. Indirect: instruction names an address of the address.
4. The book's key: all are commonly employed → option 4.

**Trap:** Some textbooks single out DIRECT as "most common" — this book's key wants "All of the Above"; follow the key.

</details>

#### 57. CPU does not perform the operation:

1. Data transfer
2. Arithmetic operation
3. Logic operation
4. All of the above

> ⚠️ **BROKEN QUESTION — do not memorize the answer.** The stem asks which operation the CPU does NOT perform, yet the CPU performs ALL THREE listed operations (data transfer, arithmetic, logic) — the explanation itself says so, contradicting the keyed "All of the above". The stem was almost certainly meant to ask which operation the CPU DOES perform (then "All of the above" would be correct). Concept tested: **CPU basic operations: data transfer, arithmetic, logic — all performed by the CPU**. Exam tactic: flag in Pass 1; in Pass 2, answer as keyed (4) within 60 seconds and move on.

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Which operations the CPU does NOT perform.

**The one fact/formula you need:** The rule being tested: the CPU's basic operations ARE data transfer, arithmetic and logic — all three are things it DOES.

**Steps:**
1. Data transfer: moves data between registers/memory — the CPU does this.
2. Arithmetic (+, −, ×, ÷) and logic (AND, OR, compare) — the CPU does these too.
3. So no listed operation is something the CPU fails to perform; yet the printed key is "All of the above".
4. The question is broken (see the ⚠️ note above) — the explanation itself contradicts the key; do not memorize it.

**Trap:** The key "All of the above" would claim the CPU does NONE of these — flatly false; flag it and move on within 60 seconds.

</details>

#### 58. Branch instructions are used to:

1. Manipulate numeric data
2. Transfer control
3. Logical data
4. Manage data

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Transfer control

**What this question is asking:** What branch instructions are for.

**The one fact/formula you need:** Branch instructions TRANSFER CONTROL — they jump the program to another address (loops, if-statements compile down to branches).

**Steps:**
1. A branch changes which instruction runs next.
2. It does not manipulate data values or manage storage.
3. Control transfer → option 2.

**Trap:** Branching moves the PC; arithmetic and logic instructions are the ones that handle data.

</details>

#### 59. Arithmetic instructions provide:

1. Data processing capabilities
2. Computational capabilities
3. Data storage capabilities
4. Control capabilities

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Computational capabilities

**What this question is asking:** What arithmetic instructions give the CPU.

**The one fact/formula you need:** Arithmetic instructions = ADD, SUBTRACT, MULTIPLY, DIVIDE — they provide COMPUTATION.

**Steps:**
1. The ALU executes them, doing the actual math.
2. Data storage is memory's job; control is the CU's job.
3. Computational capabilities → option 2.

**Trap:** Option 1 ("data processing") is vague word-play — the precise term is computational.

</details>

#### 60. The ALU of a central processing unit does the essential math work for the computer. What does the control unit do?

1. Communicates its results
2. Activates the output device
3. Monitors the flow of information
4. Control the printer

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Monitors the flow of information

**What this question is asking:** What the control unit does while the ALU does the math.

**The one fact/formula you need:** The control unit MONITORS AND COORDINATES the flow of information — fetching, decoding, timing and steering data through the CPU.

**Steps:**
1. It decides which instruction runs next and when.
2. It routes data between registers, ALU and memory.
3. Monitoring the flow → option 3.

**Trap:** Printing, output devices and printers are I/O hardware — the CU's job is orchestrating the flow, not driving peripherals directly.

</details>

#### 61. Which type of computers use the 8-bit code called EBCDIC?

1. Minicomputers
2. Mainframe
3. Microcomputers
4. Supercomputers

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Mainframe

**What this question is asking:** Which computers use the EBCDIC 8-bit code.

**The one fact/formula you need:** EBCDIC is IBM's character code, used on IBM MAINFRAME computers.

**Steps:**
1. ASCII is the code of PCs and the internet.
2. EBCDIC stayed on IBM's big machines.
3. Mainframe → option 2.

**Trap:** Microcomputers and minicomputers use ASCII — EBCDIC is the mainframe signature.

</details>

#### 62. The ALU of a computer responds to the commands coming from:

1. Primary memory
2. External memory
3. Control section
4. Cache memory

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Control section

**What this question is asking:** Where the ALU gets its commands from.

**The one fact/formula you need:** The ALU obeys the CONTROL UNIT — the control section decodes instructions and tells the ALU what to compute.

**Steps:**
1. Memory only stores; it does not command the ALU.
2. The control section (control unit) issues the operation commands.
3. → option 3.

**Trap:** The ALU is the worker, the control unit is the boss — commands flow from CU to ALU.

</details>

#### 63. The microprocessor of a computer cannot operate on any information if that information is not in its:

1. Secondary storage
2. ALU
3. Main storage
4. Logic unit

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Main storage

**What this question is asking:** Where data must be before the processor can work on it.

**The one fact/formula you need:** The microprocessor only operates on data that has been loaded into MAIN STORAGE (RAM) — nothing in the disk can be processed directly.

**Steps:**
1. Programs and data travel from backing storage into RAM.
2. From RAM they are fetched for the CPU to process.
3. Main storage → option 3.

**Trap:** Secondary storage feeds the system, but the CPU's direct working place is main memory.

</details>

#### 64. Who coordinates the sequencing of events within the central processor or computer?

1. Logic unit
2. Register unit
3. Arithmetical unit
4. Control unit

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Control unit

**What this question is asking:** Who sequences the events inside the computer.

**The one fact/formula you need:** The CONTROL UNIT coordinates the sequencing — deciding the order in which operations happen.

**Steps:**
1. The ALU computes, registers store briefly — neither decides order.
2. Sequencing = the CU's defining job.
3. → option 4.

**Trap:** "Logic unit" and "arithmetical unit" are parts that DO work — only the CU DECIDES what work happens when.

</details>

#### 65. A computer program that converts an entire program into machine language at one time is called a/an:

1. Interpreter
2. Compiler
3. Simulator
4. Commander

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Compiler

**What this question is asking:** The translator that converts an ENTIRE program to machine language at once.

**The one fact/formula you need:** COMPILER — translates the whole source program in one go; an interpreter converts and runs line by line.

**Steps:**
1. "Entire program... at one time" is the compiler's signature.
2. Interpreters process statement-by-statement instead.
3. → option 2.

**Trap:** The keyword "entire" separates compiler from interpreter — match the wording to the tool.

</details>

#### 66. What is meant by a dedicated computer?

1. Which is used by one person only
2. Which is assigned one and only one task
3. Which does one kind of software
4. Which is meant for application software only

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Which is assigned one and only one task

**What this question is asking:** What makes a computer "dedicated".

**The one fact/formula you need:** Dedicated = assigned ONE AND ONLY ONE task — e.g. a computer inside a traffic signal or a microwave oven.

**Steps:**
1. It is not about how many people use it.
2. Its design has a single fixed purpose.
3. One and only one task → option 2.

**Trap:** Options 1 and 3 talk about users and software — dedication is about the TASK, not the user.

</details>

#### 67. A complete microcomputer system consists of:

1. Microprocessor
2. Peripheral equipment
3. Memory
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** The parts of a complete microcomputer system.

**The one fact/formula you need:** Microprocessor + memory + peripheral equipment — all three together make a working microcomputer.

**Steps:**
1. The microprocessor is the brain on a chip.
2. Memory holds the program and data.
3. Peripherals (keyboard, disk, display) connect it to the world.
4. All of the above → option 4.

**Trap:** Any single component alone is an incomplete computer — the system needs the trio.

</details>

#### 68. Which major development led to the production of microcomputers?

1. Magnetic tapes
2. Logic gates
3. Floppy disks
4. Integrated circuits

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Integrated circuits

**What this question is asking:** The invention that made microcomputers possible.

**The one fact/formula you need:** INTEGRATED CIRCUITS (ICs) — packing a whole CPU onto one chip shrank computers down to desktop size.

**Steps:**
1. Before ICs, CPUs filled boards and rooms.
2. VLSI integration put processor + memory + control on chips.
3. That miniaturization birthed the microcomputer → option 4.

**Trap:** Magnetic tapes and floppy disks are STORAGE media — they did not enable miniaturization of the processor.

</details>

#### 69. The word size of a microprocessor refers to:

1. The amount of information that can be stored in a byte
2. The amount of information that can be stored in a cycle
3. The number of machine operations performed in a second
4. The maximum length of an English word that can be input to a computer

<details>

<summary>Show me the answer</summary>

**Answer:** 2. The amount of information that can be stored in a cycle

**What this question is asking:** What "word size" measures on a microprocessor.

**The one fact/formula you need:** Word size = the number of bits the processor handles in ONE machine cycle (an 8085 is 8-bit, a modern PC is 64-bit).

**Steps:**
1. It is about the width of data processed per cycle.
2. Not about bytes-in-memory, speed per second, or English words.
3. → option 2.

**Trap:** Ignore option 4 entirely — "length of an English word" is a joke.

</details>

#### 70. One computer that is not considered a portable computer is:

1. Minicomputer
2. Notebook computer
3. Laptop computer
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Minicomputer

**What this question is asking:** Which computer is NOT portable.

**The one fact/formula you need:** Minicomputers are mid-size multi-user machines — too large to carry around; laptops and notebooks are the portable ones.

**Steps:**
1. Notebook and laptop: built for portability.
2. Minicomputer: room-sized or rack-mounted, shared by many users.
3. → option 1.

**Trap:** "Mini" sounds small, but minicomputers are server-class machines, not carryables.

</details>

#### 71. Which of the following require large computer memory?

1. Imaging
2. Voice
3. Graphics
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Which applications demand large memory.

**The one fact/formula you need:** Imaging, voice and graphics all generate huge data streams — photos, audio samples and rendered pictures eat RAM.

**Steps:**
1. Images = millions of pixels, each needing bits.
2. Voice = thousands of samples per second.
3. Graphics = complex geometry stored before display.
4. All three need big memory → option 4.

**Trap:** Don't pick only graphics — media-heavy computing of every kind needs memory.

</details>

#### 72. A computer enthusiast is:

1. User friendly
2. Computer
3. A hacker
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. A hacker

**What this question is asking:** The word for a computer enthusiast.

**The one fact/formula you need:** A computer enthusiast is called a HACKER — someone deeply interested in computers and programming.

**Steps:**
1. Enthusiasm for computers and their inner workings defines the term.
2. "User friendly" and "computer" are not people-categories.
3. → option 3.

**Trap:** In everyday news "hacker" sounds criminal — in this book's vocabulary it simply means an enthusiast.

</details>

#### 73. Most of the inexpensive personal computers do not have any disk or diskette drive. What is the name of such computers?

1. Home computers
2. Dedicated computers
3. Diskless computers
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Home computers

**What this question is asking:** The name for inexpensive computers without disk drives.

**The one fact/formula you need:** The book's key: HOME computers — early budget machines that stored programs on cassettes or cartridges instead of disks.

**Steps:**
1. Cheap machines skipped the disk drive to save cost.
2. The book names them home computers.
3. → option 1.

**Trap:** "Diskless computers" (option 3) reads like the obvious answer — but the book keys "Home computers"; follow the key.

</details>

#### 74. A computer has no more sense than a light

1. Bulb
2. Switch
3. Pen
4. Pad

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Switch

**What this question is asking:** Completing the joke: "A computer has no more sense than a light ___".

**The one fact/formula you need:** The intended image: a light SWITCH — a computer, like a switch, only turns states on and off with no real understanding.

**Steps:**
1. The metaphor: computers flip 0s and 1s, nothing more.
2. A switch does exactly that — on or off, no "sense".
3. → option 2.

**Trap:** A bulb glows but cannot be flipped by instructions — the computer's twin is the switch.

</details>

#### 75. How many address lines are needed to address each memory locations in a 2048x4 memory chip?

1. 10
2. 8
3. 11
4. 12

<details>

<summary>Show me the answer</summary>

**Answer:** 3. 11

**What this question is asking:** Address lines needed for a 2048×4 memory chip.

**The one fact/formula you need:** To address N locations you need k lines where 2^k = N. Here 2^11 = 2048.

**Steps:**
1. The chip has 2048 locations (the "×4" is the data width, irrelevant to addressing).
2. 2^10 = 1024, 2^11 = 2048 → 11 lines.
3. → option 3.

**Trap:** The ×4 tempts you to multiply — only the location COUNT (2048) decides the address lines.

</details>

#### 76. The stack pointer in the 8085 microprocessor is a

1. 16-bit register that points to stack memory locations
2. 16-bit accumulator
3. Memory locations in the stack
4. Flag register used for the stack

<details>

<summary>Show me the answer</summary>

**Answer:** 1. 16-bit register that points to stack memory locations

**What this question is asking:** What the 8085's stack pointer is.

**The one fact/formula you need:** SP = a 16-BIT REGISTER that always holds the address of the TOP of the stack in memory.

**Steps:**
1. 16 bits — enough to point anywhere in the 64K space.
2. It is a register, not memory locations or a flag.
3. Points to the stack's top → option 1.

**Trap:** Three options describe OTHER things (accumulator, memory, flags) — the SP is one specific register.

</details>

#### 77. Which of the following registers is used to keep track of address of the memory location where the next instruction is located?

1. Memory address register
2. Instruction register
3. Memory data register
4. Program counter

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Program counter

**What this question is asking:** Which register tracks the address of the NEXT instruction.

**The one fact/formula you need:** PROGRAM COUNTER — it always holds the memory address of the instruction to be executed next.

**Steps:**
1. After each fetch the PC advances to the following address.
2. The instruction register holds the instruction itself, not its address.
3. → option 4.

**Trap:** Pair this with the next question: PC holds the ADDRESS; IR holds the INSTRUCTION that arrived there.

</details>

#### 78. Which of the following registers is loaded with the content of memory location pointed by the PC?

1. Memory address register
2. Instruction register
3. Memory data register
4. Program counter

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Instruction register

**What this question is asking:** Which register receives the contents at the address the PC points to.

**The one fact/formula you need:** The INSTRUCTION REGISTER — the fetched instruction bytes land in the IR, where decoding begins.

**Steps:**
1. The fetch cycle: read memory at PC's address.
2. Those bytes are loaded into the IR.
3. → option 2.

**Trap:** The MAR would hold the address being fetched FROM — the destination of the data is the IR.

</details>

#### 79. In which addressing mode, the effective address of the operand is generated by adding a constant value to the contents of a register?

1. Absolute mode
2. Immediate mode
3. Indirect mode
4. Index mode

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Index mode

**What this question is asking:** The addressing mode that computes effective address as register contents + a constant.

**The one fact/formula you need:** INDEX addressing — effective address = contents of an index register + a constant (displacement).

**Steps:**
1. Absolute: the address is given directly in the instruction.
2. Immediate: the operand is the value itself.
3. Indirect: the address points to another address.
4. Register + constant → index mode → option 4.

**Trap:** Base-register addressing is the close cousin — the option list here offers index mode as the register-plus-constant answer.

</details>

#### 81. Super computers are primarily useful for

1. Input-output intensive processing
2. Data-retrieval operations
3. Mathematical-intensive scientific applications
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Mathematical-intensive scientific applications

**What this question is asking:** What supercomputers are primarily useful for.

**The one fact/formula you need:** Supercomputers excel at MATHEMATICALLY INTENSIVE scientific work — weather models, simulations, nuclear research.

**Steps:**
1. Their design targets millions of floating-point operations per second.
2. That suits scientific modeling, not database retrieval.
3. → option 3.

**Trap:** Data-retrieval systems are database servers — supercomputers are number-crunchers.

</details>

#### 82. The heart of any computer is the

1. CPU
2. I/O units
3. Memory
4. Disks

<details>

<summary>Show me the answer</summary>

**Answer:** 1. CPU

**What this question is asking:** The "heart" of the computer.

**The one fact/formula you need:** The CPU — it performs the processing and directs every other component, exactly like a heart pumps for the body.

**Steps:**
1. All computation flows through the CPU.
2. Memory and disks only store; I/O only translates.
3. → option 1.

**Trap:** The heart analogy is about ACTIVE processing — storage devices are passive.

</details>

#### 83. The central processing unit (CPU) consists of:

1. Input, output and processing
2. Control unit, primary storage, and secondary storage
3. Control unit, arithmetical logic unit, and primary storage
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Control unit, arithmetical logic unit, and primary storage

**What this question is asking:** The components that make up the CPU.

**The one fact/formula you need:** Control unit + ALU + primary storage (registers) — the three parts inside the processor chip.

**Steps:**
1. CU directs, ALU computes, registers hold data briefly.
2. Secondary storage lives OUTSIDE the CPU — eliminate options 2 and 3's disk parts... actually option 3's "primary storage" here means registers.
3. → option 3.

**Trap:** Any option mentioning secondary storage or input/output describes the WHOLE computer, not the CPU.

</details>

#### 84. Which is not an input device?

1. CRT
2. Optical scanners
3. Voice recognition
4. COM (Computer Output Microfilm)

<details>

<summary>Show me the answer</summary>

**Answer:** 4. COM (Computer Output Microfilm)

**What this question is asking:** Which of these is NOT an input device.

**The one fact/formula you need:** COM (Computer Output Microfilm) — its name says it: an OUTPUT device that puts computer data onto microfilm.

**Steps:**
1. Optical scanners and voice recognition both bring data IN.
2. CRT is a display — also output, but the question's keyed answer is COM.
3. COM is the book's choice → option 4.

**Trap:** "Output Microfilm" literally announces its direction — spot the O in the name.

</details>

#### 85. The ascending order of a data hierarchy is:

1. Bit-bytes-field-record-file-database
2. Bytes-bit-fields-record-file-database
3. Bit-bytes-record-field-file-database
4. Bytes-bit-record-fields-file-database

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Bit-bytes-field-record-file-database

**What this question is asking:** The data hierarchy from smallest to largest.

**The one fact/formula you need:** Bit → byte → field → record → file → database — each level bundles the one below.

**Steps:**
1. A bit is a single 0/1.
2. Eight bits make a byte; fields group into records; records into files; files into databases.
3. Only option 1 lists them in that order → option 1.

**Trap:** Check the FIRST pair: bit comes before byte — options that start "Bytes-bit" are already wrong.

</details>

#### 86. What is the control unit's function in the CPU?

1. To transfer data to primary storage
2. To store program instruction
3. To perform logic operations
4. To decode program instructions

<details>

<summary>Show me the answer</summary>

**Answer:** 4. To decode program instructions

**What this question is asking:** The control unit's job on an instruction.

**The one fact/formula you need:** DECODE — the CU translates the fetched instruction into signals the hardware can act on.

**Steps:**
1. Fetch brings the instruction in.
2. The CU DECODES it — working out what it means.
3. Then it orchestrates execution → option 4.

**Trap:** Storing instructions is memory's job and logic operations are the ALU's — decoding is the CU's.

</details>

#### 87. The most common input device used today is

1. Motherboard
2. Scanner
3. Track ball
4. Keyboard

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Keyboard

**What this question is asking:** The most common input device today.

**The one fact/formula you need:** The KEYBOARD — still the primary way humans type into computers.

**Steps:**
1. Scanners and trackballs are niche devices.
2. The motherboard is not an input device at all.
3. → option 4.

**Trap:** The motherboard is internal circuitry — never an I/O device.

</details>

#### 88. Which is not a factor when categorizing a computer?

1. Speed of the output device
2. Amount of main memory the CPU can use
3. Cost of the system
4. Where is was purchased

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Where is was purchased

**What this question is asking:** What does NOT factor into categorizing computers.

**The one fact/formula you need:** Where it was PURCHASED — buying location tells nothing about the machine's class; speed, memory and cost do.

**Steps:**
1. Computers are classified by performance, capacity and price.
2. Geography of purchase is irrelevant.
3. → option 4.

**Trap:** The option's grammar is garbled ("Where is was purchased") from scraping — the meaning is still "place of purchase".

</details>

#### 89. Which is not true for primary storage?

1. Information must be transferred to primary storage
2. It is relatively more expensive
3. It allows very fast access to data
4. All of the above

> ⚠️ **BROKEN QUESTION — do not memorize the answer.** All three statements ARE true of primary storage (fast, expensive per bit, and data must be loaded into it first) — the explanation itself confirms this, contradicting the keyed "All of the above" (which would claim all three are false). Option 4 was likely meant to read "None of the above". Concept tested: **primary storage properties: fast, costly per bit, mandatory working area**. Exam tactic: flag in Pass 1; in Pass 2, answer as keyed (4) within 60 seconds and move on.

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Which statement is NOT true for primary storage.

**The one fact/formula you need:** The rule being tested: primary storage IS fast, IS expensive per bit, and data MUST be transferred into it before processing — all three statements are TRUE.

**Steps:**
1. Statement 1 (data must be transferred in): true.
2. Statement 2 (relatively more expensive): true — RAM costs more per bit than disks.
3. Statement 3 (very fast access): true.
4. The question is broken (see the ⚠️ note above) — the printed key "All of the above" would claim all three are false, which contradicts the explanation itself; do not memorize it.

**Trap:** The key says all three statements are NOT true while its own explanation says all three ARE true — flag it and move on in 60 seconds.

</details>

#### 90. Which is the most powerful type of computer?

1. Microcomputer
2. Mainframe computer
3. Minicomputer
4. Super computer

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Super computer

**What this question is asking:** The most powerful computer class.

**The one fact/formula you need:** SUPERCOMPUTER — the top of the performance ladder, built for massive parallel computation.

**Steps:**
1. Micro < mini < mainframe < supercomputer in power.
2. Supercomputers carry vector processors and pipelining.
3. → option 4.

**Trap:** Mainframes handle huge TRANSACTION volumes, but raw computing power belongs to supercomputers.

</details>

#### 91. Which kind of storage device can be carried around?

1. Floppy disk
2. System cabinet
3. Hard disk
4. Hard disk drive

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Floppy disk

**What this question is asking:** Which storage device is portable.

**The one fact/formula you need:** The FLOPPY DISK — a removable medium you physically carry; hard disks and cabinets stay installed.

**Steps:**
1. Floppies are removable by design.
2. Hard disk drives (options 3 and 4 are the same thing) are fixed inside the machine.
3. → option 1.

**Trap:** Options 3 and 4 are near-duplicates — both are internal storage, so both are wrong together.

</details>

#### 92. Which kind of devices allows the user to add components and capabilities to a computer system?

1. System board
2. Input devices
3. Storage devices
4. Expansion slots

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Expansion slots

**What this question is asking:** What lets you ADD components to a computer system.

**The one fact/formula you need:** EXPANSION SLOTS — sockets on the motherboard (PCI etc.) where cards plug in to add capability.

**Steps:**
1. Input/storage devices are already components, not add-on mechanisms.
2. Slots accept new cards: graphics, network, sound.
3. → option 4.

**Trap:** The system board HOSTS the slots — the slots are the actual openings you use.

</details>

#### 93. Group of instructions that direct a computer is called

1. Storage
2. Logic
3. Memory
4. Program

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Program

**What this question is asking:** The name for a group of instructions directing a computer.

**The one fact/formula you need:** PROGRAM — an ordered set of instructions telling the machine what to do.

**Steps:**
1. Storage and memory HOLD instructions; they are not the group itself.
2. The collection that directs the computer is the program.
3. → option 4.

**Trap:** Logic is a property of circuits — not a name for instruction groups.

</details>

#### 94. The basic components of a modern digital computer are:

1. Input device
2. Central processing unit
3. Output device
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** The basic components of a modern digital computer.

**The one fact/formula you need:** Input devices + CPU + output devices — the classic three-way decomposition.

**Steps:**
1. Input brings data in.
2. The CPU processes it.
3. Output presents results.
4. All listed → option 4.

**Trap:** None — each listed piece is a core component; "All of the above" is right.

</details>

#### 95. A collection of eight bits is called:

1. Byte
2. Record
3. Word
4. File

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Byte

**What this question is asking:** The name for a collection of eight bits.

**The one fact/formula you need:** BYTE — by definition, 8 bits.

**Steps:**
1. 1 bit = one 0 or 1.
2. Grouped eight at a time = one byte.
3. → option 1.

**Trap:** A WORD is processor-width-dependent (often 2+ bytes), and records/files are far bigger groupings.

</details>

#### 96. Processor of all computer, whether micro, mini or mainframe must have

1. ALU
2. Control unit
3. Primary storage
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** What every processor — micro, mini or mainframe — must have.

**The one fact/formula you need:** ALU (to compute) + control unit (to direct) + primary storage/registers (to hold intermediate data).

**Steps:**
1. No math possible without an ALU.
2. No coordination without a control unit.
3. No workspace without registers/primary storage.
4. All required → option 4.

**Trap:** Size classes change the scale, never the required trio.

</details>

#### 97. Where does a computer add and compare data?

1. Hard disk
2. CPU chip
3. Floppy disk
4. Memory chip

<details>

<summary>Show me the answer</summary>

**Answer:** 2. CPU chip

**What this question is asking:** Where addition and comparison physically happen.

**The one fact/formula you need:** The CPU chip — its ALU performs all arithmetic and comparisons.

**Steps:**
1. Disks and memory only store data.
2. The ALU inside the CPU chip does add and compare.
3. → option 2.

**Trap:** Data travels TO the CPU to be processed — processing never happens in the storage chips.

</details>

#### 98. If a particular idea can be implemented in hardware or software, the factor(s) that favor hardware implementation is/are

1. Cost-effectiveness
2. Reliability
3. Speed of operation
4. Frequent changes expected

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Speed of operation

**What this question is asking:** When hardware beats software as an implementation choice.

**The one fact/formula you need:** SPEED — hardware circuits execute far faster than the equivalent software; software wins on flexibility and cost.

**Steps:**
1. Frequent changes expected → favors SOFTWARE (easy to modify).
2. Cost-effectiveness at low volume → software.
3. Critical speed → hardware → option 3.

**Trap:** Option 4 is the one factor that favors SOFTWARE — do not pick it for hardware.

</details>

#### 99. Tera is 2 to the power of

1. 32
2. 40
3. 30
4. 25

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 40

**What this question is asking:** Tera as a power of two.

**The one fact/formula you need:** Tera = 2^40 ≈ 1 trillion (1,099,511,627,776).

**Steps:**
1. The prefix ladder: K = 2^10, M = 2^20, G = 2^30, T = 2^40.
2. Tera counts to about a trillion.
3. → option 2.

**Trap:** Don't say 2^32 — that is a gigabyte-adjacent size; Tera is two rungs up: 2^40.

</details>

#### 100. Von Neumann architecture is

1. SISD
2. MIMD
3. SIMD
4. MISD

<details>

<summary>Show me the answer</summary>

**Answer:** 1. SISD

**What this question is asking:** Von Neumann architecture's place in Flynn's taxonomy.

**The one fact/formula you need:** SISD — Single Instruction, Single Data: one processor, one instruction stream at a time.

**Steps:**
1. The classic von Neumann machine fetches and executes ONE instruction at a time.
2. One data stream feeds that instruction.
3. → option 1.

**Trap:** SIMD/MIMD describe PARALLEL machines — the classic von Neumann model is strictly serial.

</details>
