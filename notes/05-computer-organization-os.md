# 05 — Computer Organization, Embedded Systems & Operating System  (Syllabus Ch 4 + Ch 7 OS half) 🔴

> Covers: memory hierarchy, CPU, pipelining, cache, I/O & DMA, buses, embedded/RTOS, VHDL; then OS (processes & threads, scheduling, synchronization, deadlock, memory, interrupts & system calls).
> 🔴 = high-yield fact (very likely to appear). 🎯 = NEC-favourite fact (appeared in official model paper). ⚡ = exam trick one-liner.
> 🎯 **Ch 3–4 are HIGH priority — heavy MCQ counts.**

---

## 🔴 TOP 10 MOST-TESTED FACTS IN THIS CHAPTER (memorise first!)

1. **Memory hierarchy — smallest & fastest at the TOP:** registers > L1 > L2 > L3 > RAM > SSD > disk. 🔴 NEC classic: **L1 cache is the smallest, fastest, and closest to the CPU core** (order L1 < L2 < L3).
2. **CPU = ALU + Control Unit + Registers.** CU **interprets instructions and controls data flow**; the **ALU does the arithmetic/logic**. Never swap them. 🔴
3. **Fetch–execute cycle:** Fetch (get instruction via PC) → Decode (CU interprets) → Execute (ALU/IO) → Store (write result back).
4. **CISC = many complex instructions; RISC = few simple instructions, heavily pipelined.** One line each — NEC asks the swap.
5. **Ideal pipeline CPI = 1** (one instruction finishes per clock, no hazards). Speedup ≈ number of stages k. Hazards: **structural, data, control**. 🔴
6. **Cache:** hit = data found (fast), miss = fetch from lower level. Replacement policy decides **what to evict** (LRU/FIFO/LFU). Bigger cache → better hit ratio but may increase access time. 🔴
7. **DMA: the CPU is bypassed — data moves directly between I/O device and memory.** Real modes: **burst, cycle-stealing, transparent**; "instruction mode" is NOT a DMA mode. 🔴
8. **Page fault = process accesses a page NOT in memory** → OS fetches it from disk (slow). **Thrashing** = so much paging that the CPU spends its life swapping instead of executing.
9. **Deadlock needs ALL 4 Coffman conditions:** mutual exclusion, hold-and-wait, no preemption, circular wait. Break ANY one → deadlock impossible. **Banker's algorithm = avoidance.** 🔴
10. **Program = code sitting on disk. Process = program IN execution (own memory). Thread = lightweight unit INSIDE a process — threads share code/data, each has its own stack, registers, PC.** The **PCB** is a process's identity card. 🔴

---

# PART A — COMPUTER ORGANIZATION (Ch 4)

## 1. Memory Hierarchy 🔴🎯 — the pyramid NEC loves

**What is this, really?** Fast memory is expensive and small; big memory is slow and cheap. So computers build a PYRAMID: tiny, super-fast storage right inside the CPU, and huge, slower storage further away. Data flows up and down the pyramid as needed.

```
        (smallest, fastest, most expensive per byte)
              ┌──────────┐
              │ Registers│   inside the CPU — a handful of bytes, ~1 clock
             ┌┴──────────┴┐
             │   L1 cache │   on-chip, tiny (tens of KB), ~a few clocks
            ┌┴────────────┴┐
            │   L2 cache   │   bigger, slightly slower
           ┌┴──────────────┴┐
           │   L3 cache     │   shared, bigger still
          ┌┴────────────────┴┐
          │     Main RAM     │   GBs, ~100 ns — volatile (loses data at power-off)
         ┌┴──────────────────┴┐
         │    SSD / Disk      │   TBs, ms-range — non-volatile
        └─────────────────────┘
        (biggest, slowest, cheapest per byte)
```

Memorise the order as one sentence: **Registers → L1 → L2 → L3 → RAM → SSD → Disk.** Going down: bigger, slower, cheaper. Going up: smaller, faster, costlier per byte. 🔴

> 🎯 **NEC Q76:** "Which cache level is **smallest, fastest, and closest to the CPU core**?" → **L1 Cache** (option a). Order: L1 < L2 < L3 in size; L1 is fastest & nearest.
> ⚡ Why caches exist at all: **locality of reference** — programs reuse what they just used (temporal locality) and use what's nearby (spatial locality). So keeping the recent neighbourhood in fast cache works great.

### Hit / miss & average access time 🔴

- **Hit** = the CPU wanted data and it was IN cache → served at cache speed.
- **Miss** = not in cache → fetch from the level below (slow) and bring it up.
- **Hit ratio** = hits ÷ total accesses. **Miss rate** = 1 − hit ratio.
- **Average access time = hit time + miss rate × miss penalty** 🔴

**Worked example — every substitution shown:** hit time = 10 ns, miss penalty = 100 ns (fetch from RAM), hit ratio = 90% (miss rate = 0.10):

```
Average access time = 10 + 0.10 × 100
                    = 10 + 10
                    = 20 ns
```

