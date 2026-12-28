# 05 — Computer Organization, Embedded Systems & Operating System  (Syllabus Ch 4 + Ch 7 OS half)

> Covers: CPU, memory hierarchy, cache, I/O & DMA, pipeline, embedded/RTOS, VHDL; then OS (processes, scheduling, synchronization, deadlock, memory).
> 🎯 = NEC-favourite fact (appeared in official model paper).

---

# PART A — COMPUTER ORGANIZATION (Ch 4)

## 1. Von Neumann Architecture & CPU

- **Von Neumann (stored-program):** CPU + Memory + I/O share one bus; instructions & data in same memory.
- **Harvard:** separate instruction & data memory (used in DSP/microcontrollers).

### CPU = Control Unit + ALU + Registers
> 🎯 **NEC Q19:** "Purpose of the **control unit** in a CPU?" → **"To interpret instructions and control the flow of data within the CPU"** (option c). The CU decodes instructions and generates timing/control signals; it does NOT do arithmetic (that's the ALU).

- **ALU:** arithmetic (+,−,×,÷) & logic (AND,OR,NOT,XOR, shifts, compare).
- **Registers (inside CPU):**
  | Register | Holds |
  |----------|-------|
  | **PC** (Program Counter) | address of **next** instruction |
  | **IR** (Instruction Register) | current instruction |
  | **MAR** (Memory Address Register) | address to/from memory |
  | **MDR/MBR** (Memory Data Register) | data being transferred |
  | **Accumulator** | ALU operand/result |
  | General-purpose | temporary data |

> 🎯 **NEC Q22:** "An **instruction set** refers to…" → **"instructions that a processor can execute"** (option b). (CISC = many/complex instructions; RISC = few/simple, pipelined.)

### Instruction cycle
**Fetch** (PC→MAR, read memory→MDR→IR, PC++) → **Decode** (CU interprets) → **Execute** (ALU/IO) → **Store** (write back). Addressing modes: immediate, direct, indirect, register, indexed, relative, auto-increment.

## 2. Pipelining  🎯

- **Pipeline:** overlap instruction stages (Fetch–Decode–Execute–Write) so multiple instructions are in progress → higher throughput.

> 🎯 **NEC Q74:** "The **CPI (Cycles Per Instruction) in an ideal pipeline** is…" → **1** (option b). Ideal = one instruction completes per clock (throughput maximised), assuming no hazards and balanced stages.

- **Speedup (ideal, k stages)** ≈ k (number of stages); time without pipeline = N·k·τ, with ≈ (k+N−1)·τ.
- **Pipeline hazards:**
  | Hazard | Cause | Fix |
  |--------|-------|-----|
  | **Structural** | resource conflict | duplicate resources |
  | **Data** | instruction depends on previous result | **forwarding/bypassing**, stalls |
  | **Control** | branches | branch prediction, flush |
- **Superpipelining** = deeper pipeline (more stages per clock).

## 3. Memory Hierarchy & Cache  🎯

```
Registers → L1 → L2 → L3 → Main RAM → SSD/Disk → Tape   (faster↓, bigger↑, cost/bit↓)
```

> 🎯 **NEC Q76:** "Which cache level is **smallest, fastest, and closest to the CPU core**?" → **L1 Cache** (option a). Order: L1 < L2 < L3 in size; L1 is fastest & nearest.

> 🎯 **NEC Q20:** "Purpose of the **cache replacement policy**?" → **"To determine which data to evict from the cache when space is needed"** (option b). Policies: **LRU** (least-recently-used), FIFO, LFU, MRU, random.

> 🎯 **NEC Q75:** "**Increasing cache size** generally…" → **"improves hit ratio but may increase access time"** (option b). Bigger cache → more hits (better), but larger caches can be slower (longer access) — a trade-off.

- **Hit/miss:** hit = data in cache (fast); miss = fetch from lower level.
- **Hit ratio** = hits/accesses; **miss rate** = 1 − hit ratio; **average access time** = hit_time + miss_rate × miss_penalty.
- **Locality of reference:** temporal (soon-reused) & spatial (nearby addresses) → why caches work.

### Cache mapping
| Type | Idea | Trade-off |
|------|------|-----------|
| **Direct mapping** | each main block → **one** cache line | simple, but conflict misses |
| **Fully associative** | block → **any** line | flexible, costly (compare all tags) |
| **Set-associative** | block → a **set** of lines | compromise (e.g., 4-way, 8-way) |

- Address split: **tag + index (line) + offset (byte within block)**.
- **Write policy:** write-through (write cache+memory) vs write-back (write cache, flush on eviction, needs dirty bit).

## 4. Virtual Memory & Paging

- **Virtual memory:** program uses addresses larger than physical RAM; pages swapped in/out.
- **Paging:** memory split into fixed **pages** (logical) ↔ **frames** (physical); page table maps them.
- **Page fault:**

> 🎯 **NEC Q91:** "A **page fault** occurs when…" → **"a process tries to access a page not in memory"** (option c). The OS must fetch the page from disk (slow) → trap.

- **TLB** (Translation Lookaside Buffer): cache of page-table entries → fast translation.
- **Thrashing:** excessive paging (process spends more time swapping than executing) → reduce degree of multiprogramming.
- **Segmentation:** variable-size segments (logical units); paging + segmentation possible.
- **Demand paging:** load pages only when referenced.

## 5. I/O & DMA  🎯

### I/O methods
| Method | CPU role | Speed |
|--------|----------|-------|
| **Programmed I/O** (polling) | CPU constantly checks device status | slow, wastes CPU |
| **Interrupt-driven I/O** | device interrupts CPU on ready | better for slow/random I/O |
| **DMA** | special controller transfers, CPU bypassed | **fast for blocks** |

### DMA (Direct Memory Access)
> 🎯 **NEC Q66:** "During a DMA transfer, the CPU is…" → **"bypassed or put on hold"** (option c). The DMA controller takes over the bus; CPU is idle/holds (not actively moving data).

> 🎯 **NEC Q76:** "In DMA, data transfer is directly between…" → **"I/O device and memory"** (option c). CPU is NOT in the data path.

**DMA controller** contains: address register, word count, control/status, bus arbitration. CPU initializes (source, destination, count), then DMA moves the whole block.

**DMA transfer modes:**
> 🎯 **NEC Q21:** "Which is **NOT** a type of DMA transfer mode?" → **Instruction mode** (option d). The real modes are:
> - **Burst (block) mode** — hold the bus, transfer the whole block at once (fast, blocks CPU).
> - **Cycle-stealing mode** — steal **one word** at a time, then release the bus (CPU and DMA interleave).
> - **Transparent mode** — DMA uses the bus only when the CPU isn't using it.
> "Instruction mode" is **not** a DMA mode (CPU-per-instruction transfer = programmed I/O). Note: "interrupt mode" is also not a *transfer* mode per se — but the exam's clearest wrong answer here is **Instruction mode**.

- **Channel I/O:** dedicated I/O processor (channels) — more autonomous than DMA.

## 6. Buses & Performance

- **Bus:** shared communication path — **address** (unidirectional), **data** (bidirectional), **control** buses.
- **Multiplexed bus:** address & data share lines (saves pins; e.g., 8085 AD₀–AD₇).
- **Performance metrics:**
  - **Clock rate** (Hz), **CPI** (cycles/instruction), **CPU time = Instruction count × CPI × clock period**.
  - **MIPS** = millions of instructions/sec; **MFLOPS** (float); **throughput**; **response time**.
  - **Amdahl's law:** speedup limited by the fraction that can't be improved.

## 7. Embedded Systems & RTOS  🎯

- **Embedded system:** dedicated microcontroller-based system for a specific function (washed-in machines): fridge controller, car ECU, etc. HW + FW constraints (power, real-time, size).
- **Microcontroller (MCU):** CPU + memory + I/O **on one chip** (vs microprocessor needing external chips).
- **RTOS (Real-Time OS):** guarantees timing deadlines.
  - **Hard real-time:** missing a deadline = **catastrophic failure** (airbag, pacemaker).
  - **Soft real-time:** deadline miss = degraded quality (video streaming).

> 🎯 **NEC Q23:** "What is a **real-time kernel**?" → **"The core component of a real-time operating system"** (option a). The kernel provides scheduling, task management, IPC, and guarantees timing.

- **Scheduler:** preemptive priority-based (rate-monotonic / EDF); task states; context switch cost matters.
- **IPC in embedded:** semaphores, message queues, flags.
- **Watchdog timer:** resets hung systems.

## 8. VHDL / Hardware Description & ICs  🎯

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

## 9. OS Basics & Types

- **OS = resource manager + abstraction layer** between hardware & programs. Manages CPU, memory, I/O, files; provides a UI.
- Functions: **process management, memory management, storage/file management, I/O, security, protection**.
- **Types:** batch, **time-sharing/multitasking**, distributed, **real-time**, network, mobile, multiprogramming.

> 🎯 **NEC Q77 (shared):** "What is **multitasking** in an OS?" → **"Executing multiple tasks or processes by a single CPU"** (option c). Multiple processes share one (or few) CPUs via rapid switching (time-slicing). (Not "multiple computers" or "one task on multiple CPUs".)

- **Kernel:** core of the OS (runs in kernel mode). **User mode vs kernel mode** (privileged).
- **System calls:** interface to OS (fork, exec, read, write, open, close, wait, exit).
- **Monolithic vs microkernel**; **exokernel**.

## 10. Processes & Threads

- **Process:** program in execution (isolated; own memory space, PC, registers, stack, heap).
- **PCB (Process Control Block):** stores process state, PC, registers, memory mgmt info, I/O status, priority.
- **Process states:**
  **New → Ready → Running → Waiting (blocked) → Terminated.**
  - Ready = waiting for CPU; Running = on CPU; Waiting = waiting for event/IO.
- **Context switch:** save old process state (PCB), load new — **overhead** (no user work done).
- **Threads:** lightweight processes **within** a process; share code/data/memory; each has own stack, registers, PC. **Benefits:** concurrency, lower creation/switch cost, communication.
  - **User vs kernel threads**; multithreading models (many-to-one, one-to-one, many-to-many).

## 11. CPU Scheduling

> 🎯 (Ch 7) Scheduler decides **which ready process runs next** (and when).

| Algorithm | Type | Notes |
|-----------|------|-------|
| **FCFS** (First-Come-First-Served) | non-preemptive | simple; **convoy effect** (short waits behind long) |
| **SJF** (Shortest Job First) | non-preemptive | **optimal** avg waiting time |
| **SRTF** (Shortest Remaining Time First) | **preemptive** | SJF version |
| **Round Robin (RR)** | preemptive | time quantum; fair; good for time-sharing |
| **Priority** | either | starvation possible → **aging** fixes it |
| **Multilevel feedback queue** | | combines above |

- **Metrics:** waiting time, turnaround time (completion − arrival), response time, throughput, CPU utilisation.
- **Gantt chart:** visualise the schedule; compute avg waiting/turnaround.
- **Preemptive** = OS can interrupt a running process; **non-preemptive** = runs to completion/block.
- **Starvation:** low-priority process never runs; **aging** = gradually raise priority.
- **Convoy effect:** one long job delays many short jobs (FCFS).

## 12. Synchronization & Mutual Exclusion  🎯

- **Critical section:** code segment accessing shared data → only **one process** at a time.
- Requirements: **mutual exclusion, progress, bounded waiting.**

> 🎯 **NEC Q41:** "To enforce ______, two functions **enter-critical** and **exit-critical** are provided (taking the contended resource as argument)." → **Mutual Exclusion** (option a). enter/exit critical section = the classic mutual-exclusion primitive pattern.

> 🎯 **NEC Q90:** "If **mutual exclusion is not enforced**, what can occur?" → **Race condition** (option d). Two processes access shared data concurrently, outcome depends on interleaving → data corruption.

- **Race condition:** correctness depends on timing/interleaving of unsynchronised processes.
- **Semaphores** (Dijkstra): integer + **wait (P)** and **signal (V)** operations (atomic).
  - **Binary semaphore (= mutex):** value 0/1 → mutual exclusion.
  - **Counting semaphore:** range → controls access to N identical resources.
  - `wait(S)`: if S>0 → S−−, else block; `signal(S)`: S++ (wake a waiter).
- **Mutex lock:** acquire/release (only holder enters critical section).
- **Monitor:** high-level construct (mutual exclusion + condition variables).
- **Peterson's algorithm / test-and-set / compare-and-swap:** hardware/software solutions.

> 🎯 **NEC Q42:** "To require an **Administrator password** for administrative tasks, what account type?" → **Administrator user account** (option a). (Least privilege: standard users can't do admin tasks.)

## 13. Deadlock

- **Deadlock:** set of processes each waiting for an event held by another → none proceeds.
- **4 necessary conditions (Coffman):** **mutual exclusion, hold-and-wait, no preemption, circular wait** — deadlock needs **all four**; break any → prevent deadlock.
- **Methods:**
  - **Prevention:** break one condition (e.g., allow preemption, impose ordering on resources).
  - **Avoidance:** **Banker's algorithm** (safe/unsafe states, resource-allocation graph).
  - **Detection:** detection algorithm (resource-allocation graph cycle).
  - **Ignorance:** "Ostrich algorithm" (used by Unix/Windows).
- **Starvation ≠ deadlock:** starvation = a process never gets resources (others keep taking them); deadlock = all stuck.
- **Livelock:** processes keep changing state but make no progress (unlike deadlock where they're frozen).

## 14. Memory Management (OS)

- **Multiprogramming:** several processes in memory → keep CPU busy.
- **Contiguous allocation:** fixed/partitioned (internal & external fragmentation) → **compaction** fixes external fragmentation.
- **Paging:** fixed pages/frames (see §4) → eliminates external fragmentation; page table, TLB.
- **Segmentation:** variable segments → protection & sharing.
- **Virtual memory:** demand paging, locality.
- **Page replacement:** FIFO, LRU, Optimal (OPT), LFU, Clock. (LRU ≈ optimal.)
- **Allocation:** first-fit, best-fit, worst-fit (fragmentation trade-offs).

## 15. I/O Systems & File Management (OS)

- **Buffering** (smooth speed mismatch), **caching**, **spooling** (Simultaneous Peripheral Operation On-Line — e.g., print queue).
- **Device drivers** abstract hardware; I/O scheduling (FCFS, SSTF, elevator/SCAN, C-SCAN for disk).
- **File system:** files in directories; **FAT, NTFS, ext4, UNIX**; metadata (inode); allocation (contiguous, linked, indexed).
- **File operations:** create, read, write, delete, close; access control (permissions rwx).
- **Free-space management:** bit vector, linked list, grouping.

## 16. 🎯 NEC-Favourite Facts (Ch 4 & OS) — memorise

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
