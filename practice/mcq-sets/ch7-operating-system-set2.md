> Source: https://nec-license.gitbook.io/books/7.-data-structures-and-algorithm-database-system-and-operating-system/mcqs/mcqs-on-operating-system/set-2.md
> What: Computer book ch.7 — Operating system MCQ set 2
> Date: unknown

> For the complete documentation index, see [llms.txt](https://nec-license.gitbook.io/books/llms.txt). Markdown versions of documentation pages are available by appending `.md` to page URLs; this page is available as [Markdown](https://nec-license.gitbook.io/books/7.-data-structures-and-algorithm-database-system-and-operating-system/mcqs/mcqs-on-operating-system/set-2.md). Agents can also search and read this documentation through its [MCP server](https://nec-license.gitbook.io/books/~gitbook/mcp).

# set-2

#### 51. Which of the following is true?

1. Overlays are used to increase the size of physical memory
2. Overlays are used to increase the logical address space
3. When overlays are used, the size of a process is not limited to the size of physical memory
4. Overlays are used whenever the physical address space is smaller than the logical address space

<details>

<summary>Show me the answer</summary>

**Answer:** 3. When overlays are used, the size of a process is not limited to the size of physical memory

**What this question is asking:** What overlays let a program do.

**The one fact/formula you need:** Overlays split a program into segments and keep only the needed segments in memory — so a process can be BIGGER than physical memory.

**Steps:**
1. Physical memory size is a hardware fact — overlays cannot change it (kills option 1).
2. Segments swap in and out, so process size escapes the physical-memory limit.
3. → option 3.

**Trap:** Options 2 and 4 sound related but are loose statements — the precise benefit is "process size not limited by physical memory".

</details>

#### 52. In partitioned memory allocation scheme:

1. Best-fit algorithm is always better than the first-fit algorithm
2. First-fit algorithm is always better than the best-fit algorithm
3. Superiority of the first-fit and best-fit algorithms depends on the sequence of memory requests
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Superiority of the first-fit and best-fit algorithms depends on the sequence of memory requests

**What this question is asking:** Whether first-fit or best-fit is better in partitioned memory allocation.

**The one fact/formula you need:** Neither is universally better — which one wins depends on the SEQUENCE of memory requests.

**Steps:**
1. First-fit is faster (fewer comparisons) but can scatter bigger holes.
2. Best-fit finds tighter matches but scans more and can leave awkward slivers.
3. Neither "always" claim holds → option 3.

**Trap:** Both "always better" options (1 and 2) are traps — algorithm performance is request-sequence dependent.

</details>

#### 53. Cascading termination refers to the termination of all child processes before the parent terminates:

1. Normally
2. Normally or abnormally
3. Abnormally
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Normally or abnormally

**What this question is asking:** When cascading termination (parent's exit killing all children) happens.

**The one fact/formula you need:** Cascading termination works in BOTH cases — a parent terminating NORMALLY or ABNORMALLY takes its children down with it.

**Steps:**
1. Normal exit (parent finishes its work) → children terminated too.
2. Abnormal exit (parent crashes or is killed) → children terminated as well.
3. Both paths → option 2.

**Trap:** "Normally or abnormally" is the whole point — if only one case applied, the question would be trivial.

</details>

#### 54. For implementing a multiprogramming operating system:

1. Special support from the processor is essential
2. Special support from the processor is not essential
3. Cache memory must be available
4. More than one processor must be available

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Special support from the processor is not essential

**What this question is asking:** Whether multiprogramming needs special processor support, per the book's key.

**The one fact/formula you need:** The book's answer: NO special processor support is essential — multiple processes simply reside in memory and share one CPU by interleaving.

**Steps:**
1. The core idea is residency + time-slicing, which software can orchestrate.
2. Cache and multiple processors are about speed, not multiprogramming.
3. → option 2.

**Trap:** In practice a timer interrupt helps preempt processes — but the book's key says special support is NOT essential; follow the key.

</details>

#### 55. Consider a system having ‘m’ resources of the same type. These resources are shared by 3 processes A, B, C, which have time demands of 3, 4, 6 respectively. The minimum value of ‘m’ that ensures that deadlock will never occur is:

1. 11
2. 12
3. 13
4. 14

<details>

<summary>Show me the answer</summary>

**Answer:** 1. 11

**What this question is asking:** Minimum m (resources) that guarantees no deadlock for 3 processes with max demands 3, 4, 6.

**The one fact/formula you need:** The formula for different demands: m = (sum of each demand − 1) + 1.

**Steps:**
1. Worst case: each process holds one less than its max: 2 + 3 + 5 = 10 units held.
2. One more unit lets SOME process finish: 10 + 1 = 11.
3. → option 1.

**Trap:** With m = 10 all three could hold 2, 3, 5 and wait forever — the "+1" unit is what breaks the stand-off.

</details>

#### 56. A system has 3 processes sharing 4 resources. If each process needs a maximum of 2 units, then deadlock:

1. Can never occur
2. Has to occur
3. May occur
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Can never occur

**What this question is asking:** Whether deadlock can occur with 3 processes, 4 resources, each needing max 2.

**The one fact/formula you need:** The guarantee test: n × (max − 1) + 1 ≤ available resources → deadlock impossible. Here 3 × 1 + 1 = 4 = 4.

**Steps:**
1. Worst case: each process holds 1 (total 3), one resource remains.
2. That last unit lets one process reach its max of 2 and finish, releasing resources.
3. 4 units satisfy the test exactly → deadlock can never occur → option 1.

**Trap:** One resource short (3 units) and deadlock becomes possible — the boundary case is exactly met here.

</details>

#### 57. ‘m’ processes share ‘n’ resources of the same type. The maximum need of each process does not exceed ‘n’, and the sum of all their maximum needs is always less than m + n. In this setup, deadlock:

1. Can never occur
2. Has to occur
3. May occur
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Can never occur

**What this question is asking:** When m processes share n resources and the SUM of max needs is less than m + n, can deadlock occur?

**The one fact/formula you need:** The book's result: under that condition deadlock CAN NEVER occur — the total demand is too small for everyone to stall simultaneously.

**Steps:**
1. Deadlock needs every process holding resources while waiting for more.
2. Sum of needs < m + n means at least one process can always be fully served.
3. Someone finishes, releases, and the chain unwinds → option 1.

**Trap:** "May occur" (option 3) feels safe for a deadlock question — but this inequality is a PROVEN deadlock-free guarantee.

</details>

#### 58. A process refers to 5 pages, A, B, C, D, and E, in the order: A; B; C; D; A; E; B; C; D; E. If the page replacement algorithm is FIFO, the number of page faults with an empty internal store of 3 frames is:

1. 8
2. 10
3. 9
4. 7

> ⚠️ **BROKEN QUESTION — do not memorize the answer.** Tracing FIFO with 3 empty frames on A,B,C,D,A,E,B,C,D,E: every reference misses (A,B,C fill; then D evicts A, A evicts B, E evicts C, B evicts D, C evicts A, D evicts E, E evicts B) → **10 faults**, yet the key is 9 and even the old explanation's own trace contradicts its conclusion. Concept tested: **FIFO: evict the oldest-loaded page; count misses only**. Exam tactic: flag in Pass 1; in Pass 2, trust the trace over the key — answer 10 — and move on within 60 seconds.

<details>

<summary>Show me the answer</summary>

**Answer:** 3. 9

**What this question is asking:** FIFO page-fault count for references A,B,C,D,A,E,B,C,D,E with 3 empty frames.

**The one fact/formula you need:** The rule being tested: FIFO evicts the OLDEST-LOADED page; trace frame contents at every reference.

**Steps:**
1. A,B,C fill the frames (faults 1–3).
2. D evicts A (f4), A evicts B (f5), E evicts C (f6), B evicts D (f7), C evicts A (f8), D evicts E (f9).
3. Final reference E evicts B (f10) — every one of the 10 references misses.
4. The true count is 10, but the keyed answer is 9 — the question is broken (see the ⚠️ note above); do not memorize "9".

**Trap:** Trace it yourself — with this reference string FIFO misses on EVERY reference (10 faults); flag the mismatch and move on in 60 seconds.

</details>

#### 59. Distributed systems should:

1. Meet prescribed time constraints
2. Aim for better system utilization
3. Aim for better resource sharing
4. Aim for low system overhead

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Aim for better resource sharing

**What this question is asking:** What distributed systems aim for.

**The one fact/formula you need:** Distributed systems exist to SHARE RESOURCES — CPUs, memory and storage across connected machines.

**Steps:**
1. Multiple nodes pool their hardware and data.
2. Resource sharing is the design goal stated by the book.
3. → option 3.

**Trap:** Time constraints (option 1) describe REAL-TIME systems — a different classification axis.

</details>

#### 60. The main function of shared memory is:

1. Use primary memory efficiently
2. Do inter-process communication
3. Do intra-process communication
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Do inter-process communication

**What this question is asking:** The main function of shared memory.

**The one fact/formula you need:** Shared memory = a memory region multiple processes can read/write — its purpose is INTER-PROCESS communication (IPC).

**Steps:**
1. Processes deposit data in the shared region; others read it directly.
2. It is the fastest IPC mechanism — no kernel copying per message.
3. → option 2.

**Trap:** "Intra-process" (option 3) means communication WITHIN one process — shared memory is about BETWEEN processes.

</details>

#### 61. Which of the following is the most suitable scheduling scheme in a real-time operating system?

1. Round-robin
2. Pre-emptive scheduling
3. First-come-first-serve
4. Random scheduling

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Pre-emptive scheduling

**What this question is asking:** The best scheduling scheme for a real-time OS.

**The one fact/formula you need:** Pre-emptive scheduling — high-priority tasks must be able to interrupt lower-priority ones to meet deadlines.

**Steps:**
1. Deadlines are hard; waiting for a job to finish voluntarily is too risky.
2. Pre-emption guarantees urgent work runs immediately.
3. → option 2.

**Trap:** FCFS would let a long low-priority job block a critical task — real-time systems cannot afford that.

</details>

#### 62. ‘Aging’ is:

1. Keeping track of cache contents
2. Keeping track of what pages are currently residing in the memory
3. Keeping track of how many times a given page is referenced
4. Increasing the priority of jobs to ensure termination in a finite time

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Increasing the priority of jobs to ensure termination in a finite time

**What this question is asking:** What "aging" means in scheduling.

**The one fact/formula you need:** Aging = gradually INCREASING the priority of long-waiting jobs so starvation ends in finite time.

**Steps:**
1. A job that waits a long time gets its priority bumped.
2. Eventually its priority is high enough that it MUST run.
3. Guarantees termination for every job → option 4.

**Trap:** Options 1–3 describe cache/page tracking — aging is a SCHEDULING anti-starvation technique.

</details>

#### 63. If there are 32 segments, each of size 1 Kbytes, then the logical address should have:

1. 13 bits
2. 14 bits
3. 15 bits
4. 16 bits

<details>

<summary>Show me the answer</summary>

**Answer:** 3. 15 bits

**What this question is asking:** Logical-address width for 32 segments of 1KB each.

**The one fact/formula you need:** Segment bits = log2(32) = 5; offset bits = log2(1024) = 10; total = 5 + 10 = 15 bits.

**Steps:**
1. 32 segments need 5 bits to name one.
2. 1KB = 2^10 bytes → 10-bit offset.
3. 5 + 10 = 15 → option 3.

**Trap:** Don't forget the OFFSET — segment number alone (5 bits) would be option-less; both fields count.

</details>

#### 64. Disk requests come to a disk driver for cylinders in the order 10, 22, 20, 2, 40, 6, and 38 at a time when a disk drive is reading from cylinder 20. The seek time is 6 ms per cylinder. The total seek time, if the disk arm scheduling algorithm is first-come-first-served, is:

1. 360 ms
2. 850 ms
3. 900 ms
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. None of the above

**What this question is asking:** FCFS disk-seek total from cylinder 20 for requests 10, 22, 20, 2, 40, 6, 38 at 6 ms per cylinder.

**The one fact/formula you need:** FCFS services requests IN ORDER — sum |current − next| over the path, then multiply by 6 ms.

**Steps:**
1. Path: 20→10 (10), 10→22 (12), 22→20 (2), 20→2 (18), 2→40 (38), 40→6 (34), 6→38 (32).
2. Total cylinders = 146 → 146 × 6 = 876 ms.
3. 876 ms is not among {360, 850, 900} → "None of the above" → option 4.

**Trap:** The keyed "None of the above" is genuinely correct here — do the arithmetic and trust it over the printed numbers.

</details>

#### 65. A certain moving arm disk storage with one head has the following specifications:

* Number of tracks/recording surface = 200
* Disk rotation speed = 2400 rpm
* Track storage capacity = 62500 bits\
  The average latency time (assume that the head can move from one track to another only by traversing the entire track) is:

1. 2.5 s
2. 2.9 s
3. 3.1 s
4. 3.6 s

> ⚠️ **BROKEN QUESTION — do not memorize the answer.** One rotation at 2400 rpm = 60/2400 = 0.025 s = 25 ms ⇒ average rotational latency = 12.5 ms — none of the options (2.5 s to 3.6 s) is within a factor of 1000 of this, and the explanation forces the key ("assuming a typo in the question"). Even adding the truncated "traversing the entire track" seek term does not land on any option in seconds. Concept tested: **average latency = ½ × (60/rpm); access time = seek + latency**. Exam tactic: flag in Pass 1; in Pass 2, do not spend more than 60 seconds.

<details>

<summary>Show me the answer</summary>

**Answer:** 1. 2.5 s

**What this question is asking:** Average latency of a 2400-rpm disk.

**The one fact/formula you need:** Average rotational latency = ½ × one full rotation = ½ × (60/2400) s = 12.5 ms.

**Steps:**
1. One revolution takes 60/2400 = 0.025 s = 25 ms.
2. On average the target sector is half a revolution away → 12.5 ms.
3. No option (2.5 s to 3.6 s) is close — the question is broken (see the ⚠️ note above); do not memorize "2.5 s".

**Trap:** Memorize the formula — average latency = ½ × (60/rpm); here the options are off by a factor of ~1000, so flag and move on.

</details>

#### 66. Memory protection is normally done by the:

1. Operating system
2. Compiler
3. Processor and the associated hardware
4. User program

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Processor and the associated hardware

**What this question is asking:** Who normally enforces memory protection.

**The one fact/formula you need:** The PROCESSOR and its hardware — the MMU (with registers like bound/fence limits) checks every address in hardware.

**Steps:**
1. The OS SETS UP the protection values, but the checking happens in hardware.
2. Every memory reference passes through the MMU — software can't be trusted to police itself.
3. → option 3.

**Trap:** "Operating system" (option 1) is the tempting answer — the OS configures protection, but the hardware ENFORCES it.

</details>

#### 67. Which of the following scheduling algorithms gives the minimum average waiting time?

1. FCFS
2. SJF
3. Round-robin
4. Priority

<details>

<summary>Show me the answer</summary>

**Answer:** 2. SJF

**What this question is asking:** Which scheduling algorithm minimizes average waiting time.

**The one fact/formula you need:** SJF (Shortest Job First) — provably the minimum average waiting time among the listed policies.

**Steps:**
1. Running short jobs first gets many jobs done quickly.
2. The waiting-time sum shrinks to its minimum (a classic proven result).
3. → option 2.

**Trap:** SJF needs to KNOW burst times (usually estimated) — but as a theoretical minimum-average-waiting-time answer, it is SJF.

</details>

#### 68. In a paged segmented scheme of memory management, the segment table itself must have a page table because:

1. The segment table is often too large to fit in one page
2. Each segment is spread over a number of pages
3. Segment tables point to page tables and not to the physical location of the segment
4. The processor’s description base register points to a page table

<details>

<summary>Show me the answer</summary>

**Answer:** 1. The segment table is often too large to fit in one page

**What this question is asking:** Why the segment table in paged segmentation needs its own page table.

**The one fact/formula you need:** The segment table is often TOO LARGE to fit in one page — so it gets paged like any other data.

**Steps:**
1. Many segments → a big table.
2. If the table exceeds one page, it must be spread across pages — needing page-table machinery.
3. Size is the reason → option 1.

**Trap:** Options 2–4 describe other paging facts — the specific reason asked here is the segment table's SIZE.

</details>

#### 69. Which of the following page replacement algorithms suffers from Belady’s anomaly?

1. Optimal replacement
2. FIFO
3. LRU
4. Both optimal replacement and FIFO

<details>

<summary>Show me the answer</summary>

**Answer:** 2. FIFO

**What this question is asking:** Which page-replacement algorithm suffers Belady's anomaly.

**The one fact/formula you need:** FIFO — more frames can INCREASE page faults (Belady's anomaly). LRU and optimal never do.

**Steps:**
1. Optimal and LRU are stack algorithms — anomaly-free by proof.
2. FIFO's age-only eviction breaks monotonicity on certain strings.
3. → option 2.

**Trap:** Don't pick option 4 — optimal replacement is anomaly-FREE; FIFO is the sole sufferer here.

</details>

#### 70. Which of the following scheduling policies is well suited for a time-shared operating system?

1. Shortest job first
2. First come first serve
3. Round robin
4. Elevator

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Round robin

**What this question is asking:** The scheduling policy suited to time-shared systems.

**The one fact/formula you need:** Round robin — every process gets a fixed quantum, giving fair, responsive sharing.

**Steps:**
1. Time-sharing demands everyone gets a turn quickly.
2. RR's equal slices deliver exactly that fairness.
3. SJF/FCFS let long jobs hog the CPU; elevator (SCAN) is a DISK algorithm → option 3.

**Trap:** "Elevator" is a disk-scheduling algorithm planted among CPU schedulers — spot the category mismatch.

</details>

#### 71. The address sequence generated by tracing a particular program executing in a pure demand paging system with 100 records per page, with 1 free main memory frame is recorded as follows. What is the number of page faults?

0100, 0200, 0430, 0499, 0510, 0530, 0560, 0120, 0220, 0240, 0260, 0320, 0370.

1. 13
2. 8
3. 7
4. 10

<details>

<summary>Show me the answer</summary>

**Answer:** 3. 7

**What this question is asking:** Page-fault count for references 0100, 0200, 0430, 0499, 0510, 0530, 0560, 0120, 0220, 0240, 0260, 0320, 0370 with 100 records/page and only 1 free frame.

**The one fact/formula you need:** With 1 frame, EVERY change of page is a fault — divide each address by 100 to get its page number.

**Steps:**
1. Page sequence: 1, 2, 4, 4, 5, 5, 5, 1, 2, 2, 2, 3, 3.
2. Faults occur at every page CHANGE: 1→2, 2→4, 4→5, 5→1, 1→2, 2→3 = 6 changes, plus the initial load of page 1 = 7.
3. → option 3 (the old explanation wrongly counted unique pages; the keyed 7 is correct).

**Trap:** Count CHANGES, not unique pages — repeated accesses to the same page are hits even though the page number reappears.

</details>

#### 72. A computer system has 4 K word cache organized in a block-set-associative manner, with 4 blocks per set, 64 words per block. The number of bits in SET and WORD fields of the main memory address format is:

1. 14, 4
2. 6, 4
3. 7, 2
4. 4, 6

<details>

<summary>Show me the answer</summary>

**Answer:** 4. 4, 6

**What this question is asking:** SET and WORD field bit widths for a 4K-word, 4-way block-set-associative cache with 64 words/block.

**The one fact/formula you need:** Sets = cache words / (blocks per set × words per block) = 4096/(4 × 64) = 16 → SET = log2(16) = 4 bits; WORD = log2(64) = 6 bits.

**Steps:**
1. 16 sets need 4 bits to identify.
2. 64 words per block need 6 bits to locate a word inside it.
3. (4, 6) → option 4.

**Trap:** The TAG field takes the rest — the question asks only SET and WORD, in that order.

</details>

#### 73. A memory page containing a heavily used variable that was initialized very early and is in constant use is removed when the page replacement algorithm is used:

1. LRU
2. FIFO
3. LFU
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. FIFO

**What this question is asking:** Which algorithm can evict a HEAVILY used page that was loaded early.

**The one fact/formula you need:** FIFO — it evicts by AGE only, ignoring usage; an old but hot page is exactly FIFO's victim.

**Steps:**
1. LRU would keep it (used recently), LFU would keep it (used often).
2. FIFO sees only "loaded earliest" → evicts regardless of use.
3. → option 2.

**Trap:** The phrase "initialized very early" is the clue — EARLY LOADING is what FIFO punishes.

</details>

#### 74. A demand paging system, with the page table held in registers, takes 5 ms to service a page fault if an empty page is available, or if the page to be replaced is not dirty. It takes 15 ms if the replaced page is dirty. Memory access time is 1 microsecond. Assume we want an effective access time of 2 microseconds and that the page to be replaced is dirty 60% of the time. What is the approximate maximum acceptable page fault rate to meet this access time requirement?

1. 0.1%
2. 1.0%
3. 2.5%
4. 0.01%

<details>

<summary>Show me the answer</summary>

**Answer:** 4. 0.01%

**What this question is asking:** Maximum page-fault rate p for EAT = 2 μs when fault service averages 11 ms.

**The one fact/formula you need:** EAT = (1−p) × 1 μs + p × 11000 μs; fault service = 0.4 × 5 ms + 0.6 × 15 ms = 11 ms.

**Steps:**
1. 2 = 1 − p + 11000p → 1 = 10999p → p ≈ 0.00009.
2. That is about 0.01%.
3. → option 4.

**Trap:** Convert units first — 11 ms is 11000 μs; mixing ms and μs is the classic error in this problem.

</details>

#### 75. Memory protection is normally done by the:

1. Operating system
2. Compiler
3. Processor and the associated hardware
4. User program

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Processor and the associated hardware

**What this question is asking:** Who normally enforces memory protection. (Duplicate of Q66.)

**The one fact/formula you need:** The PROCESSOR and its hardware — the MMU (with registers like bound/fence limits) checks every address in hardware.

**Steps:**
1. The OS SETS UP the protection values, but the checking happens in hardware.
2. Every memory reference passes through the MMU — software can't be trusted to police itself.
3. → option 3.

**Trap:** "Operating system" (option 1) is the tempting answer — the OS configures protection, but the hardware ENFORCES it.

</details>

#### 76. Which of the following scheduling algorithms gives the minimum average waiting time?

1. FCFS
2. SJF
3. Round-robin
4. Priority

<details>

<summary>Show me the answer</summary>

**Answer:** 2. SJF

**What this question is asking:** Which scheduling algorithm minimizes average waiting time. (Duplicate of Q67.)

**The one fact/formula you need:** SJF (Shortest Job First) — provably the minimum average waiting time among the listed policies.

**Steps:**
1. Running short jobs first gets many jobs done quickly.
2. The waiting-time sum shrinks to its minimum (a classic proven result).
3. → option 2.

**Trap:** SJF needs to KNOW burst times (usually estimated) — but as a theoretical minimum-average-waiting-time answer, it is SJF.

</details>

#### 77. In a paged segmented scheme of memory management, the segment table itself must have a page table because:

1. The segment table is often too large to fit in one page
2. Each segment is spread over a number of pages
3. Segment tables point to page tables and not to the physical location of the segment
4. The processor’s description base register points to a page table

<details>

<summary>Show me the answer</summary>

**Answer:** 1. The segment table is often too large to fit in one page

**What this question is asking:** Why the segment table in paged segmentation needs its own page table. (Duplicate of Q68.)

**The one fact/formula you need:** The segment table is often TOO LARGE to fit in one page — so it gets paged like any other data.

**Steps:**
1. Many segments → a big table.
2. If the table exceeds one page, it must be spread across pages — needing page-table machinery.
3. Size is the reason → option 1.

**Trap:** Options 2–4 describe other paging facts — the specific reason asked here is the segment table's SIZE.

</details>

#### 78. Which of the following page replacement algorithms suffers from Belady’s anomaly?

1. Optimal replacement
2. FIFO
3. LRU
4. Both optimal replacement and FIFO

<details>

<summary>Show me the answer</summary>

**Answer:** 2. FIFO

**What this question is asking:** Which page-replacement algorithm suffers Belady's anomaly. (Duplicate of Q69.)

**The one fact/formula you need:** FIFO — more frames can INCREASE page faults (Belady's anomaly). LRU and optimal never do.

**Steps:**
1. Optimal and LRU are stack algorithms — anomaly-free by proof.
2. FIFO's age-only eviction breaks monotonicity on certain strings.
3. → option 2.

**Trap:** Don't pick option 4 — optimal replacement is anomaly-FREE; FIFO is the sole sufferer here.

</details>

#### 79. Which of the following scheduling policies is well suited for a time-shared operating system?

1. Shortest job first
2. First come first serve
3. Round robin
4. Elevator

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Round robin

**What this question is asking:** The scheduling policy suited to time-shared systems. (Duplicate of Q70.)

**The one fact/formula you need:** Round robin — every process gets a fixed quantum, giving fair, responsive sharing.

**Steps:**
1. Time-sharing demands everyone gets a turn quickly.
2. RR's equal slices deliver exactly that fairness.
3. SJF/FCFS let long jobs hog the CPU; elevator (SCAN) is a DISK algorithm → option 3.

**Trap:** "Elevator" is a disk-scheduling algorithm planted among CPU schedulers — spot the category mismatch.

</details>

#### 80. The address sequence generated by tracing a particular program executing in a pure demand paging system with 100 records per page, with 1 free main memory frame is recorded as follows. What is the number of page faults?

0100, 0200, 0430, 0499, 0510, 0530, 0560, 0120, 0220, 0240, 0260, 0320, 0370.

1. 13
2. 8
3. 7
4. 10

<details>

<summary>Show me the answer</summary>

**Answer:** 3. 7

**What this question is asking:** Page-fault count for the same 1-frame demand-paging trace. (Duplicate of Q71.)

**The one fact/formula you need:** With 1 frame, EVERY change of page is a fault — divide each address by 100 to get its page number.

**Steps:**
1. Page sequence: 1, 2, 4, 4, 5, 5, 5, 1, 2, 2, 2, 3, 3.
2. Faults occur at every page CHANGE: 1→2, 2→4, 4→5, 5→1, 1→2, 2→3 = 6 changes, plus the initial load of page 1 = 7.
3. → option 3 (the old explanation wrongly counted unique pages; the keyed 7 is correct).

**Trap:** Count CHANGES, not unique pages — repeated accesses to the same page are hits even though the page number reappears.

</details>

#### 81. A computer system has 4 K word cache organized in a block-set-associative manner, with 4 blocks per set, 64 words per block. The number of bits in SET and WORD fields of the main memory address format is:

1. 14, 4
2. 6, 4
3. 7, 2
4. 4, 6

<details>

<summary>Show me the answer</summary>

**Answer:** 4. 4, 6

**What this question is asking:** SET and WORD field bits for the same cache. (Duplicate of Q72.)

**The one fact/formula you need:** Sets = cache words / (blocks per set × words per block) = 4096/(4 × 64) = 16 → SET = log2(16) = 4 bits; WORD = log2(64) = 6 bits.

**Steps:**
1. 16 sets need 4 bits to identify.
2. 64 words per block need 6 bits to locate a word inside it.
3. (4, 6) → option 4.

**Trap:** The TAG field takes the rest — the question asks only SET and WORD, in that order.

</details>

#### 82. A memory page containing a heavily used variable that was initialized very early and is in constant use is removed when the page replacement algorithm is used:

1. LRU
2. FIFO
3. LFU
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. FIFO

**What this question is asking:** Which algorithm evicts a heavily used, early-loaded page. (Duplicate of Q73.)

**The one fact/formula you need:** FIFO — it evicts by AGE only, ignoring usage; an old but hot page is exactly FIFO's victim.

**Steps:**
1. LRU would keep it (used recently), LFU would keep it (used often).
2. FIFO sees only "loaded earliest" → evicts regardless of use.
3. → option 2.

**Trap:** The phrase "initialized very early" is the clue — EARLY LOADING is what FIFO punishes.

</details>

#### 83. A demand paging system, with the page table held in registers, takes 5 ms to service a page fault if an empty page is available, or if the page to be replaced is not dirty. It takes 15 ms if the replaced page is dirty. Memory access time is 1 microsecond. Assume we want an effective access time of 2 microseconds and that the page to be replaced is dirty 60% of the time. What is the approximate maximum acceptable page fault rate to meet this access time requirement?

1. 0.1%
2. 1.0%
3. 2.5%
4. 0.01%

<details>

<summary>Show me the answer</summary>

**Answer:** 4. 0.01%

**What this question is asking:** Maximum page-fault rate for the same EAT requirement. (Duplicate of Q74.)

**The one fact/formula you need:** EAT = (1−p) × 1 μs + p × 11000 μs; fault service = 0.4 × 5 ms + 0.6 × 15 ms = 11 ms.

**Steps:**
1. 2 = 1 − p + 11000p → 1 = 10999p → p ≈ 0.00009.
2. That is about 0.01%.
3. → option 4.

**Trap:** Convert units first — 11 ms is 11000 μs; mixing ms and μs is the classic error in this problem.

</details>

#### 84. Trojan-Horse programs:

1. Are legitimate programs that allow unauthorized access
2. Do not usually work
3. Are hidden programs that do not show up on the system
4. Usually are immediately discovered

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Are legitimate programs that allow unauthorized access

**What this question is asking:** What a Trojan-Horse program is.

**The one fact/formula you need:** A program that LOOKS legitimate but opens unauthorized access — disguise is the whole trick.

**Steps:**
1. It ships as something the user WANTS to install.
2. Once run, it creates a hidden back door.
3. Legitimate-looking + unauthorized access → option 1.

**Trap:** "Hidden programs that never show up" (option 3) describes rootkits better — a Trojan's signature is its harmless FACE.

</details>

#### 85. Page stealing:

1. Is a sign of an efficient system
2. Is taking page frames from other working sets
3. Should be the tuning goal
4. Is taking larger disk spaces for pages paged out

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Is taking page frames from other working sets

**What this question is asking:** What page stealing is.

**The one fact/formula you need:** Page stealing = taking page frames away from OTHER processes' working sets to satisfy memory demand.

**Steps:**
1. When a process needs frames, the OS may reclaim them from others.
2. The victim loses part of its working set (raising its fault rate).
3. → option 2.

**Trap:** It is not a sign of efficiency (option 1) — heavy page stealing usually signals over-allocation and thrashing risk.

</details>

#### 86. In virtual memory systems, Dynamic address translation:

1. Is the hardware necessary to implement paging
2. Stores pages at a specific location on disk
3. Is useless when swapping is used
4. Is part of the operating system paging algorithm

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Is the hardware necessary to implement paging

**What this question is asking:** What dynamic address translation (DAT) is in virtual memory.

**The one fact/formula you need:** DAT is the HARDWARE mechanism (the MMU) that converts virtual addresses to physical ones — paging is impossible without it.

**Steps:**
1. Every virtual address must be translated at run time.
2. That translation is done by hardware, not by disk placement or OS algorithms.
3. → option 1.

**Trap:** DAT translates ADDRESSES on the fly — it has nothing to do with where pages sit on disk (option 2).

</details>

#### 87. The garbage collector:

1. Prevents fragmentation from occurring
2. Is mostly used with fixed partitions
3. Collects fragmented areas of memory
4. Is critical for efficient virtual memory system

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Collects fragmented areas of memory

**What this question is asking:** What the garbage collector does.

**The one fact/formula you need:** It RECLAIMS unused/fragmented memory — collecting free areas so they can be reused.

**Steps:**
1. Allocated-then-freed blocks litter memory.
2. The collector sweeps them into usable free space.
3. Collecting fragmented areas → option 3.

**Trap:** It does not PREVENT fragmentation (option 1) — it CLEAN-UP after fragmentation occurs.

</details>

#### 88. Page-map table is:

1. A data file
2. Used for address translation
3. A directory
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Used for address translation

**What this question is asking:** What a page-map table (page table) is for.

**The one fact/formula you need:** Address translation — it maps each virtual page number to its physical frame.

**Steps:**
1. The CPU produces a virtual address; the page table says where it lives.
2. It is a table, not a data file or directory in the file-system sense.
3. → option 2.

**Trap:** "Directory" (option 3) belongs to the FILE system — the page map's job is strictly address translation.

</details>

#### 89. Which of the following rules out the use of GO TO?

1. Flowchart
2. Nassi-Shneiderman diagram
3. HIPO-DIAGRAMS
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Which tools rule out the GO TO statement.

**The one fact/formula you need:** Structured-programming notations — flowcharts, Nassi-Shneiderman charts and HIPO diagrams all express logic WITHOUT arbitrary jumps.

**Steps:**
1. Each notation forces sequence, selection and iteration constructs.
2. None of them provides a place for GO TO.
3. All of the above → option 4.

**Trap:** Flowcharts DO have arrows that look like jumps — but the structured version of each diagram bans GO TO by design.

</details>

#### 90. Which of the following is a phase of a compilation process?

1. Lexical analysis
2. Both of the above
3. Code generation
4. Static analysis

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Lexical analysis

**What this question is asking:** Which is a phase of compilation.

**The one fact/formula you need:** LEXICAL ANALYSIS — the first phase, breaking source text into tokens.

**Steps:**
1. The compiler's phases: lexical → syntax → semantic → code generation → optimization.
2. Lexical analysis is squarely one of them.
3. → option 1.

**Trap:** Option 2 ("Both of the above") is misplaced/garbled in the option list — the clean, unambiguous phase name is lexical analysis.

</details>

#### 91. A computer cannot “boot” if it does not have the:

1. Computer
2. Operating system
3. Loader
4. Assembler

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Operating system

**What this question is asking:** What a computer lacks if it cannot "boot", per the book's key.

**The one fact/formula you need:** The book's answer: the OPERATING SYSTEM — booting means loading the OS into memory, so without it there is nothing to boot into.

**Steps:**
1. Boot = the startup ritual that brings the OS in.
2. No OS → no working system after power-on, in this book's framing.
3. → option 2.

**Trap:** Strictly, boot STRIP code (firmware/loader) runs BEFORE any OS exists — the book simplifies; follow the key and note the nuance.

</details>

#### 92. Which of the following is a measure to test how good or bad a modular design is:

1. Module strength
2. Static analysis
3. Module coupling
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** What measures the quality of a modular design.

**The one fact/formula you need:** Module STRENGTH (cohesion — how focused a module is), module COUPLING (how tightly modules depend on each other), and static analysis.

**Steps:**
1. High cohesion + low coupling = good modular design.
2. Static analysis inspects the code for structural problems.
3. All listed measures count → option 4.

**Trap:** Cohesion and coupling are THE two classic metrics — if the question lists them, "All of the above" is almost always the intent.

</details>

#### 93. Which of the following types of software must you have in main memory in order to use your keyboard?

1. Word processing
2. Applications
3. Systems
4. Spreadsheet

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Systems

**What this question is asking:** Which software must be in main memory to use the keyboard.

**The one fact/formula you need:** SYSTEMS software — the OS (with its device drivers) lives in memory and mediates every hardware input.

**Steps:**
1. Keyboard input flows through OS drivers, not directly to applications.
2. Word processing, spreadsheets and other apps sit ABOVE that layer.
3. → option 3.

**Trap:** Applications NEED the system layer first — the keyboard belongs to the OS's domain.

</details>

#### 94. If you want to execute more than one program at a time, the system software you are using must be capable of:

1. Word processing
2. Compiling
3. Virtual memory
4. Multitasking

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Multitasking

**What this question is asking:** What system software capability runs more than one program at a time.

**The one fact/formula you need:** MULTITASKING — the OS shares the CPU among several programs concurrently.

**Steps:**
1. One program at a time = no multitasking, by definition.
2. The capability that overlaps programs is multitasking.
3. → option 4.

**Trap:** Virtual memory (option 3) is about memory capacity tricks — running programs CONCURRENTLY is multitasking.

</details>

#### 95. Which of the following is a type of systems software used on microcomputers?

1. Apple DOS
2. PC-DOS
3. MS-DOS
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Which are system-software types used on microcomputers.

**The one fact/formula you need:** Apple DOS, PC-DOS and MS-DOS — all are operating systems (system software) for microcomputers.

**Steps:**
1. Each named product is a disk-based OS for personal computers.
2. DOS family = classic microcomputer system software.
3. All of the above → option 4.

**Trap:** None of these is an application — every name on the list is an operating system.

</details>

#### 96. Which of the following is helpful in evaluating applications software that will best suit your needs?

1. Recommendations by other users
2. Objective software reviews
3. Computer magazines
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** What helps evaluate application software before buying.

**The one fact/formula you need:** Everything listed — user recommendations, objective reviews and computer magazines are all valid evaluation sources.

**Steps:**
1. Peer recommendations give real-world experience.
2. Professional reviews give structured comparisons.
3. Magazines cover releases and ratings broadly.
4. All helpful → option 4.

**Trap:** No single source here is "the wrong kind" — the question rewards recognizing all three.

</details>

#### 97. Which of the following are loaded into main memory when the computer is booted?

1. Internal command instructions
2. Utility programs
3. External command instructions
4. Word processing instructions

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Internal command instructions

**What this question is asking:** What is loaded into main memory at boot.

**The one fact/formula you need:** INTERNAL command instructions — the OS's built-in commands (resident part) come in during booting.

**Steps:**
1. Internal commands are part of the OS shell already in memory.
2. External commands and utilities are loaded ON DEMAND later.
3. → option 1.

**Trap:** External commands (option 3) wait on disk until called — booting brings in only the internal/resident set.

</details>

#### 98. Which of the following software types is used to simplify using systems software?

1. Spreadsheet
2. Time sharing
3. Operating environment
4. Multitasking

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Operating environment

**What this question is asking:** What software type simplifies using systems software.

**The one fact/formula you need:** The OPERATING ENVIRONMENT — a user-friendly layer (GUI/shell/tools) that makes the underlying system easier to work with.

**Steps:**
1. Raw system software is hard to operate directly.
2. An operating environment wraps it in a friendlier interface.
3. → option 3.

**Trap:** Spreadsheets and time-sharing are unrelated categories — the simplifier is the environment layer.

</details>

#### 99. Which of the following is not applications software?

1. Word processing
2. UNIX
3. Spreadsheet
4. Desktop publishing

<details>

<summary>Show me the answer</summary>

**Answer:** 2. UNIX

**What this question is asking:** Which is NOT applications software.

**The one fact/formula you need:** UNIX — it is an OPERATING SYSTEM (systems software), not an application.

**Steps:**
1. Word processing, spreadsheets and desktop publishing all END-USER applications.
2. UNIX runs the machine itself — systems software.
3. → option 2.

**Trap:** UNIX feels "familiar-software-ish" — but it hosts applications rather than being one.

</details>

#### 100. Which of the following types of software should you use if you often need to create, edit, and print documents?

1. Word processing
2. UNIX
3. Spreadsheet
4. Desktop publishing

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Word processing

**What this question is asking:** Which software to use for creating, editing and printing documents.

**The one fact/formula you need:** WORD PROCESSING — the application class built exactly for document work.

**Steps:**
1. Create + edit + print documents = the word-processor job description.
2. Spreadsheets handle numbers; desktop publishing handles layout-heavy print design; UNIX is the OS.
3. → option 1.

**Trap:** Desktop publishing (option 4) is for designed publications — everyday document creation/editing is word processing.

</details>