> ⚡ If an MCQ gives hit ratio h, penalty p, hit time t: answer = t + (1−h)·p. Build it, don't guess.

> 🎯 **NEC Q20:** "Purpose of the **cache replacement policy**?" → **"To determine which data to evict from the cache when space is needed"** (option b). Policies: **LRU** (least-recently-used), FIFO, LFU, MRU, random.
> 🎯 **NEC Q75:** "**Increasing cache size** generally…" → **"improves hit ratio but may increase access time"** (option b). Bigger cache → more hits (better), but larger caches can be slower (longer access) — a trade-off.

### Cache mapping — how does the CPU find the right line?

| Type | Idea (plain) | Trade-off |
|------|--------------|-----------|
| **Direct mapping** | each main-memory block → **exactly ONE** cache line (like numbered lockers: block 5 MUST go to locker 5 mod n) | simple & fast, but two hot blocks fighting for one line cause **conflict misses** |
| **Fully associative** | block → **any** line (free choice) | flexible, costly — hardware must compare ALL tags at once |
| **Set-associative** | block → a **set** of lines (e.g. 4-way) | the compromise everyone actually uses |

- **Address split 🔴:** every memory address is cut into **tag + index (which line) + offset (which byte inside the block)**. The index picks the line, the tag confirms it's the right block.
- **Write policy:** **write-through** (write cache AND memory — simple, slower) vs **write-back** (write cache only, flush to memory on eviction — faster, needs a **dirty bit**).

**Direct-mapped intuition (worked):** an 8-line cache, blocks numbered 0, 1, 2, … Line = block number mod 8. So blocks **0, 8, 16, 24 all fight for line 0**. If a program loops through them, every access is a MISS (conflict) even though the cache is mostly empty. ⚡ "Direct mapping = one fixed locker per block" is the one-liner they test.

## 2. CPU — Von Neumann, ALU, CU, registers 🔴🎯

**What is this, really?** The CPU is the worker: it fetches one instruction, figures out what it means, does it, and stores the result — millions of times per second.

- **Von Neumann (stored-program):** CPU + Memory + I/O share ONE bus; instructions & data live in the SAME memory. 🔴
- **Harvard:** SEPARATE instruction & data memory → both can be fetched at once (used in DSPs/microcontrollers).

### CPU = Control Unit + ALU + Registers

