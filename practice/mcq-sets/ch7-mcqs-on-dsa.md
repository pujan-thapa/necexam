> Source: https://nec-license.gitbook.io/books/7.-data-structures-and-algorithm-database-system-and-operating-system/mcqs/mcqs-on-dsa.md
> What: Computer book ch.7 — MCQs on DSA (index page)
> Date: unknown

> For the complete documentation index, see [llms.txt](https://nec-license.gitbook.io/books/llms.txt). Markdown versions of documentation pages are available by appending `.md` to page URLs; this page is available as [Markdown](https://nec-license.gitbook.io/books/7.-data-structures-and-algorithm-database-system-and-operating-system/mcqs/mcqs-on-dsa.md). Agents can also search and read this documentation through its [MCP server](https://nec-license.gitbook.io/books/~gitbook/mcp).

# MCQs ON DSA

### 1. Virtual memory is:

1. An extremely large main memory
2. An extremely large secondary memory
3. An illusion of an extremely large main memory
4. A type of memory used in supercomputers

<details>

<summary>Show me the answer</summary>

**Answer:** 3. An illusion of an extremely large main memory

**What this question is asking:** What virtual memory really is.

**The one fact/formula you need:** Virtual memory = an ILLUSION of a very large main memory — RAM plus disk paging tricks programs into believing memory is bigger than it physically is.

**Steps:**
1. Less-used pages get swapped to disk; needed pages get swapped back in (paging).
2. Programs address a huge virtual space while only a slice sits in RAM.
3. It is an illusion, not real hardware → option 3.

**Trap:** "Extremely large main memory" (option 1) claims REAL extra RAM — virtual memory is a trick of appearance, not extra chips.

</details>

***

### 2. Spatial locality refers to the phenomenon that once a location is referenced:

1. It will not be referenced again
2. It will be referenced again
3. A nearby location will be referenced soon
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. A nearby location will be referenced soon

**What this question is asking:** What spatial locality predicts after a memory location is referenced.

**The one fact/formula you need:** Spatial locality = once a location is touched, a NEARBY location will likely be touched soon (programs walk through arrays and code in order).

**Steps:**
1. Temporal locality = the same location again soon.
2. Spatial locality = the NEIGHBORS of that location soon.
3. The question asks spatial → option 3.

**Trap:** Do not pick "will be referenced again" — that is TEMPORAL locality; spatial is about nearby addresses.

</details>

***

### 3. Which of the following is an example of a SPOOLED device?

1. The terminal used to enter the input data for a program being executed
2. The secondary memory device in a virtual memory system
3. A line printer used to print the output of a number of jobs
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. A line printer used to print the output of a number of jobs

**What this question is asking:** Which device is SPOOLED (uses Simultaneous Peripheral Operations On-Line).

**The one fact/formula you need:** SPOOLing queues jobs for slow devices — the classic spooled device is a SHARED LINE PRINTER serving many jobs.

**Steps:**
1. Print jobs wait in a spool queue; the printer chews through them one by one.
2. The CPU never waits for the slow printer.
3. Terminals and virtual-memory disks are not spooled → option 3.

**Trap:** Virtual memory's disk (option 2) does swapping/paging — a different mechanism from spooling.

</details>

***

### 4. Page fault occurs when:

1. The page is in main memory
2. The page is not in main memory
3. The page is corrupted by application software
4. One tries to divide a number by 10

<details>

<summary>Show me the answer</summary>

**Answer:** 2. The page is not in main memory

**What this question is asking:** When a page fault happens.

**The one fact/formula you need:** Page fault = the needed page is NOT in main memory — the OS must fetch it from disk.

**Steps:**
1. Program references a page; the page table says "not in RAM".
2. The OS loads the page from secondary storage (possibly evicting another).
3. Page not in main memory → option 2.

**Trap:** Divide-by-zero is an arithmetic exception, not a page fault — faults are about WHERE the page lives, not what the code does.

</details>

***

### 5. Overlay is:

1. A part of an operating system
2. A specific memory location
3. A single contiguous memory that was used in the olden days for running large programs by swapping
4. Overloading the system with many user files

<details>

<summary>Show me the answer</summary>

**Answer:** 3. A single contiguous memory that was used in the olden days for running large programs by swapping

**What this question is asking:** What an overlay is.

**The one fact/formula you need:** Overlay = the old technique for running programs BIGGER than memory by swapping program SEGMENTS in and out of one contiguous memory region.

**Steps:**
1. The program is split into segments; only the needed segment stays in memory.
2. When a new segment is required, the old one is swapped out to the same space.
3. A prehistoric cousin of virtual memory → option 3.

**Trap:** Overlays are manual programmer-controlled swapping — virtual memory does it automatically; don't confuse the two.

</details>

***

### 6. Determine the number of page faults when reference to pages occurs in the order 1,2,3,4,5,2,1,2,4. Assume that the main memory can accommodate 3 pages and the main memory already has the pages 1 and 2, with page 1 having been brought earlier than page 2 (assume LRU algorithm is used).

1. 3
2. 4
3. 5
4. None of the above

> ⚠️ **BROKEN QUESTION — do not memorize the answer.** Tracing LRU with initial memory {1, 2} (1 is LRU): references 1 and 2 hit; references 3, 4, 5, 2, 1 each evict the LRU page (faults 1–5); reference 2 hits; reference 4 evicts 1 (fault 6) → **6 faults** — the explanation's own trace reaches 6, but the key is 4, and 6 is not among {3, 4, 5}, so the correct option is 4 ("None of the above"). Concept tested: **LRU: evict the page unused for the longest time; count misses only**. Exam tactic: flag in Pass 1; in Pass 2, trust the trace over the key — answer "None of the above".

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 4

**What this question is asking:** Page-fault count for references 1,2,3,4,5,2,1,2,4 with 3 frames, starting with pages 1 and 2 loaded (1 before 2), under LRU.

**The one fact/formula you need:** The rule being tested: LRU evicts the page unused for the LONGEST time; count only misses.

**Steps:**
1. Refs 1 and 2: both already in memory → hits.
2. Ref 3: evict LRU page 1 → {2,3}, fault 1. Ref 4: evict 2 → {3,4}, fault 2. Ref 5: evict 3 → {4,5}, fault 3.
3. Ref 2: evict 4 → {5,2}, fault 4. Ref 1: evict 5 → {2,1}, fault 5. Ref 2: hit. Ref 4: evict 1 → {2,4}, fault 6.
4. The trace gives 6 faults, but 6 is not among the offered values {3, 4, 5} — the question is broken (see the ⚠️ note above); the printed key "4" does not match the trace. Do not memorize it.

**Trap:** Trust the trace over the key — the true count (6) is absent from the options, so "None of the above" (option 4) is the honest pick; flag and move on in 60 seconds.

</details>

***

### 7. Concurrent processes are processes that:

1. Do not overlap in time
2. Overlap in time
3. Are executed by a processor at the same time
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Overlap in time

**What this question is asking:** What makes processes "concurrent".

**The one fact/formula you need:** Concurrent = the processes OVERLAP IN TIME — their execution periods intersect, even on one CPU (interleaved).

**Steps:**
1. Time-sharing gives each process small slices, alternating rapidly.
2. Overlapping lifetimes = concurrency; "at the same instant" would need multiple CPUs.
3. Overlap in time → option 2.

**Trap:** Option 3 ("executed at the same time") describes true PARALLELISM — concurrency is about overlapping lifetimes, not identical instants.

</details>

***

### 8. The page replacement policy that sometimes leads to more page faults when the size of the memory is increased is:

1. FIFO
2. No such policy exists
3. LRU
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. FIFO

**What this question is asking:** Which page-replacement policy can get WORSE when memory grows (Belady's anomaly).

**The one fact/formula you need:** FIFO suffers Belady's anomaly — adding frames can INCREASE page faults for some reference strings.

**Steps:**
1. FIFO evicts the oldest-loaded page regardless of use.
2. For certain sequences, more frames shuffle the eviction order badly → more faults.
3. LRU and optimal never show this anomaly → option 1.

**Trap:** Name it: BELADY'S ANOMALY = FIFO's defect; if the question mentions "more frames, more faults", answer FIFO.

</details>

### 9. The only state transition that is initiated by the user process itself is:

1. Block
2. Wake up
3. Dispatch
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Block

**What this question is asking:** Which process-state transition the USER PROCESS itself initiates.

**The one fact/formula you need:** BLOCK is self-initiated — a process asks for I/O or waits for an event and blocks ITSELF; wake-up and dispatch are done by the OS.

**Steps:**
1. The process requests data → it moves itself to Blocked.
2. Wake up happens when the awaited event completes (OS action).
3. Dispatch happens when the scheduler picks the process (OS action).
4. Only Block is user-initiated → option 1.

**Trap:** Wake up and dispatch feel symmetric but both are triggered from OUTSIDE the process — by the operating system.

</details>

***

### 10. Working set (t, k) at an instant of time, t, is the set of:

1. K future references that the operating system will make
2. Future references that the operating system will make in the next ‘k’ time units
3. K references with high frequency
4. Pages that have been referenced in the last k time units

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Pages that have been referenced in the last k time units

**What this question is asking:** The definition of a working set (t, k).

**The one fact/formula you need:** Working set at time t = the set of pages referenced in the LAST k time units — the recent past, not the future.

**Steps:**
1. The model looks BACKWARD over a window of k reference ticks.
2. Pages inside that window are the ones the process actively needs.
3. The OS keeps the working set in memory to avoid thrashing → option 4.

**Trap:** Options 1 and 2 point FORWARD ("will make") — the working set is built from references ALREADY made, never predicted ones.

</details>

### 11. Fragmentation is:

1. Dividing the secondary memory into equal-sized fragments
2. Dividing the main memory into equal-sized fragments
3. Fragments of memory words used in a page
4. Fragments of memory words unused in a page

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Fragments of memory words unused in a page

**What this question is asking:** What fragmentation means in memory terms.

**The one fact/formula you need:** Fragmentation = small pieces of memory left UNUSED inside an allocated block (internal fragmentation).

**Steps:**
1. Memory is handed out in fixed pages/blocks.
2. A process rarely fills its last block exactly — the leftover is wasted.
3. Unused fragments in a page → option 4.

**Trap:** Fragmentation is about WASTED space, not about dividing memory into equal fragments (options 1 and 2 describe allocation schemes).

</details>

### 12. Which of the following are real-time systems?

1. A process control system
2. Aircraft control system
3. An on-line railway reservation system
4. Both (B) and (C)

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Both (B) and (C)

**What this question is asking:** Which systems count as real-time, per the book's key.

**The one fact/formula you need:** Real-time = correctness depends on WHEN results are produced: hard real-time (miss a deadline = catastrophe) and soft real-time (miss = undesirable).

**Steps:**
1. Aircraft control: hard real-time — a late response can crash the aircraft.
2. Online railway reservation: soft real-time — late booking responses annoy users but don't kill anyone.
3. The book keys both → option 4.

**Trap:** Process control (option 1) is ALSO a classic real-time example — this question's option set is flawed; follow the key and move on.

</details>

### 13. Dijkstra’s banking algorithm in an operating system solves the problem of:

1. Deadlock avoidance
2. Mutual exclusion
3. Deadlock recovery
4. Context switching

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Deadlock avoidance

**What this question is asking:** What Dijkstra's banking algorithm solves.

**The one fact/formula you need:** The Banker's algorithm = DEADLOCK AVOIDANCE — it keeps the system in a SAFE state by checking whether every allocation still leaves a path for all processes to finish.

**Steps:**
1. Before granting a request, the algorithm simulates: can everyone still finish?
2. If yes → safe state, grant; if no → make the process wait.
3. It prevents deadlock before it forms → option 1.

**Trap:** Avoidance (stay safe prospectively) is NOT recovery (clean up after deadlock) and NOT prevention-by-structural-rules — the algorithm's label is avoidance.

</details>

### 14. In page memory systems, if the page size is increased, then the internal fragmentation generally:

1. Becomes less
2. Remains constant
3. Becomes more
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Becomes more

**What this question is asking:** What happens to internal fragmentation when page size grows.

**The one fact/formula you need:** Bigger pages → bigger average waste per process (on average half a page unused) → internal fragmentation INCREASES.

**Steps:**
1. A process's last page is on average half-empty.
2. Double the page size → double the average empty tail.
3. 4KB page holding 2KB of data wastes 2KB → option 3.

**Trap:** Smaller pages mean LESS internal fragmentation (but more page-table overhead) — the trade-off runs in the opposite direction.

</details>

### 15. An operating system contains 3 user processes each requiring 2 units of resource R. The minimum number of units of R such that no deadlock will ever occur is:

1. 3
2. 5
3. 4
4. 6

<details>

<summary>Show me the answer</summary>

**Answer:** 3. 4

**What this question is asking:** Minimum units of resource R so 3 processes (each needing max 2) can never deadlock.

**The one fact/formula you need:** The formula: n × (k − 1) + 1, where n = processes, k = max units each — one extra unit guarantees some process can finish.

**Steps:**
1. Worst case before anyone finishes: each process holds k − 1 = 1 unit.
2. 3 × (2 − 1) + 1 = 3 + 1 = 4 units.
3. With 4 units, at least one process can always complete and release → option 3.

**Trap:** The answer VALUE is 4 but it hides behind option 3 — and with only 3 units (option 1) all three could hold one each and wait forever.

</details>

### 16. Critical region is:

1. A part of the operating system which is not allowed to be accessed by any process
2. A set of instructions that access common shared resource which exclude one another in time
3. The portion of the main memory which can be accessed only by one process at a time
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. A set of instructions that access common shared resource which exclude one another in time

**What this question is asking:** What a critical region (critical section) is.

**The one fact/formula you need:** Critical region = the SET OF INSTRUCTIONS that touch a shared resource — processes are excluded from each other IN TIME (only one inside at a time).

**Steps:**
1. It is code, not a place in memory or a protected OS part.
2. Mutual exclusion guarantees one process at a time inside it.
3. → option 2.

**Trap:** Options 1 and 3 describe protected REGIONS of memory — the critical region is a sequence of INSTRUCTIONS, defined by what the code does.

</details>

### 17. Kernel is:

1. Considered as the critical part of the operating system
2. The software which monitors the operating system
3. The set of primitive functions upon which the rest of operating system functions are built up
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. The set of primitive functions upon which the rest of operating system functions are built up

**What this question is asking:** What the kernel is.

**The one fact/formula you need:** Kernel = the set of PRIMITIVE FUNCTIONS on which the rest of the OS is built — the always-resident core (scheduling, memory, I/O basics).

**Steps:**
1. Everything else (shell, utilities, drivers' interfaces) stacks on kernel services.
2. It is the foundation layer, not a monitor program.
3. → option 3.

**Trap:** "Critical part of the OS" (option 1) is vague flattery — the precise definition is the primitive-function foundation.

</details>

### 18. With a single resource, deadlock occurs:

1. If there are more than two processes competing for that resource
2. If there are only two processes competing for that resource
3. If there is a single process competing for that resource
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. None of the above

**What this question is asking:** Whether deadlock can occur with a SINGLE resource.

**The one fact/formula you need:** No — circular wait needs a CHAIN of resources; with one resource, a holder and a waiter can always resolve (the waiter just waits for release).

**Steps:**
1. Deadlock requires all four conditions: mutual exclusion, hold-and-wait, no preemption, circular wait.
2. One resource makes circular wait impossible.
3. Deadlock cannot occur regardless of how many processes compete → option 4.

**Trap:** Two processes fighting over one resource is just WAITING, not deadlock — deadlock needs a cycle, and cycles need at least two resources.

</details>

### 19. Necessary conditions for deadlock are:

1. Non-preemption and circular wait
2. Both (A) and (B)
3. Mutual exclusion and partial allocation
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. None of the above

**What this question is asking:** Which options state the necessary conditions for deadlock.

**The one fact/formula you need:** The four necessary conditions: mutual exclusion, HOLD AND WAIT, no preemption, circular wait — all four must hold together.

**Steps:**
1. Option 1 lists non-preemption and circular wait — two genuine conditions, but not the complete set.
2. Option 2 is corrupted ("Both (A) and (B)" where B IS option 2).
3. Option 3's "partial allocation" is not the standard term (the real one is hold-and-wait).
4. No option gives the correct complete pairing → "None of the Above" → option 4.

**Trap:** This question is poorly constructed — option 1 names two REAL conditions; the key wants "none" because no option states the canonical four-condition set. Follow the key.

</details>

### 20. In time-sharing operating systems, when the time slot given to a process is completed, the process goes from the RUNNING state to the:

1. BLOCKED State
2. SUSPENDED state
3. READY state
4. TERMINATED state

<details>

<summary>Show me the answer</summary>

**Answer:** 3. READY state

**What this question is asking:** Where a process goes when its time quantum expires.

**The one fact/formula you need:** RUNNING → READY — the preempted process waits in the ready queue for its next turn; it is not blocked and not dead.

**Steps:**
1. The quantum ran out; the process simply has no CPU now.
2. It has no pending I/O, so Blocked is wrong.
3. It goes back to READY → option 3.

**Trap:** Pair this with Q47: I/O completion moves BLOCKED → READY, and quantum expiry moves RUNNING → READY — READY is the hub of both.

</details>

### 21. At a particular time, the value of a counting semaphore is 10. It will become 7 after:

1. 3 V operations
2. 5 V operations and 2 P operations
3. 3 P operations
4. 13 P operations and 10 V operations

<details>

<summary>Show me the answer</summary>

**Answer:** 3. 3 P operations

**What this question is asking:** How a counting semaphore goes from 10 to 7.

**The one fact/formula you need:** P decrements by 1, V increments by 1 — to drop 10 → 7 you need 3 P operations (10 − 3 = 7).

**Steps:**
1. Each P takes one unit: 10 → 9 → 8 → 7.
2. Three P operations land exactly on 7.
3. Check the others: 3 V's would give 13; 5V + 2P gives 13 → option 3.

**Trap:** Direction first — P = minus, V = plus; the target is BELOW the start, so only P operations can get there.

</details>

### 22. Supervisor call:

1. Is a call made by the supervisor of the system
2. Is a call with control functions
3. Are privileged calls that are used to perform resource management functions, which are controlled by the operating system
4. Is a call made by someone working in the root directory

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Are privileged calls that are used to perform resource management functions, which are controlled by the operating system

**What this question is asking:** What a supervisor call (SVC) is.

**The one fact/formula you need:** A supervisor call = a PRIVILEGED call letting a user program request OS services (I/O, memory management) — the gateway from user mode into kernel mode.

**Steps:**
1. User code cannot do privileged operations directly.
2. SVC traps into the OS, which performs the resource-management function.
3. → option 3.

**Trap:** The "supervisor" is the OS mode, not a person or a directory — ignore options 1 and 4 entirely.

</details>

### 23. Semaphores are used to solve the problem of:

1. Race condition
2. Mutual exclusion
3. Process synchronization
4. Both (B) and (C)

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Both (B) and (C)

**What this question is asking:** What semaphores solve.

**The one fact/formula you need:** Semaphores serve BOTH mutual exclusion (one process in the critical section) AND process synchronization (ordering between processes).

**Steps:**
1. A binary semaphore guards a critical section → mutual exclusion.
2. Counting semaphores coordinate producer-consumer order → synchronization.
3. Both roles → option 4.

**Trap:** Race conditions are what semaphores PREVENT, but the book's keyed answer counts mutual exclusion + synchronization — pick (B) and (C).

</details>

### 24. If the property of locality of reference is well pronounced in a program:

1. The number of page faults will be more
2. The number of page faults will be less
3. Execution will be faster
4. Both (B) and (C)

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Both (B) and (C)

**What this question is asking:** The effect of strong locality of reference in a program.

**The one fact/formula you need:** Strong locality → the working set stays in memory → FEWER page faults → FASTER execution. Both benefits at once.

**Steps:**
1. Repeatedly touching the same pages means they rarely need reloading.
2. Fewer faults = less time waiting on disk = speed.
3. Both statements hold → option 4.

**Trap:** Do not pick only "less page faults" — speed is the DIRECT consequence, so both (B) and (C) are true.

</details>

### 25. At a particular time of computation, the value of a counting semaphore is 7. Then 20 P operations and ‘x’ V operations were completed on this semaphore. If the final value of the semaphore is 5, x will be:

1. 15
2. 18
3. 22
4. 13

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 18

**What this question is asking:** How many V operations (x) bring a semaphore from 7 to 5 after 20 P operations.

**The one fact/formula you need:** Track the arithmetic: start 7, then 7 − 20 = −13, then −13 + x = 5.

**Steps:**
1. 20 P operations subtract 20: 7 − 20 = −13.
2. Solve −13 + x = 5 → x = 18.
3. → option 2.

**Trap:** A negative semaphore value just means waiters are queued — keep computing; the algebra is the whole question.

</details>

### 26. Pre-emptive scheduling is the strategy of temporarily suspending a running process:

1. Before the CPU time slice expires
2. When it requests I/O
3. To allow starving processes to run
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Before the CPU time slice expires

**What this question is asking:** When pre-emptive scheduling suspends a running process, per the book's key.

**The one fact/formula you need:** Pre-emption = the OS can take the CPU back from a process BEFORE it voluntarily gives it up — including cutting a process short to let starved processes run.

**Steps:**
1. The defining power of pre-emptive scheduling: interrupting without the process's consent.
2. The book frames it as suspending before the process's own time is done.
3. → option 1.

**Trap:** A process requesting I/O blocks ITSELF (option 2 is not pre-emption) — pre-emption is always imposed from OUTSIDE by the scheduler.

</details>

### 27. Mutual exclusion problem occurs:

1. Between two disjoint processes that do not interact
2. Among processes that share resources
3. Among processes that do not use the same resource
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Among processes that share resources

**What this question is asking:** Between which processes the mutual-exclusion problem occurs.

**The one fact/formula you need:** Mutual exclusion matters only among processes that SHARE a resource — no sharing, no conflict, no problem.

**Steps:**
1. Two disjoint processes never touch the same data → no issue.
2. Processes sharing a resource must be serialized around it.
3. → option 2.

**Trap:** The problem needs CONTACT — if processes don't share resources (option 3), there is nothing to exclude.

</details>

### 28. Sector interleaving in disks is done by:

1. The disk manufacturer
2. The operating system
3. The disk controller cord
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. The disk manufacturer

**What this question is asking:** Who decides sector interleaving on a disk.

**The one fact/formula you need:** The book's key: the DISK MANUFACTURER — interleaving factor is fixed when the disk is formatted and manufactured.

**Steps:**
1. Interleaving spaces logical sector numbers so the next sector arrives just as the read head recovers.
2. The pattern is baked in at manufacture/format time.
3. → option 1.

**Trap:** The OS schedules REQUESTS (next question's topic) but does not rearrange physical sectors — that is a hardware/manufacturer decision.

</details>

### 29. Memory protection is of no use in a:

1. Single-user system
2. Non-multitasking system
3. Non-multiprogramming system
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. None of the above

**What this question is asking:** In which system memory protection is useless.

**The one fact/formula you need:** Nowhere — memory protection is useful in EVERY system: it stops runaway or malicious code even for a single user.

**Steps:**
1. Single-user, non-multitasking, non-multiprogramming: all three listed systems.
2. Protection still guards the OS's own memory from user mistakes.
3. No system makes it useless → "None of the Above" → option 4.

**Trap:** Options 1–3 all describe "simple" systems where protection SEEMS unneeded — but the kernel still benefits; never say it is useless.

</details>

### 30. Some computer systems support dual-mode operation—the user mode and the supervisor or monitor mode. These refer to the modes:

1. By which user programs handle their data
2. By which the operating system executes user programs
3. In which the processor and the associated hardware operate
4. Of memory access

<details>

<summary>Show me the answer</summary>

**Answer:** 3. In which the processor and the associated hardware operate

**What this question is asking:** What user mode and supervisor mode refer to.

**The one fact/formula you need:** They are PROCESSOR/HARDWARE operating modes — user mode limits instructions; supervisor (kernel) mode allows privileged instructions.

**Steps:**
1. The CPU itself runs in one of two privilege modes.
2. A mode switch (trap) happens on system calls and interrupts.
3. Processor + hardware modes → option 3.

**Trap:** These are not about how user programs HANDLE data or which memory they may access — the mode belongs to the PROCESSOR.

</details>

### 31. Disk scheduling involves deciding:

1. Which disk should be accessed next
2. The order in which disk access requests must be serviced
3. The physical location where files should be accessed in the disk
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. The order in which disk access requests must be serviced

**What this question is asking:** What disk scheduling decides.

**The one fact/formula you need:** Disk scheduling = choosing the ORDER in which pending disk-access requests get serviced (FCFS, SSTF, SCAN...) to cut seek time.

**Steps:**
1. Many requests queue up for the disk.
2. The scheduler reorders them for efficiency.
3. Which disk to use is irrelevant (usually one); file locations are the OS's file manager's business → option 2.

**Trap:** Scheduling is about ORDER and TIMING of requests — not about picking devices or placing files.

</details>

### 32. A computer system has 6 tape drives, with ‘n’ processes competing for them. Each process may need 3 tape drives. The maximum value of ‘n’ for which the system is guaranteed to be deadlock-free is:

1. 2
2. 4
3. 3
4. 1

<details>

<summary>Show me the answer</summary>

**Answer:** 1. 2

**What this question is asking:** Maximum n (processes each needing up to 3 tape drives, 6 drives total) that is guaranteed deadlock-free.

**The one fact/formula you need:** Deadlock is possible when every process could hold (max − 1) and wait: n × (3 − 1) ≥ 6 means danger. Guaranteed safe needs n × 2 < 6 → n ≤ 2.

**Steps:**
1. With 3 processes: each could hold 2 drives (3 × 2 = 6) and all wait for the last one → deadlock possible.
2. With 2 processes: worst case 2 × 2 = 4 held, 2 remain — at least one process can always finish.
3. Maximum safe n = 2 → option 1.

**Trap:** Test the boundary: n = 3 is the trap answer — it is exactly where deadlock becomes possible.

</details>

### 33. Dirty bit is used to show the:

1. Page with corrupted data
2. Wrong page in the memory
3. Page that is modified after being loaded into cache memory
4. Page that is less frequently accessed

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Page that is modified after being loaded into cache memory

**What this question is asking:** What the dirty bit shows.

**The one fact/formula you need:** Dirty bit = this page has been MODIFIED since it was loaded — so it must be written back to disk before eviction.

**Steps:**
1. Clean page: identical to its disk copy → evict silently.
2. Dirty page: newer than disk → must be saved first.
3. Modified-after-loading → option 3.

**Trap:** The option says "cache memory" — the concept is a page modified after being loaded into MEMORY; either way, the meaning is "modified, not clean".

</details>

### 34. Fence register is used for:

1. CPU protection
2. File protection
3. Memory protection
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Memory protection

**What this question is asking:** What a fence register is used for.

**The one fact/formula you need:** Memory protection — the fence register bounds the user program's memory so it cannot wander into protected regions.

**Steps:**
1. It defines a boundary (a "fence") for user processes.
2. Violating the boundary triggers a protection fault.
3. Memory protection → option 3.

**Trap:** Files get protection from the file system, and the CPU is protected by modes — the fence register's job is MEMORY.

</details>

### 35. Which of the following is a service not supported by the operating system?

1. Protection
2. Compilation
3. Accounting
4. I/O operation

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Compilation

**What this question is asking:** Which is NOT an operating-system service.

**The one fact/formula you need:** Compilation — turning source code into machine code is a COMPILER's job (a user program), not an OS service.

**Steps:**
1. The OS provides: program execution, I/O, file management, protection, accounting.
2. A compiler is just another application the OS runs.
3. → option 2.

**Trap:** Everything else on the list (protection, accounting, I/O) is a standard OS service listed in textbooks — compilation stands out.

</details>

### 36. The first-fit, best-fit, and worst-fit algorithms can be used for:

1. Contiguous allocation of memory
2. Indexed allocation of memory
3. Linked allocation of memory
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Contiguous allocation of memory

**What this question is asking:** What first-fit, best-fit and worst-fit are algorithms for.

**The one fact/formula you need:** They allocate CONTIGUOUS memory blocks — scanning free partitions for one big enough.

**Steps:**
1. First-fit: first hole that fits. Best-fit: smallest hole that fits. Worst-fit: largest hole.
2. All three need a list of contiguous free blocks.
3. Indexed and linked allocation have no "holes to fit into" → option 1.

**Trap:** These are partition/contiguous-allocation strategies — if allocation is indexed or linked, fit algorithms don't apply.

</details>

### 37. Which of the following is a single-user operating system?

1. MS-DOS
2. XENIX
3. UNIX
4. Both (A) and (C)

<details>

<summary>Show me the answer</summary>

**Answer:** 1. MS-DOS

**What this question is asking:** Which is a single-user operating system.

**The one fact/formula you need:** MS-DOS — one user at a time; UNIX and XENIX are multi-user systems.

**Steps:**
1. MS-DOS: classic one-user PC operating system.
2. UNIX/XENIX: multi-user, multi-tasking families.
3. → option 1.

**Trap:** Option 4 bundles MS-DOS with UNIX — UNIX's multi-user nature kills that combination.

</details>

### 38. In Round Robin CPU scheduling, as the time quantum is increased, the average turnaround time:

1. Increases
2. Remains constant
3. Decreases
4. Varies irregularly

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Increases

**What this question is asking:** What happens to average turnaround time as the Round Robin quantum grows, per the book's key.

**The one fact/formula you need:** The book's answer: a LARGER quantum makes average turnaround time INCREASE — processes linger longer before being re-evaluated in this book's framing.

**Steps:**
1. Turnaround time = submission to completion.
2. The keyed direction: quantum up → turnaround up.
3. → option 1.

**Trap:** In real systems a bigger quantum means fewer context switches and often FASTER completion — this book's key says otherwise; follow the key and note the discrepancy.

</details>

### 39. In a multiprogramming environment:

1. The processor executes more than one process at a time
2. The programs are developed by more than one person
3. More than one process resides in the memory
4. A single user can execute many programs at the same time

<details>

<summary>Show me the answer</summary>

**Answer:** 3. More than one process resides in the memory

**What this question is asking:** What defines a multiprogramming environment.

**The one fact/formula you need:** MULTIPLE PROCESSES RESIDE IN MEMORY at once — the CPU switches between them to stay busy.

**Steps:**
1. One CPU, several processes loaded — that is multiprogramming.
2. "Executing more than one at a time" (option 1) needs multiple CPUs — that is parallelism.
3. Multiple residents in memory → option 3.

**Trap:** RESIDE ≠ EXECUTE — multiprogramming keeps many processes IN memory while the CPU runs one at a time.

</details>

### 40. Which of the following are true?

1. A re-entrant procedure can be called any number of times
2. A re-entrant procedure can be called even before the procedure has not returned from its previous call
3. Re-entrant procedures cannot be called recursively
4. Re-entrant procedures can be called recursively

<details>

<summary>Show me the answer</summary>

**Answer:** 2. A re-entrant procedure can be called even before the procedure has not returned from its previous call

**What this question is asking:** What is true about re-entrant procedures.

**The one fact/formula you need:** Re-entrant = safe to interrupt and RE-ENTER — it can be called again before its previous call finishes (its code is shared, state lives on each caller's stack).

**Steps:**
1. The defining property: re-entry while a previous invocation is still active.
2. Option 2's wording is garbled ("before the procedure has not returned") but points at this property.
3. Re-entrant procedures CAN also be called recursively (option 4 is true too) → the book keys option 2.

**Trap:** Flawed question — options 1 and 4 are also defensible for any working procedure; the keyed distinguishing fact is interruption-and-reentry. Follow the key.

</details>

### 41. In a paged memory, the page hit ratio is 0.35. The time required to access a page in secondary memory is equal to 100ns. The time required to access a page in primary memory is 10ns. The average time required to access a page is:

1. 3.0 ns
2. 68.0 ns
3. 68.5 ns
4. 78.5 ns

<details>

<summary>Show me the answer</summary>

**Answer:** 3. 68.5 ns

**What this question is asking:** Average page-access time with hit ratio 0.35, primary access 10 ns, secondary 100 ns.

**The one fact/formula you need:** Average = (hit ratio × primary time) + (miss ratio × secondary time).

**Steps:**
1. Miss ratio = 1 − 0.35 = 0.65.
2. 0.35 × 10 = 3.5 ns; 0.65 × 100 = 65 ns.
3. 3.5 + 65 = 68.5 ns → option 3.

**Trap:** Do not weight the secondary time by the HIT ratio — the slow path is paid on the 0.65 misses; also ignore the comma-typo'd "10,ns" in the old text.

</details>

### 42. A state is safe if the system can allocate resources to each process (up to its maximum) in some order and still avoid deadlock. Which of the following are true?

1. Deadlock state is unsafe
2. Unsafe state may lead to a deadlock situation
3. Unsafe state must lead to a deadlock, deadlock state is a subset of unsafe state
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Which statements about safe/unsafe/deadlock states are true, per the book's key.

**The one fact/formula you need:** The relationship: deadlock states are unsafe; unsafe states CAN lead to deadlock but need not; safe states never deadlock.

**Steps:**
1. Deadlock state → certainly unsafe: true.
2. Unsafe → MAY lead to deadlock: true.
3. "Unsafe MUST lead to deadlock" is strictly false — unsafe means deadlock is POSSIBLE, not certain.
4. The book still keys "All of the above" (option 4); note the sloppiness in statement 3.

**Trap:** The precise hierarchy: safe ⊂ not-deadlocked, and deadlocked ⊂ unsafe — but unsafe ≠ guaranteed deadlock; the key forgives that imprecision.

</details>

### 43. The size of the virtual memory depends on the size of the:

1. Data bus
2. Address bus
3. Main memory
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Address bus

**What this question is asking:** What sets the size of virtual memory.

**The one fact/formula you need:** The ADDRESS BUS width — n address lines can name 2^n locations, so a 32-bit address bus caps virtual memory at 4GB.

**Steps:**
1. Every virtual address must fit the address bus.
2. 2^32 addresses = 4GB on a 32-bit machine.
3. The data bus only affects transfer width → option 2.

**Trap:** Main memory size limits how much is PHYSICAL, but the virtual SPACE size is capped by the address bus — two different limits.

</details>

### 44. In a multi-user operating system, 20 requests are made to use a particular resource per hour, on average. The probability that no requests are made in 45 minutes is:

1. e¹⁵
2. e⁵
3. 1 - e⁵
4. 1 - e⁻¹⁰

> ⚠️ **BROKEN QUESTION — do not memorize the answer.** Poisson: λ = 20 × (45/60) = 15 in 45 minutes ⇒ P(0 requests) = e⁻¹⁵ — the explanation itself computes e⁻¹⁵, but e⁻¹⁵ is not among the options, and the keyed 1−e⁻¹⁰ is wrong twice over: 1−e⁻ˣ is P(at least one request), not P(zero), and the exponent 10 matches no rate here. Concept tested: **Poisson: P(0) = e⁻λ**. Exam tactic: flag in Pass 1; in Pass 2, do not spend more than 60 seconds — the correct value (e⁻¹⁵) is not listed.

<details>

<summary>Show me the answer</summary>

**Answer:** 4. 1 - e⁻¹⁰

**What this question is asking:** Probability of ZERO requests in 45 minutes when requests arrive at 20 per hour.

**The one fact/formula you need:** Poisson: P(0) = e^−λ where λ = rate × time = 20 × 0.75 = 15 → P(0) = e^−15.

**Steps:**
1. λ for 45 minutes = 20 × (45/60) = 15.
2. P(0 requests) = e^−15 ≈ 3 × 10⁻⁷.
3. e^−15 is NOT among the options, and the keyed "1 − e^−10" is wrong twice (wrong form AND wrong exponent) — the question is broken (see the ⚠️ note above); do not memorize it.

**Trap:** Remember the formula P(0) = e^−λ — 1 − e^−λ is the probability of AT LEAST ONE request; flag this question and move on in 60 seconds.

</details>

### 45. In which of the following scheduling policies does context switching never take place?

1. Round-robin
2. First come first serve
3. Shortest job first
4. Both (B) and (C)

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Both (B) and (C)

**What this question is asking:** In which scheduling policies context switching never happens.

**The one fact/formula you need:** NON-PREEMPTIVE policies — FCFS and SJF let a running process finish; the CPU never switches mid-process.

**Steps:**
1. Round Robin slices time → constant switching.
2. FCFS and SJF run each process to completion → no pre-emption, no mid-process switch.
3. Both (B) and (C) → option 4.

**Trap:** Context switching still happens BETWEEN processes (saving the finished one's state) — the claim is about switching DURING a process, which non-preemptive policies avoid.

</details>

### 46. In which of the following directory systems, it is possible to have multiple complete paths for a file, starting from the root directory?

1. Single level directory
2. Tree structural directory
3. Two level directory
4. Acyclic graph

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Acyclic graph

**What this question is asking:** Which directory structure allows MULTIPLE complete paths from the root to one file.

**The one fact/formula you need:** An ACYCLIC GRAPH — shared subdirectories (links) create several routes to the same file without cycles.

**Steps:**
1. Single-level, two-level and tree structures each give exactly ONE path (a tree has no sharing).
2. A graph with shared subdirectories multiplies the paths.
3. → option 4.

**Trap:** Trees forbid multiple paths BY DEFINITION — the moment you allow sharing, you need a graph (acyclic to avoid infinite loops).

</details>

### 47. Suppose that a process is in ‘BLOCKED’ state waiting for some I/O service. When the service is completed, it goes to the:

1. RUNNING state
2. SUSPENDED state
3. READY state
4. TERMINATED state

<details>

<summary>Show me the answer</summary>

**Answer:** 3. READY state

**What this question is asking:** Where a BLOCKED process goes when its I/O completes.

**The one fact/formula you need:** BLOCKED → READY — the process is now eligible for the CPU but must still wait for the scheduler to dispatch it.

**Steps:**
1. The I/O event wakes the process.
2. It joins the ready queue — it does NOT jump straight to running.
3. → option 3.

**Trap:** Straight to RUNNING (option 1) would skip scheduling — every wake-up passes through READY first.

</details>

### 48. In a system that does not support swapping:

1. The compiler normally binds symbolic addresses (variables) to relocate addresses
2. The compiler normally binds symbolic addresses to physical addresses
3. The loader binds relocatable addresses to physical addresses
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** What is true in a system WITHOUT swapping.

**The one fact/formula you need:** Without swapping, programs cannot move between memory and disk — so address binding must be decided up front (at compile/load time), and all the listed binding statements apply.

**Steps:**
1. No swapping → processes stay put in memory once loaded.
2. Symbolic addresses get bound early; the loader finishes binding to physical addresses.
3. The book keys all the listed statements → option 4.

**Trap:** With swapping, binding can be delayed to run time — the "no swapping" condition is what forces early binding.

</details>

### 49. To obtain better memory utilization, dynamic loading is used. With dynamic loading, a routine is not loaded until it is called. For implementing dynamic loading:

1. Special support from hardware is essential
2. Special support from the operating system is essential
3. Special support from both hardware and operating system are essential
4. User programs can implement dynamic loading without any special support from the operating system or hardware

<details>

<summary>Show me the answer</summary>

**Answer:** 4. User programs can implement dynamic loading without any special support from the operating system or hardware

**What this question is asking:** What support dynamic loading needs, per the book's key.

**The one fact/formula you need:** The book's answer: user programs can implement dynamic loading THEMSELVES — a routine is loaded only when called, without special hardware or OS machinery.

**Steps:**
1. Dynamic loading = postpone loading routines until they are actually called.
2. The book credits user programs with doing this on their own.
3. → option 4.

**Trap:** The mainstream textbook view is that the LOADER/OS handles dynamic loading — this book keys the user-program answer; follow the key and note the debate.

</details>

### 50. Which of the following is true?

1. The linkage editor is used to edit programs which have to be later linked together
2. The linkage editor links object modules during compiling or assembling
3. The linkage editor links object modules and resolves external references between them before loading
4. The linkage editor resolves external references between the object modules during execution time

<details>

<summary>Show me the answer</summary>

**Answer:** 3. The linkage editor links object modules and resolves external references between them before loading

**What this question is asking:** What a linkage editor does.

**The one fact/formula you need:** It LINKS object modules into one program and RESOLVES external references between them — BEFORE loading.

**Steps:**
1. Compilation produces separate object modules with unresolved references.
2. The linkage editor stitches them together and fixes cross-references.
3. All of this happens before the program is loaded → option 3.

**Trap:** Not during compiling (option 2) and definitely not at execution time (option 4) — linking sits between compilation and loading.

</details>

### 51. Which of the following is true?

1. Overlays are used to increase the size of physical memory
2. Overlays are used to increase the logical address space
3. When overlays are used, the size of a process is not limited to the size of physical memory
4. Overlays are used whenever the physical address space is smaller than the logical address space

<details>

<summary>Show me the answer</summary>

**Answer:** 3. When overlays are used, the size of a process is not limited to the size of physical memory

**What this question is asking:** What overlays let a program do.

**The one fact/formula you need:** Overlays = keep only the CURRENT segment of a program in memory, swapping segments as needed — so a process can be LARGER than physical memory.

**Steps:**
1. The program is split into segments; only the active segment stays resident.
2. Physical memory size never changes — overlays add no RAM (option 1 is false).
3. The process's size is no longer bounded by physical memory → option 3.

**Trap:** Option 4 ("used whenever physical < logical address space") is too absolute — overlays are a programming technique chosen by the programmer, not an automatic system rule.

</details>

### 52. In partitioned memory allocation scheme:

1. Best-fit algorithm is always better than the first-fit algorithm
2. First-fit algorithm is always better than the best-fit algorithm
3. Superiority of the first-fit and best-fit algorithms depends on the sequence of memory requests
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Superiority of the first-fit and best-fit algorithms depends on the sequence of memory requests

**What this question is asking:** Whether first-fit or best-fit is universally better in partitioned allocation.

**The one fact/formula you need:** Neither dominates — performance of first-fit vs best-fit depends on the SEQUENCE of requests.

**Steps:**
1. Best-fit leaves tiny useless holes; first-fit leaves bigger but usable holes.
2. Which wastes less depends entirely on the order and sizes of allocations/frees.
3. Superiority depends on the request sequence → option 3.

**Trap:** "Always" in options 1 and 2 is the giveaway — no allocation policy wins in every scenario.

</details>

### 53. Cascading termination refers to the termination of all child processes before the parent terminates:

1. Normally
2. Normally or abnormally
3. Abnormally
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Normally or abnormally

**What this question is asking:** Under what parent termination all children are terminated (cascading termination).

**The one fact/formula you need:** Cascading termination kills all children whether the parent exits NORMALLY or ABNORMALLY.

**Steps:**
1. Parent finishes its work (normal exit) → OS can still terminate its children.
2. Parent crashes or is killed (abnormal) → children are terminated too, to reclaim resources.
3. Both cases apply → option 2.

**Trap:** Option 3 ("abnormally" only) — children are cleaned up in the normal case too; the point is that BOTH paths cascade.

</details>

### 54. For implementing a multiprogramming operating system:

1. Special support from the processor is essential
2. Special support from the processor is not essential
3. Cache memory must be available
4. More than one processor must be available

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Special support from the processor is not essential

**What this question is asking:** Whether multiprogramming needs special processor hardware.

**The one fact/formula you need:** Multiprogramming just keeps several programs in memory and switches between them — it needs interrupts/timers (basic), not exotic CPU features.

**Steps:**
1. The CPU switches processes on a timer interrupt — a standard capability of any processor.
2. No special processor support is essential (cache and multiple processors are optional bonuses).
3. Special support is not essential → option 2.

**Trap:** Option 4 (more than one processor) describes multiprocessing, not multiprogramming — one CPU suffices.

</details>

### 55. Consider a system having ‘m’ resources of the same type. These resources are shared by 3 processes A, B, C, which have time demands of 3, 4, 6 respectively. The minimum value of ‘m’ that ensures that deadlock will never occur is:

1. 11
2. 12
3. 13
4. 14

<details>

<summary>Show me the answer</summary>

**Answer:** 1. 11

**What this question is asking:** The minimum total resources m guaranteeing deadlock-free operation for 3 processes demanding 3, 4, and 6 units.

**The one fact/formula you need:** Deadlock is impossible when m >= (max1 - 1) + (max2 - 1) + (max3 - 1) + 1.

**Steps:**
1. Worst case: each process holds one unit short of its max: 2 + 3 + 5 = 10 units tied up.
2. One more resource lets SOME process finish, freeing everything: m = 10 + 1 = 11.
3. Minimum m = 11 → option 1.

**Trap:** Summing the maxima (3+4+6 = 13, option 3) answers "enough for ALL to run" — deadlock-freedom only needs ONE process able to finish.

</details>

### 56. A system has 3 processes sharing 4 resources. If each process needs a maximum of 2 units, then deadlock:

1. Can never occur
2. Has to occur
3. May occur
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Can never occur

**What this question is asking:** Whether deadlock can occur with 3 processes, 4 resources, each needing at most 2.

**The one fact/formula you need:** Deadlock impossible when m >= sum of (max_i - 1) + 1; here that bound is (1+1+1) + 1 = 4 = available resources.

**Steps:**
1. Worst case: each process holds 1 unit (one short of its max of 2) = 3 units held.
2. 1 resource remains → some process gets its 2nd unit, finishes, and returns everything.
3. 4 >= 4, so deadlock can never occur → option 1.

**Trap:** Option 3 ("may occur") — at max needs of 2, holding 1 each cannot form a circular wait because one spare always exists.

</details>

### 57. ‘m’ processes share ‘n’ resources of the same type. The maximum need of each process does not exceed ‘n’, and the sum of all their maximum needs is always less than m + n. In this setup, deadlock:

1. Can never occur
2. Has to occur
3. May occur
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Can never occur

**What this question is asking:** A general guarantee: processes' max needs sum to less than m + n — can deadlock occur?

**The one fact/formula you need:** If sum of maximum needs < m + n, at least one process can always complete → deadlock never occurs.

**Steps:**
1. With the sum strictly below m + n, the system cannot hold every process one unit short simultaneously.
2. Some process can be fully satisfied, finishes, and releases its resources.
3. Deadlock can never occur → option 1.

**Trap:** Option 3 ("may occur") ignores the guarantee — the inequality is exactly a deadlock-free SUFFICIENT condition.

</details>

### 58. A process refers to 5 pages, A, B, C, D, and E, in the order: A; B; C; D; A; E; B; C; D; E. If the page replacement algorithm is FIFO, the number of page faults with an empty internal store of 3 frames is:

1. 8
2. 10
3. 9
4. 7

> ⚠️ **BROKEN QUESTION — do not memorize the answer.** FIFO with 3 empty frames on A, B, C, D, A, E, B, C, D, E: every one of the 10 references misses (frames become {A,B,C} → evict A for D → evict B for A → evict C for E → evict D for B → evict A for C → evict E for D → evict B for E), so the true count is **10 faults** (option 2), but the key is 9. Concept tested: **FIFO: evict oldest-loaded page; count every non-resident reference as a fault**. Exam tactic: trace it yourself in under a minute — with this string no page survives to be reused, so faults = number of references.

<details>

<summary>Show me the answer</summary>

**Answer:** 3. 9

**What this question is asking:** FIFO page-fault count for references A, B, C, D, A, E, B, C, D, E in 3 EMPTY frames.

**The one fact/formula you need:** FIFO evicts the oldest-loaded page; count a fault for every reference whose page is not resident.

**Steps:**
1. Trace with frames: A(miss), B(miss), C(miss) fill {A,B,C}; D evicts A; A evicts B; E evicts C; B evicts D; C evicts A; D evicts E; E evicts B.
2. Every one of the 10 references misses — no page is ever reused while resident.
3. The true count is 10 faults, which is option 2 — but the printed key says 9 (option 3), so the KEY IS BROKEN; do not memorize it, see the ⚠️ note above.

**Trap:** Trust the trace: 3 frames cannot hold this string's reuse pattern, so all 10 references fault — the key's 9 is simply wrong.

</details>

### 59. Distributed systems should:

1. Meet prescribed time constraints
2. Aim for better system utilization
3. Aim for better resource sharing
4. Aim for low system overhead

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Aim for better resource sharing

**What this question is asking:** What distributed systems are primarily meant to achieve.

**The one fact/formula you need:** Distributed systems exist to SHARE resources (CPU, memory, storage) across independent machines.

**Steps:**
1. Multiple autonomous computers are connected so their resources serve each other.
2. Time constraints belong to real-time systems, not distribution per se.
3. The core aim is better resource sharing → option 3.

**Trap:** Option 1 (time constraints) describes real-time systems — a different goal entirely.

</details>

### 60. The main function of shared memory is:

1. Use primary memory efficiently
2. Do inter-process communication
3. Do intra-process communication
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Do inter-process communication

**What this question is asking:** The main purpose of shared memory.

**The one fact/formula you need:** Shared memory = a region multiple PROCESSES map into their address space — the classic IPC (inter-process communication) mechanism.

**Steps:**
1. Processes need a fast way to exchange data.
2. A shared region lets one process write and another read directly — no message passing overhead.
3. Inter-process communication → option 2.

**Trap:** Option 3 (intra-process) — threads of ONE process already share memory by default; shared memory as a FEATURE is about separate processes.

</details>

### 61. Which of the following is the most suitable scheduling scheme in a real-time operating system?

1. Round-robin
2. Pre-emptive scheduling
3. First-come-first-serve
4. Random scheduling

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Pre-emptive scheduling

**What this question is asking:** The scheduling scheme suited to real-time systems.

**The one fact/formula you need:** Real-time tasks have hard deadlines → pre-emptive, priority-based scheduling guarantees urgent tasks run on time.

**Steps:**
1. A deadline-missing task is a system failure, so high-priority work must not wait behind long jobs.
2. Pre-emption lets a critical task interrupt a lower-priority one immediately.
3. Pre-emptive scheduling → option 2.

**Trap:** Round-robin (option 1) bounds response but ignores urgency — a deadline task could still wait its turn behind others.

</details>

### 62. ‘Aging’ is:

1. Keeping track of cache contents
2. Keeping track of what pages are currently residing in the memory
3. Keeping track of how many times a given page is referenced
4. Increasing the priority of jobs to ensure termination in a finite time

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Increasing the priority of jobs to ensure termination in a finite time

**What this question is asking:** What "aging" means in scheduling.

**The one fact/formula you need:** Aging = gradually INCREASE the priority of long-waiting jobs so starvation is impossible.

**Steps:**
1. Pure priority scheduling can starve low-priority jobs forever.
2. Each time a job waits, aging nudges its priority up until it must run.
3. This guarantees finite waiting time for everyone → option 4.

**Trap:** Option 3 (counting page references) confuses scheduling aging with cache/page REPLACEMENT counters — different topic.

</details>

### 63. If there are 32 segments, each of size 1 Kbytes, then the logical address should have:

1. 13 bits
2. 14 bits
3. 15 bits
4. 16 bits

<details>

<summary>Show me the answer</summary>

**Answer:** 3. 15 bits

**What this question is asking:** Logical address size for 32 segments of 1 KB each.

**The one fact/formula you need:** Bits = log2(segments) + log2(segment size): 32 segments need 5 bits; 1 KB offsets need 10 bits.

**Steps:**
1. Segment number: log2(32) = 5 bits.
2. Offset within a 1 KB segment: log2(1024) = 10 bits.
3. Total = 5 + 10 = 15 bits → option 3.

**Trap:** Option 4 (16 bits) double-counts — 2^5 segments x 2^10 bytes = 2^15 total addressable bytes, not 2^16.

</details>

### 64. Disk requests come to a disk driver for cylinders in the order 10, 22, 20, 2, 40, 6, and 38 at a time when a disk drive is reading from cylinder 20. The seek time is 6 ms per cylinder. The total seek time, if the disk arm scheduling algorithm is first-come-first-served, is:

1. 360 ms
2. 850 ms
3. 900 ms
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. None of the above

**What this question is asking:** FCFS total seek time from cylinder 20 for requests 10, 22, 20, 2, 40, 6, 38 at 6 ms per cylinder.

**The one fact/formula you need:** FCFS moves the arm in REQUEST order; sum the absolute cylinder jumps, then multiply by 6 ms.

**Steps:**
1. Jumps: 20→10 = 10, 10→22 = 12, 22→20 = 2, 20→2 = 18, 2→40 = 38, 40→6 = 34, 6→38 = 32; total = 144 cylinders.
2. Seek time = 144 x 6 ms = 864 ms.
3. 864 ms is not listed (360/850/900), so → option 4, "None of the above".

**Trap:** Option 2 (850 ms) is close-but-wrong bait — compute all seven jumps; FCFS zig-zags, unlike SSTF which would minimize this.

</details>

### 65. A certain moving arm disk storage with one head has the following specifications:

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

**What this question is asking:** Average rotational latency of a 2400 rpm disk (the options are given in seconds).

**The one fact/formula you need:** Average latency = half a rotation = (1/2) x (60/2400) s = 0.0125 s = 12.5 ms.

**Steps:**
1. One rotation = 60/2400 = 0.025 s = 25 ms; average latency = 12.5 ms.
2. No option is anywhere near 12.5 ms — the choices (2.5 s to 3.6 s) are off by ~1000x, and the old explanation forces the key by inventing a typo.
3. The printed key (option 1) is broken — do not memorize it; the ⚠️ note above carries the correct method: latency = (1/2) x (60/rpm).

**Trap:** Do not "fix" the question to match an option — in the exam, apply the formula; if nothing matches, choose "none of the above"-style reasoning.

</details>

### 66. Memory protection is normally done by the:

1. Operating system
2. Compiler
3. Processor and the associated hardware
4. User program

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Processor and the associated hardware

**What this question is asking:** Which component actually enforces memory protection.

**The one fact/formula you need:** Memory protection is done by HARDWARE — the processor's MMU (with registers like base/limit or fence registers); the OS only sets them up.

**Steps:**
1. A program must not be able to read/write memory outside its own region.
2. The OS could check, but software checks are too slow and spoofable — the CPU checks every address in hardware.
3. The MMU inside the processor does the actual protection → option 3.

**Trap:** Option 1 (operating system) — the OS CONFIGURES protection but the hardware ENFORCES it; the exam wants the enforcer.

</details>

### 67. Which of the following scheduling algorithms gives the minimum average waiting time?

1. FCFS
2. SJF
3. Round-robin
4. Priority

<details>

<summary>Show me the answer</summary>

**Answer:** 2. SJF

**What this question is asking:** Which CPU scheduling algorithm minimizes average waiting time.

**The one fact/formula you need:** SJF (Shortest Job First) is provably OPTIMAL for minimum average waiting time.

**Steps:**
1. Running the shortest job first gets jobs out of the queue quickly.
2. Every longer job then waits behind less total work — the average is minimized.
3. SJF → option 2.

**Trap:** Round-robin (option 3) is FAIR but not optimal — fairness trades waiting time for response time.

</details>

### 68. In a paged segmented scheme of memory management, the segment table itself must have a page table because:

1. The segment table is often too large to fit in one page
2. Each segment is spread over a number of pages
3. Segment tables point to page tables and not to the physical location of the segment
4. The processor’s description base register points to a page table

<details>

<summary>Show me the answer</summary>

**Answer:** 1. The segment table is often too large to fit in one page

**What this question is asking:** Why, in paged segmentation, the segment table itself is paged.

**The one fact/formula you need:** The segment table can grow larger than one page — so it is broken into pages and stored like any other data.

**Steps:**
1. Segments vary in size; a program with many segments needs a big segment table.
2. A single contiguous table might not fit in one page of memory.
3. Paging the segment table solves the size problem → option 1.

**Trap:** Option 2 (segments spread over pages) describes why SEGMENTS are paged — the question asks about the segment TABLE.

</details>

### 69. Which of the following page replacement algorithms suffers from Belady’s anomaly?

1. Optimal replacement
2. FIFO
3. LRU
4. Both optimal replacement and FIFO

<details>

<summary>Show me the answer</summary>

**Answer:** 2. FIFO

**What this question is asking:** Which page replacement algorithm suffers from Belady's anomaly.

**The one fact/formula you need:** Belady's anomaly = giving a process MORE frames can INCREASE page faults — it happens for FIFO only.

**Steps:**
1. FIFO evicts by age, ignoring usage — extra frames can evict pages still needed soon.
2. Classic case: 3 frames → 9 faults, 4 frames → 10 faults for the same reference string.
3. LRU and Optimal are stack algorithms and never show the anomaly → option 2.

**Trap:** Option 4 claims Optimal also suffers it — Optimal (MIN) is the anomaly-free extreme, never worse with more frames.

</details>

### 70. Which of the following scheduling policies is well suited for a time-shared operating system?

1. Shortest job first
2. First come first serve
3. Round robin
4. Elevator

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Round robin

**What this question is asking:** Which scheduling policy fits a time-shared (interactive) system.

**The one fact/formula you need:** Time-sharing needs FAIR CPU slices for everyone → Round Robin.

**Steps:**
1. Interactive users expect quick response, not maximum throughput.
2. Round-robin gives each process a small quantum in turn, so nobody waits too long.
3. Round robin → option 3.

**Trap:** SJF (option 1) optimizes average waiting but can starve long jobs — bad for interactive fairness.

</details>

### 71. The address sequence generated by tracing a particular program executing in a pure demand paging system with 100 records per page, with 1 free main memory frame is recorded as follows. What is the number of page faults?

0100, 0200, 0430, 0499, 0510, 0530, 0560, 0120, 0220, 0240, 0260, 0320, 0370.

1. 13
2. 8
3. 7
4. 10

<details>

<summary>Show me the answer</summary>

**Answer:** 3. 7

**What this question is asking:** Page faults for the address sequence 0100, 0200, 0430, 0499, 0510, 0530, 0560, 0120, 0220, 0240, 0260, 0320, 0370 with 100 records per page and ONE free frame.

**The one fact/formula you need:** Page = address ÷ 100 (integer); with 1 frame, a fault occurs whenever the page differs from the one currently held.

**Steps:**
1. Pages in order: 1, 2, 4, 4, 5, 5, 5, 1, 2, 2, 2, 3, 3.
2. With one frame: fault on the 1st reference, then on every CHANGE: 1→2, 2→4, 4→5, 5→1, 1→2, 2→3.
3. Faults at positions 1, 2, 3, 5, 8, 9, 12 → 7 faults → option 3.

**Trap:** Counting UNIQUE pages (5) instead of CHANGES gives the wrong count — with 1 frame every page change is a fault.

</details>

### 72. A computer system has 4 K word cache organized in a block-set-associative manner, with 4 blocks per set, 64 words per block. The number of bits in SET and WORD fields of the main memory address format is:

1. 14, 4
2. 6, 4
3. 7, 2
4. 4, 6

<details>

<summary>Show me the answer</summary>

**Answer:** 4. 4, 6

**What this question is asking:** The SET and WORD bit widths for a 4K-word, block-set-associative cache (4 blocks per set, 64 words per block).

**The one fact/formula you need:** WORD bits = log2(words per block); SET bits = log2(number of sets); sets = cache words ÷ (block words × blocks per set).

**Steps:**
1. Block = 64 words → WORD field = log2(64) = 6 bits.
2. Blocks = 4096 ÷ 64 = 64; sets = 64 ÷ 4 = 16 → SET field = log2(16) = 4 bits.
3. SET, WORD = 4, 6 → option 4.

**Trap:** Option 1 (14, 4) swaps/confuses fields — 6-bit word offset is fixed by the 64-word block, so only options with 4 in the WORD slot are candidates.

</details>

### 73. A memory page containing a heavily used variable that was initialized very early and is in constant use is removed when the page replacement algorithm is used:

1. LRU
2. FIFO
3. LFU
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. FIFO

**What this question is asking:** Which algorithm evicts a heavily-used page that was loaded long ago.

**The one fact/formula you need:** FIFO evicts the OLDEST-loaded page and ignores usage completely — hot old pages die first.

**Steps:**
1. The variable is used constantly but its page was initialized very early.
2. LRU would keep it (recently referenced); LFU would keep it (high frequency).
3. FIFO sees only age, not usage → evicts it → option 2.

**Trap:** LFU (option 3) is the opposite extreme — it counts references and would NEVER evict this hot page.

</details>

### 74. A demand paging system, with the page table held in registers, takes 5 ms to service a page fault if an empty page is available, or if the page to be replaced is not dirty. It takes 15 ms if the replaced page is dirty. Memory access time is 1 microsecond. Assume we want an effective access time of 2 microseconds and that the page to be replaced is dirty 60% of the time. What is the approximate maximum acceptable page fault rate to meet this access time requirement?

1. 0.1%
2. 1.0%
3. 2.5%
4. 0.01%

<details>

<summary>Show me the answer</summary>

**Answer:** 4. 0.01%

**What this question is asking:** The maximum page-fault rate p so effective access time stays at 2 microseconds.

**The one fact/formula you need:** EAT = (1 - p) x (1 us) + p x (fault service time); fault service = 0.6 x 15 ms + 0.4 x 5 ms = 11 ms.

**Steps:**
1. Fault cost = 0.6 x 15000 us + 0.4 x 5000 us = 9000 + 2000 = 11000 us.
2. Solve (1 - p) x 1 + p x 11000 = 2 → 10999 p = 1 → p = 1/10999 ≈ 0.000091.
3. p ≈ 0.0091% ≈ 0.01% → option 4.

**Trap:** Using the DIRTY cost alone (15 ms) or ignoring the 40% clean fraction shifts the answer to 0.1% (option 1) — weight the two fault costs.

</details>

### 75. Memory protection is normally done by the:

1. Operating system
2. Compiler
3. Processor and the associated hardware
4. User program

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Processor and the associated hardware

**What this question is asking:** Which component actually enforces memory protection.

**The one fact/formula you need:** Memory protection is done by HARDWARE — the processor's MMU (with registers like base/limit or fence registers); the OS only sets them up.

**Steps:**
1. A program must not be able to read/write memory outside its own region.
2. The OS could check, but software checks are too slow and spoofable — the CPU checks every address in hardware.
3. The MMU inside the processor does the actual protection → option 3.

**Trap:** Option 1 (operating system) — the OS CONFIGURES protection but the hardware ENFORCES it; the exam wants the enforcer.

</details>

### 76. Which of the following scheduling algorithms gives the minimum average waiting time?

1. FCFS
2. SJF
3. Round-robin
4. Priority

<details>

<summary>Show me the answer</summary>

**Answer:** 2. SJF

**What this question is asking:** Which CPU scheduling algorithm minimizes average waiting time.

**The one fact/formula you need:** SJF (Shortest Job First) is provably OPTIMAL for minimum average waiting time.

**Steps:**
1. Running the shortest job first gets jobs out of the queue quickly.
2. Every longer job then waits behind less total work — the average is minimized.
3. SJF → option 2.

**Trap:** Round-robin (option 3) is FAIR but not optimal — fairness trades waiting time for response time.

</details>

### 77. In a paged segmented scheme of memory management, the segment table itself must have a page table because:

1. The segment table is often too large to fit in one page
2. Each segment is spread over a number of pages
3. Segment tables point to page tables and not to the physical location of the segment
4. The processor’s description base register points to a page table

<details>

<summary>Show me the answer</summary>

**Answer:** 1. The segment table is often too large to fit in one page

**What this question is asking:** Why, in paged segmentation, the segment table itself is paged.

**The one fact/formula you need:** The segment table can grow larger than one page — so it is broken into pages and stored like any other data.

**Steps:**
1. Segments vary in size; a program with many segments needs a big segment table.
2. A single contiguous table might not fit in one page of memory.
3. Paging the segment table solves the size problem → option 1.

**Trap:** Option 2 (segments spread over pages) describes why SEGMENTS are paged — the question asks about the segment TABLE.

</details>

### 78. Which of the following page replacement algorithms suffers from Belady’s anomaly?

1. Optimal replacement
2. FIFO
3. LRU
4. Both optimal replacement and FIFO

<details>

<summary>Show me the answer</summary>

**Answer:** 2. FIFO

**What this question is asking:** Which page replacement algorithm suffers from Belady's anomaly.

**The one fact/formula you need:** Belady's anomaly = giving a process MORE frames can INCREASE page faults — it happens for FIFO only.

**Steps:**
1. FIFO evicts by age, ignoring usage — extra frames can evict pages still needed soon.
2. Classic case: 3 frames → 9 faults, 4 frames → 10 faults for the same reference string.
3. LRU and Optimal are stack algorithms and never show the anomaly → option 2.

**Trap:** Option 4 claims Optimal also suffers it — Optimal (MIN) is the anomaly-free extreme, never worse with more frames.

</details>

### 79. Which of the following scheduling policies is well suited for a time-shared operating system?

1. Shortest job first
2. First come first serve
3. Round robin
4. Elevator

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Round robin

**What this question is asking:** Which scheduling policy fits a time-shared (interactive) system.

**The one fact/formula you need:** Time-sharing needs FAIR CPU slices for everyone → Round Robin.

**Steps:**
1. Interactive users expect quick response, not maximum throughput.
2. Round-robin gives each process a small quantum in turn, so nobody waits too long.
3. Round robin → option 3.

**Trap:** SJF (option 1) optimizes average waiting but can starve long jobs — bad for interactive fairness.

</details>

### 80. The address sequence generated by tracing a particular program executing in a pure demand paging system with 100 records per page, with 1 free main memory frame is recorded as follows. What is the number of page faults?

0100, 0200, 0430, 0499, 0510, 0530, 0560, 0120, 0220, 0240, 0260, 0320, 0370.

1. 13
2. 8
3. 7
4. 10

<details>

<summary>Show me the answer</summary>

**Answer:** 3. 7

**What this question is asking:** Page faults for the address sequence 0100, 0200, 0430, 0499, 0510, 0530, 0560, 0120, 0220, 0240, 0260, 0320, 0370 with 100 records per page and ONE free frame.

**The one fact/formula you need:** Page = address ÷ 100 (integer); with 1 frame, a fault occurs whenever the page differs from the one currently held.

**Steps:**
1. Pages in order: 1, 2, 4, 4, 5, 5, 5, 1, 2, 2, 2, 3, 3.
2. With one frame: fault on the 1st reference, then on every CHANGE: 1→2, 2→4, 4→5, 5→1, 1→2, 2→3.
3. Faults at positions 1, 2, 3, 5, 8, 9, 12 → 7 faults → option 3.

**Trap:** Counting UNIQUE pages (5) instead of CHANGES gives the wrong count — with 1 frame every page change is a fault.

</details>

### 81. A computer system has 4 K word cache organized in a block-set-associative manner, with 4 blocks per set, 64 words per block. The number of bits in SET and WORD fields of the main memory address format is:

1. 14, 4
2. 6, 4
3. 7, 2
4. 4, 6

<details>

<summary>Show me the answer</summary>

**Answer:** 4. 4, 6

**What this question is asking:** The SET and WORD bit widths for a 4K-word, block-set-associative cache (4 blocks per set, 64 words per block).

**The one fact/formula you need:** WORD bits = log2(words per block); SET bits = log2(number of sets); sets = cache words ÷ (block words × blocks per set).

**Steps:**
1. Block = 64 words → WORD field = log2(64) = 6 bits.
2. Blocks = 4096 ÷ 64 = 64; sets = 64 ÷ 4 = 16 → SET field = log2(16) = 4 bits.
3. SET, WORD = 4, 6 → option 4.

**Trap:** Option 1 (14, 4) swaps/confuses fields — 6-bit word offset is fixed by the 64-word block, so only options with 4 in the WORD slot are candidates.

</details>

### 82. A memory page containing a heavily used variable that was initialized very early and is in constant use is removed when the page replacement algorithm is used:

1. LRU
2. FIFO
3. LFU
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. FIFO

**What this question is asking:** Which algorithm evicts a heavily-used page that was loaded long ago.

**The one fact/formula you need:** FIFO evicts the OLDEST-loaded page and ignores usage completely — hot old pages die first.

**Steps:**
1. The variable is used constantly but its page was initialized very early.
2. LRU would keep it (recently referenced); LFU would keep it (high frequency).
3. FIFO sees only age, not usage → evicts it → option 2.

**Trap:** LFU (option 3) is the opposite extreme — it counts references and would NEVER evict this hot page.

</details>

### 83. A demand paging system, with the page table held in registers, takes 5 ms to service a page fault if an empty page is available, or if the page to be replaced is not dirty. It takes 15 ms if the replaced page is dirty. Memory access time is 1 microsecond. Assume we want an effective access time of 2 microseconds and that the page to be replaced is dirty 60% of the time. What is the approximate maximum acceptable page fault rate to meet this access time requirement?

1. 0.1%
2. 1.0%
3. 2.5%
4. 0.01%

<details>

<summary>Show me the answer</summary>

**Answer:** 4. 0.01%

**What this question is asking:** The maximum page-fault rate p so effective access time stays at 2 microseconds.

**The one fact/formula you need:** EAT = (1 - p) x (1 us) + p x (fault service time); fault service = 0.6 x 15 ms + 0.4 x 5 ms = 11 ms.

**Steps:**
1. Fault cost = 0.6 x 15000 us + 0.4 x 5000 us = 9000 + 2000 = 11000 us.
2. Solve (1 - p) x 1 + p x 11000 = 2 → 10999 p = 1 → p = 1/10999 ≈ 0.000091.
3. p ≈ 0.0091% ≈ 0.01% → option 4.

**Trap:** Using the DIRTY cost alone (15 ms) or ignoring the 40% clean fraction shifts the answer to 0.1% (option 1) — weight the two fault costs.

</details>

### 84. Trojan-Horse programs:

1. Are legitimate programs that allow unauthorized access
2. Do not usually work
3. Are hidden programs that do not show up on the system
4. Usually are immediately discovered

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Are legitimate programs that allow unauthorized access

**What this question is asking:** What a Trojan-horse program is.

**The one fact/formula you need:** Trojan = software that LOOKS legitimate but hides unauthorized functionality (backdoor access).

**Steps:**
1. It is disguised as useful/harmless software, so users install it willingly.
2. Once inside, it opens access an attacker can use.
3. A legitimate-looking program allowing unauthorized access → option 1.

**Trap:** Option 3 ("hidden, never show up") overstates it — trojans ARE visible as installed programs; the malice is in what they ALLOW.

</details>

### 85. Page stealing:

1. Is a sign of an efficient system
2. Is taking page frames from other working sets
3. Should be the tuning goal
4. Is taking larger disk spaces for pages paged out

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Is taking page frames from other working sets

**What this question is asking:** What "page stealing" means in memory management.

**The one fact/formula you need:** Page stealing = taking page frames away from OTHER processes' working sets to satisfy a process's memory need.

**Steps:**
1. A process needs more frames; free frames may not exist.
2. The OS borrows frames from another process's working set (that process may fault them back later).
3. Taking frames from other working sets → option 2.

**Trap:** Option 1 ("sign of efficiency") — page stealing usually signals memory pressure and can hurt the victim process's locality.

</details>

### 86. In virtual memory systems, Dynamic address translation:

1. Is the hardware necessary to implement paging
2. Stores pages at a specific location on disk
3. Is useless when swapping is used
4. Is part of the operating system paging algorithm

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Is the hardware necessary to implement paging

**What this question is asking:** What dynamic address translation (DAT) is in virtual memory.

**The one fact/formula you need:** DAT is HARDWARE (the MMU) that converts virtual addresses to physical ones on every access — paging is impossible without it.

**Steps:**
1. Every memory reference goes through translation before hitting RAM.
2. Software alone is too slow for per-access translation — dedicated hardware (MMU/TLB) does it.
3. It is the hardware necessary for paging → option 1.

**Trap:** Option 4 (part of the OS paging ALGORITHM) — DAT executes translations; deciding WHICH page to replace is the algorithm's job.

</details>

### 87. The garbage collector:

1. Prevents fragmentation from occurring
2. Is mostly used with fixed partitions
3. Collects fragmented areas of memory
4. Is critical for efficient virtual memory system

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Collects fragmented areas of memory

**What this question is asking:** What a garbage collector does.

**The one fact/formula you need:** Garbage collection RECLAIMS memory blocks that are no longer used, coalescing adjacent free areas.

**Steps:**
1. Allocation and freeing fragment memory over time.
2. The collector finds unreachable/free blocks and merges them into usable space.
3. It collects fragmented (free) areas of memory → option 3.

**Trap:** Option 1 ("prevents fragmentation") — collection happens AFTER fragmentation occurs; it repairs, it does not prevent.

</details>

### 88. Page-map table is:

1. A data file
2. Used for address translation
3. A directory
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Used for address translation

**What this question is asking:** What the page-map (page) table is for.

**The one fact/formula you need:** The page table maps each virtual page to its physical frame — its job is address TRANSLATION.

**Steps:**
1. Virtual memory splits addresses into page number + offset.
2. The page table supplies the frame number for the page.
3. Used for address translation → option 2.

**Trap:** "All of the above" (option 4) — the table is a data structure for translation; calling it a file or directory confuses it with filesystem structures.

</details>

### 89. Which of the following rules out the use of GO TO?

1. Flowchart
2. Nassi-Shneiderman diagram
3. HIPO-DIAGRAMS
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Which representations rule out GO TO statements.

**The one fact/formula you need:** Structured-programming tools (Nassi-Shneiderman diagrams, HIPO charts) have no GO TO construct — they express logic only with sequence, selection, and iteration.

**Steps:**
1. Structured programming bans goto because it creates spaghetti code.
2. NS charts and HIPO diagrams are structured notations — you literally cannot draw a goto in them.
3. The keyed answer is "all of the above" → option 4.

**Trap:** Flowcharts historically DID allow arrows anywhere — but in the structured-programming framing of this question, all listed tools embody goto-free design.

</details>

### 90. Which of the following is a phase of a compilation process?

1. Lexical analysis
2. Both of the above
3. Code generation
4. Static analysis

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Lexical analysis

**What this question is asking:** Which item is a phase of compilation.

**The one fact/formula you need:** Compiler phases: lexical analysis → syntax → semantic → intermediate code → code generation → optimization.

**Steps:**
1. Lexical analysis is the FIRST phase — it turns characters into tokens.
2. The options are scrambled ("both of the above" sits in slot 2), but lexical analysis is squarely a compilation phase.
3. → option 1.

**Trap:** Don't panic at the shuffled options — code generation is ALSO a real phase, but the printed key is 1; lexical analysis is the safe, canonical pick.

</details>

### 91. A computer cannot “boot” if it does not have the:

1. Computer
2. Operating system
3. Loader
4. Assembler

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Operating system

**What this question is asking:** What a computer needs to boot.

**The one fact/formula you need:** Booting = loading the OPERATING SYSTEM into memory; no OS means no boot.

**Steps:**
1. The boot ROM runs a tiny program whose job is to bring the OS into RAM.
2. Without an OS there is nothing to manage hardware or run programs — the machine is useless.
3. Operating system → option 2.

**Trap:** Loader/assembler (options 3-4) are tools the OS provides LATER — booting specifically needs the OS itself.

</details>

### 92. Which of the following is a measure to test how good or bad a modular design is:

1. Module strength
2. Static analysis
3. Module coupling
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** How modular design quality is measured.

**The one fact/formula you need:** Good modules = HIGH cohesion (strength) + LOW coupling, assessed with static analysis.

**Steps:**
1. Module strength (cohesion) measures how focused a module's responsibilities are.
2. Coupling measures inter-module dependence — lower is better.
3. Static analysis inspects the code for both → all are measures → option 4.

**Trap:** Option 1 alone (just strength) is incomplete — quality needs BOTH cohesion and coupling viewed together.

</details>

### 93. Which of the following types of software must you have in main memory in order to use your keyboard?

1. Word processing
2. Applications
3. Systems
4. Spreadsheet

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Systems

**What this question is asking:** Which software must be in memory to use the keyboard.

**The one fact/formula you need:** Keyboard handling is done by SYSTEM software (the OS's device drivers/I/O manager).

**Steps:**
1. Applications request input; they do not talk to the keyboard directly.
2. The OS (system software) contains the driver that scans and buffers keystrokes.
3. Systems software → option 3.

**Trap:** Word processing (option 1) USES keyboard input but is not what makes the keyboard work.

</details>

### 94. If you want to execute more than one program at a time, the system software you are using must be capable of:

1. Word processing
2. Compiling
3. Virtual memory
4. Multitasking

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Multitasking

**What this question is asking:** What system capability runs several programs at once.

**The one fact/formula you need:** Multitasking = the OS shares the CPU among multiple programs concurrently.

**Steps:**
1. "More than one program at a time" is the definition of multitasking.
2. Compiling and virtual memory serve other purposes entirely.
3. Multitasking → option 4.

**Trap:** Virtual memory (option 3) lets programs EXIST beyond RAM limits — it does not run them concurrently.

</details>

### 95. Which of the following is a type of systems software used on microcomputers?

1. Apple DOS
2. PC-DOS
3. MS-DOS
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Which are microcomputer systems software examples.

**The one fact/formula you need:** Apple DOS, PC-DOS, and MS-DOS were all operating systems for early microcomputers.

**Steps:**
1. DOS = Disk Operating System — each name is a real microcomputer OS.
2. They are system software, not applications.
3. All of the above → option 4.

**Trap:** Picking just MS-DOS (option 3) is too narrow — the question accepts every listed microcomputer OS.

</details>

### 96. Which of the following is helpful in evaluating applications software that will best suit your needs?

1. Recommendations by other users
2. Objective software reviews
3. Computer magazines
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Reliable sources for evaluating applications software.

**The one fact/formula you need:** Good evaluation combines user recommendations, objective reviews, and magazine comparisons.

**Steps:**
1. User recommendations give real-world experience.
2. Objective reviews and computer magazines give expert, comparative analysis.
3. All are helpful → option 4.

**Trap:** Any single source can bias you — the exam point is that MULTIPLE sources should be consulted.

</details>

### 97. Which of the following are loaded into main memory when the computer is booted?

1. Internal command instructions
2. Utility programs
3. External command instructions
4. Word processing instructions

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Internal command instructions

**What this question is asking:** What is loaded into main memory during boot.

**The one fact/formula you need:** Boot loads the OS core with its INTERNAL commands; external commands stay on disk until called.

**Steps:**
1. Internal commands are built into the OS shell — always in memory.
2. External commands (separate program files) are loaded only when the user invokes them.
3. Internal command instructions → option 1.

**Trap:** External commands (option 3) are precisely the ones NOT resident at boot — that is the distinction being tested.

</details>

### 98. Which of the following software types is used to simplify using systems software?

1. Spreadsheet
2. Time sharing
3. Operating environment
4. Multitasking

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Operating environment

**What this question is asking:** What makes systems software easier to use.

**The one fact/formula you need:** An operating ENVIRONMENT (GUI shell, desktop) wraps the OS in user-friendly tools.

**Steps:**
1. Raw system software is command-line and unfriendly.
2. An operating environment adds interfaces and utilities that simplify it.
3. Operating environment → option 3.

**Trap:** Multitasking (option 4) is an OS capability, not a simplifying layer for humans.

</details>

### 99. Which of the following is not applications software?

1. Word processing
2. UNIX
3. Spreadsheet
4. Desktop publishing

<details>

<summary>Show me the answer</summary>

**Answer:** 2. UNIX

**What this question is asking:** Which item is NOT applications software.

**The one fact/formula you need:** UNIX is an OPERATING SYSTEM — system software, not an application.

**Steps:**
1. Word processing, spreadsheets, and desktop publishing all serve user tasks — applications.
2. UNIX manages hardware and runs other programs — the OS layer.
3. UNIX → option 2.

**Trap:** UNIX is sometimes used "to run apps," tempting option 1-style answers — but its role is system software.

</details>

### 100. Which of the following types of software should you use if you often need to create, edit, and print documents?

1. Word processing
2. UNIX
3. Spreadsheet
4. Desktop publishing

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Word processing

**What this question is asking:** Which software creates, edits, and prints documents.

**The one fact/formula you need:** That is exactly the job of WORD PROCESSING software.

**Steps:**
1. Document creation/editing/printing is the textbook word-processor task.
2. Spreadsheets handle numeric tables; desktop publishing handles layout-heavy graphics.
3. Word processing → option 1.

**Trap:** Desktop publishing (option 4) is for polished layout (brochures), not everyday document editing.

</details>

### 101. Multiprogramming was made possible by:

1. Input/output units that operate independently of the CPU
2. Operating systems
3. Both (A) and (B)
4. Neither (A) nor (B)

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Both (A) and (B)

**What this question is asking:** What made multiprogramming possible.

**The one fact/formula you need:** Multiprogramming needs BOTH independent I/O units (so CPU can work while I/O proceeds) AND the OS (to schedule residents).

**Steps:**
1. Without I/O independent of the CPU, the CPU idles during every I/O — overlap impossible.
2. Without an OS, nothing decides which resident program gets the CPU.
3. Both (A) and (B) → option 3.

**Trap:** Choosing only the OS (option 2) misses the hardware half — both ingredients are required.

</details>

### 102. A translator which reads an entire program written in a high-level language and converts it into machine language code is:

1. Assembler
2. Compiler
3. Translator
4. System software

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Compiler

**What this question is asking:** The translator that converts an ENTIRE high-level program to machine code at once.

**The one fact/formula you need:** COMPILER: whole-program translation; assembler: one-to-one for assembly; interpreter: line-by-line execution.

**Steps:**
1. "Reads an entire program and converts it" = batch translation of the whole source.
2. That is the compiler's definition.
3. Compiler → option 2.

**Trap:** Assembler (option 1) translates assembly language, not high-level language — wrong input language.

</details>

### 103. What is the name given to all the programs inside the computer which make it usable?

1. Application software
2. Firmware
3. System software
4. Shareware

<details>

<summary>Show me the answer</summary>

**Answer:** 3. System software

**What this question is asking:** The name for all programs that make the computer usable.

**The one fact/formula you need:** System software = OS + utilities + translators — everything that makes the machine usable.

**Steps:**
1. Application software serves users' tasks; it does not make the computer usable.
2. Firmware is narrow (chip-level code); shareware is a licensing model.
3. System software → option 3.

**Trap:** Firmware (option 2) is embedded in hardware — too narrow to cover "all the programs inside the computer".

</details>

### 104. Systems software is a program that directs the overall operation of the computer, facilitates its use, and interacts with all users. What are the different types of this software?

1. Operating system
2. Utilities
3. Language translators
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** The types of systems software.

**The one fact/formula you need:** Systems software = operating systems + utilities + language translators.

**Steps:**
1. The OS directs overall operation; utilities perform maintenance tasks.
2. Language translators (compilers, interpreters) convert programs.
3. All three types → option 4.

**Trap:** Option 1 (just the OS) is the classic under-answer — utilities and translators count as systems software too.

</details>

### 105. What is the name of the system which deals with the running of the actual computer and not with the programming problems?

1. Operating system
2. Object program
3. System program
4. Source program

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Operating system

**What this question is asking:** Which system runs the computer itself rather than programming problems.

**The one fact/formula you need:** The OPERATING SYSTEM manages and runs the machine; source/object programs are programming artifacts.

**Steps:**
1. "Running the actual computer" = controlling hardware and execution — the OS's role.
2. Object/source programs are outputs/inputs of programming, not runners.
3. Operating system → option 1.

**Trap:** "System program" (option 3) sounds right but is vague — the OS is THE system that runs the computer.

</details>

### 106. Which of the following systems software does the job of merging the records from two files into one?

1. Security software
2. Networking software
3. Utility program
4. Documentation system

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Utility program

**What this question is asking:** Which systems software merges records from two files.

**The one fact/formula you need:** File manipulation tasks like merging/sorting/copying are done by UTILITY programs.

**Steps:**
1. Merging records is a housekeeping/data task, not security or networking.
2. Utilities are exactly the toolbox for such jobs.
3. Utility program → option 3.

**Trap:** Security (option 1) and networking (option 2) software protect and connect — they do not edit file contents.

</details>

### 107. The term “operating system” means:

1. A set of programs which controls computer working
2. The way a computer operator works
3. Conversion of high-level language into machine code
4. The way a floppy disk drive operates

<details>

<summary>Show me the answer</summary>

**Answer:** 1. A set of programs which controls computer working

**What this question is asking:** The meaning of "operating system".

**The one fact/formula you need:** The OS is the set of programs that CONTROLS how the computer works.

**Steps:**
1. It manages hardware/software resources and mediates between user and machine.
2. It is software, not a working style or a conversion process.
3. A set of programs which controls computer working → option 1.

**Trap:** Option 3 (high-to-machine code conversion) describes COMPILATION — a different concept the OS merely hosts.

</details>

### 108. The operating system of a computer serves as a software interface between the user and:

1. Hardware
2. Memory
3. Peripheral
4. Screen

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Hardware

**What this question is asking:** What the OS sits between.

**The one fact/formula you need:** The OS is the software interface between the USER and the HARDWARE.

**Steps:**
1. Users cannot drive hardware directly — they issue commands to the OS.
2. The OS translates those into hardware operations.
3. Hardware → option 1.

**Trap:** Memory/peripherals/screen (options 2-4) are individual hardware pieces — the OS abstracts ALL hardware, best summarized by option 1.

</details>

### 109. The primary job of the operating system of a computer is to:

1. Command resources
2. Provide utilities
3. Manage resources
4. Be user-friendly

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Manage resources

**What this question is asking:** The operating system's primary job.

**The one fact/formula you need:** The OS's core duty is RESOURCE MANAGEMENT (CPU, memory, I/O, files).

**Steps:**
1. It allocates and arbitrates every hardware/software resource among processes.
2. Utilities and user-friendliness are secondary services built on top.
3. Manage resources → option 3.

**Trap:** "Command resources" (option 1) is close wording but the standard phrase is MANAGE — allocation, arbitration, accounting.

</details>

### 110. All the time a computer is switched on, its operating system software has to stay in:

1. Main storage
2. Floppy disk
3. Primary storage
4. Disk drive

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Primary storage

**What this question is asking:** Where the OS must reside while the computer is on.

**The one fact/formula you need:** A running OS must be in PRIMARY STORAGE (RAM) — code executing from disk is not executed.

**Steps:**
1. The CPU can only execute instructions loaded into main memory.
2. The OS is continuously active, so it stays resident in primary storage the whole time.
3. Primary storage → option 3.

**Trap:** Main storage (option 1) is meant as a distractor twin of primary storage — the standard term for RAM here is primary storage, and the key is 3.

</details>

### 111. What is the name given to software which can be legally compiled and often used for free?

1. Shareware program
2. Firmware program
3. Public domain program
4. Mindware

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Public domain program

**What this question is asking:** Software that is free to use and legally compilable.

**The one fact/formula you need:** Public domain = NO copyright at all — free to use, modify, and distribute.

**Steps:**
1. Shareware = try free, PAY to continue (Q122's answer) — not free outright.
2. Public domain software has no copyright restrictions whatsoever.
3. Freely usable and modifiable → option 3.

**Trap:** Shareware (option 1) costs money after the trial — "often used for free" legally means no copyright: public domain.

</details>

### 112. What is the operating system used by Macintosh computers?

1. System 7.0
2. XENIX
3. AU/X
4. Either (A) or (B)

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Either (A) or (B)

**What this question is asking:** The operating system associated with Macintosh computers.

**The one fact/formula you need:** Classic Macintosh ran Apple's own System software — System 7.0 being the famous version.

**Steps:**
1. XENIX/AU/X are UNIX variants for PCs, not native Mac systems.
2. System 7.0 was the Macintosh OS of the early 1990s.
3. The keyed answer allows (A) or (B); the genuinely Mac OS here is System 7.0 → option 4 as printed.

**Trap:** Don't let XENIX (option 2) confuse you — it was never a real Macintosh operating system; System 7.0 is the solid pick.

</details>

### 113. Who is called the overseer and supervisor of all computer activity?

1. Central processing unit
2. Control unit
3. Operating system
4. Application program

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Operating system

**What this question is asking:** Who oversees and supervises all computer activity.

**The one fact/formula you need:** The OPERATING SYSTEM is the controller/supervisor of all computer activity.

**Steps:**
1. The CPU executes; it does not supervise.
2. The OS manages processes, memory, and I/O — the master controller.
3. Operating system → option 3.

**Trap:** Control unit (option 2) is a CPU SUB-unit for instruction decoding — far too narrow to supervise everything.

</details>

### 114. Can you name the major operating systems used in computers?

1. MS-DOS
2. UNIX
3. OS/2
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Which are major operating systems.

**The one fact/formula you need:** MS-DOS, UNIX, and OS/2 are all major OSs.

**Steps:**
1. MS-DOS dominated PCs; UNIX dominated workstations/servers; OS/2 was IBM/Microsoft's.
2. Each is a genuine, widely used operating system.
3. All of the above → option 4.

**Trap:** Naming only UNIX (option 2) is too narrow — the question asks for majors plural.

</details>

### 115. Who developed the operating system/2 (OS/2) for running IBM’s new PS/2 family of microcomputers?

1. IBM
2. Bell Laboratories
3. Microsoft Inc.
4. Digital Research Corporation

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Microsoft Inc.

**What this question is asking:** Who developed OS/2 for IBM's PS/2 microcomputers.

**The one fact/formula you need:** OS/2 was developed by MICROSOFT (in partnership with IBM).

**Steps:**
1. IBM's PS/2 line needed a 16/32-bit OS.
2. Microsoft wrote OS/2; the partnership later fractured.
3. Microsoft Inc. → option 3.

**Trap:** IBM (option 1) is tempting as the machine maker — but the OS author credited here is Microsoft.

</details>

### 116. Most of the microcomputer’s operating systems like Apple DOS, MS DOS, and PC DOS are called disk operating systems because:

1. They are memory resident
2. They are initially stored on disk
3. They are available on magnetic tapes
4. They are partly in primary memory and partly on disk

<details>

<summary>Show me the answer</summary>

**Answer:** 2. They are initially stored on disk

**What this question is asking:** Why Apple DOS, MS-DOS, and PC-DOS are called DISK operating systems.

**The one fact/formula you need:** They are stored ON DISK and loaded into memory at startup — disk is their home.

**Steps:**
1. "Disk Operating System" names where the OS LIVES, not where it runs.
2. At boot they are copied from disk into RAM.
3. Initially stored on disk → option 2.

**Trap:** Option 4 (partly memory, partly disk) describes runtime behavior — the NAME comes from their storage location: disk.

</details>

### 117. What is the name given to the process of initializing a microcomputer with its operating system?

1. Cold booting
2. Warm booting
3. Booting
4. Boot recording

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Booting

**What this question is asking:** The name for initializing a microcomputer with its OS.

**The one fact/formula you need:** BOOTING = loading the operating system into memory at startup.

**Steps:**
1. Cold/warm booting specify POWER-OFF vs restart — special cases.
2. The general term for OS initialization is booting.
3. Booting → option 3.

**Trap:** Cold booting (option 1) is only the from-power-off case — the question asks the general process.

</details>

### 118. What is the name of the operating system which was originally designed by scientists and engineers for use by scientists and engineers?

1. XENIX
2. OS/2
3. UNIX
4. MS DOS

<details>

<summary>Show me the answer</summary>

**Answer:** 3. UNIX

**What this question is asking:** The OS originally designed by scientists/engineers for scientists/engineers.

**The one fact/formula you need:** UNIX — created at Bell Laboratories by Ken Thompson and Dennis Ritchie for technical users.

**Steps:**
1. UNIX grew out of research computing, prized for flexibility and power.
2. MS-DOS/PC-DOS targeted ordinary PC users; XENIX/OS/2 came later.
3. UNIX → option 3.

**Trap:** XENIX (option 1) is a UNIX DERIVATIVE — the original designed for engineers is UNIX itself.

</details>

### 119. What are the most important features of Microsoft Windows program?

1. Windows
2. Icons
3. Pull-down menus
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Microsoft Windows' defining features.

**The one fact/formula you need:** Windows = GUI built on windows, icons, and pull-down menus.

**Steps:**
1. The graphical interface shows overlapping windows for tasks.
2. Icons represent files/programs; pull-down menus offer choices.
3. All are Windows features → option 4.

**Trap:** Any single feature (options 1-3) is incomplete — Windows is defined by the WHOLE GUI toolkit.

</details>

### 120. What is the name given to the organized collection of software that controls the overall operation of a computer?

1. Working system
2. Operating system
3. Peripheral system
4. Controlling system

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Operating system

**What this question is asking:** The name for the software collection controlling overall computer operation.

**The one fact/formula you need:** That organized collection IS the operating system.

**Steps:**
1. "Controls the overall operation" is the OS's textbook definition.
2. Peripheral/working/controlling systems are not standard terms.
3. Operating system → option 2.

**Trap:** "Controlling system" (option 4) sounds plausible — invented term; the standard name is operating system.

</details>

### 121. What is the name given to the values that are automatically provided by software to reduce keystrokes and improve a computer user’s productivity?

1. Defined values
2. Default values
3. Fixed values
4. Special values

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Default values

**What this question is asking:** Software-provided values that reduce typing.

**The one fact/formula you need:** DEFAULT values = preset values applied unless the user overrides them.

**Steps:**
1. Software pre-fills settings so users need fewer keystrokes.
2. Users can change defaults; they are the automatic starting point.
3. Default values → option 2.

**Trap:** "Fixed values" (option 3) implies unchangeable — defaults are changeable; that's what makes them defaults.

</details>

### 122. The powerful text editor called PC-Writer can be used by anybody by paying a small fee. Such programs are called:

1. Software
2. Firmware
3. Shareware
4. Mindware

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Shareware

**What this question is asking:** Software usable after paying a small fee.

**The one fact/formula you need:** SHAREWARE = free trial distribution; pay a fee to continue using it.

**Steps:**
1. The program is distributed freely for evaluation.
2. Continued use requires payment — PC-Writer's model.
3. Shareware → option 3.

**Trap:** Public domain (cf. Q111) is free FOREVER with no fee — the "paying a small fee" detail pins this to shareware.

</details>

### 123. What is the name of the operating system that reads and reacts in terms of actual time?

1. Batch system
2. Real-time system
3. Quick response system
4. Time-sharing system

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Real-time system

**What this question is asking:** The OS that reads and reacts in actual time.

**The one fact/formula you need:** Real-time systems respond to inputs within strict time constraints.

**Steps:**
1. "In terms of actual time" = timing guarantees on responses.
2. Batch and time-sharing systems make no timing promises.
3. Real-time system → option 2.

**Trap:** "Quick response system" (option 3) is a fake term — time-sharing (option 4) aims at fairness, not deadlines.

</details>

### 124. What is the name of the technique in which the operating system of a computer executes several programs concurrently by switching back and forth between them?

1. Partitioning
2. Windowing
3. Multitasking
4. Paging

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Multitasking

**What this question is asking:** The OS technique of running several programs concurrently by switching between them.

**The one fact/formula you need:** MULTITASKING = rapid CPU switching among concurrent programs.

**Steps:**
1. One CPU alternates among programs, giving the illusion of concurrency.
2. Partitioning/paging are memory schemes; windowing is a UI concept.
3. Multitasking → option 3.

**Trap:** Paging (option 4) is MEMORY management — the question is about CPU-level concurrency.

</details>

### 125. When did IBM release the first version of its disk operating system DOS version 1.0?

1. 1981
2. 1982
3. 1983
4. 1984

<details>

<summary>Show me the answer</summary>

**Answer:** 1. 1981

**What this question is asking:** When IBM released DOS 1.0.

**The one fact/formula you need:** IBM PC (1981) shipped with DOS 1.0 — the year 1981.

**Steps:**
1. IBM's first PC appeared in 1981 (see Q126).
2. Its disk operating system, PC-DOS 1.0, arrived with it.
3. 1981 → option 1.

**Trap:** 1982/1983 (options 2-3) are after the PC launch — DOS 1.0 shipped WITH the machine.

</details>

### 126. IBM released its first PC in 1981. Can you name the operating system which was most popular at that time?

1. MS-DOS
2. PC-DOS
3. OS/360
4. CP/M

<details>

<summary>Show me the answer</summary>

**Answer:** 4. CP/M

**What this question is asking:** The most popular microcomputer OS when IBM's first PC appeared (1981).

**The one fact/formula you need:** CP/M — the dominant pre-PC microcomputer OS of the late 1970s/early 1980s.

**Steps:**
1. Before MS-DOS existed, 8-bit machines ran CP/M (see Q142).
2. At the moment the first PC appeared, CP/M held the market.
3. CP/M → option 4.

**Trap:** MS-DOS (option 1) came WITH the PC — the question asks what was popular AT that time, i.e., before it.

</details>

### 127. The mathematics software allows the users to directly write and solve problems in arithmetic, trigonometry, algebra, etc. Can you name the person who created this software?

1. Thomas Abraham
2. Yuri Manin
3. Steve Jobs
4. Stephen Wolfram

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Stephen Wolfram

**What this question is asking:** Who created the mathematics software (Mathematica) for solving arithmetic/algebra/trigonometry directly.

**The one fact/formula you need:** Stephen Wolfram created Mathematica.

**Steps:**
1. The software described is Wolfram's Mathematica system.
2. Jobs built hardware/companies, not math engines.
3. Stephen Wolfram → option 4.

**Trap:** Steve Jobs (option 3) is a hardware/business figure — the mathematician-creator is Wolfram.

</details>

### 128. The higher version of the operating systems are so written that programs designed for earlier versions can still be run. What is it called?

1. Upgradability
2. Universality
3. Upward mobility
4. Upward compatibility

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Upward compatibility

**What this question is asking:** Running older-version programs on newer OS versions.

**The one fact/formula you need:** UPWARD COMPATIBILITY = new systems run software written for old versions.

**Steps:**
1. Software must not break when the OS is upgraded.
2. That property is called upward compatibility.
3. Upward compatibility → option 4.

**Trap:** Upgradability (option 1) means the OS itself can be upgraded — different direction; compatibility is about OLD programs surviving.

</details>

### 129. What is the name of the arrangement whereby several central processing units share one memory?

1. Multitasking
2. Multiprocessing
3. Multiprogramming
4. Concurrent programming

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Multiprocessing

**What this question is asking:** Several CPUs sharing one memory.

**The one fact/formula you need:** MULTIPROCESSING = multiple processors sharing memory and working concurrently.

**Steps:**
1. "Several central processing units" is the giveaway — hardware parallelism.
2. Multiprogramming is one CPU juggling programs; multitasking likewise.
3. Multiprocessing → option 2.

**Trap:** Multiprogramming (option 3) confuses the -ing words — MULTIPLE CPUs = multiprocessing; multiple PROGRAMS ≠ multiple CPUs.

</details>

### 130. A graphical-menu-driven operating system allows you to pick up from the menu of choices it displays on the screen. What is the name given to the images which are used in such image-oriented menus?

1. Figure
2. Symbol
3. Icon
4. Model

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Icon

**What this question is asking:** The name for images used in graphical menus.

**The one fact/formula you need:** ICONS = small pictures representing programs, files, or actions.

**Steps:**
1. GUI menus display pictorial shortcuts.
2. These pictorial elements are icons.
3. Icon → option 3.

**Trap:** Symbol (option 2) is close English but the technical GUI term is icon.

</details>

### 131. With reference to Windows, a DLL is:

1. Distribution level library
2. Dedicated link library
3. Dynamic link library
4. Distributed library LAN

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Dynamic link library

**What this question is asking:** What DLL stands for in Windows.

**The one fact/formula you need:** DLL = Dynamic Link Library — shared code/data used by multiple programs.

**Steps:**
1. DLLs let programs share functionality without duplicating code.
2. "Dynamic" because linking happens at load/run time.
3. Dynamic link library → option 3.

**Trap:** The other expansions (options 1, 2, 4) are invented — remember D = Dynamic, L = Link.

</details>

### 132. Windows is a(n):

1. Operating system
2. Operating environment
3. User interface
4. Programming platform

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Operating system

**What this question is asking:** What category Windows belongs to.

**The one fact/formula you need:** Windows is an OPERATING SYSTEM — it manages hardware and resources.

**Steps:**
1. It allocates CPU, memory, and storage to programs.
2. That management role is the definition of an OS (GUI alone would be just an interface).
3. Operating system → option 1.

**Trap:** "User interface" (option 3) undersells it — the GUI is only Windows' shell over a full OS.

</details>

### 133. Microcomputer operating systems are generally:

1. Copy protected
2. Not loaded into the ROM by hardware manufacturers
3. Easily available in the market
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** General traits of microcomputer operating systems.

**The one fact/formula you need:** They are copy-protected, not firmware-in-ROM, and commercially available.

**Steps:**
1. Vendors copy-protect their software; microcomputer OSs live on disk, not ROM.
2. They are sold openly in the market.
3. All listed traits hold → option 4.

**Trap:** Option 2 alone invites overthinking — all three statements are true, so "all of the above".

</details>

### 134. The part of the computer system which performs the housekeeping functions is called:

1. Interpreter
2. Operating system
3. Compiler
4. Assembler

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Operating system

**What this question is asking:** Which component performs the computer's housekeeping functions.

**The one fact/formula you need:** Housekeeping tasks (memory, process, file management) are the OPERATING SYSTEM's job.

**Steps:**
1. Housekeeping = routine resource management, not translation or interpretation.
2. Compilers/interpreters/assemblers translate programs; they do not manage the machine.
3. Operating system → option 2.

**Trap:** Compiler (option 3) transforms code — housekeeping is about RUNNING the machine, which is the OS.

</details>

### 135. An operating system designed to run on only one family of computers is called:

1. PC-DOS
2. Disk operating system
3. CP/M
4. Proprietary operating system

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Proprietary operating system

**What this question is asking:** An OS designed to run on only one family of computers.

**The one fact/formula you need:** PROPRIETARY OS = owned by one vendor, locked to its machines.

**Steps:**
1. One-family restriction = vendor-specific design.
2. PC-DOS/CP/M are product NAMES, not the category.
3. Proprietary operating system → option 4.

**Trap:** PC-DOS (option 1) is a concrete example — the question asks the CATEGORY name.

</details>

### 136. An operating system:

1. Is not required on large computers
2. Is always supplied with the computer
3. Is always written in BASIC
4. Consists of programs that help in the operation of the computer

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Consists of programs that help in the operation of the computer

**What this question is asking:** A true statement about operating systems.

**The one fact/formula you need:** An OS = programs that help the computer operate.

**Steps:**
1. Large computers absolutely need OSs (option 1 is false).
2. They are not always bundled (option 2) nor written in BASIC (option 3).
3. Consists of programs that help operation → option 4.

**Trap:** Option 1 is the classic misconception — mainframes run heavily on OSs like z/OS.

</details>

### 137. The relationship between operating system software and application software is that:

1. Application software and operating system work independently
2. Operating system monitors application software
3. Application software and operating system work together
4. Application software monitors the operating system

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Application software and operating system work together

**What this question is asking:** How OS software and application software relate.

**The one fact/formula you need:** They WORK TOGETHER — the OS provides the platform applications run on.

**Steps:**
1. Applications request services; the OS grants and manages them.
2. Neither monitors the other, and they do not run independently.
3. Working together → option 3.

**Trap:** Option 4 (apps monitor the OS) inverts the hierarchy — apps sit ON TOP of the OS, subordinate to it.

</details>

### 138. A proprietary operating system can run on machines made by:

1. Different vendors
2. IBM only
3. A specific vendor
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. A specific vendor

**What this question is asking:** Whose machines a proprietary OS runs on.

**The one fact/formula you need:** Proprietary = specific vendor's machines only.

**Steps:**
1. Vendor locks the OS to its own hardware family.
2. Not "IBM only" (too specific) and not cross-vendor.
3. A specific vendor → option 3.

**Trap:** Option 2 ("IBM only") over-specifies — proprietary means ANY single vendor, IBM or otherwise.

</details>

### 139. The most popular 16-bit operating system is:

1. CP/M
2. MS-DOS
3. UNIX
4. TRS-DOS

<details>

<summary>Show me the answer</summary>

**Answer:** 2. MS-DOS

**What this question is asking:** The most popular 16-bit operating system.

**The one fact/formula you need:** MS-DOS — the 16-bit OS that dominated PCs in the 80s/early 90s.

**Steps:**
1. CP/M was 8-bit; UNIX is 32-bit multi-user.
2. MS-DOS ran the IBM PC era's 16-bit machines.
3. MS-DOS → option 2.

**Trap:** CP/M (option 1) is the 8-BIT predecessor — the bit-width clue points to MS-DOS.

</details>

### 140. DOS is:

1. A software
2. A data organization system
3. A hardware
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. A software

**What this question is asking:** What DOS is.

**The one fact/formula you need:** DOS = Disk Operating System — SOFTWARE.

**Steps:**
1. It is a program managing files and I/O, not hardware.
2. "Data organization system" misreads the D.
3. A software → option 1.

**Trap:** Option 2 plays on "system" — in DOS the system IS the operating system software.

</details>

### 141. A computer program written into a storage medium from which it cannot be accidentally erased is called:

1. Software
2. Firmware
3. Operating system
4. ROM

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Firmware

**What this question is asking:** Software written into storage that cannot be accidentally erased.

**The one fact/formula you need:** FIRMWARE = software embedded in hardware (ROM), not user-erasable.

**Steps:**
1. ROM-backed software survives power cycles untouched.
2. "ROM" (option 4) names the CHIP; the software on it is firmware.
3. Firmware → option 2.

**Trap:** ROM (option 4) is the medium — the question asks what the PROGRAM written there is called.

</details>

### 142. The first popular microcomputer operating system developed around 1974 is:

1. PC-DOS
2. Apple-DOS
3. MS-DOS
4. CP/M

<details>

<summary>Show me the answer</summary>

**Answer:** 4. CP/M

**What this question is asking:** The first popular microcomputer OS (~1974).

**The one fact/formula you need:** CP/M — Control Program for Microcomputers, developed mid-1970s.

**Steps:**
1. Before 1981 there was no PC-DOS/MS-DOS (they arrived with the IBM PC).
2. CP/M ran the popular 8-bit micros of the era.
3. CP/M → option 4.

**Trap:** Apple-DOS (option 2) came in 1978 — later than CP/M's rise.

</details>

### 143. A microcomputer operating system which is popular with computer professionals and which can support multitasking is:

1. MS-DOS
2. UNIX
3. CP/M
4. OS

<details>

<summary>Show me the answer</summary>

**Answer:** 2. UNIX

**What this question is asking:** The multitasking microcomputer OS popular with professionals.

**The one fact/formula you need:** UNIX — multi-user, multitasking, and professional-grade.

**Steps:**
1. MS-DOS and CP/M are single-tasking.
2. UNIX supports multitasking and was favored by experts.
3. UNIX → option 2.

**Trap:** MS-DOS (option 1) was the popular CONSUMER OS — "professionals" and "multitasking" point to UNIX.

</details>

### 144. The two most popular operating systems for 8- and 16-bit personal computers are:

1. CP/M and CP/M-80
2. MS-DOS and PC-DOS
3. CP/M-80 and MS-DOS
4. MS-DOS and UNIX

<details>

<summary>Show me the answer</summary>

**Answer:** 2. MS-DOS and PC-DOS

**What this question is asking:** The two most popular OSs for 8- and 16-bit PCs.

**The one fact/formula you need:** MS-DOS and PC-DOS — the twin DOS products of that era.

**Steps:**
1. CP/M served 8-bit machines but the PC era standardized on DOS.
2. MS-DOS (Microsoft) and PC-DOS (IBM) were the same core product under two brands.
3. MS-DOS and PC-DOS → option 2.

**Trap:** Option 3 mixes generations (CP/M-80 is 8-bit era, MS-DOS 16-bit) — the paired DOS answer fits both eras' PCs.

</details>

### 145. UNIX operating system:

1. Is multi-user
2. Is multitasking
3. Can run on PCs and larger systems
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** UNIX's capabilities.

**The one fact/formula you need:** UNIX is multi-user, multitasking, and spans PCs to mainframes.

**Steps:**
1. Many users share one UNIX system simultaneously.
2. It runs several tasks at once.
3. It scales from PCs to large systems → all of the above → option 4.

**Trap:** Picking only "multi-user" (option 1) misses the other two true claims — check each before choosing.

</details>

### 146. An operating system for a large computer is:

1. Developed by the actual user
2. Developed by the buyer
3. Always supplied by the computer supplier
4. Supplied by software vendors

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Always supplied by the computer supplier

**What this question is asking:** Who supplies the OS for a large computer.

**The one fact/formula you need:** Large-computer (mainframe) OSs come from the COMPUTER SUPPLIER.

**Steps:**
1. Mainframe OSs (like IBM's) are built and shipped by the manufacturer.
2. Users/buyers don't write them; software vendors don't supply them.
3. Always supplied by the computer supplier → option 3.

**Trap:** Option 4 (software vendors) fits the MICROcomputer market — mainframes are vendor-supplied end to end.

</details>

### 147. Which of the following is not an operating system?

1. UNIX
2. MS-DOS
3. PASCAL
4. CP/M

<details>

<summary>Show me the answer</summary>

**Answer:** 3. PASCAL

**What this question is asking:** Which item is NOT an operating system.

**The one fact/formula you need:** PASCAL is a PROGRAMMING LANGUAGE — the others are OSs.

**Steps:**
1. UNIX, MS-DOS, and CP/M are all operating systems.
2. PASCAL is a language for writing programs.
3. PASCAL → option 3.

**Trap:** None — just don't confuse language names with system names; PASCAL never boots a computer.

</details>

### 148. XENIX can be used only with:

1. IBM-PCs
2. Supercomputers
3. IBM-PC/XTs
4. IBM-PC/ATs

<details>

<summary>Show me the answer</summary>

**Answer:** 4. IBM-PC/ATs

**What this question is asking:** The machine XENIX is used with.

**The one fact/formula you need:** XENIX is a UNIX variant made for IBM PC/AT-class machines.

**Steps:**
1. XENIX (Microsoft/SCO) targeted the AT's better 16-bit hardware.
2. Plain PCs/XTs were too weak for full UNIX; supercomputers used other UNIXes.
3. IBM-PC/ATs → option 4.

**Trap:** IBM-PC/XT (option 3) is the weaker sibling — XENIX needed the AT class.

</details>

### 149. The application package is used to:

1. Meet specific needs of a user
2. Run the computer system better
3. Run the compiler smoothly
4. Enable the operating system to control hardware better

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Meet specific needs of a user

**What this question is asking:** What an application package is for.

**The one fact/formula you need:** Application packages MEET SPECIFIC USER NEEDS (word processing, spreadsheets, etc.).

**Steps:**
1. They solve user tasks, not machine operation.
2. Compilers and hardware control are system-software territory.
3. Meet specific needs of a user → option 1.

**Trap:** Option 4 describes SYSTEM software — applications serve USERS, not the machine.

</details>

### 150. The part of the computer system which performs the housekeeping functions is called:

1. Interpreter
2. Operating system
3. Compiler
4. Assembler

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Operating system

**What this question is asking:** Which component performs the computer's housekeeping functions.

**The one fact/formula you need:** Housekeeping tasks (memory, process, file management) are the OPERATING SYSTEM's job.

**Steps:**
1. Housekeeping = routine resource management, not translation or interpretation.
2. Compilers/interpreters/assemblers translate programs; they do not manage the machine.
3. Operating system → option 2.

**Trap:** Compiler (option 3) transforms code — housekeeping is about RUNNING the machine, which is the OS.

</details>

### 151. A computer program written in a high-level language is called a:

1. Source program
2. Machine language program
3. Object program
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Source program

**What this question is asking:** What a high-level-language program is called.

**The one fact/formula you need:** SOURCE program = the human-written high-level code, before translation.

**Steps:**
1. High-level code must be compiled/interpreted before execution.
2. The pre-translation artifact is the source program; the result is the object program.
3. Source program → option 1.

**Trap:** Object program (option 3) is the OUTPUT of translation — reverse the pipeline and you pick the wrong one.

</details>

### 152. A compiler can diagnose:

1. Grammatical errors only
2. Logical errors only
3. Grammatical as well as logical errors
4. Neither grammatical nor logical errors

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Grammatical errors only

**What this question is asking:** What errors a compiler can diagnose.

**The one fact/formula you need:** Compilers catch SYNTAX (grammatical) errors only — logic errors need testing/debugging.

**Steps:**
1. The compiler checks form: missing semicolons, bad grammar of the language.
2. A program can be syntactically perfect yet compute nonsense.
3. Grammatical errors only → option 1.

**Trap:** Option 3 overreaches — compilers cannot know your INTENT, so logical errors pass silently.

</details>

### 153. Compilers are generally written by:

1. Computer manufacturers
2. Professional programmers
3. Computer users
4. System analysts

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Professional programmers

**What this question is asking:** Who writes compilers.

**The one fact/formula you need:** Compilers are built by PROFESSIONAL PROGRAMMERS (language-implementation experts).

**Steps:**
1. Compiler design is specialized systems work.
2. Users write applications; analysts design business systems.
3. Professional programmers → option 2.

**Trap:** Computer manufacturers (option 1) supply OSs — compilers as products come from language/tool experts.

</details>

### 154. A programmer, by mistake, writes an instruction to divide instead of multiply. Such an error can be detected by a/an:

1. Compiler
2. Compiler or interpreter both
3. Interpreter
4. Neither compiler nor interpreter

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Neither compiler nor interpreter

**What this question is asking:** Who detects a divide-instead-of-multiply mistake.

**The one fact/formula you need:** WRONG OPERATOR = LOGICAL error — no compiler or interpreter can catch it.

**Steps:**
1. The instruction is syntactically valid; both divide and multiply compile fine.
2. Only comparing expected vs actual RESULTS reveals the mistake.
3. Neither compiler nor interpreter → option 4.

**Trap:** Option 2 suggests either catches it — neither does; logic errors are found by testing, not translation.

</details>

### 155. Which is not true about ‘syntax’ and ‘semantics’ parts of a computer language?

1. Syntax is generally checked by the programmer
2. Semantics is the responsibility of the programmer
3. Semantics is checked mechanically by a computer
4. Both (B) and (C)

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Both (B) and (C)

**What this question is asking:** Which statements about syntax and semantics are NOT true.

**The one fact/formula you need:** Syntax is checked by the COMPILER; semantics (meaning) is the PROGRAMMER's responsibility.

**Steps:**
1. "Semantics is checked mechanically by a computer" (option 3) is false — machines check syntax only.
2. Meaning correctness is a human job (option 2 as stated is the programmer's responsibility — TRUE per the hint's framing).
3. The keyed pair is (B) and (C) → option 4.

**Trap:** Option 1 ("syntax checked by the programmer") is also shaky in real life — but the question's keyed answer treats the mechanical-check claim as the false one.

</details>

### 156. A series of statements explaining how the data is to be processed is called:

1. Instruction
2. Program
3. Compiler
4. Interpreter

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Program

**What this question is asking:** A series of statements explaining how data is processed.

**The one fact/formula you need:** That series IS a PROGRAM.

**Steps:**
1. A single statement is an instruction; a compiler/interpreter translates programs.
2. Statements arranged to process data = program.
3. Program → option 2.

**Trap:** Instruction (option 1) is the ATOMIC unit — the question describes a SERIES, i.e., a program.

</details>

### 157. The computer language generally translated to pseudo code is:

1. Assembly
2. Pascal
3. Machine
4. PL/I

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Assembly

**What this question is asking:** Which language is generally translated to pseudo code.

**The one fact/formula you need:** Assembly language is commonly rendered as pseudo code to make its logic readable.

**Steps:**
1. Pseudo code = informal high-level description of program logic.
2. Assembly's cryptic mnemonics are the usual source being abstracted.
3. Assembly → option 1.

**Trap:** Pascal/PL-I are already high-level — no need for pseudo-code abstraction of THEM; the garbled stem points to assembly.

</details>

### 158. Application programs used with microcomputers are generally written by:

1. The users themselves
2. Hardware suppliers
3. A team of experts known as ‘third parties’
4. IBM

<details>

<summary>Show me the answer</summary>

**Answer:** 3. A team of experts known as ‘third parties’

**What this question is asking:** Who generally writes microcomputer application programs.

**The one fact/formula you need:** THIRD-PARTY software vendors — independent expert teams.

**Steps:**
1. Users rarely build full applications; hardware suppliers build hardware.
2. Vendors like Microsoft/Borland (third parties) produce application software.
3. A team of experts known as 'third parties' → option 3.

**Trap:** "The users themselves" (option 1) happens for spreadsheets/macros — but commercial apps come from third parties.

</details>

### 159. What is true about machine language?

1. It is understood by the computer
2. It varies from one model of computer to another
3. It may always be represented by binary numbers
4. All of the above are true

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above are true

**What this question is asking:** True statements about machine language.

**The one fact/formula you need:** Machine language is directly understood by computers, varies by model, and is binary.

**Steps:**
1. CPUs execute machine code natively — no translation needed.
2. Different architectures have different instruction sets.
3. It is represented in binary → all of the above → option 4.

**Trap:** Option 1 alone is true but incomplete — all three claims are correct, so choose "all".

</details>

### 160. Object program is:

1. A program written in machine language
2. A program to be translated into machine language
3. The translation of a high-level language into machine language
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. The translation of a high-level language into machine language

**What this question is asking:** What an object program is.

**The one fact/formula you need:** Object program = the MACHINE-CODE translation of a high-level program.

**Steps:**
1. The compiler's output is the object program.
2. It is not yet "written in machine language" for execution until linked (the keyed emphasis is the translation itself).
3. The translation of a high-level language into machine language → option 3.

**Trap:** Option 2 ("to be translated") describes the SOURCE — the object program is AFTER translation.

</details>

### 161. What is true about assembly language?

1. It uses symbolic codes
2. It does not vary from one type of computer to another
3. It uses binary numbers
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. It uses symbolic codes

**What this question is asking:** A true statement about assembly language.

**The one fact/formula you need:** Assembly uses SYMBOLIC codes (mnemonics) for instructions.

**Steps:**
1. Mnemonics like MOV, ADD replace raw opcodes.
2. It DOES vary between computer types (option 2 false) and is not binary text (option 3 false).
3. Uses symbolic codes → option 1.

**Trap:** Option 3 confuses assembly with machine language — assembly is text; machine language is binary.

</details>

### 162. The process of transferring data intended for a peripheral device into a disk (or intermediate store) so that it can be transferred to the peripheral at a more convenient time or in bulk is known as:

1. Multiprogramming
2. Caching
3. Spooling
4. Virtual programming

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Spooling

**What this question is asking:** Buffering data for a peripheral until a convenient bulk transfer.

**The one fact/formula you need:** SPOOLING = Simultaneous Peripheral Operations On-Line — queue data on disk for later transfer.

**Steps:**
1. Slow peripherals (printers) shouldn't hold the CPU waiting.
2. Data goes to an intermediate disk area, then transfers in bulk.
3. Spooling → option 3.

**Trap:** Caching (option 2) speeds READS of data — spooling is about buffering OUTPUT/INPUT streams for peripherals.

</details>

### 163. A form of code that uses more than one process and processor, possibly of different types, and that may on occasion have more than one process or processor active at the same time is known as:

1. Multiprogramming
2. Broadcasting
3. Multithreading
4. Time sharing

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Multithreading

**What this question is asking:** Code using more than one process/processor, possibly active simultaneously.

**The one fact/formula you need:** MULTITHREADING — multiple threads within a program run concurrently across processors.

**Steps:**
1. "More than one process or processor active at the same time" = concurrency within one code base.
2. Broadcasting is networking; time-sharing alternates whole programs.
3. Multithreading → option 3.

**Trap:** Multiprogramming (option 1) keeps many PROGRAMS resident — the question stresses threads/processors working simultaneously.

</details>

### 164. Situations where two or more processes are reading or writing some shared data and the final result depends on who runs precisely when are called:

1. Race conditions
2. Mutual exclusion
3. Critical sections
4. Message passing

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Race conditions

**What this question is asking:** The situation where the result depends on WHO runs when, over shared data.

**The one fact/formula you need:** RACE CONDITION — outcome depends on interleaving timing of concurrent accesses.

**Steps:**
1. Two processes read/write shared data with no coordination.
2. Whichever wins the race changes the final result.
3. Race conditions → option 1.

**Trap:** Critical section (option 3) is the CODE REGION involved — the PROBLEM that arises is the race condition.

</details>

### 165. Part of a program where the shared memory is accessed and which should be executed indivisibly is called:

1. Semaphores
2. Critical section
3. Directory
4. Mutual exclusion

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Critical section

**What this question is asking:** The program part accessing shared memory that must execute indivisibly.

**The one fact/formula you need:** CRITICAL SECTION — the code region touching shared resources; only one process may be inside at a time.

**Steps:**
1. Shared data accessed here must not be corrupted by interleaving.
2. Indivisible (atomic) execution of this region is the synchronization requirement.
3. Critical section → option 2.

**Trap:** Mutual exclusion (option 4) is the RULE enforcing this — the PART OF THE PROGRAM itself is the critical section.

</details>

### 166. A relationship between processes such that each has some part (critical section) which must not be executed while the critical section of another is being executed is known as:

1. Semaphore
2. Multiprogramming
3. Mutual exclusion
4. Multitasking

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Mutual exclusion

**What this question is asking:** The relationship where no process may be in its critical section while another is.

**The one fact/formula you need:** MUTUAL EXCLUSION = only one process executes its critical section at a time.

**Steps:**
1. The description is the standard definition of mutual exclusion.
2. A semaphore is the TOOL used to enforce it; multiprogramming/multitasking are unrelated concurrency styles.
3. Mutual exclusion → option 3.

**Trap:** Option 1 (semaphore) — that is a synchronization PRIMITIVE, not the relationship described.

</details>

### 167. Which of the following operating systems use write-through caches?

1. UNIX
2. ULTRIX
3. DOS
4. XENIX

<details>

<summary>Show me the answer</summary>

**Answer:** 3. DOS

**What this question is asking:** Which OS uses a write-through cache.

**The one fact/formula you need:** Write-through cache = every write goes to BOTH cache and main memory; among the choices, DOS is the one keyed as using it.

**Steps:**
1. Write-through keeps memory always consistent — simple, no write-back needed.
2. The keyed answer for this exam bank is DOS.
3. → option 3.

**Trap:** UNIX/ULTRIX/XENIX use write-back (deferred) caching in this question's framing — the DOS answer is the bank's fixed fact.

</details>

### 168. A disk scheduling algorithm in an operating system causes the disk arm to move back and forth across the disk surface in order to service all requests in its path. This is a:

1. First come first served
2. SCAN
3. Shortest Seek Time First (SSTF)
4. Eschenbach scheme

<details>

<summary>Show me the answer</summary>

**Answer:** 2. SCAN

**What this question is asking:** Disk arm sweeps back and forth servicing requests along the way.

**The one fact/formula you need:** SCAN (elevator) moves the arm in one direction, servicing requests, reverses at the disk edge.

**Steps:**
1. FCFS serves in arrival order with zig-zag jumps; SSTF picks the nearest request.
2. The described back-and-forth sweep IS the SCAN/elevator algorithm.
3. SCAN → option 2.

**Trap:** SSTF (option 3) minimizes each seek individually but never sweeps systematically.

</details>

### 169. A system program that sets up an executable program in main memory ready for execution is:

1. Assembler
2. Loader
3. Linker
4. Text editor

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Loader

**What this question is asking:** Program that sets up an executable program in main memory ready to run.

**The one fact/formula you need:** LOADER: takes the object program and prepares it in memory for execution.

**Steps:**
1. The assembler produced object code earlier; this step is placement, not translation.
2. The linker joins modules; the loader does the final memory setup.
3. Loader → option 2.

**Trap:** Linker (option 3) combines separately compiled modules — the question asks who puts the finished program INTO memory.

</details>

### 170. A compiler for a high-level language that runs on one machine and produces code for a different machine is called:

1. Optimizing compiler
2. Cross compiler
3. One-pass compiler
4. Multi-pass compiler

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Cross compiler

**What this question is asking:** A compiler that runs on one machine but generates code for a different machine.

**The one fact/formula you need:** CROSS COMPILER: host machine ≠ target machine.

**Steps:**
1. Development happens on the host; the produced code runs elsewhere (embedded targets, etc.).
2. Optimizing/one-pass/multi-pass describe how code is produced, not where it runs.
3. Cross compiler → option 2.

**Trap:** The name traps: it is not about speed or passes — it is about host vs target being DIFFERENT machines.

</details>

### 171. An instruction in a programming language that is replaced by a sequence of instructions prior to assembly or compiling is known as:

1. Procedure name
2. Label
3. Macro
4. Literal

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Macro

**What this question is asking:** A language instruction replaced by a sequence of instructions before assembly/compiling.

**The one fact/formula you need:** MACRO = a shorthand instruction expanded into full code by the macro processor.

**Steps:**
1. One written line stands for many machine instructions.
2. Expansion happens in preprocessing, before the real translation.
3. Macro → option 3.

**Trap:** Label (option 2) only marks an address; it is never replaced by instructions.

</details>

### 172. Which of the following translator programs converts assembly language program to object program?

1. Assembler
2. Macro processor
3. Compiler
4. Linker

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Assembler

**What this question is asking:** Translator that converts assembly language to object code.

**The one fact/formula you need:** ASSEMBLER: assembly language in, object (machine) code out.

**Steps:**
1. High-level input would mean a compiler; the stem says assembly language.
2. The macro processor expands macros; the linker joins objects.
3. Assembler → option 1.

**Trap:** Compiler (option 3) takes HIGH-LEVEL language — the input here is assembly.

</details>

### 173. Which of the following system programs forgoes the production of object code to generate absolute machine code and load it into the physical main storage location from which it will be executed immediately upon completion of the assembly?

1. Two-pass assembler
2. Microprocessor
3. Load-and-go assembler
4. Compiler

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Load-and-go assembler

**What this question is asking:** Assembler that skips object code and loads absolute machine code for immediate execution.

**The one fact/formula you need:** LOAD-AND-GO ASSEMBLER: assemble and run in one step, no saved object file.

**Steps:**
1. Normal flow: assemble → object module → load → run.
2. This assembler collapses the pipeline: direct absolute code, executed right away.
3. Load-and-go assembler → option 3.

**Trap:** Two-pass assembler (option 1) still writes object code — the giveaway is "immediately upon completion".

</details>

### 174. System programs such as compilers are designed so that they are:

1. Reentrant
2. Serially usable
3. Non-reusable
4. Recursive

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Reentrant

**What this question is asking:** How compilers (system programs) are designed for safe repeated use.

**The one fact/formula you need:** System programs like compilers are designed to be REENTRANT (shareable, cannot be corrupted by concurrent use).

**Steps:**
1. Many users may invoke one copy of the compiler concurrently.
2. Reentrant code is read-only during execution, so re-entry is safe.
3. Reentrant → option 1.

**Trap:** "Recursive" (option 4) is a program property (calling itself) — not about safe sharing.

</details>

### 175. Memory:

1. Is a device that performs a sequence of operations specified by instructions in memory
2. Is the device where information is stored
3. Is a sequence of instructions
4. Is typically characterized by interactive processing and time-slicing of the CPU’s time to allow quick response to each user

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Is the device where information is stored

**What this question is asking:** What memory is.

**The one fact/formula you need:** MEMORY = the device where information (data and instructions) is STORED.

**Steps:**
1. Storing is memory's one job; executing is the processor's job.
2. "A sequence of instructions" describes a program, not the hardware.
3. The device where information is stored → option 2.

**Trap:** Option 1 describes the PROCESSOR — same option set is reused for Q176 (program) and Q177 (processor).

</details>

### 176. A program:

1. Is a device that performs a sequence of operations specified by instructions in memory
2. Is the device where information is stored
3. Is a sequence of instructions
4. Is typically characterized by interactive processing and time-slicing of the CPU’s time to allow quick response to each user

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Is a sequence of instructions

**What this question is asking:** What a program is.

**The one fact/formula you need:** PROGRAM = a sequence of instructions.

**Steps:**
1. The stem asks about instructions-as-text, not hardware.
2. Memory stores; the processor executes; a program IS the ordered instruction list.
3. A sequence of instructions → option 3.

**Trap:** Don't jump to the "device" options — a program is not hardware, it is a list of steps.

</details>

### 177. A processor:

1. Is a device that performs a sequence of operations specified by instructions in memory
2. Is the device where information is stored
3. Is a sequence of instructions
4. Is typically characterized by interactive processing and time-slicing of the CPU’s time to allow quick response to each user

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Is a device that performs a sequence of operations specified by instructions in memory

**What this question is asking:** What a processor is.

**The one fact/formula you need:** PROCESSOR = hardware that PERFORMS the operations specified by instructions in memory.

**Steps:**
1. The CPU fetches and executes instructions stored in memory.
2. It is not storage (that's memory) and not the instructions themselves.
3. Performs operations specified by instructions → option 1.

**Trap:** The "interactive processing / time-slicing" option describes time-SHARING, an OS feature — not the processor definition.

</details>

### 178. An assembler is:

1. A program that places programs into memory and prepares them for execution
2. A program that automates the translation of assembly language into machine language
3. A program that accepts a program written in a high-level language and produces an object program
4. A program that appears to execute a source program as if it were machine language

<details>

<summary>Show me the answer</summary>

**Answer:** 2. A program that automates the translation of assembly language into machine language

**What this question is asking:** What an assembler is.

**The one fact/formula you need:** Assembler automates translating ASSEMBLY language into machine language.

**Steps:**
1. Assembly in, machine code out — one-to-one translation.
2. High-level input = compiler; loading programs = loader.
3. Automates translation of assembly language → option 2.

**Trap:** Option 4 describes an INTERPRETER (executes as if machine language) — the assembler produces code instead.

</details>

### 179. An interpreter is:

1. A program that places programs into memory and prepares them for execution
2. A program that automates the translation of assembly language into machine language
3. A program that accepts a program written in a high-level language and produces an object program
4. A program that appears to execute a source program as if it were machine language

<details>

<summary>Show me the answer</summary>

**Answer:** 4. A program that appears to execute a source program as if it were machine language

**What this question is asking:** What an interpreter is.

**The one fact/formula you need:** Interpreter executes a source program statement-by-statement AS IF it were machine language — no object program saved.

**Steps:**
1. It reads, translates, and runs each statement on the spot.
2. It does not produce an object program (that's a compiler).
3. Appears to execute the source as machine language → option 4.

**Trap:** Option 3 is the COMPILER definition — the interpreter's signature is NO persistent object code.

</details>

### 180. A compiler is:

1. A program that places programs into memory and prepares them for execution
2. A program that automates the translation of assembly language into machine language
3. A program that accepts a program written in a high-level language and produces an object program
4. A program that appears to execute a source program as if it were machine language

<details>

<summary>Show me the answer</summary>

**Answer:** 3. A program that accepts a program written in a high-level language and produces an object program

**What this question is asking:** What a compiler is.

**The one fact/formula you need:** Compiler: HIGH-LEVEL program in, OBJECT program out.

**Steps:**
1. Translation is whole-program and one-to-many, producing an object module.
2. Assembly translation would be an assembler; execution-as-is would be an interpreter.
3. Accepts high-level program, produces object program → option 3.

**Trap:** Option 2 is the assembler — check the INPUT language before choosing.

</details>

### 181. A loader is:

1. A program that places programs into memory and prepares them for execution
2. A program that automates the translation of assembly language into machine language
3. A program that accepts a program written in a high-level language and produces an object program
4. A program that appears to execute a source program as if it were machine language

<details>

<summary>Show me the answer</summary>

**Answer:** 1. A program that places programs into memory and prepares them for execution

**What this question is asking:** What a loader is.

**The one fact/formula you need:** Loader places programs into memory and prepares them for execution.

**Steps:**
1. Translation happened earlier (compiler/assembler); loading is the final placement step.
2. It resolves addresses and moves code/data into main memory.
3. Places programs into memory, prepares for execution → option 1.

**Trap:** Option 3 (high-level → object) is the compiler — the loader works AFTER translation.

</details>

### 182. Virtual Memory

1. Is a method of memory allocation by which the program is subdivided into equal portions, or pages, and core is subdivided into equal portions or blocks
2. Consists of those addresses that may be generated by a processor during execution of a computation
3. Is a method of allocating processor time
4. Allows multiple programs to reside in separate areas of core at the time

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Consists of those addresses that may be generated by a processor during execution of a computation

**What this question is asking:** What virtual memory consists of.

**The one fact/formula you need:** Virtual memory = the SET OF ADDRESSES a processor can generate during execution (the logical address space).

**Steps:**
1. Programs are written against virtual addresses, not physical ones.
2. The full collection of those generated addresses IS virtual memory.
3. Addresses that may be generated by the processor → option 2.

**Trap:** Paging (option 1) is the MECHANISM that maps those addresses to frames — the question defines the space itself.

</details>

### 183. Paging

1. Is a method of memory allocation by which the program is subdivided into equal portions or pages and core is subdivided into equal portions or blocks
2. Consists of those addresses that may be generated by a processor during execution of a computation
3. Is a method of allocating processor time
4. Allows multiple programs to reside in separate areas of core at the time

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Is a method of memory allocation by which the program is subdivided into equal portions or pages and core is subdivided into equal portions or blocks

**What this question is asking:** What paging is.

**The one fact/formula you need:** PAGING: program split into fixed-size PAGES, memory split into equal BLOCKS (frames) of the same size.

**Steps:**
1. Equal subdivision removes the need for contiguous allocation.
2. The definition matches the pages/blocks wording exactly.
3. Program subdivided into pages, core into blocks → option 1.

**Trap:** Option 4 (multiple programs resident) is MULTIPROGRAMMING — paging is an allocation method.

</details>

### 184. Multiprogramming

1. Is a method of memory allocation by which the program is subdivided into equal portions or pages and core is subdivided into equal portions or blocks
2. Consists of those addresses that may be generated by a processor during execution of a computation
3. Is a method of allocating processor time
4. Allows multiple programs to reside in separate areas of core at the time

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Allows multiple programs to reside in separate areas of core at the time

**What this question is asking:** What multiprogramming is.

**The one fact/formula you need:** MULTIPROGRAMMING: several programs reside in separate areas of core at the same time.

**Steps:**
1. Residents take turns on the CPU, so memory stays busy.
2. No subdivision scheme is described here — just coexistence.
3. Multiple programs reside in separate areas of core → option 4.

**Trap:** Option 1 is paging and option 3 is scheduling — multiprogramming is about residency.

</details>

### 185. The Memory Buffer Register (MBR)

1. Is a hardware memory device which denotes the location of the current instruction being executed
2. Is a group of electrical circuits (hardware) that performs the intent of instructions fetched from memory
3. Contains the address of the memory location that is to be read from or stored into
4. Contains a copy of the designated memory location specified by the MAR after a “read” or the new contents of the memory prior to a “write”

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Contains a copy of the designated memory location specified by the MAR after a “read” or the new contents of the memory prior to a “write”

**What this question is asking:** What the Memory Buffer Register (MBR) holds.

**The one fact/formula you need:** MBR holds the DATA being transferred: after a read, the fetched copy; before a write, the new contents.

**Steps:**
1. MAR picks the address; MBR carries the data itself.
2. After "read" it holds the copy from that location; before "write" the new value.
3. Copy of the location specified by MAR → option 4.

**Trap:** Option 3 is the MAR — "address" vs "data" is the whole distinction.

</details>

### 186. The Memory Address Register (MAR)

1. Is a hardware memory device which denotes the location of the current instruction being executed
2. Is a group of electrical circuits (hardware) that performs the intent of instructions fetched from memory
3. Contains the address of the memory location that is to be read from or stored into
4. Contains a copy of the designated memory location specified by the MAR after a “read” or the new contents of the memory prior to a “write”

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Contains the address of the memory location that is to be read from or stored into

**What this question is asking:** What the Memory Address Register (MAR) holds.

**The one fact/formula you need:** MAR holds the ADDRESS of the memory location to be read from or written.

**Steps:**
1. The CPU names a location before any data moves.
2. That address sits in the MAR; the data rides in the MBR.
3. Address of the location to read/store → option 3.

**Trap:** Option 4 is the MBR (data copy) — A stands for ADDRESS, not data.

</details>

### 187. The Instruction Register (IR)

1. Is a hardware memory device which denotes the location of the current instruction being executed
2. Is a group of electrical circuits (hardware) that performs the intent of instructions fetched from memory
3. Contains the address of the memory location that is to be read from or stored into
4. Contains a copy of the designated memory location specified by the MAR after a “read” or the new contents of the memory prior to a “write”

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Is a group of electrical circuits (hardware) that performs the intent of instructions fetched from memory

**What this question is asking:** What the Instruction Register (IR) is.

**The one fact/formula you need:** IR holds the CURRENT instruction and the hardware circuits that carry out its intent.

**Steps:**
1. The instruction being executed must sit somewhere in the CPU — the IR.
2. It is decoded and performed by the control circuitry.
3. Circuitry performing the fetched instruction → option 2.

**Trap:** Options 1/3/4 describe PC/MAR/MBR roles — IR is about the instruction IN HAND.

</details>

### 188. Advantage(s) of using assembly language rather than machine language is (are):

1. It is mnemonic and easy to read
2. Addresses are symbolic, not absolute
3. Introduction of data to the program is easier
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Advantages of assembly language over machine language.

**The one fact/formula you need:** Assembly gives mnemonics, symbolic addresses, and easier data handling.

**Steps:**
1. Mnemonics (MOV, ADD) replace raw opcodes — readable.
2. Labels replace absolute addresses; directives ease data introduction.
3. All advantages hold → option 4.

**Trap:** Any single advantage (options 1-3) is true but incomplete — "all of the above".

</details>

### 189. Pass 1 of an assembler:

1. Assigns addresses to all statements in the program
2. Saves the values assigned to all labels for use in Pass 2
3. Performs some processing of assembler directives
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** What Pass 1 of an assembler does.

**The one fact/formula you need:** Pass 1 assigns addresses, saves label values, and processes directives — for Pass 2's benefit.

**Steps:**
1. Before generating code the assembler must know where everything lives.
2. It records label locations for later resolution.
3. All three listed tasks → option 4.

**Trap:** Don't pick only address assignment — label saving and directive processing also happen in Pass 1.

</details>

### 190. Pass 2 of an assembler:

1. Assembles instructions and generates data
2. Performs processing of assembler directives not done during Pass 1
3. Writes the object program and the assembly listing
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** What Pass 2 of an assembler does.

**The one fact/formula you need:** Pass 2 generates the object code, finishes remaining directives, and writes the object program + listing.

**Steps:**
1. With addresses known from Pass 1, real translation happens now.
2. Output files are produced at the end.
3. All three tasks → option 4.

**Trap:** Pass 2 does NOT assign addresses — that was Pass 1's job.

</details>

### 191. The System/370 assembler language:

1. Allows the programmer to write base registers and displacements explicitly in the source program
2. Is used to remember which of the general-purpose registers are currently available as base registers, and what base addresses they contain
3. Allows multiple programs to reside in separate areas of core at the same time
4. Is a term that refers to the control programs of an operating system

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Allows the programmer to write base registers and displacements explicitly in the source program

**What this question is asking:** What the System/370 assembler language allows the programmer to do.

**The one fact/formula you need:** System/370 assembly lets programmers write base registers and displacements EXPLICITLY.

**Steps:**
1. Base+displacement addressing is written directly in the source.
2. The other options describe the assembler's internal tables or unrelated concepts.
3. Explicit base registers and displacements → option 1.

**Trap:** Option 2 describes the base register TABLE (an internal tracker), not what the language lets you write.

</details>

### 192. A base register table:

1. Allows the programmer to write base registers and displacements explicitly in the source program
2. Is used to remember which of the general-purpose registers are currently available as base registers, and what base addresses they contain
3. Allows multiple programs to reside in separate areas of core at the same time
4. Is a term that refers to the control programs of an operating system

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Is used to remember which of the general-purpose registers are currently available as base registers, and what base addresses they contain

**What this question is asking:** What a base register table tracks.

**The one fact/formula you need:** It remembers which general-purpose registers serve as base registers and their base addresses.

**Steps:**
1. The assembler manages a pool of registers dynamically.
2. The table records who is holding what, so addresses resolve correctly.
3. Tracks available base registers and their contents → option 2.

**Trap:** Option 1 is about the PROGRAMMER's source writing — the table is the ASSEMBLER's bookkeeping.

</details>

### 193. Addressing structure:

1. Defines the fundamental method of determining effective operand addresses
2. Are variations in the use of fundamental addressing structures, or some associated actions which are related to addressing
3. Performs indicated operations on two fast registers of the machine and leaves the result in one of the registers
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Defines the fundamental method of determining effective operand addresses

**What this question is asking:** What "addressing structure" defines.

**The one fact/formula you need:** Addressing STRUCTURE = the fundamental method of determining effective operand addresses.

**Steps:**
1. The base framework for how addresses are computed.
2. "Modes" are variations on this structure (that's Q194).
3. Fundamental method of effective addresses → option 1.

**Trap:** Option 2 is the ADDRESSING MODE definition — structure is the base, modes are variants.

</details>

### 194. Addressing modes:

1. Defines the fundamental method of determining effective operand addresses
2. Are variations in the use of fundamental addressing structures, or some associated actions which are related to addressing
3. Performs indicated operations on two fast registers of the machine and leaves the result in one of the registers
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Are variations in the use of fundamental addressing structures, or some associated actions which are related to addressing

**What this question is asking:** What "addressing modes" are.

**The one fact/formula you need:** Addressing modes are VARIATIONS in using the fundamental addressing structure (immediate, direct, indirect, indexed...).

**Steps:**
1. One base structure, many flavors of operand specification.
2. The wording "variations in the use of fundamental addressing structures" is the definition.
3. → option 2.

**Trap:** Option 1 is the STRUCTURE itself — modes modify it.

</details>

### 195. The Register-to-Register (RR) instructions:

1. Have both their operands in the main store
2. Perform an operation on a register operand and an operand located in the main store, generally leaving the result in the register
3. Perform indicated operations on two fast registers of the machine and leave the result in one of the registers
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Perform indicated operations on two fast registers of the machine and leave the result in one of the registers

**What this question is asking:** What Register-to-Register (RR) instructions do.

**The one fact/formula you need:** RR: both operands and the result live in fast REGISTERS.

**Steps:**
1. No memory access needed — pure register work.
2. Operation on two registers, result kept in one.
3. Operations on two fast registers → option 3.

**Trap:** RS (option 2) involves one register + one storage operand — "to register" vs "to storage" is the tell.

</details>

### 196. The Register-to-Storage (RS) instructions:

1. Have both their operands in the main store
2. Perform an operation on a register operand and an operand located in the main store, generally leaving the result in the register
3. Perform indicated operations on two fast registers of the machine and leave the result in one of the registers
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Perform an operation on a register operand and an operand located in the main store, generally leaving the result in the register

**What this question is asking:** What Register-to-Storage (RS) instructions do.

**The one fact/formula you need:** RS: one operand in a register, the other in main storage, result generally in the register.

**Steps:**
1. Mixed operand locations: register + memory.
2. The register operand is usually the result holder.
3. Register operand and storage operand → option 2.

**Trap:** SS (option 1) has BOTH operands in storage — no register involved.

</details>

### 197. The Storage-to-Storage (SS) instructions:

1. Have both their operands in the main store
2. Perform an operation on a register operand and an operand located in the main store, generally leaving the result in the register
3. Perform indicated operations on two fast registers of the machine and leave the result in one of the registers
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Have both their operands in the main store

**What this question is asking:** What Storage-to-Storage (SS) instructions do.

**The one fact/formula you need:** SS: BOTH operands are in main storage.

**Steps:**
1. Memory-to-memory operation; no register operand named.
2. "Storage-to-storage" literally says both sides are storage.
3. Both operands in main store → option 1.

**Trap:** Option 2 (RS) names a register operand — SS has none.

</details>

### 198. Which of the following are Language Processors?

1. Assemblers
2. Interpreters
3. Compilers
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Which programs count as language processors.

**The one fact/formula you need:** Language processors = assemblers, interpreters, AND compilers (anything translating source code).

**Steps:**
1. Each one converts programs toward machine-executable form.
2. All three belong to the category.
3. All of the above → option 4.

**Trap:** Choosing just "compiler" (missed) — the category covers all translators.

</details>

### 199. The specific tasks Storage Manager performs are:

1. Allocation/deallocation of storage to programs
2. Protection of the storage area allocated to a program from illegal access by other programs in the system
3. The status of each program
4. Both (A) and (B)

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Both (A) and (B)

**What this question is asking:** The specific tasks of the storage manager.

**The one fact/formula you need:** Storage manager = ALLOCATE/DEALLOCATE memory + PROTECT allocated areas.

**Steps:**
1. It hands out memory to programs and takes it back.
2. It also fences off each program's region from others.
3. Tracking program status is the PROCESS manager's job (Q200).
4. Both (A) and (B) → option 4.

**Trap:** "Status of each program" (option 3) belongs to process management — don't mix the two managers.

</details>

### 200. The process manager (or processor manager) has to keep track of:

1. The status of each program
2. The priority of each program
3. The information management support to a programmer using the system
4. Both (A) and (B)

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Both (A) and (B)

**What this question is asking:** What the process manager must track.

**The one fact/formula you need:** The process manager tracks each program's STATUS and PRIORITY for scheduling.

**Steps:**
1. It knows which processes are ready/running/blocked.
2. Priorities decide who gets the CPU next.
3. Both status and priority → option 4.

**Trap:** File/information support (option 3) is the file manager's domain — process manager tracks state and priority.

</details>

### 201. The advantage(s) of incorporating the macro processor into Pass 1 is (are):

1. Many functions do not have to be implemented twice
2. Functions are combined and it is not necessary to create intermediate files as output from the macro processor and input to the assembler
3. More flexibility is available to the programmer in that he may use all the features of the assembler in conjunction with macros
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Advantages of building the macro processor into Pass 1.

**The one fact/formula you need:** Integration avoids double implementation, kills intermediate files, and gives the programmer full assembler+macro flexibility.

**Steps:**
1. One pass does macros and address assignment together — no duplicated work.
2. No separate macro output file is needed as assembler input.
3. Programmers can combine all assembler features with macros.
4. All of the above → option 4.

**Trap:** Each individual benefit is listed; the exam answer is the combination.

</details>

### 202. The macro processor must perform:

1. Recognize macro definitions and macro calls
2. Save the macro definitions
3. Expand macro calls and substitute arguments
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** What the macro processor must do.

**The one fact/formula you need:** It recognizes definitions/calls, saves definitions, and expands calls with arguments substituted.

**Steps:**
1. Without recognition it cannot find macros; without saving, later calls fail.
2. Expansion with argument substitution is the core action.
3. All of the above → option 4.

**Trap:** Expansion alone (option 3) misses the bookkeeping — all three steps are mandatory.

</details>

### 203. In which way(s) a macro processor for assembly language can be implemented:

1. Independent two-pass processor
2. Independent one-pass processor
3. Processor incorporated into Pass 1 of a standard two-pass assembler
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Possible implementations of an assembly-language macro processor.

**The one fact/formula you need:** It can be an independent one-pass or two-pass processor, OR built into Pass 1 of a two-pass assembler.

**Steps:**
1. Standalone designs process macros before/alongside assembly.
2. Integrated designs piggyback on the assembler's Pass 1 (see Q201).
3. All implementations valid → option 4.

**Trap:** Assuming it must be standalone — integration into Pass 1 is a standard design.

</details>

### 204. Which of the following functions is(are) performed by the loader?

1. Allocate space in memory for the programs and resolve symbolic references between object decks
2. Adjust all address-dependent locations, such as address constants, to correspond to the allocated space
3. Physically place the machine instructions and data into memory
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** What functions the loader performs.

**The one fact/formula you need:** Loader: allocate memory, resolve references, adjust addresses to allocated space, physically place instructions/data.

**Steps:**
1. Allocation comes first, then reference resolution between object decks.
2. Address constants are adjusted to final locations.
3. Machine code and data are physically placed in memory.
4. All of the above → option 4.

**Trap:** Resolution (option 1) and placement (option 3) are BOTH loader jobs — never just one.

</details>

### 205. When a computer is first turned on or restarted, a special type of absolute loader is executed, called a:

1. “Compile and Go” loader
2. Bootstrap loader
3. Boot loader
4. Relating loader

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Bootstrap loader

**What this question is asking:** The absolute loader run when a computer is switched on or restarted.

**The one fact/formula you need:** BOOTSTRAP LOADER: tiny resident program that loads the OS at startup.

**Steps:**
1. At power-on, nothing is in memory except the bootstrap.
2. Its whole job: fetch and start the operating system.
3. Bootstrap loader → option 2.

**Trap:** "Boot loader" (option 3) is a distractor twin — the classic term in this bank is BOOTSTRAP loader.

</details>

### 206. In MS-DOS 5.0, which is the number that acts as a code to uniquely identify the software?

1. MS
2. DOS
3. MS DOS
4. 5.0

<details>

<summary>Show me the answer</summary>

**Answer:** 4. 5.0

**What this question is asking:** Which part of "MS-DOS 5.0" uniquely identifies the software release.

**The one fact/formula you need:** The VERSION NUMBER (5.0) identifies the specific release.

**Steps:**
1. MS and DOS name the product family.
2. The number distinguishes versions of it.
3. 5.0 → option 4.

**Trap:** None needed — just don't overthink; version number is the identifier.

</details>

### 207. The higher versions of the operating systems are so written that programs designed for earlier versions can still be run. What is it called?

1. Upgradability
2. Universality
3. Upward mobility
4. Upward compatibility

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Upward compatibility

**What this question is asking:** Running older-version programs on newer OS versions.

**The one fact/formula you need:** UPWARD COMPATIBILITY = new systems run software written for old versions.

**Steps:**
1. Software must not break when the OS is upgraded.
2. That property is called upward compatibility.
3. Upward compatibility → option 4.

**Trap:** Upgradability (option 1) means the OS itself can be upgraded — different direction; compatibility is about OLD programs surviving.

</details>

### 208. What is the name of the process of initializing a microcomputer with its operating system?

1. Cold booting
2. Warm booting
3. Booting
4. Root recording

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Booting

**What this question is asking:** The name for initializing a microcomputer with its OS.

**The one fact/formula you need:** BOOTING = loading the operating system into memory at startup.

**Steps:**
1. Cold/warm booting specify POWER-OFF vs restart — special cases.
2. The general term for OS initialization is booting.
3. Booting → option 3.

**Trap:** Cold booting (option 1) is only the from-power-off case — the question asks the general process.

</details>

### 209. A hardware device that is capable of executing a sequence of instructions is known as:

1. CPU
2. ALU
3. CU
4. Processor

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Processor

**What this question is asking:** Hardware device capable of executing a sequence of instructions.

**The one fact/formula you need:** PROCESSOR: the general name for instruction-executing hardware.

**Steps:**
1. CPU/ALU/CU are specific components; the general term covers any executing device.
2. "Capable of executing a sequence of instructions" is the processor definition.
3. Processor → option 4.

**Trap:** CPU (option 1) is narrower than intended here — the bank keys the GENERAL term, processor.

</details>

### 210. The function(s) performed by the paging software is(are):

1. Implementation of the access environment for all programs in the system
2. Management of the physical address space
3. Sharing and protection
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** What the paging software does.

**The one fact/formula you need:** Paging software implements the access environment, manages physical address space, and handles sharing/protection.

**Steps:**
1. It sets up how every program sees memory.
2. It maps and manages physical frames.
3. It enforces sharing and protection between programs.
4. All of the above → option 4.

**Trap:** Protection (option 3) alone is incomplete — the full role includes environment and address management.

</details>

### 211. The file level is a descriptor containing all the information which would be required:

1. To connect the file to a program
2. To guard against the destruction of the file inadvertently or deliberately by another program
3. To facilitate easy creation, storage, and access of files
4. Both (A) and (B)

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Both (A) and (B)

**What this question is asking:** What the file-level descriptor contains information for.

**The one fact/formula you need:** It holds info needed to CONNECT a file to a program and to GUARD it from destruction.

**Steps:**
1. Connection: binding the file to the program that uses it.
2. Protection: preventing accidental or deliberate damage by other programs.
3. Both purposes → option 4.

**Trap:** Easy creation/storage (option 3) describes the file SYSTEM's convenience — the descriptor's job is connection + protection.

</details>

### 212. The task(s) of the lexical analysis phase is(are):

1. To parse the source program into the language
2. To build a literal table and an identifier table
3. To build a uniform symbol table
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Tasks of the lexical analysis phase.

**The one fact/formula you need:** Lexical analysis parses the source into language elements and builds the literal, identifier, and uniform symbol tables.

**Steps:**
1. Characters become tokens — the parsing here is into language elements.
2. Tables for literals and identifiers are constructed.
3. The uniform symbol table ties them together.
4. All of the above → option 4.

**Trap:** Table-building (options 2-3) happens HERE, not in the syntax phase (cf. Q231).

</details>

### 213. Which is a permanent database in the general model of a compiler?

1. Literal Table
2. Terminal Table
3. Identifier Table
4. Source code

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Terminal Table

**What this question is asking:** Which is a permanent database in the general compiler model.

**The one fact/formula you need:** The TERMINAL TABLE is permanent — it describes the LANGUAGE's symbols, not any one program.

**Steps:**
1. Literal and identifier tables change per program run.
2. The terminal table (keywords/operators) is fixed by the language.
3. Terminal table → option 2.

**Trap:** Source code (option 4) is input, not a compiler database; permanence is the clue.

</details>

### 214. Which table is a permanent database that has an entry for each terminal symbol?

1. Terminal Table
2. Identifier Table
3. Literal Table
4. Reductions

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Terminal Table

**What this question is asking:** The permanent database with an entry for each terminal symbol.

**The one fact/formula you need:** Same fact as Q213: the TERMINAL TABLE holds one entry per terminal symbol of the language.

**Steps:**
1. Terminals = keywords and special symbols defined by the language.
2. One permanent entry each.
3. Terminal table → option 1.

**Trap:** Identifier/literal tables (options 2-3) are program-specific and NOT permanent.

</details>

### 215. While running DOS on a PC, which command would be used to duplicate the entire diskette?

1. COPY
2. CHKDSK
3. DISKCOPY
4. TYPE

<details>

<summary>Show me the answer</summary>

**Answer:** 3. DISKCOPY

**What this question is asking:** DOS command that duplicates an entire diskette.

**The one fact/formula you need:** DISKCOPY duplicates a whole disk, track by track.

**Steps:**
1. COPY transfers individual files — not whole-disk imaging.
2. CHKDSK checks integrity; TYPE displays file contents.
3. DISKCOPY → option 3.

**Trap:** COPY (option 1) is file-level — the question says ENTIRE diskette.

</details>

### 216. Which of the following filename extensions suggests that the file is a backup copy of another file?

1. TXT
2. COM
3. BAS
4. BAK

<details>

<summary>Show me the answer</summary>

**Answer:** 4. BAK

**What this question is asking:** File extension that marks a backup copy.

**The one fact/formula you need:** .BAK = backup.

**Steps:**
1. .TXT is text, .COM is executable, .BAS is BASIC source.
2. Editors automatically save old versions with .BAK.
3. BAK → option 4.

**Trap:** None — standard convention question.

</details>

### 217. While working with MS-DOS, which command will you use to transfer a specific file from one disk to another?

1. DISKCOPY
2. RENAME
3. COPY
4. FORMAT

<details>

<summary>Show me the answer</summary>

**Answer:** 3. COPY

**What this question is asking:** MS-DOS command to transfer a SPECIFIC FILE between disks.

**The one fact/formula you need:** COPY moves/duplicates individual files; DISKCOPY does whole disks.

**Steps:**
1. The stem says "a specific file" — file-level operation.
2. RENAME only renames; FORMAT erases.
3. COPY → option 3.

**Trap:** DISKCOPY (option 1) is the whole-disk twin — the word FILE rules it out.

</details>

### 218. With MS-DOS, which command will divide the surface of the blank floppy disk into sectors and assign a unique address to each one?

1. FORMAT command
2. VER command
3. FAT command
4. CHKDSK command

<details>

<summary>Show me the answer</summary>

**Answer:** 1. FORMAT command

**What this question is asking:** Command that divides a blank floppy into sectors with unique addresses.

**The one fact/formula you need:** FORMAT prepares a disk: sectors, tracks, and address structure.

**Steps:**
1. A blank disk has no file system until formatted.
2. VER shows version; CHKDSK inspects existing disks; "FAT" is not a command.
3. FORMAT → option 1.

**Trap:** Don't confuse with CHKDSK (option 4) — that checks, it doesn't prepare.

</details>

### 219. The functions of the Storage Assignment is(are):

1. To assign storage to all variables referenced in the source program
2. To assign storage to all temporary locations that are necessary for intermediate results
3. To assign storage to literals, and to ensure that the storage is allocated and appropriate locations are initialized
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Functions of storage assignment (compiler phase).

**The one fact/formula you need:** It assigns storage to variables, temporaries for intermediate results, and literals (with initialization).

**Steps:**
1. Every named variable needs space.
2. Compiler-created temporaries need space too.
3. Literals are allocated and initialized.
4. All of the above → option 4.

**Trap:** Temporaries (option 2) are easy to forget — storage assignment covers ALL generated data, not just declared ones.

</details>

### 220. A non-relocatable program is one which:

1. Cannot be made to execute in any area of storage other than the one designated for it at the time of its coding or translation
2. Consists of a program and relevant information for its relocation
3. Can itself perform the relocation of its address-sensitive portions
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Cannot be made to execute in any area of storage other than the one designated for it at the time of its coding or translation

**What this question is asking:** What a non-relocatable program is.

**The one fact/formula you need:** NON-RELOCATABLE: cannot execute anywhere except its designated memory area.

**Steps:**
1. Its addresses are fixed at coding/translation time.
2. Moving it would break every absolute reference.
3. "Cannot be made to execute in any area other than designated" → option 1.

**Trap:** Options 2-3 describe RELOCATABLE/SELF-RELOCATING programs (see Q221/Q222) — this is their negative.

</details>

### 221. A relocatable program form is one which:

1. Cannot be made to execute in any area of storage other than the one designated for it at the time of its coding or translation
2. Consists of a program and relevant information for its relocation
3. Can itself perform the relocation of its address-sensitive portions
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Consists of a program and relevant information for its relocation

**What this question is asking:** What a relocatable program is.

**The one fact/formula you need:** RELOCATABLE: the program plus the information needed to relocate it — loadable at different memory locations.

**Steps:**
1. Absolute code is pinned to one location; this program is not.
2. It carries relocation info (see self-relocating programs in Q222 for the "does it itself" variant).
3. Program + relevant relocation information → option 2.

**Trap:** Option 3 describes SELF-RELOCATING programs — relocatable ones carry the info but don't necessarily do the relocating.

</details>

### 222. A self-relocating program is one which:

1. Cannot be made to execute in any area of storage other than the one designated for it at the time of its coding or translation
2. Consists of a program and relevant information for its relocation
3. Can itself perform the relocation of its address-sensitive portions
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Can itself perform the relocation of its address-sensitive portions

**What this question is asking:** What a self-relocating program is.

**The one fact/formula you need:** SELF-RELOCATING: the program itself performs relocation of its address-sensitive portions.

**Steps:**
1. Unlike a merely relocatable program, this one adjusts its own addresses at load time.
2. The code contains the relocation logic.
3. Can itself perform relocation → option 3.

**Trap:** Option 2 is the plain RELOCATABLE definition (Q221) — the "itself" is the difference.

</details>

### 223. The term "operating system" means:

1. A set of programs which controls computer working
2. The way a computer operator works
3. Conversion of high-level language into machine code
4. The way a floppy disk drive operates

<details>

<summary>Show me the answer</summary>

**Answer:** 1. A set of programs which controls computer working

**What this question is asking:** The meaning of "operating system".

**The one fact/formula you need:** The OS is the set of programs that CONTROLS how the computer works.

**Steps:**
1. It manages hardware/software resources and mediates between user and machine.
2. It is software, not a working style or a conversion process.
3. A set of programs which controls computer working → option 1.

**Trap:** Option 3 (high-to-machine code conversion) describes COMPILATION — a different concept the OS merely hosts.

</details>

### 224. Which of the following software types is used to simplify using system software?

1. Spreadsheet
2. Timesharing
3. Operating environment
4. Multitasking

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Operating environment

**What this question is asking:** What makes systems software easier to use.

**The one fact/formula you need:** An operating ENVIRONMENT (GUI shell, desktop) wraps the OS in user-friendly tools.

**Steps:**
1. Raw system software is command-line and unfriendly.
2. An operating environment adds interfaces and utilities that simplify it.
3. Operating environment → option 3.

**Trap:** Multitasking (option 4) is an OS capability, not a simplifying layer for humans.

</details>

### 225. Which of the following is not applications software?

1. Word processing
2. UNIX
3. Spreadsheet
4. Desktop publishing

<details>

<summary>Show me the answer</summary>

**Answer:** 2. UNIX

**What this question is asking:** Which item is NOT applications software.

**The one fact/formula you need:** UNIX is an OPERATING SYSTEM — system software, not an application.

**Steps:**
1. Word processing, spreadsheets, and desktop publishing all serve user tasks — applications.
2. UNIX manages hardware and runs other programs — the OS layer.
3. UNIX → option 2.

**Trap:** UNIX is sometimes used "to run apps," tempting option 1-style answers — but its role is system software.

</details>

### 226. Which of the following types of software should you use if you often need to create, edit, and print documents?

1. Word processing
2. UNIX
3. Spreadsheet
4. Desktop publishing

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Word processing

**What this question is asking:** Which software creates, edits, and prints documents.

**The one fact/formula you need:** That is exactly the job of WORD PROCESSING software.

**Steps:**
1. Document creation/editing/printing is the textbook word-processor task.
2. Spreadsheets handle numeric tables; desktop publishing handles layout-heavy graphics.
3. Word processing → option 1.

**Trap:** Desktop publishing (option 4) is for polished layout (brochures), not everyday document editing.

</details>

### 227. Which of the following will determine your choice of systems software for your computer?

1. Is the applications software you want to use compatible with it?
2. Is it expensive?
3. Is it compatible with your hardware?
4. Both (A) and (C)

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Both (A) and (C)

**What this question is asking:** What determines your choice of systems software for a computer.

**The one fact/formula you need:** Choose by COMPATIBILITY: with your hardware AND with the applications you want to run.

**Steps:**
1. Price (option 2) matters commercially but is not the technical criterion asked.
2. Applications must run on the OS; the OS must run on the hardware.
3. Both (A) and (C) → option 4.

**Trap:** Both compatibility checks are needed — picking only one misses the full requirement.

</details>

### 228. Terminal Table:

1. Contains all constants in the program
2. A permanent table of decision rules in the form of patterns for matching with the uniform symbol table to discover syntactic structure
3. Consists of a full or partial list of the token’s as they appear in the program. Created by lexical analysis and used for syntax analysis and interpretation
4. A permanent table which lists all key words and special symbols of the language in symbolic form

<details>

<summary>Show me the answer</summary>

**Answer:** 4. A permanent table which lists all key words and special symbols of the language in symbolic form

**What this question is asking:** What the terminal table is in a compiler.

**The one fact/formula you need:** Terminal table = a PERMANENT table listing all keywords and special symbols of the language in symbolic form.

**Steps:**
1. Terminals are the language's fixed vocabulary — keywords, operators, punctuation.
2. The table is permanent because it describes the LANGUAGE, not one program.
3. Lists all keywords and special symbols → option 4.

**Trap:** Identifier/literal tables (options 2-3) are program-specific; only the terminal table is permanent (cf. Q213/Q214).

</details>

### 229. Assembly code database is associated with:

1. Assembly language version of the program which is created by the code generation phase and is input to the assembly phase
2. A permanent table of decision rules in the form of patterns for matching with the uniform symbol table to discover syntactic structure
3. Consists of a full or partial list of the token’s as they appear in the program. Created by lexical analysis and used for syntax analysis and interpretation
4. A permanent table which lists all key words and special symbols of the language in symbolic form

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Assembly language version of the program which is created by the code generation phase and is input to the assembly phase

**What this question is asking:** What the assembly code database holds in a compiler.

**The one fact/formula you need:** It holds the ASSEMBLY-LANGUAGE version of the program — output of code generation, input to assembly.

**Steps:**
1. Code generation emits assembly-level code into this database.
2. The assembler phase then consumes it.
3. Assembly version created by code generation → option 1.

**Trap:** The other options describe the terminal/symbol tables — this is the program's OWN intermediate code store.

</details>

### 230. The table created by lexical analysis to describe all literals used in the source program is:

1. Terminal Table
2. Identifier Table
3. Literal Table
4. Reductions

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Literal Table

**What this question is asking:** Table describing all literals used in the source program, created by lexical analysis.

**The one fact/formula you need:** LITERAL TABLE: one entry per literal (constant) in the source.

**Steps:**
1. Literals are the constant values written in the code.
2. Lexical analysis catalogues them here.
3. Literal table → option 3.

**Trap:** Identifier table (option 2) is for variable NAMES — literals are VALUES.

</details>

### 231. The functions of the syntax phase are:

1. To recognize the major constructs of the language and to call the appropriate action routines that will generate the intermediate form or matrix for these constructs
2. To build a literal table and an identifier table
3. To build a uniform symbol table
4. To parse the source program into the basic elements or tokens of the language

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To recognize the major constructs of the language and to call the appropriate action routines that will generate the intermediate form or matrix for these constructs

**What this question is asking:** The functions of the syntax (parsing) phase.

**The one fact/formula you need:** Syntax analysis recognizes major language CONSTRUCTS and calls action routines to generate intermediate forms.

**Steps:**
1. Token-to-structure recognition is parsing's job.
2. Action routines build the intermediate representation per construct.
3. Table building belongs to lexical analysis (Q212); tokenizing is also lexical.
4. Recognize constructs, call action routines → option 1.

**Trap:** Options 2-4 describe LEXICAL analysis work — the syntax phase works on CONSTRUCTS, not raw tokens.

</details>

### 232. In an absolute loading scheme, which loader function is accomplished by the assembler?

1. Reallocation
2. Linking
3. Allocation
4. Loading

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Reallocation

**What this question is asking:** In absolute loading, which loader function the ASSEMBLER performs.

**The one fact/formula you need:** In absolute loading, the assembler does the REALLOCATION (address adjustment); the loader only loads.

**Steps:**
1. Absolute code needs its addresses fixed before memory placement.
2. The assembler bakes in the final addresses — that is reallocation.
3. The loader's job is reduced to loading (see Q233).
4. Reallocation → option 1.

**Trap:** Loader functions split differently across questions — assembler = reallocation, loader = loading.

</details>

### 233. In an absolute loading scheme, which loader function is accomplished by the loader?

1. Reallocation
2. Linking
3. Allocation
4. Loading

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Loading

**What this question is asking:** In absolute loading, which loader function the LOADER performs.

**The one fact/formula you need:** With absolute loading, the assembler already fixed addresses — so the loader's remaining job is just LOADING.

**Steps:**
1. No reallocation or linking work is left (see Q232).
2. The loader places the absolute program into memory.
3. Loading → option 4.

**Trap:** Mirror of Q232 — remember the split: assembler reallocates, loader loads.

</details>

### 234. The advantages inherent to using high-level language are:

1. Fewer people, less management, and shorter transition in learning time
2. Improved debugging capability, and superior documentation
3. A greater degree of machine independence
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Advantages of high-level languages.

**The one fact/formula you need:** High-level languages bring easier learning, better debugging/documentation, and machine independence.

**Steps:**
1. Fewer people and shorter learning curves come from readability.
2. Debugging and documentation improve with abstraction.
3. Machine independence is the classic HLL selling point.
4. All of the above → option 4.

**Trap:** Each option states a real advantage — "all" is the complete answer.

</details>

### 235. The action of parsing the source program into the proper syntactic classes is known as:

1. Syntax analysis
2. Interpretation
3. Lexical analysis
4. General syntax analysis

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Syntax analysis

**What this question is asking:** Parsing the source into proper syntactic classes is called what.

**The one fact/formula you need:** SYNTAX ANALYSIS = parsing into syntactic constructs.

**Steps:**
1. Lexical analysis produces tokens; syntax analysis groups them into structures.
2. The stem describes the parsing step itself.
3. Syntax analysis → option 1.

**Trap:** Lexical analysis (option 3) is the PREVIOUS phase — classes/structures come at the syntax level.

</details>

### 236. In analyzing the compilation of a PL/I program, the term “Lexical analysis” is associated with:

1. Recognition of basic syntactic constructs through reductions
2. Recognition of basic elements and creation of uniform symbols
3. Creation of more optional matrix
4. Use of macro processor to produce more optimal assembly code

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Recognition of basic elements and creation of uniform symbols

**What this question is asking:** In PL/I compilation, what "lexical analysis" corresponds to.

**The one fact/formula you need:** Lexical analysis = recognition of basic elements (tokens) and creation of uniform symbols.

**Steps:**
1. Basic elements are the tokens of the source.
2. They are normalized into uniform symbols for later phases.
3. Recognition of basic elements + uniform symbols → option 2.

**Trap:** Reductions (option 1) belong to syntax analysis — lexical stays at the element level.

</details>

### 237. In analyzing the compilation of a PL/I program, the term “Machine independent optimization” is associated with:

1. Recognition of basic syntactic constructs through reductions
2. Recognition of basic elements and creation of uniform symbols
3. Creation of more optional matrix
4. Use of macro processor to produce more optimal assembly code

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Creation of more optional matrix

**What this question is asking:** In PL/I compilation, what "machine independent optimization" corresponds to.

**The one fact/formula you need:** Machine-independent optimization = improving the intermediate form ("more optimal matrix") before targeting any machine.

**Steps:**
1. Optimization here works on the intermediate representation.
2. It is independent of the final hardware.
3. Creation of the more optimal matrix → option 3.

**Trap:** Optimal ASSEMBLY code (option 4) is machine-DEPENDENT work — this phase stops at the matrix.

</details>

### 238. In analyzing the compilation of a PL/I program, the description “resolving symbolic address (labels) and generating machine language” is associated with:

1. Assembly and output
2. Storage assignment
3. Code generation
4. Syntax analysis

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Assembly and output

**What this question is asking:** Which phase resolves symbolic addresses (labels) and generates machine language.

**The one fact/formula you need:** ASSEMBLY AND OUTPUT: label resolution plus machine-code emission.

**Steps:**
1. Labels from the source must become real addresses.
2. The generated machine language is output from this phase.
3. Assembly and output → option 1.

**Trap:** Code generation (option 3) produces the intermediate instructions — label fixing is the assembly/output step.

</details>

### 239. In analyzing the compilation of a PL/I program, the description “creation of more optimal matrix” is associated with:

1. Assembly and output
2. Syntax analysis
3. Code generation
4. Machine independent optimization

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Machine independent optimization

**What this question is asking:** "Creation of more optimal matrix" corresponds to which phase.

**The one fact/formula you need:** The optimized intermediate matrix is created by MACHINE-INDEPENDENT OPTIMIZATION (same fact as Q237).

**Steps:**
1. "Matrix" = the intermediate code structure.
2. Making it more optimal is the optimization phase's job.
3. Machine independent optimization → option 4.

**Trap:** Code generation (option 3) builds the FIRST matrix — this phase improves it.

</details>

### 240. Which of the following is not a part of the operating system?

1. Supervisor
2. Job-control program
3. Performance monitor
4. Input/output control program

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Performance monitor

**What this question is asking:** Which item is NOT part of the operating system.

**The one fact/formula you need:** A performance monitor is a UTILITY — supervisor, JCP, and I/O control are core OS components.

**Steps:**
1. The supervisor and job-control program are OS internals.
2. The I/O control program mediates devices — also OS.
3. Performance monitoring is an add-on utility tool.
4. Performance monitor → option 3.

**Trap:** Performance monitors SOUND core but are utilities installed alongside the OS.

</details>

### 241. Which of the following is not an advantage of multiprogramming?

1. Increased throughput
2. Shorter response time
3. Decreased operating system overhead
4. Ability to assign priorities to jobs

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Decreased operating system overhead

**What this question is asking:** Which is NOT an advantage of multiprogramming.

**The one fact/formula you need:** Multiprogramming INCREASES operating-system overhead (more context switching, more management).

**Steps:**
1. Throughput rises and response improves — real advantages.
2. Priority assignment is supported — also real.
3. Overhead goes UP, not down — the claimed "decrease" is false.
4. Decreased OS overhead → option 3.

**Trap:** The false statement is about overhead DIRECTION — multiprogramming costs more management work.

</details>

### 242. In which addressing mode the contents of a register specified in the instruction are first decremented, and then these contents are used as the effective address of the operands?

1. Index addressing
2. Auto increment
3. Indirect addressing
4. Auto decrement

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Auto decrement

**What this question is asking:** Addressing mode that decrements the register FIRST, then uses it as the effective address.

**The one fact/formula you need:** AUTO-DECREMENT: decrement, then use.

**Steps:**
1. Update-before-use is the signature of auto-decrement.
2. Auto-increment (option 2) increments; index (option 1) adds an offset without updating.
3. Auto decrement → option 4.

**Trap:** "First decremented, then used" — order of update vs use distinguishes auto-decrement from the others.

</details>

### 243. In which addressing mode, the effective address of the operand is generated by adding a constant value to the contents of a register?

1. Absolute mode
2. Immediate mode
3. Indirect mode
4. Index mode

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Index mode

**What this question is asking:** Addressing mode where a constant is added to a register's contents to form the effective address.

**The one fact/formula you need:** INDEX addressing: effective address = register content + constant (displacement).

**Steps:**
1. The register holds a base/index; the constant offsets it.
2. Immediate mode puts the operand itself in the instruction; absolute gives the address directly.
3. Index mode → option 4.

**Trap:** "Adding a constant" describes indexing — not to be confused with immediate data.

</details>

### 244. In what modules, multiple instances of execution will yield the same result even if one instance has not terminated before the next one has begun?

1. Non-reusable module
2. Reentrant module
3. Serially reusable module
4. Recursive module

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Reentrant module

**What this question is asking:** Modules whose multiple concurrent executions all yield the same result even when overlapping.

**The one fact/formula you need:** REENTRANT module: code that cannot be corrupted by re-entry — it never modifies itself.

**Steps:**
1. Overlapping executions share one copy of the code.
2. Reentrant code is read-only during execution, so instances never interfere.
3. Reentrant module → option 2.

**Trap:** "Recursive" (option 4) means calling itself — recursion is safe ONLY if the module is also reentrant.

</details>

### 245. What is the name given to all the programs inside the computer which makes it usable?

1. Application software
2. Firmware
3. System software
4. Shareware

<details>

<summary>Show me the answer</summary>

**Answer:** 3. System software

**What this question is asking:** The name for all programs that make the computer usable.

**The one fact/formula you need:** System software = OS + utilities + translators — everything that makes the machine usable.

**Steps:**
1. Application software serves users' tasks; it does not make the computer usable.
2. Firmware is narrow (chip-level code); shareware is a licensing model.
3. System software → option 3.

**Trap:** Firmware (option 2) is embedded in hardware — too narrow to cover "all the programs inside the computer".

</details>

### 246. A translator which reads an entire program written in a high-level language and converts it into machine language code is:

1. Assembler
2. Compiler
3. Translator
4. System software

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Compiler

**What this question is asking:** The translator that converts an ENTIRE high-level program to machine code at once.

**The one fact/formula you need:** COMPILER: whole-program translation; assembler: one-to-one for assembly; interpreter: line-by-line execution.

**Steps:**
1. "Reads an entire program and converts it" = batch translation of the whole source.
2. That is the compiler's definition.
3. Compiler → option 2.

**Trap:** Assembler (option 1) translates assembly language, not high-level language — wrong input language.

</details>

### 247. Which of the following is helpful in evaluating applications software that will best suit your needs?

1. Recommendations by other users
2. Objective software reviews
3. Computer magazines
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Reliable sources for evaluating applications software.

**The one fact/formula you need:** Good evaluation combines user recommendations, objective reviews, and magazine comparisons.

**Steps:**
1. User recommendations give real-world experience.
2. Objective reviews and computer magazines give expert, comparative analysis.
3. All are helpful → option 4.

**Trap:** Any single source can bias you — the exam point is that MULTIPLE sources should be consulted.

</details>

### 248. If you want to execute more than one program at a time, the system software you are using must be capable of:

1. Word processing
2. Compiling
3. Virtual memory
4. Multitasking

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Multitasking

**What this question is asking:** What system capability runs several programs at once.

**The one fact/formula you need:** Multitasking = the OS shares the CPU among multiple programs concurrently.

**Steps:**
1. "More than one program at a time" is the definition of multitasking.
2. Compiling and virtual memory serve other purposes entirely.
3. Multitasking → option 4.

**Trap:** Virtual memory (option 3) lets programs EXIST beyond RAM limits — it does not run them concurrently.

</details>

### 249. Which of the following types of software must you have in main memory in order to use your keyboard?

1. Word processing
2. Spreadsheet
3. System
4. Applications

<details>

<summary>Show me the answer</summary>

**Answer:** 3. System

**What this question is asking:** Which software must be in memory to use the keyboard.

**The one fact/formula you need:** Keyboard handling is done by SYSTEM software (the OS's device drivers/I/O manager).

**Steps:**
1. Applications request input; they do not talk to the keyboard directly.
2. The OS (system software) contains the driver that scans and buffers keystrokes.
3. Systems software → option 3.

**Trap:** Word processing (option 1) USES keyboard input but is not what makes the keyboard work.

</details>

### 250. Which of the following might be used to convert high-level language instructions into machine language?

1. System software
2. An operating environment
3. Application software
4. An interpreter

<details>

<summary>Show me the answer</summary>

**Answer:** 4. An interpreter

**What this question is asking:** What converts high-level instructions into machine language on the fly.

**The one fact/formula you need:** INTERPRETER: translates and executes one statement at a time, no saved object code.

**Steps:**
1. System software is the broad category; the specific translator asked for is the interpreter.
2. It converts instructions to machine language as it runs them.
3. An interpreter → option 4.

**Trap:** Option 1 (system software) is true but generic — the exam wants the specific tool: interpreter.

</details>

### 251. Multiprogramming was made possible by:

1. Input/output units that operate independently of the CPU
2. Operating systems
3. Both (A) and (B)
4. Neither (A) nor (B)

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Both (A) and (B)

**What this question is asking:** What made multiprogramming possible.

**The one fact/formula you need:** Multiprogramming needs BOTH independent I/O units (so CPU can work while I/O proceeds) AND the OS (to schedule residents).

**Steps:**
1. Without I/O independent of the CPU, the CPU idles during every I/O — overlap impossible.
2. Without an OS, nothing decides which resident program gets the CPU.
3. Both (A) and (B) → option 3.

**Trap:** Choosing only the OS (option 2) misses the hardware half — both ingredients are required.

</details>

### 252. What is the name of the system which deals with the running of the actual computer and not with the programming problems?

1. Operating system
2. Objective program
3. System program
4. Source program

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Operating system

**What this question is asking:** Which system runs the computer itself rather than programming problems.

**The one fact/formula you need:** The OPERATING SYSTEM manages and runs the machine; source/object programs are programming artifacts.

**Steps:**
1. "Running the actual computer" = controlling hardware and execution — the OS's role.
2. Object/source programs are outputs/inputs of programming, not runners.
3. Operating system → option 1.

**Trap:** "System program" (option 3) sounds right but is vague — the OS is THE system that runs the computer.

</details>

### 253. Which of the following scheduling objectives should be applied to the following: the system should admit jobs to create a mix that will keep most devices busy?

1. To be fair
2. To obey priorities
3. To balance resource utilization
4. To be predictable

<details>

<summary>Show me the answer</summary>

**Answer:** 3. To balance resource utilization

**What this question is asking:** Scheduling objective: admit jobs so most devices stay busy.

**The one fact/formula you need:** Keeping devices busy = balancing RESOURCE UTILIZATION.

**Steps:**
1. The goal stated is device busyness, not fairness or deadlines.
2. That is the utilization objective of scheduling.
3. Balance resource utilization → option 3.

**Trap:** Fairness (option 1) and predictability (option 4) answer different scheduling goals — read the stated objective.

</details>

### 254. Which policy replaces a page if it is not in the favored subset of a process’s pages?

1. FIFO
2. LFU
3. LRU
4. Working set

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Working set

**What this question is asking:** Which policy replaces pages outside a process's favored subset.

**The one fact/formula you need:** WORKING SET model: keep the process's current working set resident; replace pages outside it.

**Steps:**
1. The "favored subset" of pages is the working set.
2. FIFO/LRU/LFU use different criteria (age, recency, frequency) — none mention subsets.
3. Working set → option 4.

**Trap:** The subset wording is the giveaway — LRU is about recency, not set membership.

</details>

### 255. In which of the storage placement strategies a program is placed in the smallest available hole in the main memory?

1. Best fit
2. Worst fit
3. First fit
4. Buddy

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Best fit

**What this question is asking:** Placement strategy using the SMALLEST available hole.

**The one fact/formula you need:** BEST FIT picks the smallest hole that fits the program.

**Steps:**
1. First fit takes the first hole big enough; worst fit takes the largest.
2. The stem explicitly says "smallest available hole".
3. Best fit → option 1.

**Trap:** Best-fit's "best" = least leftover, NOT the fastest search (that's first fit).

</details>

### 256. Which of the following statements is false?

1. Protection in segmentation systems is more natural than in paging systems
2. Sharing is more natural in segmentation systems than in paging systems
3. Associative memory speeds up the dynamic address translation
4. Every cell of the associative memory is searched sequentially

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Every cell of the associative memory is searched sequentially

**What this question is asking:** Which statement about associative memory and protection/sharing is FALSE.

**The one fact/formula you need:** Associative (content-addressable) memory searches ALL cells IN PARALLEL at once — not sequentially.

**Steps:**
1. Sequential search (option 4) is exactly what associative memory avoids — that's the false claim.
2. Options 1-2 (segmentation makes protection/sharing natural) are standard true statements.
3. Option 3 is true — the TLB speeds translation via parallel lookup.
4. The false one → option 4.

**Trap:** "Associative" literally means lookup by CONTENT in parallel — sequential scanning defeats the purpose.

</details>

### 257. Can you name the major operating system used in computers?

1. MS DOS
2. UNIX
3. OS/2
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Which are major operating systems.

**The one fact/formula you need:** MS-DOS, UNIX, and OS/2 are all major OSs.

**Steps:**
1. MS-DOS dominated PCs; UNIX dominated workstations/servers; OS/2 was IBM/Microsoft's.
2. Each is a genuine, widely used operating system.
3. All of the above → option 4.

**Trap:** Naming only UNIX (option 2) is too narrow — the question asks for majors plural.

</details>

### 258. What is the name of the operating system which was originally designed by scientists and engineers for use by scientists and engineers?

1. XENIX
2. OS/2
3. UNIX
4. MS DOS

<details>

<summary>Show me the answer</summary>

**Answer:** 3. UNIX

**What this question is asking:** The OS originally designed by scientists/engineers for scientists/engineers.

**The one fact/formula you need:** UNIX — created at Bell Laboratories by Ken Thompson and Dennis Ritchie for technical users.

**Steps:**
1. UNIX grew out of research computing, prized for flexibility and power.
2. MS-DOS/PC-DOS targeted ordinary PC users; XENIX/OS/2 came later.
3. UNIX → option 3.

**Trap:** XENIX (option 1) is a UNIX DERIVATIVE — the original designed for engineers is UNIX itself.

</details>

### 259. Which are the most important features of Microsoft Windows program?

1. Windows
2. Icons
3. Pull-down menus
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Microsoft Windows' defining features.

**The one fact/formula you need:** Windows = GUI built on windows, icons, and pull-down menus.

**Steps:**
1. The graphical interface shows overlapping windows for tasks.
2. Icons represent files/programs; pull-down menus offer choices.
3. All are Windows features → option 4.

**Trap:** Any single feature (options 1-3) is incomplete — Windows is defined by the WHOLE GUI toolkit.

</details>

### 260. What is the name given to the organized collection of software that controls the overall operation of a computer?

1. Working system
2. Operating system
3. Peripheral system
4. Controlling system

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Operating system

**What this question is asking:** The name for the software collection controlling overall computer operation.

**The one fact/formula you need:** That organized collection IS the operating system.

**Steps:**
1. "Controls the overall operation" is the OS's textbook definition.
2. Peripheral/working/controlling systems are not standard terms.
3. Operating system → option 2.

**Trap:** "Controlling system" (option 4) sounds plausible — invented term; the standard name is operating system.

</details>

### 261. What is the name given to the values that are automatically provided by software to reduce keystrokes and improve a computer user’s productivity?

1. Defined values
2. Default values
3. Fixed values
4. Special values

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Default values

**What this question is asking:** Software-provided values that reduce typing.

**The one fact/formula you need:** DEFAULT values = preset values applied unless the user overrides them.

**Steps:**
1. Software pre-fills settings so users need fewer keystrokes.
2. Users can change defaults; they are the automatic starting point.
3. Default values → option 2.

**Trap:** "Fixed values" (option 3) implies unchangeable — defaults are changeable; that's what makes them defaults.

</details>

### 262. Producer-consumer problem can be solved using:

1. Semaphores
2. Monitors
3. Event counters
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** What can solve the producer-consumer problem.

**The one fact/formula you need:** Semaphores, monitors, and event counters are ALL classic synchronization tools for producer-consumer.

**Steps:**
1. Semaphores: count empty/full slots with wait/signal.
2. Monitors: packaged mutual exclusion with condition variables.
3. Event counters: counting-based coordination also works.
4. All of the above → option 4.

**Trap:** Choosing only semaphores (option 1) — all three are valid, textbook solutions.

</details>

### 263. Situations where two or more processes are reading or writing some shared data and the final result depends on who runs precisely when, are called:

1. Race conditions
2. Mutual exclusion
3. Critical sections
4. Message passing

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Race conditions

**What this question is asking:** The situation where the result depends on WHO runs when, over shared data.

**The one fact/formula you need:** RACE CONDITION — outcome depends on interleaving timing of concurrent accesses.

**Steps:**
1. Two processes read/write shared data with no coordination.
2. Whichever wins the race changes the final result.
3. Race conditions → option 1.

**Trap:** Critical section (option 3) is the CODE REGION involved — the PROBLEM that arises is the race condition.

</details>

### 264. A process is:

1. Program in high-level language kept on disk
2. Contents of main memory
3. A program in execution
4. A job in secondary memory

<details>

<summary>Show me the answer</summary>

**Answer:** 3. A program in execution

**What this question is asking:** What a process is.

**The one fact/formula you need:** PROCESS = a program IN EXECUTION (with its own state, memory, resources).

**Steps:**
1. A program on disk is passive — not yet a process.
2. Main-memory contents alone don't define a process either.
3. The executing instance is the process.
4. A program in execution → option 3.

**Trap:** The stored program (options 1, 4) is not the process — execution makes it one.

</details>

### 265. In which addressing mode the effective address of the operand is the contents of a register specified in the instruction and after accessing the operand, the contents of this register is incremented to point to the next item in the list?

1. Index addressing
2. Auto increment
3. Indirect addressing
4. Auto decrement

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Auto increment

**What this question is asking:** Addressing mode where the register is used as the address and THEN incremented for the next list item.

**The one fact/formula you need:** AUTO-INCREMENT: use register as effective address, then increment it.

**Steps:**
1. Use-first-then-update matches array/list walking.
2. Auto-decrement (option 4) would decrement before/after in the other direction.
3. Index addressing (option 1) adds an offset without updating the register.
4. Auto increment → option 2.

**Trap:** "After accessing" is the key phrase — increment happens post-use, pointing at the NEXT item.

</details>

### 266. A relationship between processes such that each has some part (critical section) which must not be executed while the critical section of another is being executed, is known as:

1. Semaphore
2. Multiprogramming
3. Mutual exclusion
4. Multitasking

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Mutual exclusion

**What this question is asking:** The relationship where no process may be in its critical section while another is.

**The one fact/formula you need:** MUTUAL EXCLUSION = only one process executes its critical section at a time.

**Steps:**
1. The description is the standard definition of mutual exclusion.
2. A semaphore is the TOOL used to enforce it; multiprogramming/multitasking are unrelated concurrency styles.
3. Mutual exclusion → option 3.

**Trap:** Option 1 (semaphore) — that is a synchronization PRIMITIVE, not the relationship described.

</details>

### 267. The process of transferring data intended for a peripheral device into a disk (or intermediate store) so that it can be transferred to the peripheral at a more convenient time or in bulk, is known as:

1. Multiprogramming
2. Caching
3. Spooling
4. Virtual programming

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Spooling

**What this question is asking:** Buffering data for a peripheral until a convenient bulk transfer.

**The one fact/formula you need:** SPOOLING = Simultaneous Peripheral Operations On-Line — queue data on disk for later transfer.

**Steps:**
1. Slow peripherals (printers) shouldn't hold the CPU waiting.
2. Data goes to an intermediate disk area, then transfers in bulk.
3. Spooling → option 3.

**Trap:** Caching (option 2) speeds READS of data — spooling is about buffering OUTPUT/INPUT streams for peripherals.

</details>

### 268. Which of the following statements is false?

1. A small page size causes large page tables
2. Internal fragmentation is increased with small pages
3. A large size causes instructions and data that will not be referenced to be brought into primary storage
4. I/O transfers are more efficient with large pages

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Internal fragmentation is increased with small pages

**What this question is asking:** Which page-size statement is FALSE.

**The one fact/formula you need:** SMALL pages REDUCE internal fragmentation (less waste in the last partially-used page).

**Steps:**
1. Small pages → many pages → big page tables (option 1 is true).
2. Small pages → LESS internal fragmentation, not more — option 2 claims the opposite.
3. Large pages drag in unreferenced data (option 3 true) and improve I/O efficiency (option 4 true).
4. The false statement → option 2.

**Trap:** Internal fragmentation shrinks with smaller pages — the last page wastes at most one page minus one.

</details>

### 269. The powerful text editor called PC-Write can be used by anybody by paying a small fee. Such programs are called:

1. Software
2. Firmware
3. Shareware
4. Mindware

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Shareware

**What this question is asking:** Software usable after paying a small fee.

**The one fact/formula you need:** SHAREWARE = free trial distribution; pay a fee to continue using it.

**Steps:**
1. The program is distributed freely for evaluation.
2. Continued use requires payment — PC-Writer's model.
3. Shareware → option 3.

**Trap:** Public domain (cf. Q111) is free FOREVER with no fee — the "paying a small fee" detail pins this to shareware.

</details>

### 270. What is the name of the operating system that reads and reacts in terms of actual time?

1. Batch system
2. Real-time system
3. Quick response system
4. Time-sharing system

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Real-time system

**What this question is asking:** The OS that reads and reacts in actual time.

**The one fact/formula you need:** Real-time systems respond to inputs within strict time constraints.

**Steps:**
1. "In terms of actual time" = timing guarantees on responses.
2. Batch and time-sharing systems make no timing promises.
3. Real-time system → option 2.

**Trap:** "Quick response system" (option 3) is a fake term — time-sharing (option 4) aims at fairness, not deadlines.

</details>

### 271. What is the name of the technique in which the operating system of a computer executes several programs concurrently by switching back and forth between them?

1. Partitioning
2. Windowing
3. Multitasking
4. Paging

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Multitasking

**What this question is asking:** The OS technique of running several programs concurrently by switching between them.

**The one fact/formula you need:** MULTITASKING = rapid CPU switching among concurrent programs.

**Steps:**
1. One CPU alternates among programs, giving the illusion of concurrency.
2. Partitioning/paging are memory schemes; windowing is a UI concept.
3. Multitasking → option 3.

**Trap:** Paging (option 4) is MEMORY management — the question is about CPU-level concurrency.

</details>

### 272. What is the name given to the software which can be legally compiled and often used for free?

1. Shareware program
2. Firmware program
3. Public domain program
4. Mindware

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Public domain program

**What this question is asking:** Software that is free to use and legally compilable.

**The one fact/formula you need:** Public domain = NO copyright at all — free to use, modify, and distribute.

**Steps:**
1. Shareware = try free, PAY to continue (Q122's answer) — not free outright.
2. Public domain software has no copyright restrictions whatsoever.
3. Freely usable and modifiable → option 3.

**Trap:** Shareware (option 1) costs money after the trial — "often used for free" legally means no copyright: public domain.

</details>

### 273. All the time a computer is switched on, its operating system software has to stay in:

1. Main storage
2. Floppy disk
3. Primary storage
4. Disk drive

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Primary storage

**What this question is asking:** Where the OS must reside while the computer is on.

**The one fact/formula you need:** A running OS must be in PRIMARY STORAGE (RAM) — code executing from disk is not executed.

**Steps:**
1. The CPU can only execute instructions loaded into main memory.
2. The OS is continuously active, so it stays resident in primary storage the whole time.
3. Primary storage → option 3.

**Trap:** Main storage (option 1) is meant as a distractor twin of primary storage — the standard term for RAM here is primary storage, and the key is 3.

</details>

### 274. A front-end processor is usually used in:

1. Multiprogramming
2. Timesharing
3. Virtual storage
4. Multiprocessing

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Timesharing

**What this question is asking:** What a front-end processor is usually used in.

**The one fact/formula you need:** A front-end processor offloads communication/I/O work — classically used in TIMESharing systems.

**Steps:**
1. Many terminals mean heavy communication load.
2. The front-end processor handles that traffic so the main CPU serves users.
3. Timesharing → option 2.

**Trap:** The front-end serves MANY USERS' lines — a multiprocessing/virtual-memory feature it is not.

</details>

### 275. The problem of thrashing is affected significantly by:

1. Program structure
2. Primary-storage size
3. Program size
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** What significantly affects the problem of thrashing.

**The one fact/formula you need:** Thrashing depends on program structure (locality), primary-storage size, AND program size — all of them.

**Steps:**
1. Locality of reference determines how many frames a process truly needs.
2. Too-small primary storage forces constant swapping.
3. Large programs need more resident pages.
4. All of the above → option 4.

**Trap:** Every factor listed genuinely contributes — thrashing is a system-wide balance problem.

</details>

### 276. Two basic types of operating systems are:

1. Sequential and direct
2. Sequential and real-time
3. Batch and timesharing
4. Batch and interactive

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Batch and interactive

**What this question is asking:** The two basic types of operating systems.

**The one fact/formula you need:** The basic split is BATCH vs INTERACTIVE.

**Steps:**
1. Batch: jobs queue up, no user interaction.
2. Interactive: the user drives the system directly.
3. The bank's keyed basic pair is batch and interactive → option 4.

**Trap:** "Batch and timesharing" (option 3) looks tempting — timesharing IS a form of interaction, but the bank's canonical pair is batch/interactive.

</details>

### 277. Remote computing service involves the use of timesharing and:

1. Multiprocessing
2. Batch processing
3. Interactive processing
4. Real-time processing

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Batch processing

**What this question is asking:** Remote computing service combines timesharing with what.

**The one fact/formula you need:** Remote computing services pair timesharing with BATCH processing.

**Steps:**
1. Users interact through timesharing sessions.
2. Heavy unattended jobs run as batches on the same system.
3. Batch processing → option 2.

**Trap:** Interactive processing (option 3) is redundant — timesharing IS the interactive half.

</details>

### 278. Non-modifiable procedures are called:

1. Serially unusable procedures
2. Reentrant procedures
3. Concurrent procedures
4. Top-down procedures

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Reentrant procedures

**What this question is asking:** The name for non-modifiable procedures.

**The one fact/formula you need:** REENTRANT procedures: code that must not be modified while running, so concurrent re-entry is safe.

**Steps:**
1. Non-modifiable = safe to share between callers.
2. That is the definition of reentrant (same fact as Q244/Q174).
3. Reentrant procedures → option 2.

**Trap:** "Concurrent procedures" (option 3) sounds right but is not the technical term.

</details>

### 279. An instruction in a programming language that is replaced by a sequence of instructions prior to assembly or compiling is known as:

1. Procedure name
2. Label
3. Macro
4. Literal

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Macro

**What this question is asking:** A language instruction replaced by a sequence of instructions before assembly/compiling.

**The one fact/formula you need:** MACRO = a shorthand instruction expanded into full code by the macro processor.

**Steps:**
1. One written line stands for many machine instructions.
2. Expansion happens in preprocessing, before the real translation.
3. Macro → option 3.

**Trap:** Label (option 2) only marks an address; it is never replaced by instructions.

</details>

### 280. The main function of the dispatcher (the portion of the process scheduler) is:

1. Swapping a process to the disk
2. Assigning ready processes to the CPU
3. Suspending some of the processes when the CPU load is high
4. Bringing processes from the disk to the main memory

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Assigning ready processes to the CPU

**What this question is asking:** The dispatcher's main function.

**The one fact/formula you need:** DISPATCHER: gives the CPU to a ready process (with context switch).

**Steps:**
1. The scheduler DECIDES who runs; the dispatcher PERFORMS the handover.
2. It context-switches and starts the chosen process on the CPU.
3. Assigning ready processes to the CPU → option 2.

**Trap:** Swapping to/from disk (options 1, 4) is the medium-term scheduler's work — dispatch is pure CPU assignment.

</details>

### 281. The primary job of the operating system of a computer is to:

1. Command resources
2. Provide utilities
3. Manage resources
4. Be user-friendly

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Manage resources

**What this question is asking:** The operating system's primary job.

**The one fact/formula you need:** The OS's core duty is RESOURCE MANAGEMENT (CPU, memory, I/O, files).

**Steps:**
1. It allocates and arbitrates every hardware/software resource among processes.
2. Utilities and user-friendliness are secondary services built on top.
3. Manage resources → option 3.

**Trap:** "Command resources" (option 1) is close wording but the standard phrase is MANAGE — allocation, arbitration, accounting.

</details>

### 282. The operating system of a computer serves as a software interface between the user and:

1. Hardware
2. Memory
3. Peripheral
4. Screen

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Hardware

**What this question is asking:** What the OS sits between.

**The one fact/formula you need:** The OS is the software interface between the USER and the HARDWARE.

**Steps:**
1. Users cannot drive hardware directly — they issue commands to the OS.
2. The OS translates those into hardware operations.
3. Hardware → option 1.

**Trap:** Memory/peripherals/screen (options 2-4) are individual hardware pieces — the OS abstracts ALL hardware, best summarized by option 1.

</details>

### 283. Which of the following operating systems use write-through caches?

1. UNIX
2. ULTRIX
3. DOS
4. XENIX

<details>

<summary>Show me the answer</summary>

**Answer:** 3. DOS

**What this question is asking:** Which OS uses a write-through cache.

**The one fact/formula you need:** Write-through cache = every write goes to BOTH cache and main memory; among the choices, DOS is the one keyed as using it.

**Steps:**
1. Write-through keeps memory always consistent — simple, no write-back needed.
2. The keyed answer for this exam bank is DOS.
3. → option 3.

**Trap:** UNIX/ULTRIX/XENIX use write-back (deferred) caching in this question's framing — the DOS answer is the bank's fixed fact.

</details>

### 284. A system program that combines the separately compiled modules of a program into a form suitable for execution is:

1. Assembler
2. Cross compiler
3. Linking loader
4. Load and go

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Linking loader

**What this question is asking:** System program that combines separately compiled modules into an executable form.

**The one fact/formula you need:** LINKING LOADER: joins object modules, resolves external references, prepares for execution.

**Steps:**
1. Separate compilations produce separate object modules.
2. The linking loader stitches them and fixes cross-references.
3. Linking loader → option 3.

**Trap:** "Load and go" (option 4) executes without saving; a plain loader doesn't LINK — this one does both.

</details>

### 285. What problem is solved by Dijkstra’s banker’s algorithm?

1. Mutual exclusion
2. Deadlock avoidance
3. Deadlock recovery
4. Cache coherence

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Deadlock avoidance

**What this question is asking:** What Dijkstra's banker's algorithm solves.

**The one fact/formula you need:** Banker's algorithm = DEADLOCK AVOIDANCE (keeps the system in a safe state).

**Steps:**
1. It checks whether a grant leaves a safe sequence for all processes.
2. Avoidance ≠ prevention (ignores history) and ≠ recovery (detects and fixes).
3. Deadlock avoidance → option 2.

**Trap:** Prevention (option 1 in Q287's framing) breaks a necessary condition outright — the banker's algorithm is gentler: AVOIDANCE.

</details>

### 286. A compiler for a high-level language that runs on one machine and produces code for a different machine is called:

1. Optimizing compiler
2. Cross compiler
3. One-pass compiler
4. Multi-pass compiler

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Cross compiler

**What this question is asking:** A compiler that runs on one machine but generates code for a different machine.

**The one fact/formula you need:** CROSS COMPILER: host machine ≠ target machine.

**Steps:**
1. Development happens on the host; the produced code runs elsewhere (embedded targets, etc.).
2. Optimizing/one-pass/multi-pass describe how code is produced, not where it runs.
3. Cross compiler → option 2.

**Trap:** The name traps: it is not about speed or passes — it is about host vs target being DIFFERENT machines.

</details>

### 287. Banker’s algorithm for resource allocation deals with:

1. Deadlock prevention
2. Deadlock recovery
3. Deadlock avoidance
4. Mutual exclusion

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Deadlock avoidance

**What this question is asking:** Banker's algorithm for resource allocation deals with what.

**The one fact/formula you need:** Banker's algorithm = deadlock AVOIDANCE (safe-state checking; same fact as Q285).

**Steps:**
1. Each allocation is tested for leaving a safe state.
2. Prevention would destroy a hold-and-wait-type condition; recovery cleans up after deadlock.
3. Deadlock avoidance → option 3.

**Trap:** Options mix prevention/recovery/mutual exclusion — the algorithm's label is precisely AVOIDANCE.

</details>

### 288. To avoid race conditions, the maximum number of processes that may be simultaneously inside the critical section is:

1. Hundred
2. One
3. Two
4. Three

<details>

<summary>Show me the answer</summary>

**Answer:** 2. One

**What this question is asking:** Maximum processes allowed inside the critical section to avoid race conditions.

**The one fact/formula you need:** Mutual exclusion: at most ONE process in the critical section at a time.

**Steps:**
1. Two or more concurrent actors on shared data cause races.
2. The critical-section problem's rule: exactly one at a time.
3. One → option 2.

**Trap:** None — the number is definitional.

</details>

### 289. Daisy chain is a device for:

1. Connecting a number of controllers to a device
2. Connecting a number of devices to a controller
3. Interconnecting a number of devices to a number of controllers
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Connecting a number of devices to a controller

**What this question is asking:** What a daisy chain connects.

**The one fact/formula you need:** Daisy chain: several DEVICES wired in series to ONE controller.

**Steps:**
1. Each device passes the interrupt/request signal to the next.
2. The controller stays single; the devices chain.
3. Connecting devices to a controller → option 2.

**Trap:** Option 1 reverses it (controllers to a device) — the chain is on the DEVICE side.

</details>

### 290. Scissoring enables:

1. A part of data to be displayed
2. Entire data to be displayed
3. Full data displayed
4. No data to be displayed

<details>

<summary>Show me the answer</summary>

**Answer:** 1. A part of data to be displayed

**What this question is asking:** What scissoring enables.

**The one fact/formula you need:** Scissoring displays only a PART of the data (clipping to a window/region).

**Steps:**
1. Full display would be the opposite.
2. Scissoring cuts the view to the selected portion.
3. A part of data to be displayed → option 1.

**Trap:** Options 2-3 all claim FULL display — scissoring means exactly NOT that.

</details>

### 291. Information in memory that is no longer valid or wanted is known as:

1. Non-volatile
2. Surplus
3. Volatile
4. Garbage

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Garbage

**What this question is asking:** Memory information no longer valid or wanted is called what.

**The one fact/formula you need:** GARBAGE — collected by garbage collection (see Q87).

**Steps:**
1. Unreachable/unused blocks are dead data.
2. The standard term for them is garbage.
3. Garbage → option 4.

**Trap:** Volatile/non-volatile (options 1, 3) describe POWER behavior, not usefulness.

</details>

### 292. Which of the following is a type of systems software used on microcomputers?

1. MS-DOS
2. Unix
3. PC-DOS
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Which are systems-software types used on microcomputers.

**The one fact/formula you need:** MS-DOS, UNIX, and PC-DOS all served microcomputers.

**Steps:**
1. MS-DOS/PC-DOS were THE microcomputer OSs.
2. UNIX ran on workstations and PCs too.
3. All of the above → option 4.

**Trap:** Picking one name only — the question accepts all listed systems software.

</details>

### 293. Which of the following are loaded into main memory when the computer is booted?

1. Internal command instructions
2. External command instructions
3. Utility programs
4. Word processing instructions

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Internal command instructions

**What this question is asking:** What is loaded into main memory during boot.

**The one fact/formula you need:** Boot loads the OS core with its INTERNAL commands; external commands stay on disk until called.

**Steps:**
1. Internal commands are built into the OS shell — always in memory.
2. External commands (separate program files) are loaded only when the user invokes them.
3. Internal command instructions → option 1.

**Trap:** External commands (option 3) are precisely the ones NOT resident at boot — that is the distinction being tested.

</details>

### 294. What is the name of the operating system for the laptop computer called MacLife?

1. Windows
2. MS-DOS
3. DOS
4. OZ

<details>

<summary>Show me the answer</summary>

**Answer:** 4. OZ

**What this question is asking:** The operating system of the laptop called MacLife.

**The one fact/formula you need:** The bank's keyed answer for this (odd) question is OZ.

**Steps:**
1. Windows/MS-DOS/DOS are the familiar choices but are not what this bank keys.
2. The listed answer for the MacLife laptop is OZ.
3. → option 4.

**Trap:** A trivia oddity — memorize the bank's key rather than argue from real-world knowledge.

</details>

### 295. What is the operating system used by Macintosh computers?

1. System 7.0
2. Unix
3. AU/X
4. Either A or B

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Either A or B

**What this question is asking:** The operating system associated with Macintosh computers.

**The one fact/formula you need:** Classic Macintosh ran Apple's own System software — System 7.0 being the famous version.

**Steps:**
1. XENIX/AU/X are UNIX variants for PCs, not native Mac systems.
2. System 7.0 was the Macintosh OS of the early 1990s.
3. The keyed answer allows (A) or (B); the genuinely Mac OS here is System 7.0 → option 4 as printed.

**Trap:** Don't let XENIX (option 2) confuse you — it was never a real Macintosh operating system; System 7.0 is the solid pick.

</details>

### 296. Who developed the operating system/2 (OS/2) for running IBM’s new PS/2 family of microcomputers?

1. IBM
2. Bell Laboratories
3. Microsoft Inc.
4. Digital Research Corporation

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Microsoft Inc.

**What this question is asking:** Who developed OS/2 for IBM's PS/2 microcomputers.

**The one fact/formula you need:** OS/2 was developed by MICROSOFT (in partnership with IBM).

**Steps:**
1. IBM's PS/2 line needed a 16/32-bit OS.
2. Microsoft wrote OS/2; the partnership later fractured.
3. Microsoft Inc. → option 3.

**Trap:** IBM (option 1) is tempting as the machine maker — but the OS author credited here is Microsoft.

</details>

### 297. In which addressing mode the operand is given explicitly in the instruction?

1. Absolute mode
2. Indirect mode
3. Immediate mode
4. Index mode

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Immediate mode

**What this question is asking:** Addressing mode where the operand is given explicitly in the instruction.

**The one fact/formula you need:** IMMEDIATE mode: the operand itself sits in the instruction.

**Steps:**
1. No memory lookup needed — the value is embedded.
2. Indirect mode points to the operand's address; absolute gives a fixed address; index adds a register.
3. Immediate mode → option 3.

**Trap:** "Explicitly in the instruction" = the VALUE is the operand — that's immediate, not absolute.

</details>

### 298. Which of the following programs is not a utility?

1. Debugger
2. Spooler
3. Editor
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Which program is NOT a utility.

**The one fact/formula you need:** Debuggers, spoolers, and editors are ALL utilities — the keyed answer "all of the above" fits the bank's (contrived) framing.

**Steps:**
1. Each named program genuinely is a systems utility.
2. Since none fails to be a utility, the only consistent keyed choice is "all of the above".
3. → option 4.

**Trap:** The stem is awkward ("not a utility" with an all-of-the-above key) — debuggers/spoolers/editors are utilities; the bank expects option 4.

</details>

### 299. Job Control Language (JCL) statements are used to:

1. Read the input from the slow-speed magnetic disk
2. Specify to the operating system, the beginning and end of a job in a batch
3. Allocate the CPU to a job
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Specify to the operating system, the beginning and end of a job in a batch

**What this question is asking:** What JCL statements are used for.

**The one fact/formula you need:** JCL (Job Control Language) tells the OS where a BATCH job begins and ends (and its resource needs).

**Steps:**
1. Batch jobs are streams of work; JCL delimits each one.
2. It does not read from disks or allocate CPU directly.
3. Specifying the beginning and end of a job → option 2.

**Trap:** JCL DESCRIBES jobs to the OS — it is not a data-transfer or scheduling mechanism itself (cf. Q306 for output forms).

</details>

### 300. Operating system is:

1. A collection of hardware components
2. A collection of input-output devices
3. A collection of software routines
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. A collection of software routines

**What this question is asking:** What an operating system is.

**The one fact/formula you need:** The OS is a collection of SOFTWARE ROUTINES — no hardware involved.

**Steps:**
1. Hardware components and I/O devices are what the OS MANAGES, not what it IS.
2. The OS is entirely programs: routines managing resources.
3. Collection of software routines → option 3.

**Trap:** Options 1-2 name hardware — "all of the above" is impossible since the OS contains no hardware.

</details>

### 301. Most of the microcomputer’s operating systems like Apple DOS, MS DOS, and PC DOS, etc., are called disk operating systems because:

1. They are memory resident
2. They are initially stored on disk
3. They are available on magnetic tapes
4. They are partly in primary memory and partly on disk

<details>

<summary>Show me the answer</summary>

**Answer:** 2. They are initially stored on disk

**What this question is asking:** Why Apple DOS, MS-DOS, and PC-DOS are called DISK operating systems.

**The one fact/formula you need:** They are stored ON DISK and loaded into memory at startup — disk is their home.

**Steps:**
1. "Disk Operating System" names where the OS LIVES, not where it runs.
2. At boot they are copied from disk into RAM.
3. Initially stored on disk → option 2.

**Trap:** Option 4 (partly memory, partly disk) describes runtime behavior — the NAME comes from their storage location: disk.

</details>

### 302. When did IBM release the first version of the disk operating system DOS version 1.0?

1. 1981
2. 1983
3. 1982
4. 1984

<details>

<summary>Show me the answer</summary>

**Answer:** 1. 1981

**What this question is asking:** When IBM released DOS 1.0.

**The one fact/formula you need:** IBM PC (1981) shipped with DOS 1.0 — the year 1981.

**Steps:**
1. IBM's first PC appeared in 1981 (see Q126).
2. Its disk operating system, PC-DOS 1.0, arrived with it.
3. 1981 → option 1.

**Trap:** 1982/1983 (options 2-3) are after the PC launch — DOS 1.0 shipped WITH the machine.

</details>

### 303. IBM released its first PC in 1981. Can you name the operating system which was most popular at that time?

1. MS-DOS
2. OS/360
3. PC-DOS
4. CP/M

<details>

<summary>Show me the answer</summary>

**Answer:** 4. CP/M

**What this question is asking:** The most popular microcomputer OS when IBM's first PC appeared (1981).

**The one fact/formula you need:** CP/M — the dominant pre-PC microcomputer OS of the late 1970s/early 1980s.

**Steps:**
1. Before MS-DOS existed, 8-bit machines ran CP/M (see Q142).
2. At the moment the first PC appeared, CP/M held the market.
3. CP/M → option 4.

**Trap:** MS-DOS (option 1) came WITH the PC — the question asks what was popular AT that time, i.e., before it.

</details>

### 304. Page fault frequency in an operating system is reduced when the:

1. Size of pages is reduced
2. Processes tend to be I/O-bound
3. Processes tend to be CPU-bound
4. Locality of reference is applicable to the process

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Locality of reference is applicable to the process

**What this question is asking:** What reduces page-fault frequency.

**The one fact/formula you need:** LOCALITY OF REFERENCE: processes revisit the same pages repeatedly, so faults drop.

**Steps:**
1. Smaller pages (option 1) actually INCREASE faults — more pages, more misses.
2. I/O-bound vs CPU-bound (options 2-3) don't directly cut faults.
3. Locality means the working set stays resident.
4. Locality of reference → option 4.

**Trap:** Locality is THE fault-reduction principle — every replacement policy exists to exploit it.

</details>

### 305. Which of the following is true for testing and debugging?

1. Testing checks for logical errors in the programs while debugging is a process of correcting those errors in the programs
2. Testing detects the syntax errors in the program while debugging corrects those errors in the program
3. Testing and debugging indicate the same thing
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Testing checks for logical errors in the programs while debugging is a process of correcting those errors in the programs

**What this question is asking:** The correct testing-vs-debugging distinction.

**The one fact/formula you need:** TESTING FINDS logical errors; DEBUGGING CORRECTS them.

**Steps:**
1. Syntax errors are caught by the COMPILER before testing (cf. Q152).
2. Testing runs the program to expose logic errors.
3. Debugging is the fixing phase that follows.
4. Option 1 states exactly this.

**Trap:** Option 2 wrongly says testing detects SYNTAX errors — compilers already handle those.

</details>

### 306. If special forms are needed for printing the output, the programmer specifies these forms through:

1. JCL
2. Utility program
3. IPL
4. Load modules

<details>

<summary>Show me the answer</summary>

**Answer:** 1. JCL

**What this question is asking:** How a programmer specifies special output-printing forms.

**The one fact/formula you need:** JCL: job control statements carry output requirements (forms, destinations).

**Steps:**
1. Print formatting is declared to the system, not hardcoded in the program (in the batch model).
2. Utility programs and IPL serve other purposes.
3. JCL → option 1.

**Trap:** Same tool as Q299 — JCL covers both job boundaries AND output specifications.

</details>

### 307. Under multiprogramming, turnaround time for short jobs is usually...... and for long jobs is slightly......

1. Lengthened; shortened
2. Shortened; shortened
3. Shortened; lengthened
4. Lengthened; lengthened

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Shortened; lengthened

**What this question is asking:** Multiprogramming's effect on turnaround time for short vs long jobs.

**The one fact/formula you need:** Short jobs get SHORTER turnaround; long jobs get slightly LONGER (they share the CPU with others).

**Steps:**
1. With several programs resident, a short job finishes quickly despite switching.
2. Long jobs accumulate waiting behind others — slight lengthening.
3. Shortened; lengthened → option 3.

**Trap:** Long jobs are not dramatically worse — "slightly lengthened" is the keyed nuance.

</details>

### 308. The state transition initiated by the user process itself in an operating system is:

1. Block
2. Wake up
3. Dispatch
4. Timer run out

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Block

**What this question is asking:** Which state transition is initiated by the user PROCESS itself.

**The one fact/formula you need:** BLOCK (running → blocked) is self-initiated: the process requests I/O or waits for an event.

**Steps:**
1. Wake-up and dispatch are done by the SYSTEM/another process.
2. Timer run-out is an interrupt — external.
3. Only blocking is the process's own decision.
4. Block → option 1.

**Trap:** "Wake up" (option 2) looks self-serving but is triggered externally when the awaited event completes.

</details>

### 309. Which of the following terms refers to the degree to which data in a database system are accurate and correct?

1. Data security
2. Data independence
3. Data validity
4. Data integrity

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Data integrity

**What this question is asking:** The term for accuracy and correctness of database data.

**The one fact/formula you need:** DATA INTEGRITY: data is accurate and consistent.

**Steps:**
1. Security protects against unauthorized access; independence decouples schemas.
2. Accuracy/correctness of the data itself is integrity.
3. Data integrity → option 4.

**Trap:** "Data validity" (option 3) sounds close but the standard DB term is INTEGRITY.

</details>

### 310. The total time to prepare a disk drive mechanism for a block of data to be read from it is:

1. Latency
2. Latency plus transmission time
3. Latency plus seek time
4. Latency plus seek time plus transmission time

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Latency plus seek time

**What this question is asking:** Total time to PREPARE a disk for reading a block.

**The one fact/formula you need:** Preparation = SEEK time (arm to track) + LATENCY (rotation to sector); transmission comes AFTER preparation.

**Steps:**
1. Seeking positions the arm; latency positions the sector.
2. Only once both are done does data transfer begin.
3. Latency plus seek time → option 3.

**Trap:** Option 4 includes transmission — but transmission is the READ itself, not the preparation.

</details>

### 311. Indicate whether the statement LDA B is a statement in:

1. Machine language
2. High-level language
3. Assembly language
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Assembly language

**What this question is asking:** What language "LDA B" belongs to.

**The one fact/formula you need:** LDA = Load Accumulator — a MNEMONIC, so it is assembly language.

**Steps:**
1. Machine language would show raw opcodes (binary/hex).
2. High-level languages don't name the accumulator.
3. Mnemonic instruction → assembly language.
4. → option 3.

**Trap:** Mnemonics are the tell — one-to-one with machine instructions but readable.

</details>

### 312. Indicate which describes the term “software”:

1. Systems programs only
2. Both A and B
3. Application programs only
4. All of the printer

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Both A and B

**What this question is asking:** What the term "software" covers.

**The one fact/formula you need:** Software = system programs AND application programs (both).

**Steps:**
1. "Systems programs only" and "application programs only" are each half-truths.
2. The full term covers both categories.
3. Both A and B → option 2.

**Trap:** The garbled option 4 ("all of the printer") is a scrape artifact — the real choice is "both A and B".

</details>

### 313. Bug means:

1. A logical error in a program
2. A difficult syntax error in a program
3. Documenting programs using an efficient documentation tool
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. A logical error in a program

**What this question is asking:** What a "bug" means.

**The one fact/formula you need:** BUG = a logical ERROR in a program causing wrong behavior.

**Steps:**
1. Documentation (option 3) is unrelated.
2. Syntax errors are caught by compilers — bugs are the logic kind.
3. A logical error → option 1.

**Trap:** The bank narrows "bug" to logic errors — syntax problems are a different (compiler-caught) class.

</details>

### 314. A development strategy whereby the executive control modules of a system are coded and tested first is known as:

1. Bottom-up development
2. Left-Right development
3. Top-down development
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Top-down development

**What this question is asking:** Strategy of coding and testing executive control modules FIRST.

**The one fact/formula you need:** TOP-DOWN development: high-level control modules first, then lower levels.

**Steps:**
1. "Executive control" = the top of the hierarchy.
2. Starting there and filling in detail below is top-down.
3. Top-down development → option 3.

**Trap:** Bottom-up (option 1) starts with the lowest utilities — the reverse of what's described.

</details>

### 315. Indicate which, of the following, is not true about Nassi-Shneiderman charts:

1. These charts are a type of graphical design tool
2. These charts cannot represent CASE constructs
3. These charts can represent three fundamental control structures
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. These charts cannot represent CASE constructs

**What this question is asking:** Which statement about Nassi-Shneiderman charts is NOT true.

**The one fact/formula you need:** NS charts CAN represent CASE (multi-way selection) constructs.

**Steps:**
1. They are graphical design tools (option 1 is true).
2. They show sequence, selection, iteration (option 3 is true).
3. The claim that CASE cannot be represented is false.
4. → option 2.

**Trap:** Structured notations cover ALL structured constructs including CASE — the false claim is option 2.

</details>

### 316. Indicate which, of the following, is not true about a data flow diagram (DFD):

1. It is a graphical representation of the flow of data through the system
2. It is used to analyze any system or software at any level of abstraction
3. It is a very important tool, used by system analysts and designers
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Which statement about a data flow diagram is NOT true.

**The one fact/formula you need:** All three DFD claims (graphical data-flow view, usable at any abstraction level, key analyst tool) are TRUE statements — the bank keys "all of the above".

**Steps:**
1. Each statement describes DFDs correctly.
2. With no individually false statement, the keyed answer is the collective one.
3. → option 4.

**Trap:** The question is oddly keyed — if forced, note that DFDs describe DATA flow, not control flow; but the bank's answer is option 4.

</details>

### 317. Which of the following checks cannot be carried out on the input data to a system?

1. Consistency check
2. Range checks
3. Syntax check
4. All of the above

> ⚠️ **BROKEN QUESTION — do not memorize the answer.** Consistency checks, range checks, and syntax checks are ALL standard input-data validation checks — none of them "cannot be carried out", so no listed option is correct and the printed key ("all of the above", option 4) contradicts standard fact. Concept tested: **input validation = consistency + range + existence + syntax checks (all valid)**. Exam tactic: if a similar question appears, answer from the check list itself rather than the broken options.

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Which check CANNOT be carried out on input data.

**The one fact/formula you need:** Consistency, range, and syntax checks are ALL standard input-validation checks — every one CAN be carried out.

**Steps:**
1. Consistency checks compare related data; range checks bound values; syntax checks verify format.
2. All three are legitimate input checks, so no listed option is a real "cannot".
3. The printed key says "all of the above" (option 4), which contradicts standard fact — the KEY IS BROKEN; see the ⚠️ note above.

**Trap:** Do not memorize option 4 as fact — all three checks are valid; the question itself is flawed.

</details>

### 318. Which of the following is not true about documentation?

1. Documentation of a system should be as clear and direct as possible
2. Documentation increases the maintenance time and cost
3. Documentation gives a better understanding of the problem
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Documentation increases the maintenance time and cost

**What this question is asking:** Which statement about documentation is NOT true.

**The one fact/formula you need:** Good documentation REDUCES maintenance time and cost.

**Steps:**
1. Clear, direct documentation is good (option 1 true).
2. Understanding the problem is aided by docs (option 3 true).
3. The claim that documentation INCREASES maintenance time/cost is false — it decreases them.
4. → option 2.

**Trap:** Documentation is an investment that pays back at maintenance time — the false claim inverts this.

</details>

### 319. C is:

1. An assembly language
2. A third-generation high-level language
3. A machine language
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. A third-generation high-level language

**What this question is asking:** What C is.

**The one fact/formula you need:** C is a THIRD-GENERATION high-level language.

**Steps:**
1. Not assembly (option 1) and not machine language (option 3).
2. C sits in the 3GL family — structured, portable, efficient.
3. Third-generation high-level language → option 2.

**Trap:** C's closeness to hardware tempts "assembly" answers — it is still a high-level language.

</details>

### 320. Which of the following modules does not incorporate initialization of values changed by the module?

1. Non-reusable module
2. Reentrant module
3. Serially reusable module
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Non-reusable module

**What this question is asking:** Which module does NOT incorporate initialization of values it changes.

**The one fact/formula you need:** NON-REUSABLE modules skip initialization because they are never safely re-run.

**Steps:**
1. Reentrant and serially reusable modules must re-initialize state for each use.
2. A non-reusable module doesn't bother — it is used once.
3. Non-reusable module → option 1.

**Trap:** Reusability drives the initialization requirement — the non-reusable one is the exception.

</details>

### 321. Which of the following statements is false?

1. A process scheduling algorithm is preemptive if the CPU can be forcibly removed from a process
2. Time-sharing systems generally use preemptive CPU scheduling
3. Response times are more predictable in preemptive systems than in non-preemptive systems
4. Real-time systems generally use non-preemptive CPU scheduling

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Real-time systems generally use non-preemptive CPU scheduling

**What this question is asking:** Which scheduling statement is FALSE.

**The one fact/formula you need:** Real-time systems use PREEMPTIVE scheduling — deadlines demand it.

**Steps:**
1. Preemption definition (option 1) is correct.
2. Time-sharing is preemptive (option 2, true); preemption gives more predictable response (option 3, true).
3. The claim that real-time uses NON-preemptive scheduling is false.
4. → option 4.

**Trap:** Real-time = preemption (cf. Q61) — a non-preemptive design could miss deadlines entirely.

</details>

### 322. Indicate which, of the following, is not true about an interpreter:

1. Interpreter generates an object program from the source program
2. Interpreter is a kind of translator
3. Interpreter analyzes each source statement every time it is to be executed
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Interpreter generates an object program from the source program

**What this question is asking:** Which statement about an interpreter is NOT true.

**The one fact/formula you need:** Interpreters do NOT generate an object program — they execute statements directly.

**Steps:**
1. It IS a translator (option 2, true).
2. It re-analyzes each statement every execution (option 3, true).
3. Generating a persistent object program is the COMPILER's job — false for interpreters.
4. → option 1.

**Trap:** The object-program claim is the classic compiler/interpreter swap (cf. Q179/Q180).

</details>

### 323. Indicate which, of the following, is not true about 4GL:

1. 4GL does not support a high level of screen interaction
2. Many database management system packages support 4GL
3. A 4GL is a software tool which is written possibly in some third-generation language
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. 4GL does not support a high level of screen interaction

**What this question is asking:** Which statement about 4GL is NOT true.

**The one fact/formula you need:** 4GLs DO support a high level of screen interaction.

**Steps:**
1. Many DBMS packages embed 4GLs (option 2, true).
2. A 4GL is written atop third-generation technology (option 3, true).
3. The claim that 4GL lacks high screen interaction is false — query/report tools are screen-rich.
4. → option 1.

**Trap:** 4GL's whole selling point is high-level, interaction-heavy development — option 1 denies exactly that.

</details>

### 324. An algorithm is described as:

1. A computer language
2. A step-by-step procedure for solving a problem
3. A branch of mathematics
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. A step-by-step procedure for solving a problem

**What this question is asking:** What an algorithm is.

**The one fact/formula you need:** Algorithm = a step-by-step procedure for solving a problem.

**Steps:**
1. It is not a language or a math branch.
2. Finiteness, definiteness, and ordering make it a procedure.
3. Step-by-step procedure → option 2.

**Trap:** Programs IMPLEMENT algorithms; the algorithm is the abstract procedure itself.

</details>

### 325. A sequence of instructions, in a computer language, to get the desired result is known as:

1. Algorithm
2. Program
3. Decision table
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Program

**What this question is asking:** A sequence of instructions in a computer language for a desired result is called what.

**The one fact/formula you need:** PROGRAM: instructions in a computer language producing a result.

**Steps:**
1. An algorithm is language-independent; this one is IN a computer language.
2. A decision table is a specification format, not instructions.
3. Program → option 2.

**Trap:** The "in a computer language" phrase pins it to PROGRAM over algorithm.

</details>

### 326. The strategy of allowing processes that are logically runnable to be temporarily suspended is called:

1. Preemptive scheduling
2. Shortest job first
3. Non-preemptive scheduling
4. First come first served

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Preemptive scheduling

**What this question is asking:** The strategy of temporarily suspending logically runnable processes.

**The one fact/formula you need:** PREEMPTIVE scheduling: the OS can suspend a running process at will.

**Steps:**
1. "Temporarily suspended" without finishing = preemption.
2. SJF/FCFS/non-preemptive schemes let processes run to completion or block voluntarily.
3. Preemptive scheduling → option 1.

**Trap:** The key contrast: preemptive = involuntary suspension; non-preemptive = run until done or blocked.

</details>

### 327. Part of a program where the shared memory is accessed and which should be executed indivisibly is called:

1. Semaphores
2. Critical section
3. Directory
4. Mutual exclusion

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Critical section

**What this question is asking:** The program part accessing shared memory that must execute indivisibly.

**The one fact/formula you need:** CRITICAL SECTION — the code region touching shared resources; only one process may be inside at a time.

**Steps:**
1. Shared data accessed here must not be corrupted by interleaving.
2. Indivisible (atomic) execution of this region is the synchronization requirement.
3. Critical section → option 2.

**Trap:** Mutual exclusion (option 4) is the RULE enforcing this — the PART OF THE PROGRAM itself is the critical section.

</details>

### 328. The technique, for sharing the time of a computer among several jobs, which switches jobs so rapidly such that each job appears to have the computer to itself is:

1. Time sharing
2. Time domain
3. Time out
4. FIFO

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Time sharing

**What this question is asking:** Technique that switches jobs so rapidly each appears to have the computer to itself.

**The one fact/formula you need:** TIME SHARING: rapid CPU switching among users gives the illusion of exclusive use.

**Steps:**
1. Each user gets frequent small slices.
2. The switching is fast enough to feel personal.
3. Time sharing → option 1.

**Trap:** "Time domain/time out" (options 2-3) are invented terms — the real technique is time sharing.

</details>

### 329. The operating system manages:

1. Memory
2. Disks and I/O devices
3. Processor
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** What the operating system manages.

**The one fact/formula you need:** The OS manages ALL resources: memory, disks/I-O devices, and the processor.

**Steps:**
1. Memory management allocates and protects RAM.
2. Device management handles disks and I/O.
3. Processor management schedules the CPU.
4. All of the above → option 4.

**Trap:** Any single choice is incomplete — OS resource management covers the whole list.

</details>

### 330. A form of code that uses more than one process and processor, possibly of different types, and that may on occasion have more than one process or processor active at the same time is known as:

1. Multiprogramming
2. Broadcasting
3. Multithreading
4. Time sharing

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Multithreading

**What this question is asking:** Code using more than one process/processor, possibly active simultaneously.

**The one fact/formula you need:** MULTITHREADING — multiple threads within a program run concurrently across processors.

**Steps:**
1. "More than one process or processor active at the same time" = concurrency within one code base.
2. Broadcasting is networking; time-sharing alternates whole programs.
3. Multithreading → option 3.

**Trap:** Multiprogramming (option 1) keeps many PROGRAMS resident — the question stresses threads/processors working simultaneously.

</details>

### 331. Assembly language:

1. Is usually the primary user interface
2. Requires fixed-format commands
3. Is a mnemonic form of machine language
4. Is quite different from the SCL interpreter

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Is a mnemonic form of machine language

**What this question is asking:** What assembly language is.

**The one fact/formula you need:** Assembly language = the MNEMONIC form of machine language (one readable symbol per instruction).

**Steps:**
1. Mnemonics (MOV, ADD, LDA) replace raw opcodes.
2. It is low-level — not a user interface, not fixed-format commands.
3. A mnemonic form of machine language → option 3.

**Trap:** Option 4's "SCL interpreter" is unrelated noise — the definition is the mnemonic point.

</details>

### 332. Which of the following are the advantages of modular programming?

1. The program is much easier to change
2. Modules can be reused in other programs
3. Easy debugging
4. Easy to compile

<details>

<summary>Show me the answer</summary>

**Answer:** 1. The program is much easier to change

**What this question is asking:** Advantage of modular programming.

**The one fact/formula you need:** Modules make programs much EASIER TO CHANGE (isolate modifications to one module).

**Steps:**
1. Changes are localized — one module edits without touching others.
2. Reuse and debugging are also real benefits, but the bank keys the change-ease advantage.
3. Program is much easier to change → option 1.

**Trap:** Options 2-3 are genuine benefits too, but the keyed answer is option 1 — pick the bank's primary advantage.

</details>

### 333. Which of the following can be accessed by the transfer vector approach of linking?

1. External data segments
2. Data located in other procedures
3. External subroutines
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** What the transfer vector linking approach can access.

**The one fact/formula you need:** Transfer-vector linking reaches EXTERNAL subroutines, external data segments, and data in other procedures — all of them.

**Steps:**
1. Each external reference gets a vector (pointer) filled at load/link time.
2. Subroutine calls and data accesses all route through vectors.
3. All of the above → option 4.

**Trap:** Limiting to subroutines (option 3) misses data segments — vectors cover code AND data references.

</details>

### 334. The linker:

1. Is the same as the loader
2. Is required to create a load module
3. Uses source code as input
4. Is always used before programs are executed

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Is required to create a load module

**What this question is asking:** What the linker does.

**The one fact/formula you need:** The linker creates a LOAD MODULE (joins object modules, resolves external references).

**Steps:**
1. Its input is object modules, not source code (option 3 false).
2. It is not the loader (option 1 false) and not always needed (option 4 false — single-module programs skip it).
3. Required to create a load module → option 2.

**Trap:** The linker and loader are DIFFERENT programs — linking resolves, loading places.

</details>

### 335. Indicate which is a pre-emptive scheduling algorithm:

1. Round-robin
2. Priority-based
3. Shortest-job-next
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Which are pre-emptive scheduling algorithms.

**The one fact/formula you need:** Round-robin, priority-based (preemptive variant), and shortest-job-next are ALL pre-emptive.

**Steps:**
1. Each can forcibly remove the CPU from a running process.
2. Round-robin's quantum expiry and SJN's arrival of a shorter job both pre-empt.
3. All of the above → option 4.

**Trap:** Some banks present priority scheduling as non-preemptive — here all three are keyed as pre-emptive.

</details>

### 336. A characteristic of an online real-time system is:

1. More than one CPU
2. Offline batch processing
3. No delay in processing
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. No delay in processing

**What this question is asking:** Characteristic of an online real-time system.

**The one fact/formula you need:** Real-time = NO DELAY in processing responses.

**Steps:**
1. Multiple CPUs and batch processing are unrelated to real-time-ness.
2. The defining trait is immediate, bounded-delay processing.
3. No delay in processing → option 3.

**Trap:** "Real-time" sounds like speed hardware — it is about DELIGHT deadlines, not CPU count.

</details>

### 337. Indicate which, of the following, is the worst type of module coupling:

1. Content coupling
2. Control coupling
3. No coupling
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Content coupling

**What this question is asking:** The worst type of module coupling.

**The one fact/formula you need:** CONTENT coupling (one module modifies another's internal data/code) is the worst.

**Steps:**
1. Coupling ladder (worst to best): content > common > control > stamp > data.
2. No coupling (option 3) is the BEST, not the worst.
3. Content coupling → option 1.

**Trap:** Reading "worst" as "least" flips the answer — content coupling has modules interfering inside each other.

</details>

### 338. A page fault:

1. Is an error in a specific page
2. Occurs when a program accesses a page of memory
3. Is an access to a page not currently in memory
4. Is a reference to a page belonging to another program

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Is an access to a page not currently in memory

**What this question is asking:** What a page fault is.

**The one fact/formula you need:** Page fault = access to a page NOT currently in memory (OS must fetch it from disk).

**Steps:**
1. It is not an error (option 1) — it is a normal virtual-memory event.
2. Any page access isn't automatically a fault (option 2) — only when the page is absent.
3. Access to a page not in memory → option 3.

**Trap:** Option 4 (another program's page) confuses faults with protection violations — different mechanisms.

</details>

### 339. In memory systems, boundary registers:

1. Are used for temporary program variable storage
2. Are only necessary with fixed partitions
3. Track page boundaries
4. Track the beginning and ending of programs

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Track the beginning and ending of programs

**What this question is asking:** What boundary registers do.

**The one fact/formula you need:** Boundary registers track each program's BEGINNING and ENDING addresses in memory (protection).

**Steps:**
1. A comparison of the address against low/high bounds catches illegal accesses.
2. They are not for variables or page tracking.
3. Track beginning and ending of programs → option 4.

**Trap:** Paging uses page tables, not boundary registers — the register pair fences one contiguous program.

</details>

### 340. Relocatable programs:

1. Cannot be used with fixed partitions
2. Can be loaded almost anywhere in memory
3. Do not need a linker
4. Can be loaded only at one specific location

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Can be loaded almost anywhere in memory

**What this question is asking:** What relocatable programs can do.

**The one fact/formula you need:** Relocatable programs can be loaded ALMOST ANYWHERE in memory.

**Steps:**
1. The loader adjusts their addresses at load time (relocation info, cf. Q221).
2. One specific location (option 4) describes ABSOLUTE code.
3. Can be loaded almost anywhere → option 2.

**Trap:** "Do not need a linker" (option 3) is false — multi-module programs still link.

</details>

### 341. The FIFO algorithm:

1. Executes first the job that last entered the queue
2. Executes first the job that first entered the queue
3. Executes first the job that has been in the queue the longest
4. Executes first the job with the least processor needs

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Executes first the job that first entered the queue

**What this question is asking:** What the FIFO algorithm does.

**The one fact/formula you need:** FIFO executes the job that FIRST entered the queue.

**Steps:**
1. Arrival order is served in order — no skipping.
2. "Last entered" (option 1) is LIFO; "least processor needs" (option 4) is SJF.
3. Job that first entered → option 2.

**Trap:** Option 3 ("longest in queue") also sounds FIFO-ish but describes aging/starvation logic — the simple rule is first-in-first-out.

</details>

### 342. The user interface:

1. Is relatively unimportant
2. Is slanted toward novice users
3. Supports both novice and experienced users
4. Is easy to provide, even with good support

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Supports both novice and experienced users

**What this question is asking:** What a good user interface does.

**The one fact/formula you need:** It supports BOTH novice and experienced users.

**Steps:**
1. Interfaces aren't unimportant (option 1) — they make or break usability.
2. Slanting only to novices (option 2) abandons power users.
3. Supports both → option 3.

**Trap:** "Easy to provide" (option 4) is false — good UIs are hard to build.

</details>

### 343. Memory management is:

1. Not used in modern operating systems
2. Replaced with virtual memory on current systems
3. Not used on multiprogramming systems
4. Critical for even the simplest operating systems

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Critical for even the simplest operating systems

**What this question is asking:** What is true about memory management.

**The one fact/formula you need:** Memory management is CRITICAL for even the simplest operating systems.

**Steps:**
1. Every OS must decide where programs live — no OS escapes it.
2. Virtual memory doesn't REPLACE it (option 2); it builds on it.
3. Critical even for simple systems → option 4.

**Trap:** Options 1-3 all wrongly claim memory management can be skipped — it is universally required.

</details>

### 344. The practice of “bundling” refers to:

1. Selling computers alone
2. Selling peripheral devices with computers
3. Selling software to run on computers
4. Giving away software with a computer purchase

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Giving away software with a computer purchase

**What this question is asking:** What "bundling" means in software sales.

**The one fact/formula you need:** Bundling = giving software ALONG WITH a computer purchase.

**Steps:**
1. The software comes packaged with the hardware sale.
2. Selling computers alone (option 1) is the opposite.
3. Giving away software with a purchase → option 4.

**Trap:** Selling software SEPARATELY (option 3) is unbundled sales — bundling means together.

</details>

### 345. The primary purpose of an operating system is to:

1. Make computers easier to use
2. Keep system programmers employed
3. Make the most efficient use of the hardware
4. Allow people to use the computers

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Make the most efficient use of the hardware

**What this question is asking:** The primary purpose of an operating system.

**The one fact/formula you need:** The OS makes the MOST EFFICIENT USE OF THE HARDWARE.

**Steps:**
1. Efficiency = keeping CPU, memory, and devices busy (cf. Q253).
2. Ease of use (options 1, 4) is a secondary goal.
3. Most efficient use of hardware → option 3.

**Trap:** User-friendliness answers a different question — the PRIMARY purpose is hardware efficiency.

</details>

### 346. Multiprogramming systems:

1. Are easier to develop than single programming systems
2. Execute each job faster
3. Execute more jobs in the same time period
4. Are used only on large mainframe computers

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Execute more jobs in the same time period

**What this question is asking:** What multiprogramming systems do.

**The one fact/formula you need:** They execute MORE JOBS in the same time period (throughput).

**Steps:**
1. Individual jobs aren't faster (option 2) — total output rises.
2. Not limited to mainframes (option 4) — PCs multiprogram too.
3. More jobs per time period → option 3.

**Trap:** Confusing per-job speed with THROUGHPUT — multiprogramming boosts the latter, not the former.

</details>

### 347. Spooling is most beneficial in a multiprogramming environment where:

1. Most jobs are CPU-bound
2. Most jobs are I/O-bound
3. Jobs are evenly divided as I/O-bound and CPU-bound
4. There is limited primary memory and need for secondary memory

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Most jobs are I/O-bound

**What this question is asking:** When spooling is most beneficial.

**The one fact/formula you need:** Spooling helps most when jobs are mostly I/O-BOUND.

**Steps:**
1. I/O-bound jobs spend most time waiting on devices — spooling overlaps that work with CPU use.
2. CPU-bound jobs barely touch peripherals.
3. Most jobs I/O-bound → option 2.

**Trap:** Memory pressure (option 4) is a swapping concern — spooling is about device queues.

</details>

### 348. Software that measures, monitors, analyzes, and controls real-world events is called:

1. System software
2. Scientific software
3. Real-time software
4. Business software

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Real-time software

**What this question is asking:** Software that measures/monitors/controls real-world events.

**The one fact/formula you need:** REAL-TIME software monitors and controls events as they happen.

**Steps:**
1. "Real-world events" + control = the real-time domain (cf. Q336, Q410).
2. Scientific/business software classify by application area, not timing.
3. Real-time software → option 3.

**Trap:** System software manages the machine — this software watches PHYSICAL events.

</details>

### 349. Object modules generated by assemblers that contain unresolved external references are resolved for two or more object modules by a/an:

1. Operating system
2. Linker
3. Loader
4. Compiler

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Linker

**What this question is asking:** What resolves unresolved external references between object modules.

**The one fact/formula you need:** The LINKER resolves external references across modules.

**Steps:**
1. Each module may call functions/data defined elsewhere.
2. The linker binds those references to real addresses.
3. Linker → option 2.

**Trap:** The loader places code AFTER linking — resolution happens one step earlier (cf. Q403).

</details>

### 350. Which of the following is false about disk when compared to main memory?

1. Non-volatile
2. Lower price per bit
3. Longer storage capacity
4. Faster

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Faster

**What this question is asking:** Which disk-vs-memory claim is FALSE.

**The one fact/formula you need:** Disks are SLOWER than main memory — "faster" is the false claim.

**Steps:**
1. Disks ARE non-volatile, cheaper per bit, and bigger in capacity (options 1-3 true).
2. Speed belongs to memory; disk access is milliseconds vs nanoseconds.
3. The false statement: Faster → option 4.

**Trap:** Everything else about disks in this list is true — only the speed claim inverts reality.

</details>

### 351. Which of the following capabilities is required for a system program to execute more than one program at a time?

1. Word processing
2. Virtual memory
3. Compiling
4. Multitasking

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Multitasking

**What this question is asking:** What system capability runs several programs at once.

**The one fact/formula you need:** Multitasking = the OS shares the CPU among multiple programs concurrently.

**Steps:**
1. "More than one program at a time" is the definition of multitasking.
2. Compiling and virtual memory serve other purposes entirely.
3. Multitasking → option 4.

**Trap:** Virtual memory (option 3) lets programs EXIST beyond RAM limits — it does not run them concurrently.

</details>

### 352. A critical region is:

1. A program segment that has not been proved bug-free
2. A program segment that often causes unexpected system crashes
3. A program segment where shared resources are accessed
4. One which is enclosed by a pair of P and V operations on semaphores

<details>

<summary>Show me the answer</summary>

**Answer:** 3. A program segment where shared resources are accessed

**What this question is asking:** What a critical region is.

**The one fact/formula you need:** Critical region = the program segment where SHARED RESOURCES are accessed.

**Steps:**
1. Not about bugs or crashes (options 1-2) — it is about shared data access.
2. Enclosing P/V operations (option 4) is how it is PROTECTED, not what it is.
3. Segment accessing shared resources → option 3.

**Trap:** Same concept as Q165/Q327 but a different option layout here — read the options before answering.

</details>

### 353. Which of the following addressing modes facilitates access to an operand whose location is defined relative to the beginning of the data structure in which it appears?

1. Ascending
2. Index
3. Sorting
4. Indirect

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Index

**What this question is asking:** Addressing mode for operands located RELATIVE TO the start of a data structure.

**The one fact/formula you need:** INDEX addressing: base of structure + index = operand location.

**Steps:**
1. Arrays/records are walked with a base register plus an index.
2. "Ascending/sorting" (options 1, 3) are not addressing modes; indirect adds a level of pointing.
3. Index → option 2.

**Trap:** The "relative to the beginning" phrase is indexing's definition (cf. Q243).

</details>

### 354. The register or main memory location which contains the effective address of the operand is known as:

1. Pointer
2. Special location
3. Indexed register
4. Scratch pad

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Pointer

**What this question is asking:** What a register or memory location holding an operand's EFFECTIVE ADDRESS is called.

**The one fact/formula you need:** A POINTER holds an address that points to data.

**Steps:**
1. Holding an address for indirection = pointer semantics.
2. An indexed register (option 3) is one specific kind; "pointer" is the general term.
3. Pointer → option 1.

**Trap:** Don't pick the specific register name — the question asks the general concept.

</details>

### 355. System programs such as compilers are designed so that they are:

1. Re-entrant
2. Serially usable
3. Non-reusable
4. Recursive

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Re-entrant

**What this question is asking:** How compilers (system programs) are designed for safe repeated use.

**The one fact/formula you need:** System programs like compilers are designed to be REENTRANT (shareable, cannot be corrupted by concurrent use).

**Steps:**
1. Many users may invoke one copy of the compiler concurrently.
2. Reentrant code is read-only during execution, so re-entry is safe.
3. Reentrant → option 1.

**Trap:** "Recursive" (option 4) is a program property (calling itself) — not about safe sharing.

</details>

### 356. Special software to create a job queue is called a:

1. Drive
2. Interpreter
3. Spooler
4. Linkage editor

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Spooler

**What this question is asking:** Software that creates a job queue.

**The one fact/formula you need:** A SPOOLER builds and manages job queues (SIMULTANEOUS PERIPHERAL OPERATIONS ON-LINE).

**Steps:**
1. Queued jobs wait on disk until a peripheral is free.
2. Drives and interpreters don't queue jobs; linkage editors join modules.
3. Spooler → option 3.

**Trap:** The spooler's name hides its job-queue role — remember SPOOL = peripheral job queue.

</details>

### 357. The most common security failure is:

1. Carelessness by users
2. Depending on passwords
3. Too much emphasis on preventing physical access
4. Insufficient technology used to prevent breaches

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Carelessness by users

**What this question is asking:** The most common security failure.

**The one fact/formula you need:** USER CARELESSNESS is the most common security failure.

**Steps:**
1. Weak passwords, shared credentials, and phishing are human errors.
2. Technology gaps (option 4) matter but rank below human factors.
3. Carelessness by users → option 1.

**Trap:** The tempting "insufficient technology" answer loses to the human-factor reality every security survey cites.

</details>

### 358. A public key encryption system:

1. Allows anyone to decode the transmission
2. Allows only the correct sender to decode the data
3. Allows only the correct receiver to decode the data
4. Does not encode the data before transmitting it

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Allows only the correct receiver to decode the data

**What this question is asking:** Who can decode data in public key encryption.

**The one fact/formula you need:** Sender encrypts with the RECEIVER's public key; only the receiver's PRIVATE key decrypts.

**Steps:**
1. Anyone could ENCRYPT (public keys are public) — but decoding needs the private key.
2. The private key exists only at the intended receiver.
3. Only the correct receiver can decode → option 3.

**Trap:** "Anyone can decode" (option 1) confuses the public ENCRYPTION key with the secret DECRYPTION key.

</details>

### 359. Supervisor state is:

1. Never used
2. Entered by programs when they enter the processor
3. Required to perform any I/O
4. Only allowed to the operating system

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Only allowed to the operating system

**What this question is asking:** What supervisor state is.

**The one fact/formula you need:** Supervisor state (kernel mode) is reserved for the OPERATING SYSTEM only.

**Steps:**
1. Privileged instructions run only in this mode.
2. User programs run in user mode and must trap to request OS services.
3. Only allowed to the operating system → option 4.

**Trap:** It IS entered for I/O (option 3) — but through controlled traps, and the defining fact is OS-exclusive access.

</details>

### 360. A high paging rate:

1. May cause a high I/O rate
2. Keeps the system running well
3. Is a symptom of too much processor activity
4. Always creates a slow system

<details>

<summary>Show me the answer</summary>

**Answer:** 1. May cause a high I/O rate

**What this question is asking:** What a high paging rate indicates.

**The one fact/formula you need:** High paging rate → frequent faults → HIGH I/O RATE (pages fetched from disk).

**Steps:**
1. Each fault costs a disk read — paging rate directly drives I/O volume.
2. It does not keep the system running well (option 2); it degrades it.
3. May cause a high I/O rate → option 1.

**Trap:** "Always creates a slow system" (option 4) overstates — the keyed claim is the I/O consequence; severe cases thrash (cf. Q413).

</details>

### 361. Round robin scheduling is essentially the preemptive version of:

1. FIFO
2. FILO
3. FCFS
4. Longest time first

<details>

<summary>Show me the answer</summary>

**Answer:** 1. FIFO

**What this question is asking:** Round robin is the preemptive version of which algorithm.

**The one fact/formula you need:** Round robin = preemptive FIFO (queue order kept, but each job gets only a quantum).

**Steps:**
1. Jobs still enter and are served in arrival order.
2. The quantum timer PREEMPTS each job mid-service — that's the added pre-emption.
3. FIFO → option 1.

**Trap:** FCFS (option 3) is the NON-preemptive name for the same ordering — the question asks which algorithm RR extends.

</details>

### 362. If the number of bits in the virtual address of a program is 12 and the page size is 0.5 KB, the number of pages in the virtual address space is:

1. 16
2. 32
3. 64
4. 128

> ⚠️ **BROKEN QUESTION — do not memorize the answer.** 12-bit virtual address = 2¹² = 4096 bytes; page size 0.5 KB = 512 bytes ⇒ 4096/512 = **8 pages** — the explanation itself computes 8, but 8 is not among the options (16/32/64/128), and the keyed 128 = 4096/32 corresponds to a 32-byte page, not 0.5 KB. Concept tested: **number of pages = virtual address space ÷ page size**. Exam tactic: flag in Pass 1; in Pass 2, do not spend more than 60 seconds.

<details>

<summary>Show me the answer</summary>

**Answer:** 4. 128

**What this question is asking:** Number of pages in a virtual address space with 12-bit addresses and 0.5 KB pages.

**The one fact/formula you need:** Pages = total address space ÷ page size = 2^12 bytes ÷ 512 bytes.

**Steps:**
1. 12-bit virtual address = 4096 bytes of addressable space.
2. Page size 0.5 KB = 512 bytes → 4096 ÷ 512 = 8 pages.
3. The true answer (8) is not even among the options, and the printed key (128) is wrong — the KEY IS BROKEN; see the ⚠️ note above.

**Trap:** Do not memorize 128 — the division gives 8; the question's options and key are both defective.

</details>

### 363. In which of the storage placement strategies is a program placed in the largest available hole in the main memory?

1. Best fit
2. Worst fit
3. First fit
4. Buddy

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Worst fit

**What this question is asking:** Placement strategy using the LARGEST available hole.

**The one fact/formula you need:** WORST FIT takes the biggest hole.

**Steps:**
1. Best fit (option 1) takes the smallest that fits; first fit (option 3) the first big enough.
2. The stem explicitly says "largest available hole".
3. Worst fit → option 2.

**Trap:** Worst fit's "worst" = worst leftover strategy, NOT the search order — mirror of Q255.

</details>

### 364. For how many processes which are sharing common data does Dekker’s algorithm implement mutual exclusion?

1. 1
2. 2
3. 3
4. 4

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 2

**What this question is asking:** How many processes Dekker's algorithm implements mutual exclusion for.

**The one fact/formula you need:** Dekker's algorithm is a TWO-PROCESS mutual exclusion algorithm.

**Steps:**
1. It alternates flags and turns between exactly two processes.
2. It does not generalize to 3+ (Peterson's algorithm does).
3. Two processes → option 2.

**Trap:** Don't confuse with Peterson's algorithm — Dekker's is strictly for 2.

</details>

### 365. A disk scheduling algorithm in an operating system causes the disk arm to move back and forth across the disk surface in order to service all requests in its path. This is a:

1. First come first served
2. Scan
3. Shortest Seek Time First (SSTF)
4. FIFO

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Scan

**What this question is asking:** Disk arm sweeps back and forth servicing requests along the way.

**The one fact/formula you need:** SCAN (elevator) moves the arm in one direction, servicing requests, reverses at the disk edge.

**Steps:**
1. FCFS serves in arrival order with zig-zag jumps; SSTF picks the nearest request.
2. The described back-and-forth sweep IS the SCAN/elevator algorithm.
3. SCAN → option 2.

**Trap:** SSTF (option 3) minimizes each seek individually but never sweeps systematically.

</details>

### 366. Round-robin scheduling:

1. Allows interactive tasks quicker access to the processor
2. Is quite complex to implement
3. Gives each task the same chance at the processor
4. Allows processor-bound tasks more time in the processor

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Gives each task the same chance at the processor

**What this question is asking:** What round-robin scheduling does.

**The one fact/formula you need:** Round robin gives each task the SAME CHANCE (equal time quantum) at the processor.

**Steps:**
1. Fairness = equal slices for everyone (cf. Q70, Q328).
2. It is simple to implement (option 2 false) and doesn't favor processor-bound tasks (option 4 false).
3. Same chance at the processor → option 3.

**Trap:** Quicker access for interactive tasks (option 1) sounds nice but RR is deliberately BLIND — equal slices regardless of task type.

</details>

### 367. Inter-process communication:

1. Is required for all processes
2. Is usually done via disk drives
3. Is never necessary
4. Allows processes to synchronize activity

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Allows processes to synchronize activity

**What this question is asking:** What inter-process communication does.

**The one fact/formula you need:** IPC allows processes to SYNCHRONIZE their activity (and exchange data).

**Steps:**
1. It is not required for ALL processes (option 1) — independent processes never communicate.
2. Disk drives (option 2) are storage, not the IPC channel; shared memory/messages/pipes are.
3. Allows processes to synchronize → option 4.

**Trap:** "Never necessary" (option 3) is too absolute — cooperating processes REQUIRE IPC.

</details>

### 368. Fork is:

1. The dispatching of a task
2. The creation of a new job
3. The creation of a new process
4. Increasing the priority of a task

<details>

<summary>Show me the answer</summary>

**Answer:** 3. The creation of a new process

**What this question is asking:** What the fork system call does.

**The one fact/formula you need:** FORK creates a NEW PROCESS (child, duplicating the parent).

**Steps:**
1. It is process creation, not dispatching or job creation.
2. The child continues from the fork point; the parent returns separately.
3. Creation of a new process → option 3.

**Trap:** "New job" (option 2) suggests batch job submission — fork is a PROCESS-level system call.

</details>

### 369. A process is another name for:

1. A job
2. Paging
3. A task
4. The operating system dispatcher

<details>

<summary>Show me the answer</summary>

**Answer:** 3. A task

**What this question is asking:** Another name for a process.

**The one fact/formula you need:** Process = TASK (an instance of execution with its own state).

**Steps:**
1. "Job" evokes batch-era packaging; paging and the dispatcher are different concepts.
2. In scheduling contexts, process and task are synonyms.
3. A task → option 3.

**Trap:** The dispatcher (option 4) RUNS tasks — it is not one.

</details>

### 370. Relocation bits used by relocating loader are specified (generated by):

1. Relocating loader itself
2. Assembler or translator
3. Linker
4. Macro processor

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Assembler or translator

**What this question is asking:** Who generates the relocation bits used by a relocating loader.

**The one fact/formula you need:** The ASSEMBLER/TRANSLATOR marks relocatable addresses with relocation bits at translation time.

**Steps:**
1. Only the translator knows which addresses are absolute vs relative.
2. It flags them so the loader knows what to adjust.
3. Assembler or translator → option 2.

**Trap:** The loader CONSUMES the bits — the assembler/translator GENERATES them.

</details>

### 371. Device independence:

1. Allows the computer to run without I/O devices
2. Makes all devices look the same to the operating system
3. Allows programs to be written more easily
4. Allows tape drives to be substituted for disk drives

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Allows programs to be written more easily

**What this question is asking:** What device independence does.

**The one fact/formula you need:** Device independence lets programs be written EASIER — without knowing device specifics.

**Steps:**
1. The OS presents a uniform interface; programs ignore hardware details.
2. Devices don't all look identical to the OS (option 2) — drivers still differ.
3. Programs are written more easily → option 3.

**Trap:** "Makes all devices look the same" (option 2) overstates — independence is at the PROGRAM interface level.

</details>

### 372. User-Friendly Systems are:

1. Required for object-oriented programming
2. Easy to develop
3. Common among traditional mainframe operating systems
4. Becoming more common

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Becoming more common

**What this question is asking:** What is true about user-friendly systems.

**The one fact/formula you need:** They are BECOMING MORE COMMON.

**Steps:**
1. Not required for object-oriented programming (option 1).
2. Not easy to develop (option 2) and not the mainframe tradition (option 3).
3. The trend is toward more user-friendly systems → option 4.

**Trap:** Mainframes historically had command-line interfaces — friendliness is a GROWING trait, not an old one.

</details>

### 373. Disk scheduling includes deciding:

1. Which disk should be accessed next
2. The order in which disk access requests must be serviced
3. The physical location of the file
4. The logical location of the file

<details>

<summary>Show me the answer</summary>

**Answer:** 2. The order in which disk access requests must be serviced

**What this question is asking:** What disk scheduling decides.

**The one fact/formula you need:** Disk scheduling decides the ORDER in which access requests are serviced.

**Steps:**
1. It picks which pending request goes next (seek optimization).
2. File locations are decided by the file system, not the scheduler.
3. Order of servicing requests → option 2.

**Trap:** Option 1 ("which disk") confuses drives — scheduling is within ONE device's request queue.

</details>

### 374. Which of the following translator programs convert assembly language program to object program?

1. Assembler
2. Macro processor
3. Compiler
4. Linker

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Assembler

**What this question is asking:** Translator that converts assembly language to object code.

**The one fact/formula you need:** ASSEMBLER: assembly language in, object (machine) code out.

**Steps:**
1. High-level input would mean a compiler; the stem says assembly language.
2. The macro processor expands macros; the linker joins objects.
3. Assembler → option 1.

**Trap:** Compiler (option 3) takes HIGH-LEVEL language — the input here is assembly.

</details>

### 375. Data encryption:

1. Is mostly used by public networks
2. Is mostly used by financial networks
3. Cannot be used by private installations
4. Is not necessary, since data cannot be intercepted

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Is mostly used by financial networks

**What this question is asking:** Where data encryption is mostly used.

**The one fact/formula you need:** Encryption is mostly used by FINANCIAL networks.

**Steps:**
1. Money transfers demand confidentiality in transit.
2. Private installations CAN use it (option 3 false) and interception IS possible (option 4 false).
3. Financial networks → option 2.

**Trap:** Public networks (option 1) also encrypt, but the bank keys financial networks as the primary domain.

</details>

### 376. Seeks analysis:

1. Is used for analyzing paging problems
2. Is used for analyzing device busy problems
3. Is used for analyzing control-unit busy problems
4. Is only shown on real-time displays

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Is used for analyzing device busy problems

**What this question is asking:** What seeks analysis is used for.

**The one fact/formula you need:** Seeks analysis diagnoses DEVICE-BUSY problems (disk arm contention).

**Steps:**
1. Seeks are disk-arm movements; analyzing them shows device overload.
2. Paging problems and control-unit busy are different analyses.
3. Device busy problems → option 2.

**Trap:** The name suggests paging — but SEEKS belong to disk DEVICE analysis.

</details>

### 377. Swapping:

1. Works best with many small partitions
2. Allows many programs to use memory simultaneously
3. Allows each program in turn to use the memory
4. Does not work with overlaying

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Allows each program in turn to use the memory

**What this question is asking:** What swapping does.

**The one fact/formula you need:** Swapping lets EACH PROGRAM IN TURN use memory (others swapped out to disk).

**Steps:**
1. One program is resident at a time in the swapped region.
2. Not many simultaneously (option 2) — that's multiprogramming; overlays also work with swapping (option 4 false).
3. Each program in turn → option 3.

**Trap:** Swapping and multiprogramming are different density strategies — swapping SEQUENCES programs through memory.

</details>

### 378. Feedback queue:

1. Are very easy to implement
2. Dispatch tasks according to execution characteristics
3. Are used to favor real-time tasks
4. Require manual intervention to implement properly

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Dispatch tasks according to execution characteristics

**What this question is asking:** What feedback queues do.

**The one fact/formula you need:** Feedback queues dispatch tasks according to their EXECUTION CHARACTERISTICS (history-based priority adjustment).

**Steps:**
1. Tasks that use full quanta drop to lower queues (multilevel feedback).
2. This adapts scheduling to observed behavior.
3. Dispatch by execution characteristics → option 2.

**Trap:** It is not specifically for real-time favoring (option 3) — it is adaptive, behavior-driven scheduling.

</details>

### 379. A file organization component of a VSAM file is:

1. Relative record data set
2. Entry sequential data set
3. Keyed sequential data set
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** VSAM file organization components.

**The one fact/formula you need:** VSAM supports ENTRY-SEQUENCED, KEY-SEQUENCED, and RELATIVE-RECORD datasets — all three.

**Steps:**
1. KSDS sorts by key; ESDS is sequential; RRDS addresses by record number.
2. All are legitimate VSAM organizations.
3. All of the above → option 4.

**Trap:** Naming only keyed-sequential (option 3) is too narrow — VSAM spans all three.

</details>

### 380. The file structure that redefines its first record at a basic of zero uses the term:

1. Relative organization
2. Dynamic reallocation
3. Key fielding
4. Hashing

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Relative organization

**What this question is asking:** File structure that numbers records from zero relative to a base.

**The one fact/formula you need:** RELATIVE ORGANIZATION: records accessed by relative record number.

**Steps:**
1. Record number = position relative to the start (base).
2. Keyed/hashed files locate by CONTENT, not position.
3. Relative organization → option 1.

**Trap:** "Redefines its first record at a base of zero" = numbering from the start — that's relative addressing.

</details>

### 381. File record length:

1. Should always be fixed
2. Should always be variable
3. Depends upon the size of the file
4. Should be chosen to match the data characteristics

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Should be chosen to match the data characteristics

**What this question is asking:** How file record length should be chosen.

**The one fact/formula you need:** Record length should MATCH THE DATA CHARACTERISTICS.

**Steps:**
1. Neither always-fixed (option 1) nor always-variable (option 2) is universal.
2. File size (option 3) doesn't determine record length.
3. Choose to match the data → option 4.

**Trap:** The absolute words "always" in options 1-2 are the giveaway — design follows the data.

</details>

### 382. An incremental backup:

1. Should be done each month
2. Uses more tapes
3. Saves all files
4. Saves only files that have recently changed

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Saves only files that have recently changed

**What this question is asking:** What an incremental backup saves.

**The one fact/formula you need:** Incremental backup saves ONLY FILES CHANGED SINCE THE LAST BACKUP.

**Steps:**
1. Full (image) backups save everything; incrementals save deltas.
2. That keeps tapes small and backups fast.
3. Only recently changed files → option 4.

**Trap:** "Saves all files" (option 3) is the FULL backup — incremental is the change-only cousin.

</details>

### 383. A partitioned data set is most used for:

1. Program or source library
2. Storing backup information
3. Storing program data
4. Storing ISAM file

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Program or source library

**What this question is asking:** What partitioned data sets are most used for.

**The one fact/formula you need:** PDS: storing PROGRAM/SOURCE LIBRARIES (many members in one dataset).

**Steps:**
1. Libraries of related programs need grouped storage — PDS provides it.
2. Backup data and ISAM files use other structures.
3. Program or source library → option 1.

**Trap:** PDS is a LIBRARY container — think of it as a folder of program members.

</details>

### 384. System generation:

1. Is always quite simple
2. Is always very difficult
3. Varies in difficulty between systems
4. Requires extensive tools to be understandable

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Varies in difficulty between systems

**What this question is asking:** What is true about system generation (sysgen).

**The one fact/formula you need:** Sysgen difficulty VARIES BETWEEN SYSTEMS.

**Steps:**
1. Some systems generate trivially; complex ones need deep configuration.
2. Neither "always simple" (option 1) nor "always difficult" (option 2) holds.
3. Varies in difficulty → option 3.

**Trap:** Absolute statements about sysgen are wrong — it depends entirely on the target system.

</details>

### 385. Object code:

1. Is ready to execute
2. Is the output of compilers, but not assemblers
3. Must be “loaded” before execution
4. Must be rewritten before execution

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Must be “loaded” before execution

**What this question is asking:** What is true about object code.

**The one fact/formula you need:** Object code must be LOADED before execution (and linked if multi-module).

**Steps:**
1. It is not directly executable (option 1 false).
2. BOTH compilers and assemblers produce it (option 2 false).
3. Loading precedes execution → option 3.

**Trap:** "Ready to execute" (option 1) is the classic misconception — the loader step is mandatory.

</details>

### 386. Virtual memory is:

1. Simple to implement
2. Used in all major commercial operating systems
3. Less efficient in utilization of memory
4. Useful when fast I/O devices are not available

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Used in all major commercial operating systems

**What this question is asking:** What is true about virtual memory.

**The one fact/formula you need:** Virtual memory is used in ALL MAJOR COMMERCIAL operating systems.

**Steps:**
1. It is not simple to implement (option 1) — page tables, faults, replacement policies.
2. It IMPROVES memory utilization (option 3 false) by oversubscribing RAM.
3. Universal in commercial OSs → option 2.

**Trap:** Slow I/O (option 4) is what virtual memory suffers FROM, not what it helps when.

</details>

### 387. System maintenance:

1. Is usually not necessary
2. Is necessary on all systems, regardless of how good
3. Is not required if the system is well written
4. Always requires several programs

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Is necessary on all systems, regardless of how good

**What this question is asking:** What is true about system maintenance.

**The one fact/formula you need:** Maintenance is NECESSARY on ALL systems, however good they are.

**Steps:**
1. Software decays: bugs surface, environments change, hardware upgrades.
2. Well-written systems (option 3) still need it.
3. Necessary on all systems → option 2.

**Trap:** "Not necessary if well written" (option 3) is the tempting myth — maintenance is universal.

</details>

### 388. Which of the following statements is not true?

1. Time sharing is an example of multiprogramming
2. JCL is used only to communicate between systems programmers
3. A batch file contains a series of operating system commands
4. The primary function of operating systems is to make the computer hardware easily usable

<details>

<summary>Show me the answer</summary>

**Answer:** 2. JCL is used only to communicate between systems programmers

**What this question is asking:** Which statement is NOT true.

**The one fact/formula you need:** JCL is NOT just communication between systems programmers — it defines and controls batch jobs for the OS.

**Steps:**
1. Time sharing IS multiprogramming (option 1 true); batch files ARE command series (option 3 true); OSs DO make hardware usable (option 4 true).
2. JCL's role is job definition/control (cf. Q299, Q306) — far broader than programmer chatter.
3. The false statement → option 2.

**Trap:** JCL talks to the OPERATING SYSTEM, not between programmers — scope error is the flaw.

</details>

### 389. What scheduling algorithm allows processes that are logically runnable to be temporarily suspended?

1. Preemptive scheduling
2. FIFO
3. Non-preemptive scheduling
4. FCFS

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Preemptive scheduling

**What this question is asking:** The strategy of temporarily suspending logically runnable processes.

**The one fact/formula you need:** PREEMPTIVE scheduling: the OS can suspend a running process at will.

**Steps:**
1. "Temporarily suspended" without finishing = preemption.
2. SJF/FCFS/non-preemptive schemes let processes run to completion or block voluntarily.
3. Preemptive scheduling → option 1.

**Trap:** The key contrast: preemptive = involuntary suspension; non-preemptive = run until done or blocked.

</details>

### 390. The term ‘polling’ in a computer means a process by which a computer system:

1. Detects/corrects errors
2. Multiplexes the inputs and updates the memory accordingly
3. Decides the correct alternative by analyzing several ones
4. Inquiries to see if a terminal has any transaction to send

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Inquiries to see if a terminal has any transaction to send

**What this question is asking:** What "polling" means.

**The one fact/formula you need:** Polling = repeatedly INQUIRING devices (terminals) whether they have data to send.

**Steps:**
1. The CPU checks each device in turn — no interrupt, just asking.
2. It is not error correction or analysis.
3. Inquiries to see if a terminal has a transaction → option 4.

**Trap:** Interrupts are the alternative — polling is the "ask everyone" strategy that wastes cycles.

</details>

### 391. In a magnetic disk, data is recorded in a set of concentric tracks which are subdivided into:

1. Periods
2. Zones
3. Sectors
4. Groups

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Sectors

**What this question is asking:** What magnetic disk tracks are subdivided into.

**The one fact/formula you need:** Tracks are subdivided into SECTORS (the smallest addressable unit).

**Steps:**
1. Each track splits into fixed-size sectors holding one block each.
2. Zones/periods/groups are not the subdivision term.
3. Sectors → option 3.

**Trap:** Sector = track slice; cylinder = the same track position across all surfaces (different concept).

</details>

### 392. Which of the following is true for machine language?

1. Repeated execution of program segments
2. Depicting flow of data in a system
3. A sequence of instructions which, when followed properly, solves a problem
4. The language which communicates with the computer using only the binary digits 1 and 0

<details>

<summary>Show me the answer</summary>

**Answer:** 4. The language which communicates with the computer using only the binary digits 1 and 0

**What this question is asking:** What is true for machine language.

**The one fact/formula you need:** Machine language communicates using ONLY BINARY DIGITS 1 and 0.

**Steps:**
1. Options 1-3 describe algorithms/flowcharts, not languages.
2. The CPU executes binary instructions directly.
3. Binary 1s and 0s language → option 4.

**Trap:** "Sequence of instructions solving a problem" (option 3) defines an ALGORITHM (cf. Q324).

</details>

### 393. The LRU algorithm:

1. Pages out pages that have been used recently
2. Pages out pages that have not been used recently
3. Pages out pages that have been least used recently
4. Pages out the first page in a given area

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Pages out pages that have been least used recently

**What this question is asking:** What the LRU algorithm pages out.

**The one fact/formula you need:** LRU evicts the LEAST RECENTLY USED page.

**Steps:**
1. "Used recently" pages (option 1) are exactly the ones LRU KEEPS.
2. Least-used-recently = the page untouched for the longest time.
3. Pages least used recently → option 3.

**Trap:** Option 2's wording is close but option 3 is the bank's precise LRU phrasing — pick the direct match.

</details>

### 394. A linker:

1. Creates a load module
2. Is not necessary with variable partitions
3. Must be run after the loader
4. Is not needed with a good compiler

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Creates a load module

**What this question is asking:** What a linker does.

**The one fact/formula you need:** The linker CREATES A LOAD MODULE (cf. Q334).

**Steps:**
1. It joins object modules and resolves external references.
2. It runs BEFORE the loader (option 3 false) and is not skipped by good compilers (option 4 false).
3. Creates a load module → option 1.

**Trap:** Same fact as Q334 with different option positions — always re-read which option number holds what.

</details>

### 395. Global locks:

1. Synchronize access to local resources
2. Synchronize access to global resources
3. Are used to avoid local locks
4. Prevent access to global resources

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Synchronize access to global resources

**What this question is asking:** What global locks synchronize.

**The one fact/formula you need:** Global locks synchronize access to GLOBAL (system-wide shared) resources.

**Steps:**
1. "Global" in the name matches "global" in the answer.
2. They don't prevent access (option 4) — they ORDER it.
3. Synchronize access to global resources → option 2.

**Trap:** Local locks handle per-node resources — the global lock spans the whole system.

</details>

### 396. The dynamic allocation of storage areas with VSAM files is accomplished by:

1. Hashing
2. Overflow areas
3. Control splits
4. Relative recording

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Control splits

**What this question is asking:** How VSAM dynamically allocates storage areas.

**The one fact/formula you need:** VSAM uses CONTROL SPLITS when datasets grow.

**Steps:**
1. A full CI (control interval) forces a split, redistributing records.
2. Hashing and overflow areas handle other needs; relative recording is an organization.
3. Control splits → option 3.

**Trap:** Overflow areas (option 2) absorb transient growth — the STRUCTURAL reallocation is the control split.

</details>

### 397. Which of the following refers to associative memory?

1. The address of the data is generated by the CPU
2. The address of the data is supplied by the user
3. There is no need for an address, i.e., the data is used as an address
4. The data are accessed sequentially

<details>

<summary>Show me the answer</summary>

**Answer:** 3. There is no need for an address, i.e., the data is used as an address

**What this question is asking:** What characterizes associative memory.

**The one fact/formula you need:** Associative (content-addressable) memory: NO ADDRESS NEEDED — the DATA ITSELF is matched.

**Steps:**
1. Lookup is by content, in parallel across all cells (cf. Q256).
2. CPU/user-supplied addresses (options 1-2) describe ordinary RAM.
3. Data used as its own address → option 3.

**Trap:** Sequential access (option 4) is the exact opposite — associative lookup is parallel.

</details>

### 398. Link encryption:

1. Is more secure than end-to-end encryption
2. Is less secure than end-to-end encryption
3. Cannot be used in a public network
4. Is used only to debug

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Is less secure than end-to-end encryption

**What this question is asking:** How link encryption compares to end-to-end encryption.

**The one fact/formula you need:** Link encryption is LESS SECURE than end-to-end (data is exposed at every intermediate node).

**Steps:**
1. Link encryption protects only hop-by-hop; each router decrypts and re-encrypts.
2. End-to-end protects the whole path — source to destination.
3. Less secure → option 2.

**Trap:** "More secure" (option 1) inverts it — intermediate nodes see plaintext under link encryption.

</details>

### 399. Which of the following is a characteristic of an operating system?

1. Resource management
2. Memory management
3. Error recovery
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Characteristics of an operating system.

**The one fact/formula you need:** OS characteristics include resource management, memory management, AND error recovery.

**Steps:**
1. Each listed item is a genuine OS responsibility (cf. Q329).
2. None is excluded.
3. All of the above → option 4.

**Trap:** Error recovery (option 3) is easy to overlook — handling failures is squarely an OS job.

</details>

### 400. Files can have:

1. Read access
2. Write access
3. Copy access
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** What accesses files can have.

**The one fact/formula you need:** Files can have read, write, and copy access — all listed.

**Steps:**
1. Read and write are the core permissions.
2. Copy (duplicate) access is also a valid file operation.
3. All of the above → option 4.

**Trap:** All three are legitimate — no exclusion applies.

</details>

### 401. A file is sometimes called a:

1. Collection of input data
2. Temporary place to store data
3. Data set
4. Program

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Data set

**What this question is asking:** Another name for a file.

**The one fact/formula you need:** A file is also called a DATA SET.

**Steps:**
1. Mainframe terminology equates file and dataset.
2. Input collections and temporary stores are narrower descriptions.
3. Data set → option 3.

**Trap:** "Program" (option 4) is one SPECIAL kind of file — the general synonym is dataset.

</details>

### 402. In MS-DOS, relocatable object files and load modules have extensions:

1. OBJ and .COM or .EXE respectively
2. COM and .OBJ, respectively
3. EXE and .OBJ, respectively
4. DAS and .EXE, respectively

<details>

<summary>Show me the answer</summary>

**Answer:** 1. OBJ and .COM or .EXE respectively

**What this question is asking:** MS-DOS extensions for relocatable object files and load modules.

**The one fact/formula you need:** Object files: .OBJ; load modules: .COM or .EXE.

**Steps:**
1. .OBJ marks translator output awaiting linking.
2. .COM/.EXE mark the linked, loadable program.
3. OBJ and .COM/.EXE respectively → option 1.

**Trap:** Option 2 reverses the pair — O for OBJECT starts with O, and executables END in M/E.

</details>

### 403. Resolution of externally defined symbols is performed by:

1. Linker
2. Compiler
3. Loader
4. Assembler

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Linker

**What this question is asking:** Who resolves externally defined symbols.

**The one fact/formula you need:** The LINKER resolves external symbol references (cf. Q349).

**Steps:**
1. Compilers/assemblers produce objects with UNresolved externals.
2. The linker binds them to definitions in other modules.
3. Linker → option 1.

**Trap:** Same job as Q349 at a different option position — read carefully which number says linker.

</details>

### 404. In which of the following page replacement policies does Belady’s anomaly occur?

1. FIFO
2. LFU
3. LRU
4. NRU

<details>

<summary>Show me the answer</summary>

**Answer:** 1. FIFO

**What this question is asking:** Which page replacement policy suffers Belady's anomaly.

**The one fact/formula you need:** Belady's anomaly (more frames → more faults) occurs for FIFO ONLY.

**Steps:**
1. FIFO's age-based eviction can discard soon-needed pages when frames are added.
2. LRU/NRU/LFU are stack-ish or frequency-based and don't exhibit it here.
3. FIFO → option 1.

**Trap:** Same fact as Q69/Q78 — FIFO is the anomaly's home; LRU and Optimal never suffer it.

</details>

### 405. Four necessary conditions for deadlock to exist are: mutual exclusion, no-preemption, circular wait, and:

1. Hold and wait
2. Race around condition
3. Deadlock avoidance
4. Buffer overflow

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Hold and wait

**What this question is asking:** The fourth necessary deadlock condition (given mutual exclusion, no-preemption, circular wait).

**The one fact/formula you need:** The four Coffman conditions: mutual exclusion, hold AND WAIT, no preemption, circular wait.

**Steps:**
1. Hold-and-wait: processes hold resources while requesting more.
2. Race conditions and buffer overflows are unrelated.
3. Hold and wait → option 1.

**Trap:** All four must HOLD SIMULTANEOUSLY for deadlock — breaking ANY one prevents it.

</details>

### 406. A system program that sets up an executable program in main memory ready for execution is:

1. Assembler
2. Loader
3. Linker
4. Compiler

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Loader

**What this question is asking:** Program that sets up an executable program in main memory ready to run.

**The one fact/formula you need:** LOADER: takes the object program and prepares it in memory for execution.

**Steps:**
1. The assembler produced object code earlier; this step is placement, not translation.
2. The linker joins modules; the loader does the final memory setup.
3. Loader → option 2.

**Trap:** Linker (option 3) combines separately compiled modules — the question asks who puts the finished program INTO memory.

</details>

### 407. The principle of locality of reference justifies the use of:

1. Re-entrant code
2. Virtual memory
3. Non-reusable code
4. Cache memory

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Cache memory

**What this question is asking:** What the locality of reference principle justifies.

**The one fact/formula you need:** Locality justifies CACHE MEMORY (keep recently/nearby-used items close and fast).

**Steps:**
1. Programs revisit the same locations — temporal and spatial locality.
2. Caching exploits exactly that by holding hot data nearby.
3. Cache memory → option 4.

**Trap:** Virtual memory (option 2) also benefits from locality, but the bank keys CACHE as the classic justification.

</details>

### 408. The details of all external symbols and relocation information (relocation list or map) are provided to the linker by:

1. Macro processor
2. Loader
3. Translator
4. Editor

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Translator

**What this question is asking:** Who provides external symbol and relocation details to the linker.

**The one fact/formula you need:** The TRANSLATOR (compiler/assembler) emits the symbol tables and relocation maps.

**Steps:**
1. Only the translator knows all symbols and relocatable spots.
2. It records them in maps the linker consumes.
3. Translator → option 3.

**Trap:** The loader comes AFTER linking — the information flows translator → linker → loader.

</details>

### 409. Scheduling is:

1. Allowing jobs to use the processor
2. Unrelated to performance considerations
3. Not required in uniprocessor systems
4. The same regardless of the purpose of the system

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Allowing jobs to use the processor

**What this question is asking:** What scheduling is.

**The one fact/formula you need:** Scheduling = ALLOWING JOBS TO USE THE PROCESSOR.

**Steps:**
1. It is deeply tied to performance (option 2 false).
2. Even uniprocessors need it among competing jobs (option 3 false).
3. Its goals vary by system purpose (option 4 false).
4. Allowing jobs to use the processor → option 1.

**Trap:** The other options are all "scheduling is NOT" traps — the positive definition is CPU allocation.

</details>

### 410. Real-time systems are:

1. Primarily used on mainframe computers
2. Used for monitoring events as they occur
3. Used for program analysis
4. Used for real-time interactive users

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Used for monitoring events as they occur

**What this question is asking:** What real-time systems are used for.

**The one fact/formula you need:** Real-time systems MONITOR EVENTS AS THEY OCCUR.

**Steps:**
1. Deadline-bound response to live events is the core use (cf. Q336, Q348).
2. Not mainframe-exclusive and not for program analysis.
3. Monitoring events as they occur → option 2.

**Trap:** "Real-time interactive users" (option 4) muddles time-SHARING with real-time — different goals.

</details>

### 411. Access time is the highest in the case of:

1. Floppy disk
2. Swapping devices
3. Cache
4. Magnetic disk

### 412. The most common systems security method is:

1. Passwords
2. Firewall
3. Encryption
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Passwords

**What this question is asking:** The most common systems security method.

**The one fact/formula you need:** PASSWORDS are the most common security method.

**Steps:**
1. Authentication by secret string is the baseline control everywhere.
2. Firewalls and encryption are stronger but less universal.
3. Passwords → option 1.

**Trap:** The question asks COMMON, not BEST — firewalls (option 2) win on strength, passwords on prevalence.

</details>

### 413. Poor response times are caused by:

1. Processor busy
2. High paging rates
3. High I/O rate
4. Any of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Any of the above

**What this question is asking:** What causes poor response times.

**The one fact/formula you need:** ANY of: busy processor, high paging rates, or high I/O rate can cause poor response.

**Steps:**
1. CPU saturation delays everything.
2. Paging storms (thrashing) stall processes on disk (cf. Q360, Q416).
3. I/O saturation blocks completion.
4. Any of the above → option 4.

**Trap:** Each cause alone is plausible — the question accepts ANY single one as sufficient.

</details>

### 414. Which of the following is a block device?

1. Mouse
2. Terminals
3. Printer
4. Disk

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Disk

**What this question is asking:** Which is a block device.

**The one fact/formula you need:** DISK is a block device (fixed-size blocks); mouse/terminals/printer are character devices.

**Steps:**
1. Block devices transfer whole blocks — storage class.
2. Character devices stream bytes — human-interface devices.
3. Disk → option 4.

**Trap:** Printers LOOK storage-ish but stream characters — the block/character split is about transfer granularity.

</details>

### 415. Which of the following statements is false?

1. The technique of storage compaction involves moving all occupied areas of storage to one end or other of main storage
2. Compaction does not involve relocation of programs
3. Compaction is also known as garbage collection
4. The system must stop everything while it performs compaction

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Compaction does not involve relocation of programs

**What this question is asking:** Which compaction statement is FALSE.

**The one fact/formula you need:** Compaction DOES involve RELOCATING programs (moving them to consolidate free space).

**Steps:**
1. Compaction = garbage collection by moving occupied areas together (options 1, 3 true).
2. Moving programs changes their addresses — relocation is inherent (option 2 claims it isn't).
3. The system may need to pause during compaction (option 4 true).
4. The false statement → option 2.

**Trap:** "Does not involve relocation" inverts reality — every move is a relocation.

</details>

### 416. Thrashing can be avoided if:

1. The pages belonging to the working set of the programs are in main memory
2. The speed of the CPU is increased
3. The speed of the I/O processor is increased
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. The pages belonging to the working set of the programs are in main memory

**What this question is asking:** How to avoid thrashing.

**The one fact/formula you need:** Keep each process's WORKING SET resident in main memory.

**Steps:**
1. Thrashing = spending more time swapping than executing (cf. Q275, Q420).
2. Faster CPU or I/O (options 2-3) just speeds up the swapping, not fixes it.
3. Working-set pages in memory → option 1.

**Trap:** Hardware speedups mask symptoms — the cure is RESIDENCY (working set model).

</details>

### 417. Operating system:

1. Links a program with the subroutines it references
2. Provides a layered, user-friendly interface
3. Enables the programmer to draw a flowchart
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Provides a layered, user-friendly interface

**What this question is asking:** What an operating system does.

**The one fact/formula you need:** The OS provides a LAYERED, USER-FRIENDLY INTERFACE.

**Steps:**
1. Linking subroutines (option 1) is the linker's job.
2. Drawing flowcharts (option 3) is a design-tool activity.
3. Layered friendly interface → option 2.

**Trap:** The OS wraps hardware in layers (syscalls, shell, utilities) — that layering IS the interface.

</details>

### 418. A task in a blocked state:

1. Is executable
2. Is running
3. Must still be placed in the run queues
4. Is waiting for something temporarily unavailable

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Is waiting for something temporarily unavailable

**What this question is asking:** What a blocked task is doing.

**The one fact/formula you need:** Blocked = WAITING for something temporarily unavailable (I/O, event, resource).

**Steps:**
1. A blocked task is neither executable nor running (options 1-2 false).
2. It is NOT in the run queue (option 3) — it sits in a wait queue.
3. Waiting for something unavailable → option 4.

**Trap:** Blocked vs ready: ready tasks ARE executable (just waiting for CPU); blocked tasks wait for EVENTS.

</details>

### 419. Backups should be done:

1. Daily for most installations
2. Weekly for most installations
3. As several image copies, followed by an incremental
4. As several incremental, followed by an image copy

<details>

<summary>Show me the answer</summary>

**Answer:** 4. As several incremental, followed by an image copy

**What this question is asking:** The recommended backup pattern.

**The one fact/formula you need:** Several INCREMENTAL backups followed by an IMAGE COPY (full backup).

**Steps:**
1. Incrementals (cf. Q382) keep daily costs low.
2. Periodic image copies anchor recovery — restores need a full base.
3. Incrementals-then-image-copy → option 4.

**Trap:** The reverse order (option 3) leaves too long since the last full copy — incrementals ride ON TOP of image copies.

</details>

### 420. Which of the following statements is true?

1. The LRU algorithm pages out pages that have been used recently
2. Thrashing is a natural consequence of virtual memory systems
3. Seek analysis is used for analyzing control-unit busy problems
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Thrashing is a natural consequence of virtual memory systems

**What this question is asking:** Which statement is TRUE.

**The one fact/formula you need:** Thrashing IS a natural consequence of virtual memory systems.

**Steps:**
1. LRU pages out LEAST-recently-used pages, not recently used (option 1 false).
2. Seek analysis targets DEVICE-busy problems, not control-unit busy (option 3 false, cf. Q376).
3. Oversubscribed virtual memory can thrash (cf. Q416) — true.
4. → option 2.

**Trap:** Two near-miss statements are subtly wrong on detail — verify each before trusting "all of the above".

</details>

### 421. A flowchart that uses predefined symbols to describe data flow in a system is known as:

1. Program flowchart
2. Data flow diagram
3. System flowchart
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Data flow diagram

**What this question is asking:** Flowchart with predefined symbols showing data flow.

**The one fact/formula you need:** DATA FLOW DIAGRAM (DFD) — standardized symbols for data movement (cf. Q316).

**Steps:**
1. Program flowcharts show CONTROL logic; system flowcharts show processes/files.
2. DFDs use a predefined symbol set (processes, data stores, flows).
3. Data flow diagram → option 2.

**Trap:** The "predefined symbols" phrase is DFD's signature — analysts use it at every abstraction level.

</details>

### 422. Which of the following is true about pseudo code?

1. A machine language
2. A high-level language
3. An assembly language
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. None of the above

**What this question is asking:** What pseudo code is, by language category.

**The one fact/formula you need:** Pseudo code is NOT a real language at all — informal algorithm description.

**Steps:**
1. It is not machine, high-level, or assembly language.
2. It mixes natural language with programming-like constructs.
3. None of the above → option 4.

**Trap:** Pseudo code LOOKS like code but is never compiled or executed — it is a design notation.

</details>

### 423. A program that converts a high-level language program to a set of instructions that can run on a computer is called a:

1. Compiler
2. Editor
3. Debugger
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Compiler

**What this question is asking:** Program that converts high-level language to runnable instructions.

**The one fact/formula you need:** COMPILER (cf. Q102, Q246).

**Steps:**
1. Editors and debuggers don't translate languages.
2. Whole-program high-level-to-machine conversion is compiling.
3. Compiler → option 1.

**Trap:** Editors (option 2) edit text; debuggers (option 3) find errors — neither translates.

</details>

### 424. Which of the following statements is not true about the FORTRAN language?

1. FORTRAN is a high-level language
2. A FORTRAN program, written for the IBM-PC, is totally different from a FORTRAN program written for execution on the SUN machine
3. FORTRAN is extensively used to write programs for performing scientific computations
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. A FORTRAN program, written for the IBM-PC, is totally different from a FORTRAN program written for execution on the SUN machine

**What this question is asking:** Which FORTRAN statement is NOT true.

**The one fact/formula you need:** FORTRAN is PORTABLE — an IBM-PC FORTRAN program is NOT totally different from a SUN one.

**Steps:**
1. FORTRAN IS high-level (option 1 true) and standard for scientific computing (option 3 true).
2. Portability means the same source compiles (with minor tweaks) anywhere — "totally different" is false.
3. The false statement → option 2.

**Trap:** High-level languages abstract hardware — the "totally different" claim breaks that promise.

</details>

### 425. The initial value of the semaphore that allows only one of the many processes to enter their critical section is:

1. 8
2. 1
3. 16
4. 0

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 1

**What this question is asking:** Semaphore initial value that admits only ONE process to the critical section.

**The one fact/formula you need:** A binary semaphore initialized to 1 = mutual exclusion (one in, others wait).

**Steps:**
1. P() decrements: with value 1, the first process passes (value becomes 0).
2. Every later P() finds 0 and blocks until V() restores it.
3. Initial value 1 → option 2.

**Trap:** 0 (option 4) would block EVERYONE forever; 8/16 (options 1, 3) would admit multiple processes.

</details>

### 426. The principles of structured programming forbid the use of:

1. WHILE-DO
2. IF-THEN-ELSE
3. GO TO
4. DO-WHILE

<details>

<summary>Show me the answer</summary>

**Answer:** 3. GO TO

**What this question is asking:** What structured programming forbids.

**The one fact/formula you need:** Structured programming FORBIDS GO TO statements.

**Steps:**
1. Only sequence, selection, and iteration are allowed.
2. WHILE-DO/IF-THEN-ELSE/DO-WHILE ARE the structured constructs.
3. GO TO → option 3.

**Trap:** The other options are the building blocks OF structured programming — goto is the banned spaghetti source.

</details>

### 427. Which of the following is necessary to work on a computer?

1. Compiler
2. Assembly
3. Operating system
4. Interpreter

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Operating system

**What this question is asking:** What is necessary to work on a computer.

**The one fact/formula you need:** The OPERATING SYSTEM is essential.

**Steps:**
1. Without an OS there is no boot, no device handling, no program execution environment (cf. Q91).
2. Compilers/assemblers/interpreters are tools that run ON the OS.
3. Operating system → option 3.

**Trap:** The translators are optional extras — the OS is the non-negotiable foundation.

</details>

### 428. Dividing a project into segments and smaller units in order to simplify the analysis, design, and programming efforts is known as:

1. Modular approach
2. Bottom-up approach
3. Top-down approach
4. Left-right approach

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Modular approach

**What this question is asking:** Dividing a project into segments/smaller units.

**The one fact/formula you need:** MODULAR APPROACH (cf. Q332).

**Steps:**
1. Top-down/bottom-up describe DEVELOPMENT ORDER, not division itself.
2. Breaking into modules simplifies analysis, design, programming.
3. Modular approach → option 1.

**Trap:** "Left-right" (option 4) is invented; the direction words describe sequencing, not decomposition.

</details>

### 429. The errors that can be pointed out by the compiler are:

1. Syntax errors
2. Logical errors
3. Semantic errors
4. Internal errors

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Syntax errors

**What this question is asking:** Errors a compiler can point out.

**The one fact/formula you need:** Compilers detect SYNTAX errors only (cf. Q152).

**Steps:**
1. Logic/semantic errors need testing — compilers cannot know intent.
2. Grammar violations are exactly what parsing catches.
3. Syntax errors → option 1.

**Trap:** Semantic errors (option 3) sound compiler-ish but meaning-checking is a human responsibility.

</details>

### 430. The dispatcher:

1. Actually schedules the tasks into the processor
2. Puts tasks in I/O wait
3. Is always small and simple
4. Never changes task priorities

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Actually schedules the tasks into the processor

**What this question is asking:** What the dispatcher does.

**The one fact/formula you need:** The dispatcher actually PLACES tasks onto the processor (cf. Q280).

**Steps:**
1. The scheduler SELECTS; the dispatcher PERFORMS the switch and start.
2. It doesn't put tasks in I/O wait or manage priorities.
3. Actually schedules tasks into the processor → option 1.

**Trap:** Scheduler-vs-dispatcher split: decision (scheduler) vs execution (dispatcher).

</details>

### 431. The SJF algorithm executes first the job:

1. That last entered the queue
2. The first entered the queue
3. That has been in the queue the longest
4. With the least processor needs

<details>

<summary>Show me the answer</summary>

**Answer:** 4. With the least processor needs

**What this question is asking:** Which job SJF executes first.

**The one fact/formula you need:** SJF runs the job with the LEAST PROCESSOR NEEDS (shortest burst).

**Steps:**
1. Arrival order is irrelevant — burst length decides.
2. Longest-waiting is aging, not SJF.
3. Least processor needs → option 4.

**Trap:** SJF optimizes average waiting (cf. Q67) precisely BECAUSE it picks the smallest jobs first.

</details>

### 432. Semaphores:

1. Synchronize critical resources to prevent deadlock
2. Synchronize critical resources to prevent contention
3. Are used to do I/O
4. Are used for memory management

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Synchronize critical resources to prevent deadlock

**What this question is asking:** What semaphores do.

**The one fact/formula you need:** Semaphores synchronize critical resources (the bank's framing: to prevent deadlock).

**Steps:**
1. P/V operations coordinate access to shared resources.
2. They are not I/O or memory-management tools.
3. Synchronize critical resources → option 1.

**Trap:** The bank pairs synchronization with deadlock prevention (option 1) over mere contention (option 2) — go with the keyed answer.

</details>

### 433. Fragmentation of the file system:

1. Occurs only if the file system is used improperly
2. Can always be prevented
3. Can be temporarily removed by compaction
4. Is a characteristic of all file systems

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Can be temporarily removed by compaction

**What this question is asking:** What is true about file-system fragmentation.

**The one fact/formula you need:** It can be TEMPORARILY REMOVED BY COMPACTION.

**Steps:**
1. Fragmentation is normal wear (option 4 too strong) and not always preventable (option 2 false).
2. Compaction reclaims contiguous space temporarily — files scatter again with use.
3. Temporarily removed by compaction → option 3.

**Trap:** "Temporarily" is the key word — compaction is a repair, not a permanent cure.

</details>

### 434. The command interpreter:

1. Is usually the primary user interface
2. Requires fixed format commands
3. Is menu driven
4. Is quite different from the SCL interpreter

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Is usually the primary user interface

**What this question is asking:** What the command interpreter is.

**The one fact/formula you need:** The command interpreter (shell) is USUALLY THE PRIMARY USER INTERFACE.

**Steps:**
1. Users type commands; the shell interprets them for the OS.
2. Commands are free-form (option 2 false); menu-driven (option 3) is optional.
3. Usually the primary user interface → option 1.

**Trap:** Mirror of Q331: ASSEMBLY is the mnemonic form of MACHINE language; the SHELL is the interface form of the OS.

</details>

### 435. A translator is best described as:

1. An application software
2. A hardware component
3. A system software
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. A system software

**What this question is asking:** What category a translator belongs to.

**The one fact/formula you need:** Translators (compilers/assemblers/interpreters) are SYSTEM SOFTWARE.

**Steps:**
1. They serve the programming environment, not user tasks.
2. Not hardware, not applications.
3. System software → option 3.

**Trap:** Translators sit in the systems-software family (cf. Q104) — applications run ON what translators produce.

</details>

### 436. The part of the machine-level instruction, which tells the central processor what has to be done, is:

1. Operation code
2. Locator
3. Address
4. Flip-flop

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Operation code

**What this question is asking:** Which instruction part tells the CPU what to do.

**The one fact/formula you need:** The OPERATION CODE (opcode) specifies the operation.

**Steps:**
1. An instruction = opcode (what) + operands (where).
2. Addresses locate data; the opcode names the action.
3. Operation code → option 1.

**Trap:** "Address" (option 3) answers WHERE, not WHAT — the question asks for the action field.

</details>

### 437. Which of the following instruction steps would be written within the diamond-shaped box of a flowchart?

1. S = B - C
2. PRINT A
3. IS A < 10
4. DATA X, 4, Z

<details>

<summary>Show me the answer</summary>

**Answer:** 3. IS A < 10

**What this question is asking:** What goes inside a flowchart's diamond.

**The one fact/formula you need:** Diamonds are DECISIONS — conditions like "IS A < 10".

**Steps:**
1. Rectangles process (S = B - C, PRINT A); diamonds test.
2. Only option 3 is a condition with a yes/no outcome.
3. IS A < 10 → option 3.

**Trap:** Diamond = decision shape — anything that is not a question does not belong there.

</details>

### 438. Block caches or buffer caches are used:

1. To improve disk performance
2. To handle interrupts
3. To increase the capacity of the main memory
4. To speed up main memory read operation

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To improve disk performance

**What this question is asking:** What block/buffer caches are for.

**The one fact/formula you need:** Block caches IMPROVE DISK PERFORMANCE (hot disk blocks kept in memory).

**Steps:**
1. Repeatedly-read disk blocks stay cached — fewer slow disk reads.
2. They don't handle interrupts or expand main memory.
3. Improve disk performance → option 1.

**Trap:** Caching speeds DISK access patterns — main memory reads (option 4) are already fast.

</details>

### 439. To avoid the race condition, the maximum number of processes that may be simultaneously inside their critical section is:

1. 8
2. 1
3. 16
4. 0

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 1

**What this question is asking:** Maximum processes simultaneously in the critical section (race-condition avoidance).

**The one fact/formula you need:** ONE (cf. Q288) — mutual exclusion is definitional.

**Steps:**
1. Two concurrent actors on shared data cause races.
2. The critical-section rule: exactly one at a time.
3. 1 → option 2.

**Trap:** 0 (option 4) would mean NOBODY can enter — the limit is one, not zero.

</details>

### 440. What is the initial value of the semaphore to allow only one of the many processes to enter their critical section?

1. 8
2. 1
3. 16
4. 0

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 1

**What this question is asking:** Semaphore initial value that admits only ONE process to the critical section.

**The one fact/formula you need:** A binary semaphore initialized to 1 = mutual exclusion (one in, others wait).

**Steps:**
1. P() decrements: with value 1, the first process passes (value becomes 0).
2. Every later P() finds 0 and blocks until V() restores it.
3. Initial value 1 → option 2.

**Trap:** 0 (option 4) would block EVERYONE forever; 8/16 (options 1, 3) would admit multiple processes.

</details>

### 441. Which technique stores a program on disk and then transfers the program into main storage as and when they are needed, is known as:

1. Spooling
2. Thrashing
3. Swapping
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Swapping

**What this question is asking:** Technique that stores a program on disk and brings it into main storage as needed.

**The one fact/formula you need:** SWAPPING: processes live on disk and are moved into main memory when needed (medium-term scheduling).

**Steps:**
1. The program is not permanently resident — it sits on disk.
2. The system transfers it into main storage when it is needed.
3. That back-and-forth movement is swapping.
4. Swapping → option 3.

**Trap:** Dynamic loading (Q482/Q517) fetches individual ROUTINES on call — this question describes whole-PROGRAM movement, which the bank keys as swapping.

</details>

### 442. Which of the following is not true about the description of a decision table?

1. A decision table is easy to modify
2. A decision table is directly understood by the computer
3. A decision table is easy to understand
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. A decision table is directly understood by the computer

**What this question is asking:** Which claim about a decision table is NOT true.

**The one fact/formula you need:** A decision table is a HUMAN design tool — the computer never reads it directly.

**Steps:**
1. It IS easy to modify and easy to understand (options 1, 3 true).
2. The computer does not execute decision tables — programmers turn them into code.
3. The false claim → option 2.

**Trap:** Decision tables look machine-ish (tabular logic) but they are documentation for humans.

</details>

### 443. The memory allocation scheme subject to ‘external’ fragmentation is:

1. Segmentation
2. Pure demand paging
3. Swapping
4. Multiple contiguous fixed partitions

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Segmentation

**What this question is asking:** Which memory-allocation scheme suffers from EXTERNAL fragmentation.

**The one fact/formula you need:** EXTERNAL fragmentation = variable-sized allocations leave scattered free gaps; segmentation is the classic sufferer.

**Steps:**
1. Variable-size segments are allocated/deallocated freely, leaving unusable small gaps.
2. Paging's fixed frames only cause INTERNAL fragmentation, not external.
3. Segmentation → option 1.

**Trap:** Paging = internal fragmentation; segmentation = external fragmentation — the pair is memorized together.

</details>

### 444. The advantage of a command processor running only built-in commands is:

1. Flexibility to the users in running lists of commands by simply collecting them in named batch command files
2. The command set being common across different hardware configurations
3. Users can create system programs and run them as commands
4. The processing is much faster than would otherwise be the case when user-defined commands are used

<details>

<summary>Show me the answer</summary>

**Answer:** 2. The command set being common across different hardware configurations

**What this question is asking:** Advantage of a command processor running only built-in commands.

**The one fact/formula you need:** Built-in commands are part of the shell itself — the SAME command set works across hardware configurations.

**Steps:**
1. No external files to install, so availability is uniform.
2. Batch command files (option 1) and user-created commands (option 3) need user-defined commands.
3. Speed (option 4) is not the keyed benefit.
4. Common command set across hardware → option 2.

**Trap:** The advantage is CONSISTENCY/PORTABILITY of the command set, not speed or user scripting.

</details>

### 445. Which of the following is not true about memory management?

1. Virtual memory is used only in multiuser systems
2. Segmentation suffers from external fragmentation
3. Paging suffers from internal fragmentation
4. Segmented memory can be paged

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Virtual memory is used only in multiuser systems

**What this question is asking:** Which statement about memory management is NOT true.

**The one fact/formula you need:** Virtual memory is used in BOTH single-user and multi-user systems.

**Steps:**
1. Segmentation does suffer external fragmentation (option 2 true).
2. Paging does suffer internal fragmentation (option 3 true); segmented memory can be paged (option 4 true).
3. The "only multiuser systems" restriction is false.
4. Virtual memory used only in multiuser systems → option 1.

**Trap:** Any PC with virtual memory proves option 1 wrong — single machines use it too.

</details>

### 446. In which way(s) can a macro processor for assembly language be implemented?

1. Independent two-pass processor
2. Independent one-pass processor
3. Processor incorporated into pass 1 of a standard two-pass assembler
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Ways a macro processor for assembly language can be implemented.

**The one fact/formula you need:** A macro processor can stand ALONE (one-pass or two-pass) or be built INTO the assembler.

**Steps:**
1. Independent two-pass processor: expand macros, then assemble.
2. Independent one-pass processor: expand as it assembles.
3. Integrated version rides inside pass 1 of a standard two-pass assembler.
4. All of the above → option 4.

**Trap:** Every listed implementation is legitimate — no exclusion applies.

</details>

### 447. The disadvantage of “Compile and GO” loading scheme is (are):

1. A portion of memory is wasted because the core occupied by the assembler is unavailable to the object program
2. It is necessary to retranslate the user’s program deck every time it is run
3. It is very difficult to handle multiple segments, especially if the source programs are in different languages, and to produce orderly modular programs
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Disadvantages of the "Compile and GO" loading scheme.

**The one fact/formula you need:** Compile-and-go keeps the assembler resident with the program — wasting memory, forcing retranslation every run, and handling multi-segment work poorly.

**Steps:**
1. The assembler's memory is unavailable to the object program.
2. No saved object code means retranslating the deck every time it runs.
3. Multiple segments in different languages are awkward to manage.
4. All of the above → option 4.

**Trap:** All three are standard textbook drawbacks of compile-and-go — the scheme saves no object code.

</details>

### 448. In analyzing the compilation of a PL/I program, the term “syntax analysis” is associated with:

1. Recognition of basic syntactic constructs through reductions
2. Recognition of basic elements and creation of uniform symbols
3. Creation of more optional matrix
4. Use of macro processor to produce more optimal assembly code

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Recognition of basic syntactic constructs through reductions

**What this question is asking:** What "syntax analysis" means in PL/I compilation analysis.

**The one fact/formula you need:** Syntax analysis = recognizing STRUCTURES (constructs) through reductions of the token stream.

**Steps:**
1. Reductions collapse token sequences into syntactic constructs.
2. Recognition of basic elements + uniform symbols is LEXICAL analysis (cf. Q236).
3. The "optimal matrix" belongs to machine-independent optimization (cf. Q237).
4. Recognition of constructs through reductions → option 1.

**Trap:** The lexical/syntax split keeps coming back — elements first, constructs next.

</details>

### 449. Uniform Symbols Table:

1. Contains all constants in the program
2. A permanent table of decision rules in the form of patterns for matching with the uniform symbol table to discover syntactic structure
3. Consists of a full or partial list of the tokens as they appear in the program, created by lexical analysis and used for syntax analysis and interpretation
4. A permanent table which lists all keywords and special symbols of the language in symbolic form

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Consists of a full or partial list of the tokens as they appear in the program, created by lexical analysis and used for syntax analysis and interpretation

**What this question is asking:** What the uniform symbols table contains.

**The one fact/formula you need:** It holds the TOKENS produced by lexical analysis, feeding syntax analysis.

**Steps:**
1. Constants live in the literal table (option 1); keywords in the terminal table (option 4).
2. Decision-rule patterns (option 2) are not this table.
3. Tokens as they appear in the program, created by lexical analysis, used by syntax analysis.
4. → option 3.

**Trap:** "Uniform symbols" = normalized TOKENS — the lexical-analyzer's output stream.

</details>

### 450. The function(s) of the scheduler is (are):

1. It selects which ready process is to be run next
2. It specifies the time slice
3. It is waiting for an event to occur before continuing execution
4. Both A and B

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Both A and B

**What this question is asking:** Functions of the scheduler.

**The one fact/formula you need:** The scheduler SELECTS the next ready process and (in time-sharing) sets the time slice.

**Steps:**
1. Selection of the next process is the core function.
2. Specifying the time slice is also a scheduler decision.
3. Waiting for an event (option 3) is a process STATE, not a scheduler function.
4. Both A and B → option 4.

**Trap:** The actual CPU handover belongs to the dispatcher — the scheduler only DECIDES.

</details>

### 451. The function(s) of the file system is (are):

1. To provide complete file naming freedom to the users and to permit controlled sharing of files
2. To provide for long and short-term storage of files with appropriate economic tradeoffs
3. To provide security against loss of information due to system failure
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Functions of the file system.

**The one fact/formula you need:** File systems provide naming + controlled sharing, economical long/short-term storage, and failure protection.

**Steps:**
1. Naming freedom and sharing control are core services.
2. Storage tradeoffs (fast vs archival) are managed by the file system.
3. Protection against loss from system failure is included.
4. All of the above → option 4.

**Trap:** Each option is a real file-system responsibility — none is excluded.

</details>

### 452. Moving a process from main memory to disk is called:

1. Scheduling
2. Swapping
3. Caching
4. Spooling

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Swapping

**What this question is asking:** Name for moving a process from main memory to disk.

**The one fact/formula you need:** SWAPPING: processes move between main memory and disk to free memory.

**Steps:**
1. Scheduling (option 1) decides WHO runs; this question is about MOVEMENT.
2. Caching (option 3) keeps hot data in memory; spooling (option 4) queues I/O jobs.
3. Memory-to-disk process movement is swapping.
4. Swapping → option 2.

**Trap:** Same family as Q441 — swapping is the movement; scheduling is the decision.

</details>

### 453. In order to allow only one process to enter its critical section, binary semaphores are initialized to:

1. 0
2. 1
3. 2
4. 3

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 1

**What this question is asking:** Initial value of a binary semaphore that admits only one process to the critical section.

**The one fact/formula you need:** Binary semaphore initialized to 1 = mutual exclusion.

**Steps:**
1. Value 1: the first P() passes (value drops to 0).
2. Every later P() sees 0 and waits until V() restores 1.
3. Initialized to 1 → option 2.

**Trap:** 0 (option 1) blocks EVERYONE forever; 2 or 3 (options 3-4) would admit multiple processes.

</details>

### 454. The state transition initiated by the user process itself in an operating system is:

1. Block
2. Wake up
3. Dispatch
4. Timer run out

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Block

**What this question is asking:** Which state transition is initiated by the user PROCESS itself.

**The one fact/formula you need:** BLOCK (running → blocked) is self-initiated: the process requests I/O or waits for an event.

**Steps:**
1. Wake-up and dispatch are done by the SYSTEM/another process.
2. Timer run-out is an interrupt — external.
3. Only blocking is the process's own decision.
4. Block → option 1.

**Trap:** "Wake up" (option 2) looks self-serving but is triggered externally when the awaited event completes.

</details>

### 455. Which of the following terms refers to the degree to which data in a database system are accurate and correct?

1. Data security
2. Data independence
3. Data validity
4. Data integrity

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Data integrity

**What this question is asking:** The term for accuracy and correctness of database data.

**The one fact/formula you need:** DATA INTEGRITY: data is accurate and consistent.

**Steps:**
1. Security protects against unauthorized access; independence decouples schemas.
2. Accuracy/correctness of the data itself is integrity.
3. Data integrity → option 4.

**Trap:** "Data validity" (option 3) sounds close but the standard DB term is INTEGRITY.

</details>

### 456. The total time to prepare a disk drive mechanism for a block of data to be read from it is:

1. Latency
2. Latency plus transmission time
3. Latency plus seek time
4. Latency plus seek time plus transmission time

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Latency plus seek time

**What this question is asking:** Total time to PREPARE a disk for reading a block.

**The one fact/formula you need:** Preparation = SEEK time (arm to track) + LATENCY (rotation to sector); transmission comes AFTER preparation.

**Steps:**
1. Seeking positions the arm; latency positions the sector.
2. Only once both are done does data transfer begin.
3. Latency plus seek time → option 3.

**Trap:** Option 4 includes transmission — but transmission is the READ itself, not the preparation.

</details>

### 457. The paging rate:

1. Should never be greater than 100 per second
2. Is greater for large programs
3. Is the number of I/O interrupts each second
4. Increases as the number of page faults increases

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Increases as the number of page faults increases

**What this question is asking:** What the paging rate tracks.

**The one fact/formula you need:** Paging rate rises with the number of PAGE FAULTS — each fault brings a page in.

**Steps:**
1. There is no fixed cap like 100/second (option 1 false).
2. Large programs are not inherently higher (option 2 false).
3. It is not the I/O interrupt count (option 3).
4. Increases as page faults increase → option 4.

**Trap:** Paging rate and fault count move together — that link is the whole point.

</details>

### 458. Thrashing:

1. Is a natural consequence of virtual memory systems
2. Can always be avoided by swapping
3. Always occurs on large computers
4. Can be caused by poor paging algorithms

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Can be caused by poor paging algorithms

**What this question is asking:** What is true about thrashing.

**The one fact/formula you need:** Thrashing CAN BE CAUSED BY POOR PAGING ALGORITHMS (evicting pages the process needs soon).

**Steps:**
1. Swapping does not ALWAYS avoid it (option 2) — it is often the cause.
2. It does not always occur on large computers (option 3).
3. Poor algorithms (or too little memory) drive the fault-storm behavior.
4. Can be caused by poor paging algorithms → option 4.

**Trap:** "Natural consequence of virtual memory" (option 1) is defensible in general, but the bank keys option 4 here — pick the stated cause.

</details>

### 459. The computational technique used to compute the disk storage address of individual records is called:

1. Bubble memory
2. Dynamic reallocation
3. Key fielding
4. Hashing

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Hashing

**What this question is asking:** Technique that computes the disk address of individual records.

**The one fact/formula you need:** HASHING: apply a hash function to the record's key to compute its address directly.

**Steps:**
1. Bubble memory (option 1) is storage hardware, unrelated.
2. Dynamic reallocation (option 2) and key fielding (option 3) are not address-computation techniques.
3. The key-to-address mapping is hashing.
4. Hashing → option 4.

**Trap:** Hashing gives O(1)-style direct access — the reason hashed files are fast for single-record lookups.

</details>

### 460. Capacity planning:

1. Requires detailed system performance information
2. Is independent of the operating system
3. Does not depend on the monitoring tools available
4. Is not needed in small installations

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Requires detailed system performance information

**What this question is asking:** What characterizes capacity planning.

**The one fact/formula you need:** Capacity planning REQUIRES DETAILED SYSTEM PERFORMANCE INFORMATION.

**Steps:**
1. You cannot plan capacity without measured performance data.
2. It is NOT independent of the OS (option 2) and DEPENDS on monitoring tools (option 3).
3. Small installations need it too (option 4).
4. Requires detailed performance information → option 1.

**Trap:** Planning without data is guessing — monitoring feeds every capacity decision.

</details>

### 461. In a multiprogramming system, a set of processes is deadlocked if each process in the set is waiting for an event to occur that can be initiated only by another process in the set. Which of the following is not one of the four conditions that are necessary for deadlock to occur?

1. Non-preemption
2. Partial assignment of resources
3. Process suspension
4. Circular wait

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Process suspension

**What this question is asking:** Which is NOT one of the four necessary deadlock conditions.

**The one fact/formula you need:** The Coffman conditions: mutual exclusion, HOLD AND WAIT, no preemption, circular wait.

**Steps:**
1. Non-preemption (option 1) and circular wait (option 4) ARE conditions.
2. Partial assignment of resources (option 2) is the bank's phrasing of hold-and-wait.
3. "Process suspension" is not among the four.
4. Process suspension → option 3.

**Trap:** The four conditions must ALL hold simultaneously — breaking any one prevents deadlock.

</details>

### 462. Belady's anomaly occurs in:

1. Optimal replacement
2. LRU
3. FIFO
4. Both in FIFO and LRU

<details>

<summary>Show me the answer</summary>

**Answer:** 3. FIFO

**What this question is asking:** Which algorithm Belady's anomaly occurs in.

**The one fact/formula you need:** Belady's anomaly (more frames → MORE faults) is a FIFO property.

**Steps:**
1. Optimal (option 1) and LRU (option 2) never suffer it — they are stack-algorithm family.
2. FIFO can discard a soon-needed page when frames are added.
3. FIFO → option 3.

**Trap:** Same fact as Q69/Q404 — FIFO is the anomaly's home; option 4 wrongly implicates LRU too.

</details>

### 463. The CPU, after receiving an interrupt from an I/O device:

1. Halts for a predetermined time
2. Hands over control of the address bus and data bus to the interrupting device
3. Branches off to the interrupt service routine immediately
4. Branches off to the interrupt service routine after completion of the current instruction

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Branches off to the interrupt service routine after completion of the current instruction

**What this question is asking:** What the CPU does after receiving an I/O interrupt.

**The one fact/formula you need:** The CPU finishes the CURRENT INSTRUCTION first, then branches to the interrupt service routine.

**Steps:**
1. It does not halt for a fixed time (option 1).
2. Handing over buses (option 2) is DMA behavior, not interrupt handling.
3. Branching IMMEDIATELY (option 3) would corrupt mid-instruction state.
4. Branch to ISR after the current instruction completes → option 4.

**Trap:** Interrupts are honored at instruction boundaries — atomicity of the current instruction is preserved.

</details>

### 464. Which of the following is not a characteristic of a daisy chaining priority control scheme?

1. Priority is programmable
2. It is relatively easy to add more devices to the chain
3. The failure of one device may affect other devices on the chain
4. The number of control lines is independent of the number of devices on the chain

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Priority is programmable

**What this question is asking:** Which is NOT a characteristic of daisy-chaining priority control.

**The one fact/formula you need:** In daisy chaining, priority is FIXED BY PHYSICAL POSITION in the chain — not programmable.

**Steps:**
1. Adding devices is easy (option 2 true); one device's failure can block the chain (option 3 true).
2. Control lines stay few regardless of device count (option 4 true).
3. Priority is NOT programmable — it is wiring order.
4. Priority is programmable → option 1.

**Trap:** The chain's order IS the priority — changing it means rewiring, not programming.

</details>

### 465. An example of a system development program is:

1. Operating system
2. Database management systems
3. Performance monitors
4. Language translators

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Language translators

**What this question is asking:** Which is an example of a system development program.

**The one fact/formula you need:** LANGUAGE TRANSLATORS (compilers, assemblers, interpreters) are system development programs.

**Steps:**
1. The OS (option 1) and DBMS (option 2) are system/platform software, not development tools.
2. Performance monitors (option 3) are analysis utilities.
3. Translators BUILD programs from source.
4. Language translators → option 4.

**Trap:** Development programs TURN SOURCE into runnable code — monitors and platforms do other jobs.

</details>

### 466. Which of the following is not a part of the operating system?

1. Supervisor
2. Job-control program
3. Performance monitor
4. Input/output control program

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Performance monitor

**What this question is asking:** Which item is NOT part of the operating system.

**The one fact/formula you need:** A performance monitor is a UTILITY — supervisor, JCP, and I/O control are core OS components.

**Steps:**
1. The supervisor and job-control program are OS internals.
2. The I/O control program mediates devices — also OS.
3. Performance monitoring is an add-on utility tool.
4. Performance monitor → option 3.

**Trap:** Performance monitors SOUND core but are utilities installed alongside the OS.

</details>

### 467. If special forms are needed for printing the output, the programmer specifies these through:

1. JCL
2. Utility programs
3. IPL
4. Load modules

<details>

<summary>Show me the answer</summary>

**Answer:** 1. JCL

**What this question is asking:** How a programmer specifies special output-printing forms.

**The one fact/formula you need:** JCL: job control statements carry output requirements (forms, destinations).

**Steps:**
1. Print formatting is declared to the system, not hardcoded in the program (in the batch model).
2. Utility programs and IPL serve other purposes.
3. JCL → option 1.

**Trap:** Same tool as Q299 — JCL covers both job boundaries AND output specifications.

</details>

### 468. Which of the following is not an advantage of multiprogramming?

1. Increased throughput
2. Shorter response time
3. Decreased operating system overhead
4. Ability to assign priorities to jobs

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Decreased operating system overhead

**What this question is asking:** Which is NOT an advantage of multiprogramming.

**The one fact/formula you need:** Multiprogramming INCREASES operating-system overhead (context switching, process management).

**Steps:**
1. Increased throughput and shorter response times are real advantages.
2. Priority assignment is supported — also real.
3. OS overhead goes UP, not down — the claimed decrease is false.
4. Decreased operating system overhead → option 3.

**Trap:** The false claim is about overhead DIRECTION — more resident programs means more management work.

</details>

### 469. The problem of thrashing is affected significantly by:

1. Program structure
2. Primary-storage size
3. Program size
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Program structure

**What this question is asking:** What significantly affects the problem of thrashing.

**The one fact/formula you need:** Thrashing is driven mainly by PROGRAM STRUCTURE — its locality of reference decides how many frames a process truly needs.

**Steps:**
1. Poor locality (spread-out access pattern) forces constant page misses.
2. Storage size and program size matter, but the bank keys the structural cause here.
3. Program structure → option 1.

**Trap:** Compare Q275, whose "all of the above" key includes storage/program size — same concept, different keyed option set.

</details>

### 470. Logical extension of multiprogramming of operating system is:

1. Time sharing
2. Single programming
3. Multi-tasking
4. Both (A) and (B)

> ⚠️ **BROKEN QUESTION — do not memorize the answer.** Time sharing is the textbook logical extension of multiprogramming; single programming is the OPPOSITE of multiprogramming and cannot be an extension, so the printed key ("both (A) and (B)", option 4) is wrong. Concept tested: **time sharing = logical extension of multiprogramming**. Exam tactic: answer time sharing (option 1) on similar questions rather than the broken pairing.

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Both (A) and (B)

**What this question is asking:** What is the logical extension of multiprogramming.

**The one fact/formula you need:** TIME SHARING is the textbook logical extension of multiprogramming (interactive CPU sharing).

**Steps:**
1. Multiprogramming keeps several jobs resident; time sharing extends that with rapid switching for interactivity.
2. Single programming (option 2) is the OPPOSITE of multiprogramming — it cannot be an extension.
3. The printed key says "both (A) and (B)" (option 4), which wrongly includes single programming — the KEY IS BROKEN; see the ⚠️ note above.

**Trap:** Do not memorize option 4 — the standard answer is time sharing (option 1); the key's pairing is defective.

</details>

### 471. Under multiprogramming, turnaround time for short jobs is usually...... and that for long jobs is slightly......

1. Lengthened; shortened
2. Shortened; shortened
3. Shortened; lengthened
4. Shortened; unchanged

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Shortened; lengthened

**What this question is asking:** Multiprogramming's effect on turnaround time for short vs long jobs.

**The one fact/formula you need:** Short jobs get SHORTER turnaround; long jobs get slightly LONGER (they share the CPU with others).

**Steps:**
1. With several programs resident, a short job finishes quickly despite switching.
2. Long jobs accumulate waiting behind others — slight lengthening.
3. Shortened; lengthened → option 3.

**Trap:** Long jobs are not dramatically worse — "slightly lengthened" is the keyed nuance.

</details>

### 472. Remote computing service involves the use of time-sharing and......

1. Multiprocessing
2. Batch processing
3. Interactive processing
4. Real-time processing

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Real-time processing

**What this question is asking:** Remote computing service combines time sharing with what.

**The one fact/formula you need:** The bank's printed key for THIS question is real-time processing.

**Steps:**
1. Remote services pair interactive timesharing sessions with responsive, deadline-aware processing.
2. The printed key here is real-time processing → option 4.
3. Note the inconsistency: Q277 (same concept) keyed batch processing — follow each question's own printed key.

**Trap:** The bank keys this fact TWO WAYS (batch at Q277, real-time at Q472) — never argue from one to override the other.

</details>

### 473. Under which circumstances the scheduling scheme is non-preemptive:

1. When a process switches from running to waiting state, when a process terminates
2. When a process switches from waiting to the ready state
3. When a process switches from waiting to the ready state
4. Both (A) and (B)

<details>

<summary>Show me the answer</summary>

**Answer:** 1. When a process switches from running to waiting state, when a process terminates

**What this question is asking:** When is scheduling NON-preemptive.

**The one fact/formula you need:** Non-preemptive = the process RELEASES the CPU voluntarily (switch to waiting, or terminate).

**Steps:**
1. Running → waiting and termination are voluntary releases — the CPU is never stolen.
2. Waiting → ready (options 2-3) involves no CPU allocation at all.
3. Running → waiting plus termination → option 1.

**Trap:** The mirror of Q474: voluntary release = non-preemptive; forced removal = preemptive.

</details>

### 474. Under which circumstances the scheduling scheme is preemptive:

1. When a process switches from running to waiting state
2. When a process switches from running to the ready state
3. When a process switches from waiting to the ready state
4. Both (B) and (C)

> ⚠️ **BROKEN QUESTION — do not memorize the answer.** Preemption occurs only when the OS forcibly removes the CPU from a RUNNING process (running → ready, e.g. quantum expiry); waiting → ready involves no CPU at all, so the printed key ("both (B) and (C)", option 4) is wrong. Concept tested: **preemptive switch = running → ready**. Exam tactic: answer running → ready (option 2) on similar questions.

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Both (B) and (C)

**What this question is asking:** Under which circumstance the scheduling scheme is PREEMPTIVE.

**The one fact/formula you need:** Preemption = the OS forcibly takes the CPU from a RUNNING process — that is running → ready.

**Steps:**
1. Running → waiting (option 1) is voluntary — not preemption.
2. Running → ready happens when the quantum expires or a higher-priority process arrives — THAT is preemption.
3. Waiting → ready (option 3) involves no CPU at all.
4. The printed key says "both (B) and (C)" (option 4), but only (B) is the preemption circumstance — the KEY IS BROKEN; see the ⚠️ note above.

**Trap:** Do not memorize option 4 — the verifiable circumstance is running → ready (option 2); the key wrongly adds waiting → ready.

</details>

### 475. ......gives control of the CPU to the process selected by the short-term scheduler.

1. Long-term scheduler
2. Dispatcher
3. Medium-term scheduler
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Dispatcher

**What this question is asking:** What gives the CPU to the process chosen by the short-term scheduler.

**The one fact/formula you need:** The DISPATCHER performs the handover the short-term scheduler decides.

**Steps:**
1. The short-term scheduler SELECTS; someone must EXECUTE the switch.
2. The dispatcher context-switches and starts the chosen process.
3. Long-term (option 1) and medium-term (option 3) schedulers admit/swap processes — different layers.
4. Dispatcher → option 2.

**Trap:** Scheduler DECIDES, dispatcher DISPATCHES — the classic split (cf. Q280, Q430).

</details>

### 476. Which of the following are the functions of the dispatcher?

1. Swapping
2. Jumping to the proper location in the user program to restart that program
3. Scheduling
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Jumping to the proper location in the user program to restart that program

**What this question is asking:** Which is a function of the dispatcher.

**The one fact/formula you need:** The dispatcher JUMPS to the proper location in the user program to restart it (after restoring state).

**Steps:**
1. Swapping (option 1) is the medium-term scheduler's work.
2. Scheduling (option 3) is the SELECTOR's decision — the dispatcher acts on it.
3. The dispatcher restores registers and jumps to the resume point.
4. Jumping to the proper location to restart → option 2.

**Trap:** Dispatcher = the ACTUATOR of scheduling: save old state, load new state, jump to restart address.

</details>

### 477. Which of the following are CPU scheduling criteria?

1. CPU utilization
2. Dispatcher latency
3. Waiting time
4. Both (A) and (B)

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Both (A) and (B)

**What this question is asking:** Which options are CPU scheduling criteria.

**The one fact/formula you need:** The standard criteria are CPU utilization, throughput, turnaround time, WAITING TIME, and response time — "dispatcher latency" is not among them.

**Steps:**
1. CPU utilization (option 1) is a genuine criterion; waiting time (option 3) is too.
2. Dispatcher latency (option 2) is not a standard scheduling criterion.
3. The printed key says "both (A) and (B)" (option 4), pairing utilization with the non-standard item — the bank's odd key; follow it on this question.

**Trap:** If a similar question appears, answer from the standard five criteria — waiting time beats dispatcher latency every time.

</details>

### 478. Which of the following is true for the algorithms for allocating regions of contiguous memory?

1. First-fit
2. Best-fit
3. Next-fit
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Which algorithms allocate regions of contiguous memory.

**The one fact/formula you need:** First-fit, best-fit, and next-fit are ALL contiguous-allocation strategies.

**Steps:**
1. First fit scans from the start for the first hole big enough.
2. Best fit picks the smallest hole that fits; next fit continues from the last allocation.
3. All three are legitimate region-allocation algorithms.
4. All of the above → option 4.

**Trap:** These three differ only in SEARCH order — the allocation decision itself is the same.

</details>

### 479. The first-fit algorithm for allocating regions of contiguous memory does......

1. Scan memory region list from start for first fit
2. Scan memory region list from point of last allocation to next
3. Tends to leave small unusable regions, and slower due to requirement of searching the entire list
4. There is no such algorithm

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Scan memory region list from start for first fit

**What this question is asking:** What the first-fit algorithm does.

**The one fact/formula you need:** FIRST FIT scans the region list FROM THE START for the first hole big enough.

**Steps:**
1. Scanning from the last allocation point (option 2) is NEXT fit.
2. Small unusable leftovers with full-list searches (option 3) misdescribes it — first fit stops early.
3. Scan from start for first fit → option 1.

**Trap:** First fit is the FASTEST strategy precisely because it stops at the first success.

</details>

### 480. The best-fit algorithm for allocating regions of contiguous memory does......

1. Scan memory regions from start for first fit
2. Pick the closest free region in the entire list
3. There is no such algorithm
4. Find the worst fit in the entire list

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Pick the closest free region in the entire list

**What this question is asking:** What the best-fit algorithm does.

**The one fact/formula you need:** BEST FIT picks the CLOSEST (smallest sufficient) free region in the whole list.

**Steps:**
1. Scanning from the start for the first fit (option 1) is first fit — not this.
2. "Worst fit" (option 4) takes the LARGEST hole; the algorithm obviously exists (option 3 false).
3. Smallest sufficient region = closest fit.
4. Pick the closest free region → option 2.

**Trap:** Best fit's "best" = least leftover space, and it must check the ENTIRE list.

</details>

### 481. Which of the following are scheduling algorithms:

1. First come first serve
2. Priority scheduling
3. Shortest job first
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Which are scheduling algorithms.

**The one fact/formula you need:** FCFS, priority scheduling, and shortest-job-first are ALL classic CPU scheduling algorithms.

**Steps:**
1. FCFS serves in arrival order; SJF by shortest burst; priority by rank.
2. None of them is excluded by the question.
3. All of the above → option 4.

**Trap:** All three appear in every textbook scheduling chapter — no traps here.

</details>

### 482. Routine is not loaded until it is called. All routines are kept on disk in a reloadable load format. The main program is loaded into memory & is executed. This type of loading is called ______.

1. Static loading
2. Dynamic linking
3. Dynamic loading
4. Overlays

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Dynamic loading

**What this question is asking:** Loading scheme where a routine is not loaded until it is called (routines kept on disk meanwhile).

**The one fact/formula you need:** DYNAMIC LOADING: routines load into memory only at the moment they are called.

**Steps:**
1. The main program is loaded and runs; other routines wait on disk.
2. When a routine is called, only that routine is brought in.
3. This keeps memory usage minimal.
4. Dynamic loading → option 3.

**Trap:** Dynamic LINKING (option 2) resolves references at run time; overlays (option 4) are programmer-managed swaps — here the loader fetches on call.

</details>

### 483. Which of the following is crucial time while accessing data on the disk?

1. Seek time
2. Transmission time
3. Rotational time
4. Waiting time

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Seek time

**What this question is asking:** Which is a crucial time when accessing data on disk.

**The one fact/formula you need:** SEEK TIME (arm movement to the track) dominates disk access cost.

**Steps:**
1. Transmission (option 2) and rotation (option 3) are real components, but seek dominates.
2. Waiting time (option 4) is queueing, not device mechanics.
3. Seek time → option 1.

**Trap:** Seek time is WHY disk scheduling algorithms (FCFS/SSTF/etc.) exist — minimizing seeks is their goal.

</details>

### 484. The host repeatedly checks if the controller is busy until it is not. It is in a loop that status register’s busy bit becomes clear. This is called ______and a mechanism for the hardware controller to notify the CPU that it is ready is called ______.

1. Interrupt and Polling
2. Polling and Interrupt
3. Polling and Spooling
4. Deadlock and Starvation

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Polling and Interrupt

**What this question is asking:** The busy-bit checking loop is called what, and the controller's CPU-notification mechanism is called what.

**The one fact/formula you need:** Repeated status checking = POLLING; hardware notifying the CPU when ready = INTERRUPT.

**Steps:**
1. The host looping on the busy bit is polling (cf. Q390).
2. The ready-notification mechanism is the interrupt.
3. Order matters: polling first, interrupt second.
4. Polling and interrupt → option 2.

**Trap:** Option 1 reverses the order — read which blank comes first in the stem.

</details>

### 485. Unix Operating System is an ______.

1. Time Sharing Operating System
2. Multi-tasking Operating System
3. Multi-User Operating Systems
4. All of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the Above

**What this question is asking:** What kind of operating system Unix is.

**The one fact/formula you need:** Unix is time-sharing, multi-tasking, AND multi-user — all at once.

**Steps:**
1. Many users run simultaneously (multi-user).
2. Many tasks per user run concurrently (multi-tasking).
3. CPU time is shared rapidly among them (time-sharing).
4. All of the above → option 4.

**Trap:** Unix earns every label in the list — none is excluded.

</details>

### 486. Which of the following memory allocation scheme suffers from External fragmentation?

1. Segmentation
2. Swapping
3. Pure demand paging
4. Paging

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Segmentation

**What this question is asking:** Which memory-allocation scheme suffers from EXTERNAL fragmentation.

**The one fact/formula you need:** EXTERNAL fragmentation = variable-sized allocations leave scattered free gaps; segmentation is the classic sufferer.

**Steps:**
1. Variable-size segments are allocated/deallocated freely, leaving unusable small gaps.
2. Paging's fixed frames only cause INTERNAL fragmentation, not external.
3. Segmentation → option 1.

**Trap:** Paging = internal fragmentation; segmentation = external fragmentation — the pair is memorized together.

</details>

### 487. Information about a process is maintained in a ______.

1. Stack
2. Process Control Block
3. Translation Look aside Buffer
4. Program Control Block

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Process Control Block

**What this question is asking:** Where information about a process is maintained.

**The one fact/formula you need:** The PROCESS CONTROL BLOCK (PCB) holds all process information.

**Steps:**
1. The stack (option 1) holds one process's call frames — not all process info.
2. The TLB (option 3) caches address translations.
3. "Program control block" (option 4) is a decoy name.
4. Process Control Block → option 2.

**Trap:** PCB is THE per-process record: state, program counter, registers, memory limits, open files.

</details>

### 488. Distributed OS works on the ______principle.

1. File Foundation
2. Multi system image
3. Single system images
4. Networking image

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Single system images

**What this question is asking:** The principle a distributed operating system works on.

**The one fact/formula you need:** A distributed OS presents a SINGLE SYSTEM IMAGE — many machines look like one computer.

**Steps:**
1. Users should not need to know where resources physically live.
2. File foundation (option 1) and networking image (option 4) are not the principle.
3. "Multi system image" (option 2) says the opposite of the goal.
4. Single system images → option 3.

**Trap:** The whole point of distribution is TRANSPARENCY — one logical system hiding many physical ones.

</details>

### 489. The problem of fragmentation arises in ______.

1. Static storage allocation
2. Stack allocation storage
3. Stack allocation with dynamic binding
4. Heap allocation

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Heap allocation

**What this question is asking:** Where the fragmentation problem arises.

**The one fact/formula you need:** Fragmentation arises in HEAP ALLOCATION — dynamic allocate/free cycles scatter free space.

**Steps:**
1. Static allocation (option 1) has fixed, pre-divided regions — no dynamic gaps.
2. Stack allocation (options 2-3) is contiguous LIFO — it never fragments internally.
3. The heap's random-size alloc/dealloc creates holes.
4. Heap allocation → option 4.

**Trap:** Heap fragmentation is both internal (within blocks) and external (between blocks) — compaction fixes the external kind (cf. Q433).

</details>

### 490. Which file system does DOS typically use?

1. FAT16
2. NTFS
3. FAT32
4. WNFS

<details>

<summary>Show me the answer</summary>

**Answer:** 1. FAT16

**What this question is asking:** File system DOS typically uses.

**The one fact/formula you need:** DOS uses FAT16 (16-bit file allocation table).

**Steps:**
1. NTFS (option 2) is the modern Windows NT-family system.
2. FAT32 (option 3) came later for bigger disks; WNFS (option 4) is not real.
3. Classic DOS → FAT16.
4. FAT16 → option 1.

**Trap:** FAT versions escalate over time: FAT16 (DOS) → FAT32 (later Windows) → NTFS (NT family).

</details>

### 491. The program is known as ______which interacts with the inner part of called kernel.

1. Compiler
2. Protocol
3. Device Driver
4. Shell

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Shell

**What this question is asking:** The program that interacts with the kernel as the user-facing interface.

**The one fact/formula you need:** The SHELL sits between users and the kernel, interpreting commands.

**Steps:**
1. Compilers (option 1) translate programs; protocols (option 2) govern communication.
2. Device drivers (option 3) talk to hardware, not to users.
3. The shell interprets user commands and passes them to the kernel.
4. Shell → option 4.

**Trap:** Driver = hardware-facing interface; shell = USER-facing interface — different audiences.

</details>

### 492. The time taken by the disk arm to locate the specific address of a sector for getting information is called ______.

1. Rotational Latency
2. Search Time
3. Seek Time
4. Response Time

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Seek Time

**What this question is asking:** Name for the time the disk arm takes to locate a sector's track.

**The one fact/formula you need:** SEEK TIME = arm movement to the target track.

**Steps:**
1. Rotational latency (option 1) is waiting for the sector to spin under the head.
2. Search time (option 2) and response time (option 4) are not the standard terms.
3. Arm movement to the track is seek time.
4. Seek time → option 3.

**Trap:** Seek (where) vs rotational latency (when) — the two positioning costs are always tested together.

</details>

### 493. Which file system does Windows 95 typically use?

1. FAT16
2. NTFS
3. FAT32
4. LMFS

<details>

<summary>Show me the answer</summary>

**Answer:** 3. FAT32

**What this question is asking:** File system Windows 95 typically uses.

**The one fact/formula you need:** Windows 95 (OSR2 and later eras) uses FAT32 for larger disks.

**Steps:**
1. NTFS (option 2) belongs to the NT line (NT/2000/XP), not Windows 95.
2. FAT16 (option 1) caps at 4 GB partitions — too small for later 95 installs; LMFS (option 4) is a Linux variant.
3. Windows 95 → FAT32.
4. FAT32 → option 3.

**Trap:** The 9x line (95/98) stayed on FAT families; only NT went to NTFS.

</details>

### 494. Identify the odd thing in the services of operating system.

1. Accounting
2. Error detection and correction
3. Protections
4. Deadlock handling

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Error detection and correction

**What this question is asking:** The odd one out among operating system services.

**The one fact/formula you need:** Accounting, protection, and deadlock handling ARE OS services; error detection/correction is not (hardware/lower layers handle it).

**Steps:**
1. Accounting tracks usage; protection controls access; deadlock handling manages blocking.
2. Error detection and correction sits with hardware and device controllers.
3. The odd service → option 2.

**Trap:** OS services list = programs, devices, system programs, communications, protection, accounting, deadlock — error correction is absent from that list.

</details>

### 495. Cryptography technique is used in ______.

1. Polling
2. Protection
3. Job Scheduling
4. File Management

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Protection

**What this question is asking:** Where cryptography techniques are used.

**The one fact/formula you need:** Cryptography serves PROTECTION — securing data against unauthorized access.

**Steps:**
1. Polling (option 1) is I/O status checking; job scheduling (option 3) orders CPU work.
2. File management (option 4) organizes storage — encryption's home is protection.
3. Cryptography hides data's meaning → protection.
4. Protection → option 2.

**Trap:** Encryption is a PROTECTION mechanism — same family as passwords, access control, and auditing.

</details>

### 496. Which of the following is not an advantage of multiprogramming?

1. Increased throughput
2. Shorter response times
3. Decreased operating system overhead
4. Ability to assign priorities to jobs

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Decreased operating system overhead

**What this question is asking:** Which is NOT an advantage of multiprogramming.

**The one fact/formula you need:** Multiprogramming INCREASES operating-system overhead (context switching, process management).

**Steps:**
1. Increased throughput and shorter response times are real advantages.
2. Priority assignment is supported — also real.
3. OS overhead goes UP, not down — the claimed decrease is false.
4. Decreased operating system overhead → option 3.

**Trap:** The false claim is about overhead DIRECTION — more resident programs means more management work.

</details>

### 497. In ______OS, the response time is very critical.

1. Multitasking
2. Online
3. Batch
4. Real-time

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Real-time

**What this question is asking:** In which OS response time is very critical.

**The one fact/formula you need:** REAL-TIME systems must respond within strict deadlines.

**Steps:**
1. Multitasking (option 1) shares the CPU but has no deadline promises.
2. Online (option 2) and batch (option 3) systems tolerate delays.
3. Deadline-bound response is real-time's defining requirement.
4. Real-time → option 4.

**Trap:** Response time vs turnaround time — real-time cares about RESPONSE (first output), batch about completion.

</details>

### 498. An optimal scheduling algorithm in terms of minimizing the average waiting time of a given set of processes is ______.

1. FCFS scheduling algorithm
2. Round robin scheduling algorithm
3. Shortest job-first scheduling algorithm
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Shortest job-first scheduling algorithm

**What this question is asking:** The scheduling algorithm that minimizes average waiting time.

**The one fact/formula you need:** SJF (shortest job first) is provably optimal for average waiting time.

**Steps:**
1. FCFS (option 1) lets long jobs block many short ones behind them.
2. Round robin (option 2) trades waiting time for fairness.
3. Serving the shortest bursts first minimizes the average.
4. Shortest job-first → option 3.

**Trap:** SJF needs burst-time KNOWLEDGE (or prediction) — that is its practical weakness despite being optimal.

</details>

### 499. Real-time systems are ______.

1. Primarily used on mainframe computers
2. Used for monitoring events as they occur
3. Used for program development
4. Used for real-time interactive users

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Used for monitoring events as they occur

**What this question is asking:** What real-time systems are used for.

**The one fact/formula you need:** Real-time systems MONITOR EVENTS AS THEY OCCUR.

**Steps:**
1. Deadline-bound response to live events is the core use (cf. Q336, Q348).
2. Not mainframe-exclusive and not for program analysis.
3. Monitoring events as they occur → option 2.

**Trap:** "Real-time interactive users" (option 4) muddles time-SHARING with real-time — different goals.

</details>

### 500. Which technique was introduced because a single job could not keep both the CPU and the I/O devices busy?

1. Time-sharing
2. Preemptive scheduling
3. Spooling
4. Multiprogramming

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Multiprogramming

**What this question is asking:** Technique introduced because a single job could not keep both the CPU and I/O devices busy.

**The one fact/formula you need:** MULTIPROGRAMMING: several jobs resident in memory, so when one waits on I/O another uses the CPU.

**Steps:**
1. A single job alternating CPU bursts with I/O waits leaves devices idle.
2. Keeping multiple jobs resident fills those idle gaps.
3. CPU and devices both stay busy.
4. Multiprogramming → option 4.

**Trap:** Time-sharing (option 1) slices the CPU for fairness; spooling (option 3) queues I/O — neither targets the CPU-vs-device overlap directly.

</details>

### 501. Inter-process communication can be done through ______.

1. Mail
2. System calls
3. Messages
4. Traps

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Messages

**What this question is asking:** Mechanism through which inter-process communication is done.

**The one fact/formula you need:** MESSAGE PASSING is a classic IPC mechanism (with shared memory and pipes).

**Steps:**
1. Mail (option 1) is a user application, not the OS IPC primitive.
2. System calls (option 2) request OS services; traps (option 4) are the hardware exception path.
3. Processes exchange MESSAGES through the kernel.
4. Messages → option 3.

**Trap:** The IPC trio to memorize: shared memory, message passing, pipes.

</details>

### 502. In Priority Scheduling, a priority number (integer) is associated with each process. The CPU is allocated to the process with the highest priority (smallest integer = highest priority). The problem of starvation (low priority processes may never execute) is resolved by ______.

1. Terminating the process
2. Mutual Exclusion
3. Aging
4. Semaphore

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Aging

**What this question is asking:** What resolves starvation in priority scheduling.

**The one fact/formula you need:** AGING: gradually raise the priority of long-waiting processes.

**Steps:**
1. Without aging, low-priority processes can wait forever.
2. Aging adds priority over time until the process eventually runs.
3. Termination (option 1) and semaphores (option 4) are unrelated fixes.
4. Aging → option 3.

**Trap:** Starvation (priority) vs deadlock (circular wait) — aging fixes the former; prevention/avoidance fix the latter.

</details>

### 503. CPU performance is measured through ______.

1. Throughput
2. Flops
3. MHz
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Throughput

**What this question is asking:** How CPU performance is measured.

**The one fact/formula you need:** Throughput (processes completed per unit time) measures CPU performance here.

**Steps:**
1. Flops (option 2) measures raw arithmetic speed; MHz (option 3) is clock rate — neither is the OS-level measure asked.
2. Throughput captures useful work done per unit time.
3. Throughput → option 1.

**Trap:** The question is OS-flavored — among scheduling metrics, throughput is the performance yardstick.

</details>

### 504. PCB = ______.

1. Program Control Block
2. Process Communication Block
3. Process Control Block
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Process Control Block

**What this question is asking:** What PCB stands for.

**The one fact/formula you need:** PCB = PROCESS CONTROL BLOCK.

**Steps:**
1. It is about PROCESSES, not programs (option 1) and not communication (option 2).
2. The block stores state, program counter, registers, memory limits, open files.
3. Process Control Block → option 3.

**Trap:** "Program Control Block" (option 1) is the classic decoy expansion.

</details>

### 505. Software is a program that directs the overall operation of the computer, facilitates its use, and interacts with the user. What are the different types of this software?

1. Operating system
2. Utilities
3. Language Compiler
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Types of the software that directs a computer's operation, facilitates use, and interacts with users.

**The one fact/formula you need:** That software family includes the operating system, utilities, AND language compilers.

**Steps:**
1. The OS directs overall operation; utilities assist; compilers translate.
2. All three serve the system-software role described.
3. All of the above → option 4.

**Trap:** The stem describes SYSTEM software broadly — each named type belongs to it.

</details>

### 506. A ______is software that manages the time of a microprocessor to ensure that all time-critical events are processed as efficiently as possible. This software allows the system activities to be divided into multiple independent elements called tasks.

1. Kernel
2. Processor
3. Shells
4. Device Driver

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Kernel

**What this question is asking:** Software that manages microprocessor time so time-critical events process efficiently, dividing activities into tasks.

**The one fact/formula you need:** The KERNEL is the core component that manages tasks and time-critical processing.

**Steps:**
1. A processor (option 2) is hardware; shells (option 3) are user interfaces.
2. Device drivers (option 4) handle one device class.
3. The kernel owns scheduling, task management, and resource control.
4. Kernel → option 1.

**Trap:** Kernel = the brain of the OS; everything else in the list is either hardware or a peripheral layer.

</details>

### 507. The primary job of the operating system of a computer is to ______.

1. Command Resources
2. Provide Utilities
3. Manage Resources
4. Be user-friendly

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Manage Resources

**What this question is asking:** The primary job of an operating system.

**The one fact/formula you need:** The OS MANAGES RESOURCES (CPU, memory, devices).

**Steps:**
1. Commanding resources (option 1) is not the term; utilities (option 2) are add-ons.
2. User-friendliness (option 4) is a quality, not the primary job.
3. Resource management is the OS's core mission (cf. Q329, Q507 family).
4. Manage resources → option 3.

**Trap:** Every other option is secondary — management of the hardware/software resource pool is THE job.

</details>

### 508. With the round-robin CPU scheduling in a time-shared system ______.

1. Using very large time slices degenerates into the first-come-first-served algorithm
2. Using extremely small time slices improves performance
3. Using extremely small time slices degenerates into the last-in-first-out algorithm
4. Using medium-sized time slices leads to the shortest request time first algorithm

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Using very large time slices degenerates into the first-come-first-served algorithm

**What this question is asking:** What happens with very large (or very small) time slices in round-robin scheduling.

**The one fact/formula you need:** HUGE time slices degenerate round-robin into FCFS — each job finishes before the next starts.

**Steps:**
1. With slices ≥ job lengths, no preemption ever occurs — pure arrival order.
2. Extremely small slices (option 2) do NOT improve performance — context-switch overhead dominates.
3. LIFO (option 3) and SJF (option 4) are not what slices produce.
4. Very large slices degenerate into FCFS → option 1.

**Trap:** Slice-size extremes: huge = FCFS; tiny = switch-overhead thrashing — the sweet spot is medium.

</details>

### 509. Which of the following is a criterion to evaluate a scheduling algorithm?

1. CPU Utilization: Keep CPU utilization as high as possible
2. Throughput: Number of processes completed per unit time
3. Waiting Time: Amount of time spent ready to run but not running
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Criteria to evaluate a scheduling algorithm.

**The one fact/formula you need:** CPU utilization, throughput, and waiting time are ALL standard criteria.

**Steps:**
1. Utilization should be maximized; throughput counts completions per unit time.
2. Waiting time measures ready-but-not-running time.
3. All three are canonical evaluation criteria.
4. All of the above → option 4.

**Trap:** The full criteria set also includes turnaround time and response time — see Q477 for the bank's odd variant.

</details>

### 510. Which of the following is contained in Process Control Block (PCB)?

1. Process Number
2. Memory Limits
3. List of Open Files
4. All of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the Above

**What this question is asking:** What is contained in the Process Control Block.

**The one fact/formula you need:** The PCB holds process number, memory limits, AND the list of open files.

**Steps:**
1. Each item is a genuine PCB field (process ID, memory management info, resources).
2. Nothing listed is excluded.
3. All of the above → option 4.

**Trap:** PCB = everything the OS must remember about a process — the list is intentionally inclusive.

</details>

### 511. Supercomputers typically employ ______.

1. Real-time Operating system
2. Desktop OS
3. Multiprocessors OS
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Multiprocessors OS

**What this question is asking:** What supercomputers typically employ.

**The one fact/formula you need:** Supercomputers use MULTIPROCESSOR operating systems — many coordinated CPUs.

**Steps:**
1. Real-time (option 1) is about deadlines; desktop OSs (option 2) target single users.
2. Supercomputer power comes from MANY processors working together.
3. A multiprocessors OS manages that parallelism.
4. Multiprocessors OS → option 3.

**Trap:** Parallelism is the supercomputer signature — the OS's job there is processor coordination.

</details>

### 512. Round-robin scheduling is essentially ______the preemptive version of ______.

1. FIFO
2. Shortest remaining
3. Shortest job first
4. Longest time first

<details>

<summary>Show me the answer</summary>

**Answer:** 1. FIFO

**What this question is asking:** Round-robin scheduling is essentially the preemptive version of which algorithm.

**The one fact/formula you need:** Round robin = preemptive FIFO (same arrival-order service, plus a quantum timer).

**Steps:**
1. Jobs still queue in arrival order — the FIFO backbone.
2. The quantum expiry PREEMPTS each job mid-service.
3. Shortest-remaining (option 2) and SJF (option 3) reorder by burst length — RR does not.
4. FIFO → option 1.

**Trap:** RR keeps FIFO's ordering and ADDS preemption — it never reorders by length (cf. Q361).

</details>

### 513. A page fault occurs.

1. When the page is not in the memory
2. When the page is in the memory
3. When the process enters the blocked state
4. When the process is in the ready state

<details>

<summary>Show me the answer</summary>

**Answer:** 1. When the page is not in the memory

**What this question is asking:** When a page fault occurs.

**The one fact/formula you need:** A page fault happens when the referenced page is NOT in memory.

**Steps:**
1. Page present in memory (option 2) → access proceeds, no fault.
2. Blocking (option 3) and ready state (option 4) are process states, unrelated to the fault condition.
3. Absent page → the OS must fetch it from disk.
4. When the page is not in the memory → option 1.

**Trap:** Fault = page ABSENT; high fault rates cause thrashing (cf. Q416/Q458) — opposite of Q338's option layout.

</details>

### 514. Which of the following will determine your choice of systems software for your computer?

1. Is the applications software you want to use compatible with it?
2. Is it expensive?
3. Is it compatible with your hardware?
4. Both (A) and (C)

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Both (A) and (C)

**What this question is asking:** What determines your choice of systems software for a computer.

**The one fact/formula you need:** Choose by COMPATIBILITY: with your hardware AND with the applications you want to run.

**Steps:**
1. Price (option 2) matters commercially but is not the technical criterion asked.
2. Applications must run on the OS; the OS must run on the hardware.
3. Both (A) and (C) → option 4.

**Trap:** Both compatibility checks are needed — picking only one misses the full requirement.

</details>

### 515. Let S and Q be two semaphores initialized to 1, where P0 and P1 processes the following statements: wait(S); wait(Q); —; signal(S); signal(Q) and wait(Q); wait(S); —; signal(Q); signal(S); respectively. The above situation depicts a ______.

1. Semaphore
2. Signal
3. Deadlock
4. Interrupt

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Deadlock

**What this question is asking:** What the two-semaphore, two-process wait/signal scenario depicts.

**The one fact/formula you need:** Each process holds one semaphore and waits for the other's — a circular wait = DEADLOCK.

**Steps:**
1. P0: wait(S) then wait(Q); P1: wait(Q) then wait(S) — opposite orders.
2. Each holds its first semaphore and blocks on the second — forever.
3. No signal can ever execute; nobody progresses.
4. Deadlock → option 3.

**Trap:** This is the textbook lock-ordering deadlock — reversing one process's order would fix it.

</details>

### 516. What is a shell?

1. It is a hardware component
2. It is a part in compiler
3. It is a command interpreter
4. It is a tool in CPU scheduling

<details>

<summary>Show me the answer</summary>

**Answer:** 3. It is a command interpreter

**What this question is asking:** What a shell is.

**The one fact/formula you need:** The shell is the COMMAND INTERPRETER between users and the OS.

**Steps:**
1. It is software, not hardware (option 1) and not a compiler part (option 2).
2. CPU scheduling (option 4) is internal OS machinery users never touch.
3. The shell interprets typed commands for the kernel.
4. Command interpreter → option 3.

**Trap:** Shell = interface layer; kernel = executor layer (cf. Q491).

</details>

### 517. Routine is not loaded until it is called. All routines are kept on disk in a relocatable load format. The main program is loaded into memory & is executed. This type of loading is called ______.

1. Static loading
2. Dynamic linking
3. Dynamic loading
4. Overlays

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Dynamic loading

**What this question is asking:** Loading scheme where a routine is not loaded until it is called (routines kept on disk meanwhile).

**The one fact/formula you need:** DYNAMIC LOADING: routines load into memory only at the moment they are called.

**Steps:**
1. The main program is loaded and runs; other routines wait on disk.
2. When a routine is called, only that routine is brought in.
3. This keeps memory usage minimal.
4. Dynamic loading → option 3.

**Trap:** Dynamic LINKING (option 2) resolves references at run time; overlays (option 4) are programmer-managed swaps — here the loader fetches on call.

</details>

### 518. In the blocked state:

1. The processes waiting for I/O are found
2. The process which is running is found
3. The processes waiting for the processor are found
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. The processes waiting for I/O are found

**What this question is asking:** What is found in the blocked state.

**The one fact/formula you need:** BLOCKED processes are WAITING FOR IO (or an event) to complete.

**Steps:**
1. The RUNNING process (option 2) is in the running state, not blocked.
2. Processes waiting for the PROCESSOR (option 3) are READY — they sit in the ready queue.
3. Blocked = event wait, typically I/O.
4. Processes waiting for I/O → option 1.

**Trap:** Ready = wants CPU; blocked = wants I/O/event — the states are never confused.

</details>

### 519. What is the memory from 1K - 640K called?

1. Extended Memory
2. Low Memory
3. Normal Memory
4. Conventional Memory

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Conventional Memory

**What this question is asking:** What the memory from 1K to 640K is called.

**The one fact/formula you need:** That first 640 KB is CONVENTIONAL MEMORY (DOS's usable base region).

**Steps:**
1. Extended memory (option 1) is ABOVE 1 MB; low memory (option 2) is the reserved bottom 640 KB region below 1K usage talk.
2. "Normal memory" (option 3) is not a standard term.
3. The 1K-640K band is conventional memory.
4. Conventional memory → option 4.

**Trap:** The 640K boundary is DOS history — below it: conventional; above it: upper/extended.

</details>

### 520. The process related to process control, file management, device management, information about system and communication that is requested by any higher-level language can be performed by ______.

1. Editors
2. System Call
3. Compilers
4. Caching

<details>

<summary>Show me the answer</summary>

**Answer:** 2. System Call

**What this question is asking:** What performs process control, file/device management, and system-info requests from higher-level languages.

**The one fact/formula you need:** SYSTEM CALLS are the programming interface to OS services.

**Steps:**
1. Editors (option 1) and compilers (option 3) are user-facing tools.
2. Caching (option 4) is a performance technique.
3. Higher-level code requests OS services THROUGH system calls.
4. System call → option 2.

**Trap:** Syscall = the bridge from user programs into kernel mode — every OS service request passes through it.

</details>

### 521. If the Disk head is located initially at 32, find the number of disk moves required with FCFS if the disk queue of I/O blocks requests are 98, 37, 14, 124, 65, 67.

1. 310
2. 315
3. 324
4. 321

<details>

<summary>Show me the answer</summary>

**Answer:** 4. 321

**What this question is asking:** Total disk head movement under FCFS from cylinder 32 for queue 98, 37, 14, 124, 65, 67.

**The one fact/formula you need:** FCFS visits requests in QUEUE ORDER; total movement = sum of absolute differences between consecutive positions.

**Steps:**
1. 32 → 98: |98 - 32| = 66.
2. 98 → 37: |37 - 98| = 61.
3. 37 → 14: |14 - 37| = 23.
4. 14 → 124: |124 - 14| = 110.
5. 124 → 65: |65 - 124| = 59.
6. 65 → 67: |67 - 65| = 2.
7. Total = 66 + 61 + 23 + 110 + 59 + 2 = 321.
8. 321 → option 4.

**Trap:** FCFS never reorders — reversing any two queue entries changes the total; always follow the printed order.

</details>

### 522. Multiprogramming systems ______.

1. Are easier to develop than single programming systems
2. Execute each job faster
3. Execute more jobs in the same time
4. Are used only on large mainframe computers

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Execute more jobs in the same time

**What this question is asking:** What multiprogramming systems do.

**The one fact/formula you need:** They execute MORE JOBS in the same time period (throughput).

**Steps:**
1. Individual jobs aren't faster (option 2) — total output rises.
2. Not limited to mainframes (option 4) — PCs multiprogram too.
3. More jobs per time period → option 3.

**Trap:** Confusing per-job speed with THROUGHPUT — multiprogramming boosts the latter, not the former.

</details>

### 523. Which is not the state of the process?

1. Blocked
2. Ready
3. Running
4. Privileged

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Privileged

**What this question is asking:** Which is NOT a process state.

**The one fact/formula you need:** The process states are NEW, READY, RUNNING, WAITING/BLOCKED, TERMINATED — "privileged" is not one.

**Steps:**
1. Blocked (option 1), ready (option 2), and running (option 3) are the classic three.
2. Privileged (option 4) describes a CPU MODE (kernel/user), not a process state.
3. Privileged → option 4.

**Trap:** Mode (privileged vs user) and state (ready vs running vs blocked) are different axes — the classic confusion.

</details>

### 524. The solution to the Critical Section Problem is: Mutual Exclusion, Progress, and Bounded Waiting.

1. The statement is false
2. The statement is contradictory
3. The statement is true
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. The statement is true

**What this question is asking:** Whether the critical-section solution requirements (mutual exclusion, progress, bounded waiting) are true.

**The one fact/formula you need:** A correct critical-section solution MUST satisfy all three requirements.

**Steps:**
1. Mutual exclusion: one process at a time; progress: others don't block unnecessarily.
2. Bounded waiting: no process waits forever.
3. The statement listing all three is TRUE.
4. The statement is true → option 3.

**Trap:** All three requirements are needed together — dropping any one permits races or starvation.

</details>

### 525. The problem of thrashing is affected significantly by ______.

1. Program structure
2. Primary storage size
3. Program size
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Program structure

**What this question is asking:** What significantly affects the problem of thrashing.

**The one fact/formula you need:** Thrashing is driven mainly by PROGRAM STRUCTURE — its locality of reference decides how many frames a process truly needs.

**Steps:**
1. Poor locality (spread-out access pattern) forces constant page misses.
2. Storage size and program size matter, but the bank keys the structural cause here.
3. Program structure → option 1.

**Trap:** Compare Q275, whose "all of the above" key includes storage/program size — same concept, different keyed option set.

</details>

### 526. The state of a process after it encounters an I/O instruction is ______.

1. Ready
2. Idle
3. Blocked/Waiting
4. Running

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Blocked/Waiting

**What this question is asking:** The state of a process after it executes an I/O instruction.

**The one fact/formula you need:** Issuing I/O blocks the process until the operation completes.

**Steps:**
1. Ready (option 1) would mean it could run again immediately — but it is now waiting.
2. Idle (option 2) is not a process state.
3. The process moves to blocked/waiting until I/O finishes.
4. Blocked/Waiting → option 3.

**Trap:** I/O instruction → blocked; I/O COMPLETION (interrupt) → ready — two opposite transitions.

</details>

### 527. The number of processes completed per unit time is known as ______.

1. Output
2. Efficiency
3. Throughput
4. Capacity

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Throughput

**What this question is asking:** Name for the number of processes completed per unit time.

**The one fact/formula you need:** Throughput = completions per unit time.

**Steps:**
1. Output (option 1) is results produced; efficiency (option 2) is resource utilization ratio.
2. Capacity (option 4) is maximum load, not achieved rate.
3. The completion-rate measure is throughput.
4. Throughput → option 3.

**Trap:** Throughput (rate achieved) vs capacity (maximum possible) — same family as Q503.

</details>

### 528. ______is the situation in which a process is waiting on another process, which is also waiting on another process ... which is waiting on the first process. None of the processes involved in this circular wait are making progress.

1. Deadlock
2. Dormant
3. Starvation
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Deadlock

**What this question is asking:** The situation where processes wait in a circle on each other and none progresses.

**The one fact/formula you need:** That circular wait with no progress is DEADLOCK.

**Steps:**
1. Dormant (option 2) is not a scheduling term; starvation (option 3) is one process waiting indefinitely WITHOUT a circle.
2. A → B → C → … → A dependency chain is the deadlock signature.
3. Deadlock → option 1.

**Trap:** Deadlock = circular; starvation = unlucky but breakable — aging fixes starvation (Q502), not deadlock.

</details>

### 529. Which technique was introduced because a single job could not keep both the CPU and the I/O devices busy?

1. Time-sharing
2. Preemptive scheduling
3. Spooling
4. Multiprogramming

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Multiprogramming

**What this question is asking:** Technique introduced because a single job could not keep both the CPU and I/O devices busy.

**The one fact/formula you need:** MULTIPROGRAMMING: several jobs resident in memory, so when one waits on I/O another uses the CPU.

**Steps:**
1. A single job alternating CPU bursts with I/O waits leaves devices idle.
2. Keeping multiple jobs resident fills those idle gaps.
3. CPU and devices both stay busy.
4. Multiprogramming → option 4.

**Trap:** Time-sharing (option 1) slices the CPU for fairness; spooling (option 3) queues I/O — neither targets the CPU-vs-device overlap directly.

</details>

### 530. The mechanism that brings a page into memory only when it is needed is called ______.

1. Segmentation
2. Demand Paging
3. Fragmentation
4. Page Replacement

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Demand Paging

**What this question is asking:** Mechanism that brings a page into memory only when needed.

**The one fact/formula you need:** DEMAND PAGING loads pages on reference, not upfront.

**Steps:**
1. Segmentation (option 1) is a different memory scheme; fragmentation (option 3) is a problem, not a mechanism.
2. Page replacement (option 4) evicts pages — it works AFTER demand paging brought one in.
3. Loading only on demand is demand paging.
4. Demand paging → option 2.

**Trap:** Demand paging = lazy loading; replacement = eviction policy — they cooperate but answer different blanks.

</details>

### 531. Switching the CPU to another Process requires saving the state of the old process and loading the new process state. This is called as ______.

1. Process Blocking
2. Time Sharing
3. Context Switch
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Context Switch

**What this question is asking:** Name for saving the old process's state and loading the new one's when switching CPU.

**The one fact/formula you need:** CONTEXT SWITCH: state save + state load (the dispatcher performs it).

**Steps:**
1. Process blocking (option 1) is a state transition, not the switch mechanism.
2. Time sharing (option 2) is the SYSTEM built on top of switching.
3. The save/restore dance itself is the context switch.
4. Context switch → option 3.

**Trap:** Context switch is pure overhead — no user work happens during it.

</details>

### 532. Which directory implementation is used in most Operating Systems?

1. Single level directory structure
2. Tree directory structure
3. Two level directory structure
4. Acyclic directory structures

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Tree directory structure

**What this question is asking:** Which directory implementation most operating systems use.

**The one fact/formula you need:** Most OSs use a TREE directory structure (hierarchical folders).

**Steps:**
1. Single-level (option 1) allows name collisions; two-level (option 3) still collides across users.
2. Acyclic-graph (option 4) adds sharing complexity most systems avoid by default.
3. The tree gives clean hierarchy and naming.
4. Tree directory structure → option 2.

**Trap:** Trees dominate because hierarchies map naturally to projects/users — cf. Q536 for their benefit.

</details>

### 533. The Banker’s algorithm is used:

1. To prevent deadlock in operating systems
2. To detect deadlock in operating systems
3. To rectify a deadlocked state
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To prevent deadlock in operating systems

**What this question is asking:** What the Banker's algorithm is used for (per this question's options).

**The one fact/formula you need:** This bank keys Banker's as deadlock PREVENTION here (keeping the system in a safe state).

**Steps:**
1. Detection (option 2) and rectification (option 3) come AFTER deadlock exists — the Banker's algorithm acts before.
2. Its safe-state test keeps grants from ever leading to deadlock.
3. The bank's framing here: to prevent deadlock.
4. To prevent deadlock → option 1.

**Trap:** Note Q285 keys the same algorithm as AVOIDANCE — the bank uses prevention/avoidance loosely; pick per-question options.

</details>

### 534. A thread:

1. Is a lightweight process where the context switching is low
2. Is a lightweight process where the context switching is high
3. Is used to speed up paging
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Is a lightweight process where the context switching is low

**What this question is asking:** What a thread is.

**The one fact/formula you need:** A thread is a LIGHTWEIGHT PROCESS — context switching between threads of one process is CHEAP.

**Steps:**
1. Threads share the process's memory, so no full state save/restore is needed.
2. Switching cost is LOW, not high (option 2 wrong).
3. Threads have nothing to do with paging (option 3).
4. Lightweight process with low context-switching cost → option 1.

**Trap:** Threads within a process share address space — that sharing is why their switches are fast.

</details>

### 535. ______is a high-level abstraction over Semaphore.

1. Shared memory
2. Monitor
3. Message passing
4. Mutual exclusion

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Monitor

**What this question is asking:** What is a high-level abstraction over semaphores.

**The one fact/formula you need:** A MONITOR packages mutual exclusion (semaphore-like control) behind a clean interface.

**Steps:**
1. Shared memory (option 1) is a communication mechanism; message passing (option 3) another.
2. Mutual exclusion (option 4) is the GOAL monitors achieve, not the construct.
3. Monitors encapsulate locks and condition variables — the high-level tool over raw semaphores.
4. Monitor → option 2.

**Trap:** Semaphore = raw P/V; monitor = packaged, language-supported equivalent (cf. Q262).

</details>

### 536. A tree-structured file directory system ______.

1. Allows easy storage and retrieval of file names
2. Is a much-debated unnecessary feature
3. Is not essential when we have millions of files
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Allows easy storage and retrieval of file names

**What this question is asking:** What a tree-structured file directory system does.

**The one fact/formula you need:** Tree directories make file names easy to STORE and RETRIEVE (unique paths).

**Steps:**
1. Hierarchical organization gives every file one clear path.
2. It is not a debated extra (option 2) and is MORE essential with millions of files (option 3).
3. Easy storage and retrieval of names is the benefit.
4. Allows easy storage and retrieval → option 1.

**Trap:** The tree solves the NAMING problem (collisions) — cf. Q532 for why it is the default choice.

</details>

### 537. Translator for low-level programming language were termed as:

1. Assembler
2. Linker
3. Compiler
4. Loader

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Assembler

**What this question is asking:** The translator for low-level programming language.

**The one fact/formula you need:** An ASSEMBLER translates assembly (low-level) language to machine code.

**Steps:**
1. Linkers (option 2) join modules; loaders (option 4) place programs in memory.
2. Compilers (option 3) handle HIGH-level languages.
3. Low-level source → assembly language → its translator is the assembler.
4. Assembler → option 1.

**Trap:** The translator family splits by source level: compiler (high), assembler (low), interpreter (either, on the fly).

</details>

### 538. Analysis which determines the meaning of a statement once its grammatical structure becomes known is termed as:

1. Semantic analysis
2. Regular analysis
3. Syntax analysis
4. General analysis

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Semantic analysis

**What this question is asking:** Analysis that determines a statement's MEANING once its grammar is known.

**The one fact/formula you need:** SEMANTIC ANALYSIS checks meaning; syntax analysis checks structure.

**Steps:**
1. Regular analysis (option 2) is not a compiler phase name.
2. Syntax analysis (option 3) is the PREVIOUS phase — grammar only.
3. Once structure parses, semantics decide what it MEANS.
4. Semantic analysis → option 1.

**Trap:** Syntax = FORM; semantics = MEANING — the phases always come in that order.

</details>

### 539. Load address for the first word of the program is called:

1. Linker address origin
2. Phase library
3. Load address origin
4. Absolute library

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Load address origin

**What this question is asking:** Name for the load address of the program's first word.

**The one fact/formula you need:** LOAD ADDRESS ORIGIN = starting address where the program is placed.

**Steps:**
1. Linker-origin (option 1) and the library options (options 2, 4) are not standard terms.
2. The first word's load location has one name: load address origin.
3. Load address origin → option 3.

**Trap:** Origin = WHERE loading starts — pairs with relocation info from Q221/Q370.

</details>

### 540. Symbolic names can be associated with:

1. Information
2. Operand
3. Data or instruction
4. Mnemonic operation

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Data or instruction

**What this question is asking:** What symbolic names can be associated with.

**The one fact/formula you need:** Symbolic names label DATA or INSTRUCTIONS (variables, labels, mnemonics targets).

**Steps:**
1. Information (option 1) is too vague; operands (option 2) are only half the story.
2. Mnemonic operation (option 4) is the opcode's own name, not what symbols label.
3. Labels name both data locations and instruction addresses.
4. Data or instruction → option 3.

**Trap:** Symbolic addressing covers the program's TWO noun kinds — data and instructions.

</details>

### 541. The translator which performs macro expansion is called a:

1. Macro processor
2. Micro pre-processor
3. Macro pre-processor
4. Assembler

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Macro processor

**What this question is asking:** The translator that performs macro expansion.

**The one fact/formula you need:** A MACRO PROCESSOR expands macro invocations into their full code.

**Steps:**
1. "Micro pre-processor" (option 2) is invented; the macro pre-processor (option 3) is a decoy near-name.
2. The assembler (option 4) may CONTAIN a macro processor, but the expanding component itself is the macro processor.
3. Macro expansion is its defining job (cf. Q446).
4. Macro processor → option 1.

**Trap:** Macro processor can be standalone or embedded in the assembler — the NAME of the expander never changes.

</details>

### 542. Shell is the exclusive feature of:

1. UNIX
2. System software
3. DOS
4. Application software

<details>

<summary>Show me the answer</summary>

**Answer:** 1. UNIX

**What this question is asking:** The system of which the shell is an exclusive feature (per the bank).

**The one fact/formula you need:** The bank keys the shell as UNIX's signature feature.

**Steps:**
1. System/application software (options 2, 4) are categories, not systems with "exclusive" features.
2. DOS has command.com but the shell-as-concept is UNIX's.
3. The bank's keyed answer: UNIX.
4. UNIX → option 1.

**Trap:** Historically loose (shells exist elsewhere) — but the bank treats THE shell as UNIX's exclusive feature.

</details>

### 543. A program in execution is called:

1. Process
2. Procedure
3. Instruction
4. Function

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Process

**What this question is asking:** What a program in execution is called.

**The one fact/formula you need:** PROCESS = program in execution (same fact as Q264).

**Steps:**
1. Procedure (option 2) and function (option 4) are language-level units.
2. Instruction (option 3) is a single step.
3. The running instance is the process.
4. Process → option 1.

**Trap:** Program on disk ≠ process; EXECUTION is what makes it one (cf. Q264, Q369).

</details>

### 544. Interval between the time of submission and completion of the job is called:

1. Waiting time
2. Throughput
3. Turnaround time
4. Response time

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Turnaround time

**What this question is asking:** Name for the interval between job submission and completion.

**The one fact/formula you need:** Turnaround time = submission → completion.

**Steps:**
1. Waiting time (option 1) counts only ready-queue time.
2. Throughput (option 2) is completions per unit time; response time (option 4) is time to FIRST output.
3. The full submission-to-completion span is turnaround.
4. Turnaround time → option 3.

**Trap:** Turnaround (whole job) vs response (first sign of life) vs waiting (queue only) — three distinct intervals.

</details>

### 545. A scheduler which selects processes from secondary storage device is called:

1. Short-term scheduler
2. Medium-term scheduler
3. Long-term scheduler
4. Process scheduler

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Long-term scheduler

**What this question is asking:** The scheduler that selects processes from secondary storage.

**The one fact/formula you need:** The LONG-TERM (job) scheduler admits processes from disk into ready memory queues.

**Steps:**
1. Short-term (option 1) picks among RESIDENT ready processes.
2. Medium-term (option 2) swaps processes out/in.
3. Admission from secondary storage is the long-term scheduler's job.
4. Long-term scheduler → option 3.

**Trap:** Long-term ADMITS, medium-term SWAPS, short-term DISPATCHES — three schedulers, three jobs.

</details>

### 546. The scheduling in which CPU is allocated to the process with the least CPU-burst time is called:

1. Priority Scheduling
2. Round Robin Scheduling
3. Shortest job-first Scheduling
4. Multilevel Queue Scheduling

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Shortest job-first Scheduling

**What this question is asking:** Scheduling that gives the CPU to the least CPU-burst process.

**The one fact/formula you need:** That is SHORT JOB FIRST (SJF).

**Steps:**
1. Priority (option 1) ranks by importance; round robin (option 2) cycles equally.
2. Multilevel queue (option 4) groups processes into classes first.
3. Smallest burst wins the CPU — SJF.
4. Shortest job-first → option 3.

**Trap:** SJF is optimal for average waiting (Q498) precisely because short bursts clear quickly.

</details>

### 547. The term ‘page traffic’ describes:

1. Number of pages in memory at a given instant
2. Number of papers required to be brought in at a given page request
3. The movement of pages in and out of memory
4. Number of pages of executing programs loaded in memory

<details>

<summary>Show me the answer</summary>

**Answer:** 3. The movement of pages in and out of memory

**What this question is asking:** What the term "page traffic" describes.

**The one fact/formula you need:** Page traffic = the MOVEMENT of pages in and out of memory.

**Steps:**
1. Instantaneous page counts (options 1, 4) are occupancy, not traffic.
2. "Papers required" (option 2) is a pun on the word, not the concept.
3. Traffic implies flow — pages swapping in and out.
4. Movement of pages in and out → option 3.

**Trap:** Heavy page traffic = high fault rate = thrashing risk (cf. Q457/Q458).

</details>

### 548. The “turn-around” time of a user job is the:

1. Time since its submission to the time its results become available
2. Time duration for which the CPU is allotted to the job
3. Total time taken to execute the job
4. Time taken for the job to move from assembly phase to completion phase

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Time since its submission to the time its results become available

**What this question is asking:** What the "turn-around" time of a user job is.

**The one fact/formula you need:** Turnaround = from submission until RESULTS become available.

**Steps:**
1. CPU allotment duration (option 2) is service time only.
2. Total execution time (option 3) excludes queueing and I/O waits.
3. Option 4's assembly-to-completion phrasing is not standard.
4. Submission → results available → option 1.

**Trap:** Turnaround includes WAITING — that is why multiprogramming lengthens long jobs slightly (Q471).

</details>

### 549. Which of the following can be used as a criterion for classification of data structures used in language processing?

1. Nature of a data structure
2. Lifetime of a data structure
3. Purpose of a data structure
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Criteria for classifying data structures used in language processing.

**The one fact/formula you need:** Data structures classify by NATURE, LIFETIME, and PURPOSE — all of them.

**Steps:**
1. Nature: static vs dynamic; lifetime: compile-time vs run-time.
2. Purpose: what the structure is used for in the compiler.
3. All three are valid classification axes.
4. All of the above → option 4.

**Trap:** Language-processing structures (symbol tables, stacks, ASTs) are each characterized on all three axes.

</details>

### 550. Memory utilization factor shall be computed as follows:

1. Memory in use/allocated memory
2. Memory in use/total memory connected
3. Memory allocated/free existing memory
4. Memory committed/total memory available

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Memory in use/allocated memory

**What this question is asking:** How the memory utilization factor is computed.

**The one fact/formula you need:** Memory utilization factor = MEMORY IN USE ÷ ALLOCATED MEMORY.

**Steps:**
1. The ratio compares active usage against what was handed out.
2. Total connected/available memory (options 2, 4) answers a different ratio (allocation efficiency).
3. Option 3's allocated/free mix is not a utilization factor.
4. Memory in use / allocated memory → option 1.

**Trap:** Utilization measures USE of what is ALLOCATED — not use of everything installed.

</details>

### 550. Memory utilization factor shall be computed as follows:

1. Memory in use/allocated memory
2. Memory in use/total memory connected
3. Memory allocated/free existing memory
4. Memory committed/total memory available

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Memory in use/allocated memory

**What this question is asking:** How the memory utilization factor is computed.

**The one fact/formula you need:** Memory utilization factor = MEMORY IN USE ÷ ALLOCATED MEMORY.

**Steps:**
1. The ratio compares active usage against what was handed out.
2. Total connected/available memory (options 2, 4) answers a different ratio (allocation efficiency).
3. Option 3's allocated/free mix is not a utilization factor.
4. Memory in use / allocated memory → option 1.

**Trap:** Utilization measures USE of what is ALLOCATED — not use of everything installed.

</details>

### 551. Program ‘preemption’ is:

1. Forced deallocation of the CPU from a program which is executing on the CPU
2. Release of CPU by the program after completing its task
3. Forced allotment of CPU by a program to itself
4. A program terminating itself due to detection of an error

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Forced deallocation of the CPU from a program which is executing on the CPU

**What this question is asking:** What program "preemption" means.

**The one fact/formula you need:** PREEMPTION = forced removal of the CPU from a RUNNING program.

**Steps:**
1. Voluntary release after finishing (option 2) is the opposite — that is non-preemptive behavior.
2. Self-allotment (option 3) and error-termination (option 4) are not preemption.
3. The OS forcibly takes the CPU away.
4. Forced deallocation of the CPU → option 1.

**Trap:** Forced vs voluntary is the whole definition (cf. Q473-Q474, Q624-Q625).

</details>

### 552. An assembler is:

1. Programming language dependent
2. Machine dependent
3. Syntax dependent
4. Data dependent

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Machine dependent

**What this question is asking:** What kind of dependency an assembler has.

**The one fact/formula you need:** An assembler is MACHINE DEPENDENT — its output is that processor's machine code.

**Steps:**
1. Assembly language is tied 1:1 to one instruction set.
2. The same assembly source will not assemble for a different CPU.
3. That makes the assembler machine-dependent.
4. Machine dependent → option 2.

**Trap:** High-level compilers aim for portability; assemblers are bound to the hardware.

</details>

### 553. Which of the following is not a fundamental process state?

1. Ready
2. Executing
3. Terminated
4. Blocked

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Executing

**What this question is asking:** Which term is NOT a fundamental process state.

**The one fact/formula you need:** The fundamental states are NEW, READY, RUNNING, WAITING/BLOCKED, TERMINATED.

**Steps:**
1. Ready (option 1), terminated (option 3), and blocked (option 4) are fundamental.
2. The bank's canonical name for the CPU state is "Running" — "Executing" (option 2) is keyed as the non-standard term here.
3. Executing → option 2.

**Trap:** The five-state diagram says RUNNING — this bank treats "Executing" as the odd label; know both names.

</details>

### 554. LRU page replacement policy is:

1. Last Replaced Unit
2. Least Recently Used
3. Last Restored Unit
4. Least Required Unit

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Least Recently Used

**What this question is asking:** What LRU stands for.

**The one fact/formula you need:** LRU = LEAST RECENTLY USED page replacement policy.

**Steps:**
1. It evicts the page untouched for the longest time.
2. The other expansions are invented phrases.
3. Least Recently Used → option 2.

**Trap:** LRU exploits locality (Q598) and never suffers Belady's anomaly (Q462).

</details>

### 555. Which of the following is true?

1. Block cipher technique is an encryption technique
2. Stream cipher technique is an encryption technique
3. Both (A) and (B)
4. Neither of (A) and (B)

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Both (A) and (B)

**What this question is asking:** Whether block cipher and stream cipher are encryption techniques.

**The one fact/formula you need:** BOTH are encryption techniques — block works on fixed-size chunks, stream bit-by-bit.

**Steps:**
1. Block cipher encrypts data in fixed blocks (DES, AES).
2. Stream cipher encrypts continuously, bit by bit.
3. Both are legitimate encryption families.
4. Both (A) and (B) → option 3.

**Trap:** Neither is excluded — the two families divide ALL symmetric encryption.

</details>

### 556. Which of the following approaches do not require knowledge of the system state?

1. Deadlock detection
2. Deadlock avoidance
3. Deadlock prevention
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Deadlock prevention

**What this question is asking:** Which deadlock approach does NOT need knowledge of the system state.

**The one fact/formula you need:** PREVENTION breaks a necessary condition statically — no runtime state tracking needed.

**Steps:**
1. Detection and avoidance (options 1-2) both examine the CURRENT allocation state.
2. Prevention merely forbids one condition (e.g., no hold-and-wait) up front.
3. No state knowledge required.
4. Deadlock prevention → option 3.

**Trap:** Avoidance (banker's) is the state-HUNGIEST approach; prevention is the state-FREE one.

</details>

### 557. Program generation activity aims at:

1. Automatic generation of program
2. Organize execution of a program written in PL
3. Skips generation of program
4. Speed generation of program

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Automatic generation of program

**What this question is asking:** What program generation activity aims at.

**The one fact/formula you need:** Program generation = AUTOMATIC generation of programs (from templates/specifications).

**Steps:**
1. Organizing execution (option 2) is the OS's job; skipping (option 3) and merely speeding (option 4) miss the point.
2. Generators produce program code automatically from what you specify.
3. Automatic generation of program → option 1.

**Trap:** The emphasis is AUTOMATIC — humans specify, machines generate.

</details>

### 558. Which amongst the following is not an advantage of Distributed systems?

1. Reliability
2. Resource sharing
3. Incremental growth
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. None of the above

**What this question is asking:** Which is NOT an advantage of distributed systems.

**The one fact/formula you need:** Reliability, resource sharing, and incremental growth are ALL advantages.

**Steps:**
1. Distribution adds reliability (no single point of failure).
2. Resources are shared across machines, and growth is incremental (add machines cheaply).
3. Nothing listed fails to be an advantage.
4. None of the above → option 4.

**Trap:** All three classic advantages are listed — the "not" in the stem finds no victim.

</details>

### 559. An imperative statement:

1. Reserves areas of memory and associates names with them
2. Indicates an action to be performed during execution of assembled program
3. Indicates an action to be performed during optimization
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Indicates an action to be performed during execution of assembled program

**What this question is asking:** What an imperative statement indicates.

**The one fact/formula you need:** An imperative statement specifies an ACTION to perform when the program EXECUTES.

**Steps:**
1. Memory reservation with names (option 1) is a DIRECTIVE's job, not an imperative's.
2. Optimization-time action (option 3) is not a thing here.
3. Imperatives become machine instructions executed at run time.
4. Indicates an action during execution → option 2.

**Trap:** Directive = tells the ASSEMBLER what to do; imperative = tells the CPU what to do.

</details>

### 560. Which of the following loader is executed when a system is first turned on or restarted?

1. Boot loader
2. Bootstrap loader
3. Compile and Go loader
4. Relating loader

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Bootstrap loader

**What this question is asking:** Which loader runs when the system is first turned on or restarted.

**The one fact/formula you need:** The BOOTSTRAP LOADER (in firmware/ROM) loads the OS at power-on.

**Steps:**
1. "Boot loader" (option 1) is a near-decoy phrasing; the standard term is bootstrap loader.
2. Compile-and-go (option 3) and "relating loader" (option 4) serve other purposes.
3. Small ROM-resident program pulls the OS into memory.
4. Bootstrap loader → option 2.

**Trap:** Bootstrap = pulling yourself up by bootstraps — the first loader of all, from ROM.

</details>

### 561. Poor response time is usually caused by:

1. Process busy
2. High paging rate
3. High I/O rates
4. Any of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Any of the above

**What this question is asking:** What causes poor response times.

**The one fact/formula you need:** ANY of: busy processor, high paging rates, or high I/O rate can cause poor response.

**Steps:**
1. CPU saturation delays everything.
2. Paging storms (thrashing) stall processes on disk (cf. Q360, Q416).
3. I/O saturation blocks completion.
4. Any of the above → option 4.

**Trap:** Each cause alone is plausible — the question accepts ANY single one as sufficient.

</details>

### 562. The “blocking factor” of a file is:

1. The number of blocks accessible to a file
2. The number of blocks allocated to a file
3. The number of logical records in one physical record
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. The number of logical records in one physical record

**What this question is asking:** What a file's "blocking factor" is.

**The one fact/formula you need:** Blocking factor = number of LOGICAL RECORDS packed into one PHYSICAL block/record.

**Steps:**
1. Accessible blocks (option 1) and allocated blocks (option 2) count blocks, not records-per-block.
2. The packing ratio of records into a block is the blocking factor.
3. It affects I/O efficiency — bigger factor, fewer I/Os per scan.
4. Logical records in one physical record → option 3.

**Trap:** Blocking factor is a PACKING ratio (records per block) — never a count of blocks.

</details>

### 563. Which of these is a component of a process precedence sequence?

1. Process name
2. Concurrency operator
3. Sequence operator ';'
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Components of a process precedence sequence.

**The one fact/formula you need:** Precedence sequences use process NAMES, concurrency operators, and the sequencing operator ';'.

**Steps:**
1. Names identify which process each fragment belongs to.
2. Concurrency operators spawn parallel paths.
3. The sequence operator orders steps.
4. All of the above → option 4.

**Trap:** A precedence graph needs all three ingredients — names, parallelism, and ordering.

</details>

### 564. Which amongst the following is valid syntax of the Fork and Join Primitive?

1. Fork
2. For
3. Fork
4. Fork

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Fork

**What this question is asking:** Valid syntax of the Fork and Join primitive.

**The one fact/formula you need:** Fork takes a LABEL marking where the new process starts: "Fork <label>".

**Steps:**
1. The bank's valid form is the FORK statement with a label.
2. This scrape's options are mangled (all printed identically) — the bank keys option 1.
3. Join then merges the forked paths back.
4. Fork → option 1.

**Trap:** The option text is corrupted by scraping; rely on the hint's form: Fork <label>, with Join rejoining.

</details>

### 565. Nested Macro calls are expanded using the:

1. FIFO rule (First in first out)
2. FILO rule (First in last out)
3. LIFO (Last in First out)
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. LIFO (Last in First out)

**What this question is asking:** Rule followed when nested macro calls are expanded.

**The one fact/formula you need:** Nested macros expand in LIFO order — like a stack, the most recently invoked macro body expands first.

**Steps:**
1. Macro invocations stack up as the assembler meets them.
2. Expansion pops from the top — newest invocation first.
3. LIFO → option 3.

**Trap:** FIFO/FILO/LILO distractors describe queue-like rules — macro expansion is strictly stack-ordered.

</details>

### 566. A parser which is a variant of top-down parsing without backtracking is:

1. Recursive Descent
2. LL(1) parser
3. Operator Precedence
4. LALR Parser

<details>

<summary>Show me the answer</summary>

**Answer:** 2. LL(1) parser

**What this question is asking:** Top-down parser variant that needs NO backtracking.

**The one fact/formula you need:** The LL(1) parser decides productions using ONE token of lookahead — no backtracking needed.

**Steps:**
1. Plain recursive descent (option 1) DOES backtrack.
2. Operator precedence (option 3) and LALR (option 4) are bottom-up methods.
3. LL(1)'s single-token lookahead picks the right rule deterministically.
4. LL(1) parser → option 2.

**Trap:** The "1" in LL(1) IS the anti-backtracking trick — one lookahead token suffices.

</details>

### 567. The expansion of nested macro calls follows:

1. FIFO rule
2. LILO rule
3. LIFO rule
4. Priority rule

<details>

<summary>Show me the answer</summary>

**Answer:** 3. LIFO rule

**What this question is asking:** Rule followed when nested macro calls are expanded.

**The one fact/formula you need:** Nested macros expand in LIFO order — like a stack, the most recently invoked macro body expands first.

**Steps:**
1. Macro invocations stack up as the assembler meets them.
2. Expansion pops from the top — newest invocation first.
3. LIFO → option 3.

**Trap:** FIFO/FILO/LILO distractors describe queue-like rules — macro expansion is strictly stack-ordered.

</details>

### 568. In a two-pass assembler, the task of the Pass II is to:

1. Separate the symbol, mnemonic opcode, and operand fields
2. Build the symbol table
3. Construct intermediate code
4. Synthesize the target program

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Synthesize the target program

**What this question is asking:** What Pass II of a two-pass assembler does.

**The one fact/formula you need:** Pass I builds the symbol table; Pass II SYNTHESIZES the target program.

**Steps:**
1. Field separation (option 1) and symbol-table building (option 2) are PASS I work.
2. With addresses now known, pass II emits the machine code.
3. Intermediate code construction (option 3) is not an assembler task.
4. Synthesize the target program → option 4.

**Trap:** Pass 1 DEFINES (table, location counter); pass 2 GENERATES — the division is always tested.

</details>

### 569. A linker program:

1. Places the program in the memory for the purpose of execution
2. Relocates the program to execute from the specific memory area allocated to it
3. Links the program with other programs needed for its execution
4. Interfaces the program with the entities generating its input data

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Links the program with other programs needed for its execution

**What this question is asking:** What a linker program does.

**The one fact/formula you need:** The linker LINKS the program with other programs/modules needed for execution.

**Steps:**
1. Placing in memory (option 1) is the LOADER's job.
2. Relocation to an allocated area (option 2) is the relocating loader's work.
3. Input-data interfacing (option 4) is not linking.
4. Links with other needed programs → option 3.

**Trap:** Linker JOINS modules and resolves externals; loader PLACES the result in memory (cf. Q334, Q595).

</details>

### 570. Which scheduling policy is most suitable for a time-shared operating system?

1. Shortest-job First
2. Round-Robin
3. Elevator
4. First-Come-First-Serve

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Round-Robin

**What this question is asking:** The scheduling policy most suitable for a time-shared OS.

**The one fact/formula you need:** ROUND ROBIN — equal quanta give every user a fair slice.

**Steps:**
1. SJF (option 1) needs burst estimates and favors short jobs — unfair to interactive users.
2. Elevator (option 3) is DISK scheduling, a decoy here.
3. FCFS (option 4) lets one long job monopolize the machine.
4. RR's fixed quantum gives every user a fair slice → option 2.

**Trap:** Time sharing = fairness by design — RR is its canonical policy (cf. Q328, Q508).

</details>

### 571. A critical section is a program segment:

1. Which should run in a certain specified amount of time
2. Which avoids deadlocks
3. Where shared resources are accessed
4. Which must be enclosed by a pair of semaphore operations, P and V

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Where shared resources are accessed

**What this question is asking:** What a critical section IS.

**The one fact/formula you need:** A critical section is the code segment where SHARED RESOURCES are accessed.

**Steps:**
1. Timing requirements (option 1) and deadlock avoidance (option 2) are not its definition.
2. Being enclosed in P/V operations (option 4) is how it is PROTECTED, not what it is.
3. Shared-resource access is the essence.
4. Where shared resources are accessed → option 3.

**Trap:** Same family as Q352/Q636 — the definition (shared access) vs the protection (P/V bracket) are different blanks.

</details>

### 572. An operating system contains 3 user processes each requiring 2 units of resource R. The minimum number of units of R such that no deadlocks will ever arise is:

1. 4
2. 3
3. 5
4. 6

<details>

<summary>Show me the answer</summary>

**Answer:** 1. 4

**What this question is asking:** Minimum units of resource R so 3 processes (each needing 2 units) can NEVER deadlock.

**The one fact/formula you need:** Deadlock-free guarantee: n processes each needing k units → minimum units = n*(k-1) + 1.

**Steps:**
1. n = 3 processes, k = 2 units each.
2. Worst case: every process holds k-1 = 1 unit → 3 units held, nobody can finish.
3. One extra unit lets SOME process reach its 2 and complete, releasing resources.
4. n*(k-1)+1 = 3*1 + 1 = 4.
5. 4 → option 1.

**Trap:** With only 3 units all three could hold one each and wait forever — the +1 is what guarantees progress.

</details>

### 573. Locality of reference implies that the page reference being made by a process:

1. Will always be to the page used in the previous page reference
2. Is likely to be the one of the pages used in the last few page references
3. Will always be to one of the pages existing in memory
4. Will always lead to a page fault

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Is likely to be the one of the pages used in the last few page references

**What this question is asking:** What locality of reference implies about the next page reference.

**The one fact/formula you need:** Locality: the next reference is LIKELY to be among the pages used RECENTLY (temporal locality).

**Steps:**
1. "Always the previous page" (option 1) is too strict — locality is a tendency, not a chain.
2. Pages in memory (option 3) and forced faults (option 4) are unrelated claims.
3. Recent references predict future ones.
4. Likely among pages used in the last few references → option 2.

**Trap:** Locality powers LRU and caching — "likely", never "always" (cf. Q407, Q598).

</details>

### 574. This of these is not a part of Synthesis phase:

1. Obtain machine code corresponding to the mnemonic from the Mnemonics table
2. Obtain address of a memory operand from the symbol table
3. Perform LC processing
4. Synthesize a machine instruction or the machine form of a constant

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Perform LC processing

**What this question is asking:** Which task is NOT part of the assembler's synthesis phase.

**The one fact/formula you need:** Location-counter (LC) processing belongs to the ANALYSIS phase, not synthesis.

**Steps:**
1. Fetching opcodes from the mnemonic table (option 1), addresses from the symbol table (option 2), and emitting instructions/constants (option 4) ARE synthesis.
2. LC bookkeeping happens while ANALYZING instructions.
3. LC processing → option 3.

**Trap:** Analysis = understand and locate; synthesis = emit machine code — LC is an analysis bookkeeping task.

</details>

### 575. The syntax of the assembler directive EQU is:

1. EQU
2. EQU
3. EQU
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. EQU

**What this question is asking:** The syntax of the assembler directive EQU.

**The one fact/formula you need:** EQU assigns a value to a symbol: "<symbol> EQU <expression>".

**Steps:**
1. EQU defines a symbolic constant (no memory allocated).
2. This scrape's options are mangled (all printed as bare "EQU") — the bank keys option 3.
3. The hint's form is the standard one.
4. EQU → option 3.

**Trap:** Options are corrupted by scraping; the directive's real syntax is symbol EQU value.

</details>

### 576. The following features are needed to implement top-down parsing:

1. Source string marker
2. Matching and Backtracking
3. Prediction making mechanism
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Features needed to implement top-down parsing.

**The one fact/formula you need:** Top-down parsing needs a source-string marker, matching with BACKTRACKING, and a prediction mechanism.

**Steps:**
1. The marker tracks progress through the input string.
2. Matching plus backtracking explores wrong productions.
3. Prediction picks which rule to try first (LL(1) uses lookahead to avoid it — cf. Q566).
4. All of the above → option 4.

**Trap:** Backtracking is listed as REQUIRED for general top-down parsing — LL(1) is the special no-backtrack case.

</details>

### 577. A macro definition consists of:

1. Macro prototype statement
2. Macro pre-processor statements
3. One or more model statements
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** What a macro definition consists of.

**The one fact/formula you need:** A macro definition = macro prototype statement + pre-processor statements + one or more model (body) statements.

**Steps:**
1. The prototype names the macro and its parameters.
2. Pre-processor statements set expansion context.
3. Model statements form the body injected at each call.
4. All of the above → option 4.

**Trap:** Definition (macro name/body) vs invocation (the call site) — this question is the DEFINITION's parts.

</details>

### 578. The main reason to encrypt a file is to:

1. Reduce its size
2. Prepare it for backup
3. Secure it for transmission
4. Include it in the start-up sequence

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Secure it for transmission

**What this question is asking:** The main reason to encrypt a file.

**The one fact/formula you need:** Encryption SECURES data for transmission/storage — confidentiality.

**Steps:**
1. Encryption does not shrink files (option 1) — that is compression.
2. Backup preparation (option 2) and start-up inclusion (option 4) are unrelated.
3. Protecting contents from unauthorized readers is the purpose.
4. Secure it for transmission → option 3.

**Trap:** Encryption ≠ compression ≠ backup — confidentiality is the only goal here.

</details>

### 579. This of the following is not a key piece of information, stored in a single page table entry, assuming pure paging and virtual memory:

1. Frame number
2. A bit indicating whether the page is in physical memory or on the disk
3. A reference for the disk block that stores the page
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. A reference for the disk block that stores the page

**What this question is asking:** Which is NOT stored in a single page table entry (pure paging).

**The one fact/formula you need:** A PTE holds the FRAME NUMBER + valid bit (+ protection/reference bits) — NOT a disk-block pointer.

**Steps:**
1. Frame number (option 1) and the in-memory/on-disk bit (option 2) are core PTE fields.
2. When off-memory, the page's disk location is found via the page table's structure elsewhere, not per-entry disk references in this model.
3. The odd item out → option 3.

**Trap:** PTE = where-in-memory + status bits; the bank keys the disk-block reference as absent.

</details>

### 580. A UNIX device driver is:

1. Structured into two halves called top half and bottom half
2. Three equal partitions
3. Unstructured
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Structured into two halves called top half and bottom half

**What this question is asking:** How a UNIX device driver is structured.

**The one fact/formula you need:** UNIX drivers split into a TOP HALF (interrupt handler) and a BOTTOM HALF (deferred work).

**Steps:**
1. The top half runs at interrupt time — quick, minimal work.
2. The bottom half does the slow processing later, with interrupts enabled.
3. Not three equal partitions (option 2) and not unstructured (option 3).
4. Two halves: top and bottom → option 1.

**Trap:** Splitting keeps interrupt latency SHORT — the classic UNIX driver design.

</details>

### 581. The following is not a layer of IO management module:

1. PIOCS (Physical Input Output Control System)
2. LIOCS (Logical Input Output Control System)
3. FS (File System)
4. MCS (Management Control System)

<details>

<summary>Show me the answer</summary>

**Answer:** 4. MCS (Management Control System)

**What this question is asking:** Which is NOT a layer of the I/O management module.

**The one fact/formula you need:** The I/O layers are PIOCS, LIOCS, and the file system — "MCS" is not one.

**Steps:**
1. LIOCS handles logical I/O; PIOCS handles physical device control.
2. The file system sits atop them, mapping files to I/O.
3. "Management Control System" (option 4) is an invented layer.
4. MCS → option 4.

**Trap:** The real stack: programs → LIOCS → file system → PIOCS → devices; MCS appears nowhere.

</details>

### 582. Which amongst the following is not a valid page replacement policy?

1. LRU policy (Least Recently Used)
2. FIFO policy (First in first out)
3. RU policy (Recurrently used)
4. Optimal page replacement policy

<details>

<summary>Show me the answer</summary>

**Answer:** 3. RU policy (Recurrently used)

**What this question is asking:** Which is NOT a valid page replacement policy.

**The one fact/formula you need:** Valid policies: OPTIMAL, LRU, FIFO (plus NRU, LFU, clock) — "RU (Recurrently Used)" does not exist.

**Steps:**
1. LRU (option 1), FIFO (option 2), and optimal (option 4) are all real.
2. The RU expansion is a fabricated name.
3. RU policy → option 3.

**Trap:** Watch for invented acronyms — every real policy has a standard expansion you should recognize.

</details>

### 583. Consider a program with a linked origin of 5000. Let the memory area allocated to it have the start address of 70000. Which amongst the following will be the value to be loaded in the relocation register?

1. 20000
2. 50000
3. 70000
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. None of the above

**What this question is asking:** Value to load in the relocation register (linked origin 5000, allocated start 70000).

**The one fact/formula you need:** Relocation register = ACTUAL start − linked origin.

**Steps:**
1. Actual start = 70000; linked origin = 5000.
2. Register value = 70000 − 5000 = 65000.
3. The options offer 20000, 50000, 70000 — none equals 65000.
4. None of the above → option 4.

**Trap:** Do NOT pick 70000 (the raw start) — the register carries the OFFSET between origins.

</details>

### 584. An assembly language is a:

1. Low-level programming language
2. Middle-level programming language
3. High-level programming language
4. Internet-based programming language

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Low-level programming language

**What this question is asking:** What level of language assembly language is.

**The one fact/formula you need:** Assembly language is a LOW-LEVEL language.

**Steps:**
1. High-level (option 3) and middle-level (option 2) languages abstract away hardware.
2. Assembly keeps 1:1 mapping to machine instructions — direct hardware control.
3. "Internet-based" (option 4) is invented.
4. Low-level programming language → option 1.

**Trap:** Mnemonic ≠ high-level: readability does not change the level — closeness to the opcode does.

</details>

### 585. TII stands for:

1. Table of Incomplete Instructions
2. Table of Information Instructions
3. Translation of Instructions Information
4. Translation of Information Instruction

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Table of Incomplete Instructions

**What this question is asking:** What TII stands for.

**The one fact/formula you need:** TII = TABLE OF INCOMPLETE INSTRUCTIONS (assembler bookkeeping for unresolved instructions).

**Steps:**
1. It tracks instructions not yet fully resolved during assembly.
2. The other expansions are fabricated word-salad.
3. Table of Incomplete Instructions → option 1.

**Trap:** "Incomplete" is the key word — TII holds items awaiting resolution, not information.

</details>

### 586. An analysis, which determines the syntactic structure of the source statement, is called:

1. Semantic Analysis
2. Syntax Analysis
3. Process Analysis
4. Function Analysis

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Syntax Analysis

**What this question is asking:** Analysis that determines the SYNTACTIC structure of a source statement.

**The one fact/formula you need:** Syntax analysis checks structure against the grammar.

**Steps:**
1. Semantic analysis (option 1) checks MEANING — the later phase.
2. Process/function analysis (options 3-4) are not compiler phases.
3. Structure determination is parsing's job.
4. Syntax analysis → option 2.

**Trap:** Syntax = form, semantics = meaning (cf. Q538, Q601) — the same split recurs.

</details>

### 587. Actions implementing instruction’s meaning are actually carried out by:

1. Instruction Fetch
2. Instruction Execution
3. Instruction Decode
4. Instruction Program

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Instruction Execution

**What this question is asking:** Which step actually carries out the actions implementing an instruction's meaning.

**The one fact/formula you need:** The EXECUTION phase performs the operations (fetch → decode → EXECUTE).

**Steps:**
1. Fetch (option 1) retrieves the instruction; decode (option 3) interprets it.
2. Neither fetch nor decode performs the operation.
3. "Instruction program" (option 4) is not a phase.
4. Instruction execution → option 2.

**Trap:** Decode UNDERSTANDS the opcode; execution DOES the work — understanding ≠ doing.

</details>

### 588. The field that contains a segment index or an internal index is called:

1. Target Datum
2. Segment Field
3. Target Offset
4. Fis Data

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Segment Field

**What this question is asking:** Name of the field holding a segment index or internal index.

**The one fact/formula you need:** The SEGMENT FIELD names which segment/index an address belongs to.

**Steps:**
1. The target datum (option 1) and target offset (option 3) name the INSIDE of a segment, not the segment itself.
2. "Fis data" (option 4) is scrape noise.
3. The indexing field is the segment field.
4. Segment field → option 2.

**Trap:** Segment FIELD = which segment; offset = where within it — the pair completes a logical address.

</details>

### 589. A program in execution is called:

1. Process
2. CPU
3. Function
4. Memory

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Process

**What this question is asking:** What a program in execution is called.

**The one fact/formula you need:** PROCESS = a program in execution.

**Steps:**
1. CPU (option 2) and memory (option 4) are hardware the process uses.
2. Function (option 3) is a language-level unit.
3. The running instance is the process.
4. Process → option 1.

**Trap:** Same definition as Q543/Q608 — execution is what converts program into process.

</details>

### 590. Jobs which are admitted to the system for processing are called:

1. Long-term scheduling
2. Medium-term scheduling
3. Short-term scheduling
4. Queuing

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Long-term scheduling

**What this question is asking:** What the admitting of jobs into the system for processing is called.

**The one fact/formula you need:** Long-term (job) SCHEDULING is the admission function.

**Steps:**
1. Medium-term (option 2) swaps processes; short-term (option 3) selects ready ones for CPU.
2. Queuing (option 4) is where jobs wait, not the act of admission.
3. Admitting jobs from secondary storage is long-term scheduling.
4. Long-term scheduling → option 1.

**Trap:** Three schedulers, three moments: admit (long), swap (medium), dispatch-select (short).

</details>

### 591. A set of techniques that allow executing a program which is not entirely in memory is called:

1. Demand Paging
2. Auxiliary Memory
3. Virtual Memory
4. Secondary Memory

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Virtual Memory

**What this question is asking:** Set of techniques allowing execution of a program not entirely in memory.

**The one fact/formula you need:** VIRTUAL MEMORY — programs run with only parts resident.

**Steps:**
1. Demand paging (option 1) is one IMPLEMENTATION of it.
2. Auxiliary/secondary memory (options 2, 4) are the storage used, not the technique.
3. The umbrella technique is virtual memory.
4. Virtual memory → option 3.

**Trap:** Demand paging implements virtual memory — technique vs implementation, different blanks.

</details>

### 592. SSTF stands for:

1. Shortest-Seek-Time-First scheduling
2. Simple-Seek-Time-First
3. Small–Small-Time-First
4. Small-Simple-Time-First scheduling

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Shortest-Seek-Time-First scheduling

**What this question is asking:** What SSTF stands for.

**The one fact/formula you need:** SSTF = SHORTEST-SEEK-TIME-FIRST disk scheduling.

**Steps:**
1. It services the request closest to the current head position.
2. The other expansions are fabricated.
3. Shortest-Seek-Time-First scheduling → option 1.

**Trap:** SSTF minimizes each individual seek but can STARVE distant requests — FCFS never starves.

</details>

### 593. Before proceeding with its execution, each process must acquire all the resources it needs is called:

1. Hold and Wait
2. Circular Wait
3. No Pre-emption
4. Starvation

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Hold and Wait

**What this question is asking:** The condition related to acquiring all needed resources before execution proceeds.

**The one fact/formula you need:** This behavior targets the HOLD AND WAIT condition (requiring everything upfront BREAKS it).

**Steps:**
1. Circular wait (option 2) is a cycle of dependencies; no preemption (option 3) is about forced removal.
2. Starvation (option 4) is priority unfairness.
3. The bank keys this behavior to hold and wait.
4. Hold and wait → option 1.

**Trap:** Demanding ALL resources at once is a PREVENTION strategy against hold-and-wait — the condition it addresses is option 1.

</details>

### 594. Relocation bits used by relocating loader are specified by:

1. Relocating loader itself
2. Macro processor
3. Assembler or Translator
4. Both (A) and (B)

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Assembler or Translator

**What this question is asking:** Who specifies the relocation bits used by a relocating loader.

**The one fact/formula you need:** The ASSEMBLER/TRANSLATOR marks relocatable spots at translation time.

**Steps:**
1. The loader itself (option 1) CONSUMES the bits — it cannot know which addresses are relocatable.
2. A macro processor (option 2) expands macros — unrelated.
3. Only the translator knows absolute vs relative addresses.
4. Assembler or translator → option 3.

**Trap:** Generator vs consumer: translator GENERATES relocation bits; loader CONSUMES them (cf. Q370).

</details>

### 595. Resolution of externally defined symbols is performed by:

1. Linker
2. Compiler
3. Loader
4. Editor

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Linker

**What this question is asking:** Who resolves externally defined symbols.

**The one fact/formula you need:** The LINKER binds external references between object modules.

**Steps:**
1. The compiler (option 2) produces objects with UNresolved externals.
2. The loader (option 3) places the linked program in memory; the editor (option 4) edits text.
3. Cross-module symbol binding is the linker's job.
4. Linker → option 1.

**Trap:** Same fact recurs at Q349/Q403 with different option positions — always read which number says linker.

</details>

### 596. Relocation programs:

1. Cannot be used with fixed partitions
2. Can be loaded almost anywhere in memory
3. Do not need a linker
4. Can be loaded only at one specific location

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Can be loaded almost anywhere in memory

**What this question is asking:** What relocatable programs can do.

**The one fact/formula you need:** Relocatable programs can be loaded ALMOST ANYWHERE in memory.

**Steps:**
1. The loader adjusts their addresses at load time (relocation info, cf. Q221).
2. One specific location (option 4) describes ABSOLUTE code.
3. Can be loaded almost anywhere → option 2.

**Trap:** "Do not need a linker" (option 3) is false — multi-module programs still link.

</details>

### 597. Authentication is a fundamental building block in most computers:

1. Security Context
2. Execution Context
3. Control Context
4. Performance Context

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Security Context

**What this question is asking:** What context authentication is a fundamental building block of.

**The one fact/formula you need:** Authentication belongs to the SECURITY context.

**Steps:**
1. Verifying identity is about protecting the system — security.
2. Execution, control, and performance contexts (options 2-4) don't concern identity.
3. Authentication anchors security.
4. Security context → option 1.

**Trap:** Authentication (who are you) vs authorization (what may you do) — both live in security.

</details>

### 598. Page fault frequency in an operating system is reduced when the:

1. Processes tend to be I/O-bound
2. Size of pages is reduced
3. Processes tend to be CPU-bound
4. Locality of reference is applicable to the process

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Locality of reference is applicable to the process

**What this question is asking:** What reduces page fault frequency.

**The one fact/formula you need:** LOCALITY OF REFERENCE — hot pages stay resident, so faults drop.

**Steps:**
1. I/O-bound (option 1) and CPU-bound (option 3) behavior doesn't directly cut faults.
2. Smaller pages (option 2) INCREASE faults — more pages to miss.
3. Locality keeps the working set in memory.
4. Locality of reference applies → option 4.

**Trap:** Locality is THE fault-reduction principle — every replacement policy exists to exploit it (cf. Q304).

</details>

### 599. Which of the following are language processors?

1. Assembler
2. Interpreter
3. Compiler
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Which are language processors.

**The one fact/formula you need:** Assemblers, interpreters, and compilers are ALL language processors (translators).

**Steps:**
1. Each converts source language to machine-executable form.
2. Assembler: low-level source; compiler: high-level source; interpreter: on-the-fly.
3. None is excluded.
4. All of the above → option 4.

**Trap:** "Language processor" is the umbrella term for all three translators.

</details>

### 600. Virtual memory can be implemented with:

1. Segmentation
2. None
3. Paging
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** What virtual memory can be implemented with.

**The one fact/formula you need:** Virtual memory can be built on PAGING or SEGMENTATION (or both).

**Steps:**
1. Paging maps pages to frames; segmentation maps variable segments.
2. Both are legitimate implementation bases.
3. The bank's key is "all of the above" despite the odd "None" option.
4. All of the above → option 4.

**Trap:** The option list is sloppy (contains "None" AND "all") — the fact to keep: paging and segmentation BOTH implement VM.

</details>

### 601. Recognition of basic syntactic constructs through reductions, this task is performed by:

1. Lexical Analysis
2. Semantic Analysis
3. Syntax Analysis
4. Structure Analysis

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Syntax Analysis

**What this question is asking:** Which phase recognizes basic syntactic constructs through reductions.

**The one fact/formula you need:** Syntax analysis recognizes STRUCTURES by reducing the token stream into constructs.

**Steps:**
1. Lexical analysis (option 1) handles basic ELEMENTS, not constructs.
2. Semantic analysis (option 2) checks meaning — the later phase.
3. Reductions to basic syntactic constructs = syntax analysis.
4. Syntax analysis → option 3.

**Trap:** The same fact is keyed at option 1 in Q448 — always read which option number names the phase.

</details>

### 602. A grammar for a programming language is a formal description of:

1. Syntax
2. Structure
3. Semantics
4. Code

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Syntax

**What this question is asking:** What a grammar formally describes about a programming language.

**The one fact/formula you need:** A grammar formally describes the language's SYNTAX.

**Steps:**
1. Syntax = the rules for building valid programs.
2. Semantics (option 3) describes MEANING; code (option 4) is the program itself.
3. Structure description is the grammar's job.
4. Syntax → option 1.

**Trap:** Grammar = syntax; semantics is a separate, later concern (cf. Q538, Q586).

</details>

### 603. ______is a technique of temporarily removing inactive programs from the memory of a computer system:

1. Swapping
2. Semaphore
3. Spooling
4. Scheduler

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Swapping

**What this question is asking:** Technique for temporarily removing inactive programs from memory.

**The one fact/formula you need:** SWAPPING moves inactive processes to secondary storage to free memory.

**Steps:**
1. Semaphore (option 2) synchronizes processes; spooling (option 3) queues I/O jobs.
2. The scheduler (option 4) decides WHO runs — it does not move programs.
3. Moving inactive programs out of memory is swapping.
4. Swapping → option 1.

**Trap:** Swapping = the MOVEMENT; scheduling = the DECISION (cf. Q441, Q452).

</details>

### 604. ______is a technique of improving the priority of processes waiting in the queue for CPU allocation:

1. Starvation
2. Revocation
3. Aging
4. Relocation

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Aging

**What this question is asking:** Technique that raises the priority of processes waiting for the CPU.

**The one fact/formula you need:** AGING gradually boosts the priority of long-waiting processes.

**Steps:**
1. Starvation (option 1) is the PROBLEM aging fixes.
2. Revocation (option 2) and relocation (option 4) are unrelated.
3. Longer wait → higher priority, until the process runs.
4. Aging → option 3.

**Trap:** Aging is the standard starvation cure (cf. Q502, Q620).

</details>

### 605. ______is the time required by a sector to reach below the read/write head:

1. Seek Time
2. Access Time
3. Latency Time
4. None

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Latency Time

**What this question is asking:** Time required for a sector to rotate under the read/write head.

**The one fact/formula you need:** ROTATIONAL LATENCY = waiting for the desired sector to arrive under the head.

**Steps:**
1. Seek time (option 1) is arm movement to the track — a different positioning cost.
2. Access time (option 2) is the TOTAL (seek + latency + transfer).
3. The sector arriving under the head is latency time.
4. Latency time → option 3.

**Trap:** Seek = WHERE; latency = WHEN — the two positioning costs are always tested together (cf. Q492).

</details>

### 606. Which of the following is the most general phase-structured grammar?

1. Context-Sensitive
2. Context-Free
3. Regular
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Context-Sensitive

**What this question is asking:** The most general phase-structured grammar.

**The one fact/formula you need:** Chomsky hierarchy: context-sensitive is the broadest class listed (it contains context-free, which contains regular).

**Steps:**
1. Regular (option 3) and context-free (option 2) are more restrictive.
2. Context-sensitive rules may depend on surrounding symbols — the widest power here.
3. The most general is context-sensitive.
4. Context-sensitive → option 1.

**Trap:** "Most general" = the LARGEST language class among the choices.

</details>

### 607. File record length:

1. Should always be fixed
2. Should always be variable
3. Depends upon the size of the file
4. Should be chosen to match the data characteristics

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Should be chosen to match the data characteristics

**What this question is asking:** How file record length should be chosen.

**The one fact/formula you need:** Record length should MATCH THE DATA CHARACTERISTICS.

**Steps:**
1. Neither always-fixed (option 1) nor always-variable (option 2) is universal.
2. File size (option 3) doesn't determine record length.
3. Choose to match the data → option 4.

**Trap:** The absolute words "always" in options 1-2 are the giveaway — design follows the data.

</details>

### 608. The process is:

1. An instance of a program in execution
2. A program only
3. Processor state
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. An instance of a program in execution

**What this question is asking:** What a process is (this question's phrasing).

**The one fact/formula you need:** A process is an INSTANCE OF A PROGRAM IN EXECUTION — code, data, and resources together.

**Steps:**
1. A program only (option 2) is passive — on disk, not running.
2. Processor state (option 3) is only PART of what a process carries.
3. The running instance is the process.
4. An instance of a program in execution → option 1.

**Trap:** Same definition family as Q589/Q609 — execution is what turns a program into a process.

</details>

### 609. A program is passive while a process is:

1. Inactive
2. Spontaneous
3. Active
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Active

**What this question is asking:** Program vs process — which one is active.

**The one fact/formula you need:** A program is PASSIVE (on disk); a process is ACTIVE (executing).

**Steps:**
1. Inactive (option 1) is the opposite of what a running process is.
2. Spontaneous (option 2) is not a systems term.
3. The process is the active entity.
4. Active → option 3.

**Trap:** Passive = the file on disk; active = the execution in memory (cf. Q608).

</details>

### 610. A process is created and is initially put in the:

1. Ready queue
2. Device output
3. Any of the above
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Ready queue

**What this question is asking:** Where a newly created process is initially placed.

**The one fact/formula you need:** A new process enters the READY QUEUE, waiting to be scheduled.

**Steps:**
1. Device output (option 2) is not a queue processes enter at creation.
2. "Any of the above" (option 3) is too loose — there is one specific queue.
3. The PCB is built and the process waits in the ready queue.
4. Ready queue → option 1.

**Trap:** Created → ready → (dispatch) running → (I/O) blocked — the state cycle starts at ready.

</details>

### 611. Exit() system call results in:

1. Forced termination
2. Normal termination
3. Abnormal termination
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Normal termination

**What this question is asking:** What the Exit() system call produces.

**The one fact/formula you need:** Exit() terminates a process NORMALLY, releasing its resources.

**Steps:**
1. Forced (option 1) and abnormal (option 3) terminations come from errors or external kills.
2. Exit() is the process's own orderly finish.
3. Normal termination with cleanup.
4. Normal termination → option 2.

**Trap:** Exit() = voluntary/normal; error or parent kill = abnormal/forced.

</details>

### 612. A thread is a:

1. Task
2. Process
3. Program
4. Lightweight process

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Lightweight process

**What this question is asking:** What a thread is.

**The one fact/formula you need:** A thread is a LIGHTWEIGHT PROCESS sharing its process's memory.

**Steps:**
1. A task (option 1) and program (option 3) are too vague or wrong.
2. A full process (option 2) has its own address space — a thread does not.
3. Threads are lightweight: shared resources, cheap switches.
4. Lightweight process → option 4.

**Trap:** Mirror of Q629: process = heavyweight, thread = lightweight.

</details>

### 613. Generally, we have user-level threads and:

1. Programmer-level thread
2. Kernel-level thread
3. Program-level thread
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Kernel-level thread

**What this question is asking:** The thread family that pairs with user-level threads.

**The one fact/formula you need:** Threads come in USER-LEVEL (managed by the application) and KERNEL-LEVEL (managed by the OS).

**Steps:**
1. "Programmer-level" (option 1) and "program-level" (option 3) are invented names.
2. The OS manages the second family.
3. The pairing is user-level + kernel-level.
4. Kernel-level thread → option 2.

**Trap:** User-level = fast, invisible to the OS; kernel-level = scheduled by the OS.

</details>

### 614. IPCs can be done through:

1. Mails
2. Messages
3. System calls
4. Traps

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Messages

**What this question is asking:** The mechanism IPC is done through (this question's option layout).

**The one fact/formula you need:** MESSAGES are a classic IPC mechanism (with shared memory and pipes).

**Steps:**
1. Mail (option 1) is a user application, not the OS IPC primitive.
2. System calls (option 3) request services; traps (option 4) are the hardware exception path.
3. Processes exchange messages through the kernel.
4. Messages → option 2.

**Trap:** Same fact as Q501 but a different option layout — messages is option 2 here, option 3 there.

</details>

### 615. RR scheduling is a preemptive version of:

1. FIFO
2. SJF
3. MLQ
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. FIFO

**What this question is asking:** RR scheduling is the preemptive version of which algorithm.

**The one fact/formula you need:** ROUND ROBIN = PREEMPTIVE FIFO (arrival-order service plus a quantum timer).

**Steps:**
1. Jobs still queue in arrival order — the FIFO backbone.
2. SJF (option 2) and MLQ (option 3) reorder by length or class; RR does not.
3. Quantum expiry adds preemption to FIFO.
4. FIFO → option 1.

**Trap:** Same fact as Q512 — RR keeps FIFO's ordering and adds a clock.

</details>

### 616. A scheduling where in the jobs are allowed to move between the queues:

1. Multilevel queue scheduling
2. Multilevel feedback scheduling
3. RR scheduling
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Multilevel feedback scheduling

**What this question is asking:** Scheduling where jobs are allowed to move between queues.

**The one fact/formula you need:** MULTILEVEL FEEDBACK QUEUES let processes move between queues based on observed behavior.

**Steps:**
1. Plain multilevel queue (option 1) has fixed classes — no movement.
2. RR (option 3) cycles within one queue.
3. Feedback queues demote long-running jobs and promote interactive ones.
4. Multilevel feedback scheduling → option 2.

**Trap:** The keyword is MOVE — plain multilevel queue cannot move jobs between queues.

</details>

### 617. In RR Scheduling, a ready queue is treated as:

1. Circular queue
2. Doubly linked list
3. Stack
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Circular queue

**What this question is asking:** How the ready queue is treated in RR scheduling.

**The one fact/formula you need:** The RR ready queue is a CIRCULAR QUEUE (FIFO ring).

**Steps:**
1. A doubly linked list (option 2) is an implementation detail, not the queue's character.
2. A stack (option 3) would be LIFO — the opposite of fair rotation.
3. Each process takes a slice, then goes to the rear.
4. Circular queue → option 1.

**Trap:** Circular = the quantum cycle; the queue itself stays FIFO.

</details>

### 618. FIFO scheduling is:

1. Preemptive
2. Non-preemptive
3. Deadline scheduling
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Non-preemptive

**What this question is asking:** Whether FIFO scheduling is preemptive.

**The one fact/formula you need:** FIFO is NON-PREEMPTIVE — once started, a process runs to completion.

**Steps:**
1. No timer interrupts a running job in plain FCFS.
2. Deadline scheduling (option 3) is a different family.
3. A process keeps the CPU until it completes or blocks.
4. Non-preemptive → option 2.

**Trap:** FCFS non-preemptive; RR preemptive — same ordering, different CPU policy (cf. Q615).

</details>

### 619. The indefinite blocking of low-priority processes by high-priority processes is known as:

1. Starvation
2. Deadlock
3. Aging
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Starvation

**What this question is asking:** Name for the indefinite blocking of low-priority processes.

**The one fact/formula you need:** STARVATION = a process waits forever because higher-priority jobs keep arriving.

**Steps:**
1. Deadlock (option 2) is a circular hold-and-wait — a different failure.
2. Aging (option 3) is the CURE, not the problem.
3. Low-priority processes blocked indefinitely = starvation.
4. Starvation → option 1.

**Trap:** Starvation = unlucky but breakable; deadlock = circular and permanent (cf. Q528).

</details>

### 620. The technique of gradually increasing the priority of processes that wait in the system for a long time is called:

1. Aging
2. Throughput
3. FCFS
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Aging

**What this question is asking:** Name for gradually increasing the priority of long-waiting processes.

**The one fact/formula you need:** That technique is AGING.

**Steps:**
1. Throughput (option 2) and FCFS (option 3) are unrelated.
2. Longer wait → priority creeps up until the process runs.
3. The technique's name is aging.
4. Aging → option 1.

**Trap:** Aging is the starvation cure (Q502, Q604) — same concept, different option positions.

</details>

### 621. The main objective of scheduling is:

1. CPU utilization
2. Increase the throughput
3. Both A and B
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Both A and B

**What this question is asking:** Main objective of scheduling.

**The one fact/formula you need:** Scheduling aims to maximize CPU utilization AND throughput.

**Steps:**
1. CPU utilization (option 1) alone is only half the goal.
2. Throughput (option 2) alone is the other half.
3. The bank keys both together.
4. Both A and B → option 3.

**Trap:** The full objective list also includes turnaround, waiting, and response time — cf. Q509.

</details>

### 622. The total time elapsed from the time the job is submitted (or process is created) to the time the job (or process) is completed is called:

1. Response time
2. Waiting time
3. Turnaround time
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Turnaround time

**What this question is asking:** Name for the total time from submission to completion.

**The one fact/formula you need:** TURNAROUND TIME = submission → completion.

**Steps:**
1. Response time (option 1) is time to FIRST output.
2. Waiting time (option 2) counts only ready-queue time.
3. The full submission-to-completion span is turnaround time.
4. Turnaround time → option 3.

**Trap:** Three intervals to keep straight: turnaround (whole job), response (first sign), waiting (queue only) — cf. Q544.

</details>

### 623. ______is defined as the average fraction of time during which the CPU is busy, executing either user programs or system modules:

1. Throughput
2. CPU utilization
3. Response time
4. Waiting time

<details>

<summary>Show me the answer</summary>

**Answer:** 2. CPU utilization

**What this question is asking:** Name for the average fraction of time the CPU is busy.

**The one fact/formula you need:** CPU UTILIZATION = the fraction of time the CPU executes work.

**Steps:**
1. Throughput (option 1) counts completions per unit time — a RATE, not a fraction.
2. Response time (option 3) and waiting time (option 4) are per-process measures.
3. "Fraction of time busy" is utilization by definition.
4. CPU utilization → option 2.

**Trap:** Utilization = fraction busy; throughput = jobs per second — different yardsticks (cf. Q503).

</details>

### 624. In ______scheduling, if once a process has been allocated CPU, then the CPU cannot be taken away from that process:

1. Pre-emptive scheduling
2. Non-preemptive scheduling
3. Both A and C
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Non-preemptive scheduling

**What this question is asking:** Scheduling where, once the CPU is allocated, it cannot be taken away.

**The one fact/formula you need:** NON-PREEMPTIVE scheduling never steals the CPU from a running process.

**Steps:**
1. Pre-emptive (option 1) is the opposite — it CAN take the CPU away.
2. "Both A and C" (option 3) pairs opposites — contradictory.
3. Once allocated, the process keeps the CPU until it completes or blocks.
4. Non-preemptive scheduling → option 2.

**Trap:** Mirror of Q625 — the same fact asked from both sides.

</details>

### 625. In ______, the CPU can be taken away before the completion of the process:

1. Pre-emptive scheduling
2. Non-preemptive
3. Both A and B
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Pre-emptive scheduling

**What this question is asking:** Scheduling where the CPU can be taken away before completion.

**The one fact/formula you need:** PRE-EMPTIVE scheduling forcibly removes the CPU (e.g., quantum expiry).

**Steps:**
1. Non-preemptive (option 2) never interrupts a running process.
2. "Both A and B" (option 3) contradicts itself — the two are opposites.
3. Early removal = preemption.
4. Pre-emptive scheduling → option 1.

**Trap:** Mirror of Q624; the definition also tested at Q551.

</details>

### 626. “If there are n-processes in a ready queue and the time quantum is ‘q’ time intervals, then each process gets ‘1/n’, of the CPU time in the chunks of at most ‘q’ units of time. Each process will have to wait for (n -1) x q time unit until its next time quantum comes in” This principle is suitable for which one of the following:

1. Round robin algorithm
2. SFJ
3. FCFS
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Round robin algorithm

**What this question is asking:** Which algorithm the quoted 1/n quantum principle describes.

**The one fact/formula you need:** Each of n processes gets at most q time per round, waiting for the other n-1 to be served — that is ROUND ROBIN.

**Steps:**
1. SJF (option 2) and FCFS (option 3) have no quantum rotation.
2. The formula describes equal shares in chunks of at most q.
3. That is RR's fairness principle.
4. Round robin algorithm → option 1.

**Trap:** The quoted wait for the other n-1 processes is RR's worst case between quanta — the formula is RR's signature.

</details>

### 627. Process can be in one of the following states:

1. New, Ready
2. Running
3. Waiting, Blocked, Terminate
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Which states a process can be in.

**The one fact/formula you need:** The full state set: NEW, READY, RUNNING, WAITING/BLOCKED, TERMINATED.

**Steps:**
1. New+ready (option 1), running (option 2), waiting/blocked/terminated (option 3) are all genuine states.
2. None is excluded.
3. All listed states are valid.
4. All of the above → option 4.

**Trap:** The three options together ARE the five-state diagram — cf. Q523, Q553.

</details>

### 628. Process is:

1. Loosely coupled
2. Tightly coupled
3. Both A and B
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Loosely coupled

**What this question is asking:** How processes are coupled (vs threads).

**The one fact/formula you need:** Processes are LOOSELY COUPLED — independent, communicating through IPC.

**Steps:**
1. Tightly coupled (option 2) describes THREADS, which share memory.
2. "Both A and B" (option 3) contradicts itself.
3. Processes run independently with separate address spaces.
4. Loosely coupled → option 1.

**Trap:** Process = loose coupling; thread = tight coupling (cf. Q629).

</details>

### 629. Process is:

1. Lightweight process
2. Heavyweight process
3. Tightly coupled
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Heavyweight process

**What this question is asking:** Process vs thread weight.

**The one fact/formula you need:** A process is a HEAVYWEIGHT entity (own address space); a thread is lightweight.

**Steps:**
1. Lightweight (option 1) is the THREAD's label.
2. Tightly coupled (option 3) again describes threads.
3. The process carries its own memory — the heavier unit.
4. Heavyweight process → option 2.

**Trap:** Mirror of Q628 and Q612 — weight and coupling both mark threads as light.

</details>

### 630. The high paging activity is called:

1. Segmentation
2. Thrashing
3. Demand Paging
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Thrashing

**What this question is asking:** Name for high paging activity.

**The one fact/formula you need:** THRASHING = the system spends more time swapping pages than executing.

**Steps:**
1. Segmentation (option 1) is a memory scheme; demand paging (option 3) is a loading technique.
2. Constant page traffic with no progress is thrashing.
3. High paging activity → thrashing.
4. Thrashing → option 2.

**Trap:** Heavy page traffic = high fault rate = thrashing risk (cf. Q547, Q633).

</details>

### 631. The process of merging adjacent holes to form a single larger hole is called as:

1. Fragmentation
2. Coalescing
3. Swapping
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Coalescing

**What this question is asking:** Name for merging adjacent holes into one larger hole.

**The one fact/formula you need:** COALESCING merges adjacent free blocks.

**Steps:**
1. Fragmentation (option 1) is the PROBLEM coalescing reduces.
2. Swapping (option 3) moves whole processes — different granularity.
3. Adjacent free blocks fuse into one.
4. Coalescing → option 2.

**Trap:** Coalescing fights EXTERNAL fragmentation — same family as compaction (cf. Q433, Q489).

</details>

### 632. The degree of multiprogramming is controlled by:

1. CPU scheduler
2. Context switching
3. Long-term scheduler
4. Medium-term scheduler

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Long-term scheduler

**What this question is asking:** What controls the degree of multiprogramming.

**The one fact/formula you need:** The LONG-TERM SCHEDULER controls it by deciding which jobs enter memory.

**Steps:**
1. The CPU scheduler (option 1) picks among resident processes.
2. Context switching (option 2) is a mechanism; the medium-term scheduler (option 4) swaps.
3. Admission from disk sets how many processes are resident.
4. Long-term scheduler → option 3.

**Trap:** More admitted processes = higher degree of multiprogramming — long-term scheduling is the dial.

</details>

### 633. Thrashing occurs:

1. When excessive swapping takes place
2. When you thrash your computer
3. Whenever deadlock occurs
4. When no swapping takes place

<details>

<summary>Show me the answer</summary>

**Answer:** 1. When excessive swapping takes place

**What this question is asking:** When thrashing occurs.

**The one fact/formula you need:** Thrashing occurs when EXCESSIVE SWAPPING/paging dominates execution.

**Steps:**
1. "When you thrash your computer" (option 2) is a joke option.
2. Deadlock (option 3) is a different failure; no swapping (option 4) is the healthy state.
3. A page-storm of swapping is the trigger.
4. When excessive swapping takes place → option 1.

**Trap:** Thrashing = fault storm; locality and admission control are the fixes (cf. Q598, Q632).

</details>

### 634. Boundary registers:

1. Are available in temporary program variables storage
2. Are only necessary with fixed partitions
3. Track the beginning and ending of programs
4. Track page boundaries

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Track the beginning and ending of programs

**What this question is asking:** What boundary registers do.

**The one fact/formula you need:** BOUNDARY REGISTERS track the START and END addresses of a program in memory.

**Steps:**
1. They are not for temporary program variables (option 1).
2. They are needed in variable partitions too, not only fixed ones (option 2).
3. Page boundaries (option 4) are handled by the page table, not boundary registers.
4. Track the beginning and ending of programs → option 3.

**Trap:** Boundary register = the guard rails of a partition — an early protection mechanism.

</details>

### 635. A scheduling algorithm is fair:

1. If no process faces starvation
2. If a process is starved, detect it and run it with high priority
3. If it uses semaphores
4. Only if a queue is used for scheduling

<details>

<summary>Show me the answer</summary>

**Answer:** 1. If no process faces starvation

**What this question is asking:** What makes a scheduling algorithm fair.

**The one fact/formula you need:** FAIR = NO PROCESS STARVES.

**Steps:**
1. Detecting and boosting starved processes (option 2) is aging — a cure, not the definition.
2. Semaphores (option 3) synchronize; queues (option 4) are just a structure.
3. Fairness means nobody waits indefinitely.
4. If no process faces starvation → option 1.

**Trap:** Fairness is about the OUTCOME (no starvation); aging is one way to achieve it.

</details>

### 636. A critical region:

1. Is a piece of code which only one process executes at a time
2. Is a region prone to deadlock
3. Is a piece of code which only a finite number of processes executes
4. Is found only in Windows N operating system

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Is a piece of code which only one process executes at a time

**What this question is asking:** What a critical region is.

**The one fact/formula you need:** A critical region is code that only ONE process may execute at a time.

**Steps:**
1. It is not deadlock-prone by nature (option 2).
2. "A finite number of processes" (option 3) understates it — the limit is ONE.
3. It exists in every OS, not just Windows NT (option 4).
4. Only one process executes at a time → option 1.

**Trap:** Critical region vs critical section — same idea (cf. Q571); mutual exclusion = one at a time.

</details>

### 637. In one of the deadlock prevention methods, impose a total ordering of all resource types, and require that each process requests resources in an increasing order of enumeration. This violates the ______condition of deadlock:

1. Mutual exclusion
2. Hold and Wait
3. Circular wait
4. No preemption

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Circular wait

**What this question is asking:** Which deadlock condition the total-ordering rule violates.

**The one fact/formula you need:** Requesting resources in increasing enumeration order makes CYCLES impossible — breaking CIRCULAR WAIT.

**Steps:**
1. Mutual exclusion (option 1) and no preemption (option 4) are untouched by ordering.
2. Hold and wait (option 2) is broken by requesting ALL resources upfront (cf. Q593).
3. A strict total order forbids any cycle of requests.
4. Circular wait → option 3.

**Trap:** Ordering breaks the CIRCLE; pre-allocation breaks HOLD AND WAIT — two different prevention rules.

</details>

### 638. Semaphore can be used for solving:

1. Wait and signal
2. Deadlock
3. Synchronization
4. Priority

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Synchronization

**What this question is asking:** What semaphores are used for.

**The one fact/formula you need:** Semaphores solve SYNCHRONIZATION (and mutual exclusion).

**Steps:**
1. "Wait and signal" (option 1) names the OPERATIONS, not the problem solved.
2. Semaphores do not solve deadlock (option 2) — they can even cause it (cf. Q515).
3. Controlled access to shared resources = synchronization.
4. Synchronization → option 3.

**Trap:** P/V are the tools; synchronization is the goal; monitors are the high-level wrapper (cf. Q535).

</details>

### 639. The hardware mechanism that enables a device to notify the CPU is called:

1. Polling
2. Interrupt
3. System call
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Interrupt

**What this question is asking:** The hardware mechanism by which a device notifies the CPU.

**The one fact/formula you need:** An INTERRUPT is the device-to-CPU notification signal.

**Steps:**
1. Polling (option 1) is the CPU asking the device — the reverse direction.
2. A system call (option 3) is software requesting a service.
3. The device raises a signal when it needs attention.
4. Interrupt → option 2.

**Trap:** Interrupt = device notifies CPU; polling = CPU checks device — opposite directions (cf. Q484).

</details>

### 640. ______begins at the root and follows a path down to the specified file:

1. Relative path name
2. Absolute path name
3. Standalone name
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Absolute path name

**What this question is asking:** The path name that begins at the root directory.

**The one fact/formula you need:** An ABSOLUTE PATH starts at the root and gives the full route.

**Steps:**
1. A relative path (option 1) starts from the CURRENT directory.
2. "Standalone name" (option 3) is not a path type.
3. Root-to-file route = absolute.
4. Absolute path name → option 2.

**Trap:** Absolute = full route from root; relative = short route from here.

</details>

### 641. Process state is a part of:

1. Process control block
2. Node
3. File allocation table
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Process control block

**What this question is asking:** Where the process state is stored.

**The one fact/formula you need:** The PCB holds the process's STATE.

**Steps:**
1. A node (option 2) is a graph/list element; the FAT (option 3) tracks disk allocation.
2. State (running/ready/blocked) is a per-process record field.
3. The PCB is that record.
4. Process control block → option 1.

**Trap:** The PCB stores everything about a process: state, program counter, registers, limits, open files (cf. Q510, Q645).

</details>

### 642. Virtual memory is commonly implemented by:

1. Segmentation
2. Swapping
3. Demand paging
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Demand paging

**What this question is asking:** How virtual memory is commonly implemented.

**The one fact/formula you need:** DEMAND PAGING — pages load only when referenced.

**Steps:**
1. Segmentation (option 1) is an alternative scheme; plain swapping (option 2) moves whole processes.
2. Lazy page loading on demand is the common VM implementation.
3. It keeps only the working set resident.
4. Demand paging → option 3.

**Trap:** Virtual memory is the umbrella; demand paging is its most common implementation (cf. Q530, Q591).

</details>

### 643. Paging:

1. Solves the memory fragmentation problem
2. Allows modular programming
3. Allows structured programming
4. Avoids deadlock

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Solves the memory fragmentation problem

**What this question is asking:** What paging solves.

**The one fact/formula you need:** Paging's fixed frames eliminate EXTERNAL fragmentation.

**Steps:**
1. Modular/structured programming (options 2-3) are language concerns, not memory-management effects.
2. Deadlock (option 4) is a resource problem.
3. Any free frame can host any page — no scattered gaps.
4. Solves the memory fragmentation problem → option 1.

**Trap:** Paging kills EXTERNAL fragmentation but keeps INTERNAL (last page partially used) — cf. Q443, Q489.

</details>

### 644. Which of the following is a criterion to evaluate a scheduling algorithm?

1. CPU Utilization: keep CPU utilization as high as possible
2. Throughput: number of processes completed per unit time
3. Waiting time: amount of time spent ready to run but not running
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Criteria to evaluate a scheduling algorithm.

**The one fact/formula you need:** CPU utilization, throughput, and waiting time are ALL standard criteria.

**Steps:**
1. Utilization should be maximized; throughput counts completions per unit time.
2. Waiting time measures ready-but-not-running time.
3. All three are canonical evaluation criteria.
4. All of the above → option 4.

**Trap:** The full criteria set also includes turnaround time and response time — see Q477 for the bank's odd variant.

</details>

### 645. Which of the following is contained in Process Control Block (PCB)?

1. Process number
2. List of open files
3. Memory limits
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** What is contained in the Process Control Block.

**The one fact/formula you need:** The PCB holds process number, memory limits, AND the list of open files.

**Steps:**
1. Each item is a genuine PCB field (process ID, memory management info, resources).
2. Nothing listed is excluded.
3. All of the above → option 4.

**Trap:** PCB = everything the OS must remember about a process — the list is intentionally inclusive.

</details>

### 646. With the round-robin CPU scheduling in a time-shared system:

1. Using very large time slice degenerates into the first-come-first-served algorithm
2. Using extremely small time slices improves performance
3. Using extremely small time slices degenerates into the last-in-first-out algorithm
4. Using medium-sized time slices leads to the shortest request time first algorithm

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Using very large time slice degenerates into the first-come-first-served algorithm

**What this question is asking:** What happens with very large (or very small) time slices in round-robin scheduling.

**The one fact/formula you need:** HUGE time slices degenerate round-robin into FCFS — each job finishes before the next starts.

**Steps:**
1. With slices ≥ job lengths, no preemption ever occurs — pure arrival order.
2. Extremely small slices (option 2) do NOT improve performance — context-switch overhead dominates.
3. LIFO (option 3) and SJF (option 4) are not what slices produce.
4. Very large slices degenerate into FCFS → option 1.

**Trap:** Slice-size extremes: huge = FCFS; tiny = switch-overhead thrashing — the sweet spot is medium.

</details>
