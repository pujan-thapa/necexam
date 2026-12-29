> Source: https://nec-license.gitbook.io/books/7.-data-structures-and-algorithm-database-system-and-operating-system/mcqs/mcqs-on-operating-system/set-1.md
> What: Computer book ch.7 — Operating system MCQ set 1
> Date: unknown

> For the complete documentation index, see [llms.txt](https://nec-license.gitbook.io/books/llms.txt). Markdown versions of documentation pages are available by appending `.md` to page URLs; this page is available as [Markdown](https://nec-license.gitbook.io/books/7.-data-structures-and-algorithm-database-system-and-operating-system/mcqs/mcqs-on-operating-system/set-1.md). Agents can also search and read this documentation through its [MCP server](https://nec-license.gitbook.io/books/~gitbook/mcp).

# set-1

#### 1. Virtual memory is:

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

#### 2. Spatial locality refers to the phenomenon that once a location is referenced:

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

#### 3. Which of the following is an example of a SPOOLED device?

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

#### 4. Page fault occurs when:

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

#### 5. Overlay is:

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

#### 6. Determine the number of page faults when reference to pages occurs in the order 1,2,3,4,5,2,1,2,4. Assume that the main memory can accommodate 3 pages and the main memory already has the pages 1 and 2, with page 1 having been brought earlier than page 2 (assume LRU algorithm is used).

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

#### 7. Concurrent processes are processes that:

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

#### 8. The page replacement policy that sometimes leads to more page faults when the size of the memory is increased is:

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

#### 9. The only state transition that is initiated by the user process itself is:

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

#### 10. Working set (t, k) at an instant of time, t, is the set of:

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

#### 11. Fragmentation is:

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

#### 12. Which of the following are real-time systems?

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

#### 13. Dijkstra’s banking algorithm in an operating system solves the problem of:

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

#### 14. In page memory systems, if the page size is increased, then the internal fragmentation generally:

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

#### 15. An operating system contains 3 user processes each requiring 2 units of resource R. The minimum number of units of R such that no deadlock will ever occur is:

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

#### 16. Critical region is:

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

#### 17. Kernel is:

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

#### 18. With a single resource, deadlock occurs:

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

#### 19. Necessary conditions for deadlock are:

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

#### 20. In time-sharing operating systems, when the time slot given to a process is completed, the process goes from the RUNNING state to the:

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

#### 21. At a particular time, the value of a counting semaphore is 10. It will become 7 after:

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

#### 22. Supervisor call:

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

#### 23. Semaphores are used to solve the problem of:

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

#### 24. If the property of locality of reference is well pronounced in a program:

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

#### 25. At a particular time of computation, the value of a counting semaphore is 7. Then 20 P operations and ‘x’ V operations were completed on this semaphore. If the final value of the semaphore is 5, x will be:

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

#### 26. Pre-emptive scheduling is the strategy of temporarily suspending a running process:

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

#### 27. Mutual exclusion problem occurs:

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

#### 28. Sector interleaving in disks is done by:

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

#### 29. Memory protection is of no use in a:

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

#### 30. Some computer systems support dual-mode operation—the user mode and the supervisor or monitor mode. These refer to the modes:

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

#### 31. Disk scheduling involves deciding:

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

#### 32. A computer system has 6 tape drives, with ‘n’ processes competing for them. Each process may need 3 tape drives. The maximum value of ‘n’ for which the system is guaranteed to be deadlock-free is:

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

#### 33. Dirty bit is used to show the:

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

#### 34. Fence register is used for:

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

#### 35. Which of the following is a service not supported by the operating system?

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

#### 36. The first-fit, best-fit, and worst-fit algorithms can be used for:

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

#### 37. Which of the following is a single-user operating system?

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

#### 38. In Round Robin CPU scheduling, as the time quantum is increased, the average turnaround time:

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

#### 39. In a multiprogramming environment:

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

#### 40. Which of the following are true?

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

#### 41. In a paged memory, the page hit ratio is 0.35. The time required to access a page in secondary memory is equal to 100ns. The time required to access a page in primary memory is 10ns. The average time required to access a page is:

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

#### 42. A state is safe if the system can allocate resources to each process (up to its maximum) in some order and still avoid deadlock. Which of the following are true?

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

#### 43. The size of the virtual memory depends on the size of the:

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

#### 44. In a multi-user operating system, 20 requests are made to use a particular resource per hour, on average. The probability that no requests are made in 45 minutes is:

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

#### 45. In which of the following scheduling policies does context switching never take place?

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

#### 46. In which of the following directory systems, it is possible to have multiple complete paths for a file, starting from the root directory?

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

#### 47. Suppose that a process is in ‘BLOCKED’ state waiting for some I/O service. When the service is completed, it goes to the:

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

#### 48. In a system that does not support swapping:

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

#### 49. To obtain better memory utilization, dynamic loading is used. With dynamic loading, a routine is not loaded until it is called. For implementing dynamic loading:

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

#### 50. Which of the following is true?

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