> 🎯 **NEC Q19:** "Purpose of the **control unit** in a CPU?" → **"To interpret instructions and control the flow of data within the CPU"** (option c). The CU decodes instructions and generates timing/control signals; it does NOT do arithmetic (that's the ALU).
> **Trap:** MCQ offers "ALU interprets instructions" — FALSE. ALU calculates; CU directs. Say it as: **CU = the boss (reads orders), ALU = the calculator (does maths).**

- **ALU:** arithmetic (+, −, ×, ÷) & logic (AND, OR, NOT, XOR, shifts, compare).
- **Registers (inside CPU) — the tiny scratchpad:**

| Register | Holds (plain) |
|----------|---------------|
| **PC** (Program Counter) | address of the **NEXT** instruction |
| **IR** (Instruction Register) | the CURRENT instruction being worked on |
| **MAR** (Memory Address Register) | the address we want to read/write |
| **MDR/MBR** (Memory Data Register) | the data being transferred |
| **Accumulator** | one ALU operand / the result |
| General-purpose | temporary data |

> 🎯 **NEC Q22:** "An **instruction set** refers to…" → **"instructions that a processor can execute"** (option b). (CISC = many/complex instructions; RISC = few/simple, pipelined.)

### Instruction types (know the categories)

**Data transfer** (MOV, LOAD, STORE), **arithmetic** (ADD, SUB, MUL, DIV), **logical** (AND, OR, XOR, COMP, SHIFT), **branch/control** (JMP, JZ, CALL, RET), **I/O** (IN, OUT), **machine control** (HLT, NOP). ⚡ An instruction = **opcode** (the verb) + **operands** (the nouns: which registers/addresses).

### The fetch–execute cycle, step by step 🔴

**What is this, really?** One instruction's whole life, in four beats — repeated forever until HLT:

```
1. FETCH:  PC ──> MAR   ("which instruction?")
           Memory[MAR] ──> MDR ──> IR   ("bring it in")
           PC ← PC + 1  ("line up the next one")
2. DECODE: Control Unit reads IR and works out what it means
3. EXECUTE: ALU computes / branch decides / I/O talks to a device
4. STORE:  result written back (register or memory via MAR/MDR)
```

- ⚡ Addressing modes = "where does the instruction keep its data?" — immediate (data is IN the instruction), direct (full address in instruction), indirect (address of the address), register, indexed, relative, auto-increment. (8085 versions in notes/03.)

## 3. CISC vs RISC 🔴 (one-liner table — memorise)

| | **CISC** | **RISC** |
|---|---|---|
| Instructions | **Many, complex** (one instruction can do a lot) | **Few, simple** |
| Instruction length | variable | fixed |
| Execution | takes several clocks each | **1 clock each, pipelined** |
| Hardware | complex (harder to design) | simple → easier, faster clock |
| Programs | fewer lines | more lines (compiler works harder) |
| Examples | x86 (Intel) | ARM (phones), MIPS, RISC-V |

> ⚡ One-liner for the exam: **"CISC = Complex Instruction Set Computer; RISC = Reduced Instruction Set Computer — RISC is simpler, faster per instruction, and pipelined."** If an MCQ says "RISC has more complex instructions" → FALSE.


## 4. Pipelining 🎯

**What is this, really?** Laundry analogy: washing → drying → ironing → folding are 4 stages. If you wash ONE load and wait for every stage to finish before starting the next, you're slow. But as soon as load 1 leaves the washer, you can put load 2 in — now the washer, dryer, iron, and folder are ALL working at the same time on DIFFERENT loads. Same for a CPU: stages **Fetch–Decode–Execute–Write** overlap, so several instructions are in progress together. **Throughput** (instructions finished per second) goes up — each individual instruction still takes the same time.

**Worked timing example — 5 instructions, 4 stages, each stage = 1 time unit (τ):**

Without pipeline (one finishes before the next starts):

```
I1: F D E W                    = 4τ
I2:   F D E W                  ...
5 instructions × 4τ = 20τ total
```

With pipeline (stages overlap):

```
Time:   1   2   3   4   5   6   7   8
I1:     F   D   E   W
I2:         F   D   E   W
I3:             F   D   E   W
I4:                 F   D   E   W
I5:                     F   D   E   W
Total = (k + N − 1)τ = (4 + 5 − 1) = 8τ      ← fill (k) + rest (N−1)
```

> 🔴 **Speedup (ideal, k stages) ≈ k**; formulas: no-pipeline time = N·k·τ, pipelined ≈ (k + N − 1)·τ. Speedup here = 20/8 = **2.5×**. ⚡ For "ideal pipeline, n instructions, k stages" questions: answer = (k + n − 1)τ.

> 🎯 **NEC Q74:** "The **CPI (Cycles Per Instruction) in an ideal pipeline** is…" → **1** (option b). Ideal = one instruction completes per clock (throughput maximised), assuming no hazards and balanced stages.

### Pipeline hazards — three causes of stalls 🔴

**What is this, really?** A hazard = "two stages need the same thing at the same time", so the pipeline must WAIT (stall) or redo work.

| Hazard | Cause (plain) | Fix |
|--------|---------------|-----|
| **Structural** | two stages want the SAME hardware resource | duplicate the resource |
| **Data** | an instruction needs a result the previous one hasn't produced yet | **forwarding/bypassing** (pass the result early), or stall |
| **Control** | a BRANCH — we fetched the wrong next instruction | **branch prediction**, flush on wrong guess |

- ⚡ Mnemonic: **S-D-C** = "Structure, Data, Control" — one hardware fight, one data dependency, one branch. All three are the recognised hazards; anything else offered ("cache hazard") is wrong.
- **Superpipelining** = deeper pipeline (more stages per clock).

## 5. Number representation (quick refresher — full detail in notes/03) 🔴

**What is this, really?** Computers store everything as bits (0/1). The exam's favourite angles:

- n bits → **2^n** different values; unsigned 8-bit range = **0 to 255**; signed 2's-complement 8-bit = **−128 to +127** (one extra negative — asymmetry is a favourite trap).
- **2's complement** = invert all bits + add 1 (only ONE zero — why every computer uses it). 2's complement of 00011011 = **11100101**.
- **1 hex digit = 4 bits; 1 octal digit = 3 bits.** 8-bit weights: 128, 64, 32, 16, 8, 4, 2, 1.
- ⚡ Full conversions, K-maps, and the 8085/8086 hardware live in **notes/03** — cross-refer, don't relearn.

## 6. Buses & performance 🎯

**What is this, really?** A bus = the roads connecting CPU, memory, and I/O. Three kinds, and knowing which way traffic flows is an MCQ:

- **Address bus:** CPU → everywhere, **UNIDIRECTIONAL** (the CPU never receives addresses). 🔴
- **Data bus:** both ways, **BIDIRECTIONAL**. 🔴
- **Control bus:** read/write/interrupt signals.
- **Multiplexed bus:** address & data SHARE the same lines at different times (saves pins; e.g. 8085 AD0–AD7 tamed by **ALE** — notes/03 §7).

**Performance metrics — the formula they test:**

- **CPU time = Instruction count × CPI × clock period** 🔴
  - Worked: 2 GHz clock (period = 0.5 ns), CPI = 2, 1 million instructions → CPU time = 10^6 × 2 × 0.5 ns = **1 ms**.
- **Clock rate** (Hz), **MIPS** = millions of instructions per second, **MFLOPS** (floating-point work), **throughput**, **response time**.
- ⚡ MIPS = clock rate (MHz) ÷ CPI. (100 MHz, CPI 2 → 50 MIPS.)
- **Amdahl's law:** speedup is limited by the fraction of the work that CAN'T be improved — improving 90% of a task can never beat ~10×.

## 7. I/O & DMA 🎯🔴

**What is this, really?** I/O devices (keyboard, disk) are MILLIONS of times slower than the CPU. So how does the CPU hand data to them? Three strategies, from dumb to smart:

| Method | CPU role (plain analogy) | Speed |
|--------|--------------------------|-------|
| **Programmed I/O (polling)** | CPU keeps ASKING "done yet? done yet?" — wastes life waiting | slow |
| **Interrupt-driven I/O** | device RINGS A BELL when ready; CPU does other work until then | better for slow/random I/O |
| **DMA** | a COURIER (DMA controller) carries the whole block directly — CPU only signs the delivery note | **fast for blocks** |

### DMA (Direct Memory Access) 🔴

> 🎯 **NEC Q66:** "During a DMA transfer, the CPU is…" → **"bypassed or put on hold"** (option c). The DMA controller takes over the bus; CPU is idle/holds (not actively moving data).
> 🎯 **NEC Q76:** "In DMA, data transfer is directly between…" → **"I/O device and memory"** (option c). CPU is NOT in the data path.
> **Trap:** "CPU copies data during DMA" is FALSE — that's programmed I/O. DMA = device ↔ memory, CPU only initialised the transfer.

**How it works:** CPU tells the DMA controller (source address, destination, word count) → controller grabs the bus and moves the WHOLE block by itself → interrupts the CPU when finished. The controller contains: **address register, word count, control/status, bus arbitration**.

> 🎯 **NEC Q21:** "Which is **NOT** a type of DMA transfer mode?" → **Instruction mode** (option d). The real modes are:
> - **Burst (block) mode** — hold the bus, transfer the whole block at once (fast, blocks CPU).
> - **Cycle-stealing mode** — steal **one word** at a time, then release the bus (CPU and DMA interleave — CPU barely notices).
> - **Transparent mode** — DMA uses the bus only when the CPU isn't using it.
> "Instruction mode" is **not** a DMA mode (CPU-per-instruction transfer = programmed I/O). Note: "interrupt mode" is also not a *transfer* mode per se — but the exam's clearest wrong answer here is **Instruction mode**.

- ⚡ Mnemonic for the 3 real modes: **"B-C-T: Burst, Cycle-stealing, Transparent."**
- **Channel I/O:** dedicated I/O processors (channels) — even more autonomous than DMA.

## 8. Embedded systems & RTOS 🎯

**What is this, really?** An embedded system = a computer BUILT INTO a device to do ONE job (fridge controller, car ECU, washing machine). It's not a general-purpose PC — it's tiny, low-power, and often has hard timing deadlines.

### Microcontroller vs microprocessor 🔴 (one-liner table)

| | **Microcontroller (MCU)** | **Microprocessor (MPU)** |
|---|---|---|
| What's on the chip | **CPU + memory + I/O ALL on one chip** | **CPU only** — needs external RAM/ROM/I/O chips |
| Purpose | dedicated single task | general-purpose computing |
| Power/size | low power, small | higher power, needs a whole board |
| Examples | 8051, AVR, ARM Cortex-M | 8085, 8086, Core i7 |

> ⚡ Exam one-liner: **"MCU = computer on a chip; MPU = just the brain, body comes separately."**

- **RTOS (Real-Time OS):** guarantees timing deadlines.
  - **Hard real-time:** missing a deadline = **catastrophic failure** (airbag, pacemaker).
  - **Soft real-time:** deadline miss = degraded quality (video streaming).

> 🎯 **NEC Q23:** "What is a **real-time kernel**?" → **"The core component of a real-time operating system"** (option a). The kernel provides scheduling, task management, IPC, and guarantees timing.

- **Scheduler:** preemptive priority-based (rate-monotonic / EDF); context switch cost matters.
- **IPC in embedded:** semaphores, message queues, flags.
- **Watchdog timer:** resets hung systems (a "are you still alive?" counter that reboots if not answered).

## 9. VHDL / Hardware Description & ICs 🎯

- **HDL (Hardware Description Language):** describes digital circuits (VHDL, Verilog). You **synthesise** HDL → gate-level netlist → FPGA/ASIC.
- **VHDL `signal` vs `variable`:**
  - **`signal`:** models a **physical wire**; updates are **scheduled** (delta delay); used for inter-process communication.
  - **`variable`:** updates **immediately**; used **inside a process** (algorithmic/behavioural).

> 🎯 **NEC Q24:** "What is a **signal** in VHDL?" → **"A physical wire used to transmit data in a digital circuit"** (option b). (Not "a variable to store a value" — that's closer to a variable.)

> 🎯 **NEC Q77:** "Which is **NOT** a VHDL modelling style?" → **Algorithmic** (option d). The three recognised styles are:
> - **Behavioural** (what it does — algorithms),
> - **Dataflow** (data flows between components — RTL),
> - **Structural** (interconnection of components/gates).
> "Algorithmic" is **not** a named VHDL modelling style.

- **FPGA:** field-programmable gate array (reprogrammable hardware). **ASIC:** application-specific IC. **CPLD, SoC, PLD** related.
- **Logic families:** TTL, CMOS (CMOS = low power, standard).
- **State machine in HDL:** FSM (Moore/Mealy) implemented in HDL.


---

# PART B — OPERATING SYSTEM (Ch 7, OS half)

## 10. OS Basics, Interrupts & System Calls 🔴

**What is this, really?** The OS is the building MANAGER: it owns all hardware (CPU, memory, disk) and rents it out to programs fairly and safely. Without it, every program would have to fight over the CPU itself.

- **OS = resource manager + abstraction layer** between hardware & programs. Manages CPU, memory, I/O, files; provides a UI.
- Functions: **process management, memory management, storage/file management, I/O, security, protection**.
- **Types:** batch, **time-sharing/multitasking**, distributed, **real-time**, network, mobile, multiprogramming.

> 🎯 **NEC Q77 (shared):** "What is **multitasking** in an OS?" → **"Executing multiple tasks or processes by a single CPU"** (option c). Multiple processes share one (or few) CPUs via rapid switching (time-slicing). (Not "multiple computers" or "one task on multiple CPUs".)

- **Kernel:** the core of the OS — always resident, runs in **kernel mode** (full privileges). Programs run in **user mode** (limited) and must ask the kernel for privileged work.
- **System calls 🔴:** a program's REQUEST TICKET to the OS — "please read this file", "give me more memory", "create a child". Examples: `fork, exec, read, write, open, close, wait, exit`. The call TRAPS into the kernel (user mode → kernel mode switch). ⚡ One-liner: **system call = software's way of asking the OS for a service; it switches to kernel mode.**
- **Interrupts 🔴:** hardware's "stop and deal with this NOW" signals (key pressed, timer tick, disk ready). CPU finishes the current instruction, saves its state, runs the **ISR (Interrupt Service Routine)**, then resumes. (8085 interrupt details & priority order: notes/03 §9.) ⚡ **Interrupt = hardware calls the OS; system call = software calls the OS.** Both pause the current work — that similarity is a favourite MCQ.
- **Monolithic vs microkernel:** monolithic = everything in one big kernel; microkernel = only the bare essentials in kernel mode, rest runs as small services.

## 11. Processes & Threads 🔴🎯

**What is this, really?** Three words that the exam loves to swap:

| Word | What it really is |
|------|-------------------|
| **Program** | passive CODE sitting on disk (a .exe file) |
| **Process** | a program IN EXECUTION — an isolated instance with its OWN memory space, PC, registers, stack, heap |
| **Thread** | a lightweight unit OF WORK INSIDE a process — threads of one process SHARE code/data/memory; each thread has its OWN stack, registers, PC |

> ⚡ One-liner: **"Program = file; process = running program (isolated); thread = task inside a process (shares memory)."** If an MCQ asks "what do threads of the same process share?" → **code, data, memory** — and what is private? → **stack, registers, PC.**

- **PCB (Process Control Block) 🔴:** a process's IDENTITY CARD — the OS stores everything about it here: **process state, PC, registers, memory-management info, I/O status, priority.** Context switch = save old PCB, load new one.
- **Context switch:** pure OVERHEAD — no user work is done while the OS saves/restores state. ⚡ "Context switch time is overhead because…" → "no useful work is done".

### Process states — the diagram, in text 🔴

```
                 admit
                   |
                   v
   +--------> [ READY ] -- scheduler picks --> [ RUNNING ]
   |             ^    ^                           |   |
   |             |    +------- preempted ---------+   | I/O request /
   |             |        (quantum over)              | event wait
   |             |                                    v
   |             +--------- I/O complete -------- [ WAITING ]
   |
   +-------------------------- [ TERMINATED ] <--- Running exits
```

- **Ready** = wants the CPU, waiting for its turn. **Running** = actually on the CPU. **Waiting (blocked)** = waiting for an EVENT (I/O completion) — NOT for the CPU.
- ⚡ The classic trap MCQ: "A process waiting for CPU completion is in ___ state?" → **Ready**. "Waiting for I/O?" → **Waiting/Blocked**. "Finished?" → **Terminated**.

### Threads — benefits

- **Benefits:** concurrency, LOWER creation cost, LOWER switch cost, easier communication (shared memory — no IPC machinery needed).
- **User vs kernel threads**; multithreading models (many-to-one, one-to-one, many-to-many).
- ⚡ One downside MCQ: "if one thread crashes…" → in many-to-one/one-to-one processes, a bad thread can kill the whole process (shared fate).

## 12. CPU Scheduling 🔴🎯 — ONE worked example each

**What is this, really?** The CPU is one worker but many processes are READY. The scheduler is the bouncer who decides WHO gets the CPU next and for HOW LONG.

| Algorithm | Type | Notes |
|-----------|------|-------|
| **FCFS** (First-Come-First-Served) | non-preemptive | simple queue; **convoy effect** (short jobs stuck behind one long job) |
| **SJF** (Shortest Job First) | non-preemptive | **optimal** — gives the MINIMUM average waiting time 🔴 |
| **SRTF** (Shortest Remaining Time First) | **preemptive** | SJF's preemptive version — always the SHORTEST REMAINING job runs |
| **Round Robin (RR)** | preemptive | fixed **time quantum**; fair; good for time-sharing |
| **Priority** | either | starvation possible → **aging** fixes it |
| **Multilevel feedback queue** | | combines the above |

**Metrics (definitions first, then we use them):**
- **Waiting time (WT)** = time spent SITTING in the ready queue.
- **Turnaround time (TAT)** = completion − arrival (total time from arrival to finish).
- **Response time** = time until FIRST run.
- **Gantt chart** = the timeline picture; compute WT/TAT from it.
- **Preemptive** = OS can interrupt a running process; **non-preemptive** = runs to completion (or blocks).
- **Starvation:** low-priority process never runs; **aging** = gradually raise the priority of waiters. **Convoy effect:** one long job delays many short jobs (FCFS's disease).

### Worked example — SAME dataset for all three (so you can compare) 🔴

Processes all arrive at time 0: **P1 burst 5, P2 burst 3, P3 burst 2.**

**FCFS (arrival order: P1, P2, P3):**

```
Gantt:  P1        P2     P3
      |0--------5|5----8|8--10|
WT:  P1 = 0
     P2 = 5 − 0 = 5     (waited while P1 ran)
     P3 = 8 − 0 = 8     (waited through P1 and P2)
     Average WT = (0 + 5 + 8)/3 = 13/3 ≈ 4.33
TAT (=WT+burst): P1=5, P2=8, P3=10 → avg = 23/3 ≈ 7.67
```

**SJF (shortest first: P3, P2, P1):**

```
Gantt:   P3    P2      P1
       |0--2|2---5|5-----10|
WT:  P3 = 0
     P2 = 2
     P1 = 5
     Average WT = (0 + 2 + 5)/3 = 7/3 ≈ 2.33   <- SMALLEST possible ✔ (SJF = optimal)
TAT: P3=2, P2=5, P1=10 → avg = 17/3 ≈ 5.67
```

**Round Robin (quantum = 3):** each job gets at most 3 time units, then goes to the back of the queue:

```
Gantt:  P1   P2   P3   P1
      |0--3|3--6|6--8|8-10|
      (P1 has 2 left after its first 3; P2 finished in its full 3;
       P3 finished in 2; P1's remaining 2 runs to completion)
Completion: P1=10, P2=6, P3=8
WT = completion − arrival − burst:
     P1 = 10 − 0 − 5 = 5   (sat while P2 and P3 ran)
     P2 = 6 − 0 − 3 = 3
     P3 = 8 − 0 − 2 = 6
     Average WT = (5 + 3 + 6)/3 = 14/3 ≈ 4.67
TAT: P1=10, P2=6, P3=8 → avg = 24/3 = 8
```

> ⚡ Compare: SJF (2.33) < FCFS (4.33) < RR (4.67). **SJF is optimal for average waiting time** — but it needs to KNOW burst times (unknown in practice) and can STARVE long jobs. RR is fair but waits more. If an MCQ asks "minimum average waiting time?" → **SJF/SRTF.**
> **Trap:** RR waiting time is NOT just "quantum × turns" — always use WT = completion − arrival − burst, or count the idle slices between runs.


## 13. Synchronization & Mutual Exclusion 🎯

**What is this, really?** Two processes touching the SAME data at the same time = chaos (one reads half-updated data). The fix: a **critical section** — a code region using shared data that only ONE process may enter at a time. Like a one-seat toilet: one person inside, others wait outside.

- **Critical section:** code segment accessing shared data → only **one process** at a time.
- Requirements: **mutual exclusion, progress, bounded waiting.** (Three rules: only one in; whoever's waiting gets in eventually; no infinite waiting.)

> 🎯 **NEC Q41:** "To enforce ______, two functions **enter-critical** and **exit-critical** are provided (taking the contended resource as argument)." → **Mutual Exclusion** (option a). enter/exit critical section = the classic mutual-exclusion primitive pattern.
> 🎯 **NEC Q90:** "If **mutual exclusion is not enforced**, what can occur?" → **Race condition** (option d). Two processes access shared data concurrently, outcome depends on interleaving → data corruption.

- **Race condition:** correctness depends on timing/interleaving of unsynchronised processes. ⚡ "Result depends on WHO runs first" = race condition.
- **Semaphores** (Dijkstra): an integer + two ATOMIC operations — **wait (P)** and **signal (V)**:
  - `wait(S)`: if S > 0 → S−− and enter; else BLOCK (wait).
  - `signal(S)`: S++ (and wake one waiter).
  - **Binary semaphore (= mutex):** value 0/1 → mutual exclusion. **Counting semaphore:** controls access to N identical resources.
- **Mutex lock:** acquire/release (only holder enters). **Monitor:** high-level construct (mutual exclusion + condition variables).
- **Peterson's algorithm / test-and-set / compare-and-swap:** hardware/software solutions.

> 🎯 **NEC Q42:** "To require an **Administrator password** for administrative tasks, what account type?" → **Administrator user account** (option a). (Least privilege: standard users can't do admin tasks.)

## 14. Deadlock 🔴🎯

**What is this, really?** Two students each hold ONE of the two books needed for a shared report, and each waits for the other to hand over theirs. Neither can ever start. That frozen standoff = **deadlock**: a set of processes each waiting for an event held by another → none proceeds.

### The 4 necessary conditions (Coffman) 🔴 — ALL FOUR must hold:

| Condition | Plain meaning |
|-----------|---------------|
| **Mutual exclusion** | a resource is ONE-at-a-time |
| **Hold and wait** | a process holds one resource WHILE waiting for another |
| **No preemption** | nobody can be forcibly taken a resource away |
| **Circular wait** | P1 waits for P2 waits for P3 waits for P1 — a closed loop |

> ⚡ **Deadlock needs ALL FOUR at once — break ANY ONE and deadlock becomes impossible.** That's prevention. (MCQ: "Deadlock occurs when all of the following hold EXCEPT…" — hunt for the option that is NOT one of these four.)

**Prevention intuition (break each condition):**
- Mutual exclusion → make resources shareable (impossible for printers, fine for read-only files).
- Hold-and-wait → request ALL resources at once before starting.
- No preemption → allow the OS to TAKE a resource away if needed.
- Circular wait → impose an ORDER: everyone may only ask for resources in numbered order (no loops possible).

**What to do about it (know the four strategies):**
- **Prevention:** break one condition structurally (above).
- **Avoidance:** **Banker's algorithm** — before granting, check the system stays in a SAFE state (never enter an unsafe state). Named after a banker who never lends money that could break the bank.
- **Detection:** run a detection algorithm (resource-allocation graph — a CYCLE = deadlock).
- **Ignorance:** the **"Ostrich algorithm"** (bury your head — used by Unix/Windows; deadlock is rare, so why pay for prevention?).

- ⚡ **Starvation ≠ deadlock:** starvation = ONE process never gets resources (others keep winning); deadlock = ALL are stuck forever. **Livelock:** processes keep changing state but make no progress (they're dancing, not frozen).

## 15. Memory Management (OS) 🔴

**What is this, really?** RAM is the scarcest resource. The OS must decide WHO sits in RAM, WHERE, and what happens when a program is bigger than RAM.

### Paging 🔴 — the locker analogy

**What is this, really?** Chop a program's logical memory into fixed-size **pages**; chop RAM into same-size **frames**. A page can go into ANY free frame — no need for contiguous space! The **page table** is the map: "my page 3 lives in frame 7". Every address = (page number, offset within page); the hardware (MMU) translates it using the page table.

```
Process view (pages)          Page table          Physical RAM (frames)
[page 0][page 1][page 2]      0→frame 5           [frame 5: page 0]
                              1→frame 9    →      [frame 9: page 1]
                              2→frame 2           [frame 2: page 2]   ...
```

- **Benefit:** eliminates **EXTERNAL fragmentation** (the "leftover gaps between programs" problem). **Internal fragmentation** remains: the last page of a program is often partly empty (average waste ≈ half a page).
- **Page fault 🔴:** the wanted page is NOT in RAM → OS traps, finds it on disk, loads a frame (may evict another page), resumes. SLOW (disk access).
- **TLB (Translation Lookaside Buffer):** a tiny CACHE of page-table entries → fast translation without walking the table every time. ⚡ TLB = "cache of the page table".
- **Demand paging:** load a page ONLY when it's referenced (don't preload everything).
- **Page replacement:** FIFO, **LRU**, Optimal (OPT), LFU, Clock. (LRU ≈ optimal in practice.)
- **Thrashing 🔴 one-liner:** so many processes page constantly that the CPU spends nearly all its time SWAPPING instead of executing — the fix is to REDUCE the degree of multiprogramming. ⚡ "Thrashing = paging storm; system busy but doing nothing."

> 🎯 **NEC Q91:** "A **page fault** occurs when…" → **"a process tries to access a page not in memory"** (option c). The OS must fetch the page from disk (slow) → trap.

### Segmentation vs paging 🔴 (classic comparison MCQ)

| | **Paging** | **Segmentation** |
|---|---|---|
| Unit size | FIXED (pages/frames) | VARIABLE (code, data, stack…) |
| Matches | what the HARDWARE does | what the PROGRAMMER thinks in |
| Fragmentation | internal (none external) | **external** |
| Protection/sharing | per page (coarse) | per segment (natural — e.g. share the code segment) |
| Page table / segment table | page table + TLB | segment table (base + limit) |

> ⚡ One-liner: **"Paging kills external fragmentation but wastes the last page; segmentation matches logical units but leaves external holes."** Paging + segmentation can be combined.

### Other memory facts (keep for MCQs)

- **Multiprogramming:** several processes in memory at once → keep CPU busy.
- **Contiguous allocation:** fixed partitions → internal & external fragmentation → **compaction** fixes external fragmentation (shuffle processes together).
- **Allocation strategies:** **first-fit** (first hole big enough — fast), **best-fit** (smallest hole that fits — least waste but needs a search), **worst-fit** (biggest hole — leaves big leftovers). ⚡ Best-fit gives the least waste per allocation.
- **Virtual memory:** program uses addresses LARGER than physical RAM; pages swapped in/out on demand. ⚡ "Virtual memory is larger than RAM because…" → "it uses DISK as extension; only active pages sit in RAM".

## 16. I/O Systems & File Management (OS)

- **Buffering** (smooths the speed mismatch between fast CPU/slow device — a holding tank), **caching** (keep copies of hot data), **spooling** (Simultaneous Peripheral Operation On-Line — e.g. a PRINT QUEUE: many jobs queue up, printer takes them one by one).
- **Device drivers** abstract hardware (one driver per device type; apps never touch hardware directly).
- I/O scheduling for disks: **FCFS, SSTF, elevator/SCAN, C-SCAN** (elevator = go one direction picking up requests, then reverse — like a real lift).
- **File system:** files in directories; **FAT, NTFS, ext4, UNIX**; metadata (**inode**); allocation (contiguous, linked, indexed).
- **File operations:** create, read, write, delete, close; access control (permissions **rwx** — read/write/execute for owner/group/other).
- **Free-space management:** bit vector, linked list, grouping.

## 17. 🎯 NEC-Favourite Facts (Ch 4 & OS) — memorise

1. **Control unit = interprets instructions & directs data flow** (ALU does arithmetic).
2. **Instruction set = instructions the processor can execute.**
3. **Ideal pipeline CPI = 1.**
4. **L1 cache = smallest, fastest, closest to CPU core** (L1 < L2 < L3).
5. **Cache replacement policy = decides which data to evict** (LRU/FIFO/LFU).
6. **Bigger cache → better hit ratio but may increase access time.**
7. **Page fault = process accesses a page NOT in memory** (fetch from disk).
8. **DMA: CPU is bypassed/on hold; transfer is I/O ↔ memory** (not CPU).
9. **DMA modes: burst (block), cycle-stealing, transparent** → **"instruction mode" is NOT a DMA mode.**
10. **Real-time kernel = core component of an RTOS.**
11. **VHDL `signal` = physical wire** (`variable` = inside-process, immediate update).
12. **VHDL modelling styles: behavioural, dataflow, structural** → **"algorithmic" is NOT a style.**
13. **Multitasking = one CPU executing multiple tasks/processes.**
14. **No mutual exclusion → race condition;** enter/exit-critical enforces **mutual exclusion**.
15. **Administrator account** for admin tasks; deadlock needs 4 conditions (mutual exclusion, hold-and-wait, no-preemption, circular wait).
16. 🔴 **Memory hierarchy order: registers > L1 > L2 > L3 > RAM > SSD > disk** (smallest/fastest at top).
17. 🔴 **SJF = minimum average waiting time (optimal); FCFS has the convoy effect; RR uses a time quantum and is fair.**
18. 🔴 **Threads share code/data/memory; each thread has its own stack, registers, PC. Process = isolated; PCB = identity card.**
19. **Average access time = hit time + miss rate × miss penalty.**
20. **Thrashing = excessive paging; CPU busy swapping, not executing. TLB = cache of page-table entries.**

---

### Quick self-test before you move on (cover the answers!)

1. Which is smallest and fastest: L1, L2, L3, or RAM? → **L1** (order: registers > L1 > L2 > L3 > RAM > SSD > disk).
2. Who does arithmetic in the CPU — CU or ALU? → **ALU** (CU interprets/directs; CU does NOT calculate).
3. Ideal pipeline with 4 stages, CPI = ? → **1**. Time for n instructions? → **(k + n − 1)τ**; speedup ≈ k.
4. During a DMA transfer, where does the data move between? → **I/O device ↔ memory directly** (CPU bypassed). Name the 3 real modes. → **burst, cycle-stealing, transparent**.
5. Hit time 5 ns, miss penalty 50 ns, hit ratio 80% — average access time? → **5 + 0.20 × 50 = 15 ns**.
6. P1(0,5), P2(0,3), P3(0,2), quantum 3 — RR Gantt order? → **P1, P2, P3, P1** (P1 finishes at 10).
7. Which scheduling gives minimum average waiting time? → **SJF** (preemptive version: SRTF).
8. Name the 4 Coffman conditions. → **mutual exclusion, hold-and-wait, no preemption, circular wait** (break any one → prevention).
9. A process is waiting for I/O completion — which state is it in? → **Waiting/Blocked** (Ready = waiting for CPU; different!).
10. What causes thrashing, and what is the TLB? → **excessive paging (swapping storm)**; TLB = **cache of page-table entries** for fast address translation.
