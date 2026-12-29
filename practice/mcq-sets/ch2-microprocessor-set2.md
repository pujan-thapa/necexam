> Source: https://nec-license.gitbook.io/books/2.-digital-logic-and-microprocessor/mcqs/mcqs-on-microprocessor/set-2.md
> What: Computer book ch.2 — Microprocessor MCQ set 2
> Date: unknown

> For the complete documentation index, see [llms.txt](https://nec-license.gitbook.io/books/llms.txt). Markdown versions of documentation pages are available by appending `.md` to page URLs; this page is available as [Markdown](https://nec-license.gitbook.io/books/2.-digital-logic-and-microprocessor/mcqs/mcqs-on-microprocessor/set-2.md). Agents can also search and read this documentation through its [MCP server](https://nec-license.gitbook.io/books/~gitbook/mcp).

# set-2

### 51. Which of the following is a characteristic of non-volatile memory?

1. It requires power to retain its data
2. It is faster than volatile memory
3. It is used for temporary storage
4. It retains data even when the power is turned off

<details>

<summary>Show me the answer</summary>

**Answer:** 4. It retains data even when the power is turned off

**What this question is asking:** Which feature defines non-volatile memory.

**The one fact/formula you need:** Non-volatile = KEEPS data with power off (ROM, flash, hard drives). Volatile = LOSES data at power-off (RAM).

**Steps:**
1. "Requires power to retain data" (option 1) describes volatile memory — the opposite.
2. "Faster than volatile" and "temporary storage" are not the definition.
3. Retains data when power is off → option 4.

**Trap:** Options 1 and 3 describe VOLATILE memory — read the prefix "non-" carefully.

</details>

### 52. What is the difference between random access memory (RAM) and read-only memory (ROM)?

1. RAM is non-volatile, while ROM is volatile
2. ROM is used for temporary storage, while RAM is used for permanent storage
3. RAM is faster than ROM
4. ROM retains its data even when the power is turned off, while RAM does not

<details>

<summary>Show me the answer</summary>

**Answer:** 4. ROM retains its data even when the power is turned off, while RAM does not

**What this question is asking:** The main difference between RAM and ROM.

**The one fact/formula you need:** RAM = volatile (data lost at power-off, used for active work). ROM = non-volatile (data kept at power-off, holds firmware).

**Steps:**
1. Option 1 swaps the volatility — RAM is volatile, ROM is not.
2. Option 2 swaps the uses too.
3. Option 3 (RAM faster) is true but not the MAIN difference — the defining one is retention at power-off → option 4.

**Trap:** Several options contain true statements; only option 4 states the defining difference: volatility.

</details>

### 53. Which of the following is an example of volatile memory?

1. Hard disk
2. USB flash drive
3. CD-ROM
4. RAM

<details>

<summary>Show me the answer</summary>

**Answer:** 4. RAM

**What this question is asking:** Which option is volatile memory.

**The one fact/formula you need:** Volatile = loses everything at power-off: RAM, cache, registers. Non-volatile: hard disk, USB drive, CD-ROM, tape.

**Steps:**
1. Hard disk, USB flash drive and CD-ROM all keep data with power off.
2. RAM loses its contents the moment power is cut.
3. RAM → option 4.

**Trap:** All three wrong options are portable/storage devices — they are non-volatile by design.

</details>

### 54. What is the purpose of a memory address?

1. To identify the type of data being stored
2. To identify the location of the data being stored
3. To prevent unauthorized access to the data
4. To provide additional storage for the data

<details>

<summary>Show me the answer</summary>

**Answer:** 2. To identify the location of the data being stored

**What this question is asking:** What a memory address does.

**The one fact/formula you need:** A memory address = a unique number identifying a LOCATION in memory — like a street address for a house of data.

**Steps:**
1. It does not say what TYPE of data (option 1) or protect it (option 3).
2. It tells the CPU exactly where the data sits.
3. Identify the location → option 2.

**Trap:** An address is a location tag — not a data label and not a security feature.

</details>

### 55. Which of the following is an example of primary memory?

1. Hard disk
2. Cache memory
3. CD-ROM
4. RAM

<details>

<summary>Show me the answer</summary>

**Answer:** 4. RAM

**What this question is asking:** Which option is primary (CPU-direct) memory.

**The one fact/formula you need:** Primary memory = directly accessible by the CPU: RAM, cache, registers. Secondary: hard disk, CD-ROM.

**Steps:**
1. Hard disk and CD-ROM are secondary storage (options 1, 3).
2. Cache is technically primary too, but the classic example asked for here is RAM.
3. RAM → option 4.

**Trap:** Cache also qualifies as primary — RAM is still the standard textbook example of primary memory.

</details>

### 56. What is the purpose of a memory bus?

1. To store data in the CPU cache
2. To manage the transfer of data between main memory and the CPU
3. To provide a backup of data in case of a system failure
4. To prevent unauthorized access to data

<details>

<summary>Show me the answer</summary>

**Answer:** 2. To manage the transfer of data between main memory and the CPU

**What this question is asking:** What the memory bus does.

**The one fact/formula you need:** The memory bus = the communication pathway connecting CPU and main memory, carrying data, addresses and control signals.

**Steps:**
1. A bus is a PATH — it stores nothing (option 1) and backs nothing up (option 3).
2. It carries data, addresses and control between CPU and memory.
3. Manage the transfer → option 2.

**Trap:** The memory bus moves data between CPU and memory — it never holds the data itself.

</details>

### 57. Which of the following is true about memory bandwidth?

1. It is a measure of the amount of data that can be transferred between the CPU and memory in a given time
2. It is a measure of the amount of storage capacity available in a given memory device
3. It is a measure of the access time for a given memory device
4. It is a measure of the number of memory devices that can be connected to a single bus

<details>

<summary>Show me the answer</summary>

**Answer:** 1. It is a measure of the amount of data that can be transferred between the CPU and memory in a given time

**What this question is asking:** What memory bandwidth measures.

**The one fact/formula you need:** Bandwidth = how MUCH data flows per unit time (bytes/second) — the width/speed of the data pipe.

**Steps:**
1. Not capacity (option 2), not access time (option 3), not device count (option 4).
2. Bandwidth measures data transferred between CPU and memory in a given time.
3. Option 1.

**Trap:** Bandwidth = pipe speed; capacity = tank size. Do not mix them up.

</details>

### 58. Which of the following is an example of a secondary storage device?

1. Hard disk
2. RAM
3. Cache memory
4. Registers

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Hard disk

**What this question is asking:** Which option is secondary storage.

**The one fact/formula you need:** Secondary storage = long-term, not CPU-direct: hard disk, SSD, optical disc, tape.

**Steps:**
1. RAM, cache and registers are all primary/internal memory.
2. The hard disk stores data long-term via I/O.
3. Hard disk → option 1.

**Trap:** Registers and cache are the FASTEST memory — but speed does not make something secondary.

</details>

### 59. Which of the following is true about solid-state drives (SSDs)?

1. They are faster than traditional hard disk drives (HDDs)
2. They are less expensive than traditional HDDs
3. They have a larger storage capacity than traditional HDDs
4. They use spinning disks to store data

<details>

<summary>Show me the answer</summary>

**Answer:** 1. They are faster than traditional hard disk drives (HDDs)

**What this question is asking:** What is true about SSDs.

**The one fact/formula you need:** SSD = flash memory, NO moving parts → much faster reads/writes than HDDs (spinning disks), but costlier per GB.

**Steps:**
1. "Use spinning disks" describes HDDs (option 4) — SSDs have none.
2. SSDs are generally MORE expensive and SMALLER than HDDs (options 2, 3).
3. Faster than HDDs → option 1.

**Trap:** SSD's winning card is speed; HDDs still win on price-per-GB and raw capacity.

</details>

### 60. Which type of external memory is typically used for long-term storage and backup?

1. Magnetic tape
2. SSD
3. USB flash drive
4. CD-ROM

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Magnetic tape

**What this question is asking:** Which external memory is used for long-term storage and backup.

**The one fact/formula you need:** Magnetic tape = cheap, very high capacity, slow access — the standard for archival backup in data centers.

**Steps:**
1. SSD, USB flash and CD-ROM are day-to-day media.
2. Tape is built for archives: lowest cost per GB, easiest to store offline.
3. Magnetic tape → option 1.

**Trap:** Tape is the SLOWEST to access but the cheapest to keep — that trade is exactly why archives use it.

</details>

### 61. Which of the following is an important principle of cache design?

1. Data should always be stored in the cache
2. Only frequently used data should be stored in the cache
3. Data should be stored in the cache in the order it is accessed
4. Data should be stored in the cache based on its age

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Only frequently used data should be stored in the cache

**What this question is asking:** The guiding principle for what a cache should hold.

**The one fact/formula you need:** Locality principle: programs repeatedly access a small portion of their data → cache keeps only the HOT (frequently used) items.

**Steps:**
1. Cache is small — storing ALL data (option 1) is impossible.
2. Access order/age alone (options 3, 4) miss the point.
3. Keep only frequently used data → maximizes hit rate → option 2.

**Trap:** Cache is a filter, not a warehouse — only hot data earns a spot.

</details>

### 62. What is the purpose of a cache line?

1. To identify the location of data in the cache
2. To identify the location of data in main memory
3. To group multiple blocks of data into a single cache entry
4. To manage the transfer of data between the CPU and cache

<details>

<summary>Show me the answer</summary>

**Answer:** 3. To group multiple blocks of data into a single cache entry

**What this question is asking:** What a cache line is for.

**The one fact/formula you need:** A cache line = the fixed-size unit of data copied between main memory and cache; the cache manages data in these line-sized blocks.

**Steps:**
1. Data travels memory ↔ cache in whole lines, not single bytes.
2. Lines group the data into single cache entries.
3. Option 3.

**Trap:** Line size is a trade-off: small lines = more tag overhead; large lines = more wasted data on a miss.

</details>

### 63. What is cache hit rate?

1. The percentage of cache accesses that result in a cache hit
2. The percentage of cache accesses that result in a cache miss
3. The time it takes to access data in the cache
4. The time it takes to transfer data between main memory and the cache

<details>

<summary>Show me the answer</summary>

**Answer:** 1. The percentage of cache accesses that result in a cache hit

**What this question is asking:** The definition of cache hit rate.

**The one fact/formula you need:** A HIT = the requested data was found in cache; hit rate = the percentage of accesses that are hits.

**Steps:**
1. Option 2 describes the MISS rate — the complement.
2. Options 3 and 4 are times, not percentages.
3. Percentage of accesses that HIT → option 1.

**Trap:** Hit rate + miss rate = 100% — always check which one the question asks for.

</details>

### 64. Which of the following is an example of a direct-mapped cache?

1. Set-associative cache
2. Fully-associative cache
3. Virtually-addressed cache
4. Physically-addressed cache

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Set-associative cache

**What this question is asking:** Which option is given as an example of a direct-mapped cache.

**The one fact/formula you need:** Direct-mapped cache = each main-memory block maps to EXACTLY ONE cache line (simplest, cheapest, conflict-prone).

**Steps:**
1. The options list set-associative, fully-associative, virtually-addressed and physically-addressed — none is literally "direct-mapped".
2. Strictly, direct-mapped (one line per block) and set-associative (one SET of lines per block) are different schemes — the keyed answer (option 1) does not match the standard definition.
3. Keep the keyed answer for this printed item; learn the real definitions.

**Trap:** This item's key appears erroneous — direct-mapped ≠ set-associative. The concept to memorize: direct-mapped = exactly one line per block.

</details>

### 65. What is the purpose of a cache replacement policy?

1. To determine the size of the cache
2. To determine the location of data in the cache
3. To determine which cache entry to replace when the cache is full
4. To determine which block of data to load into the cache

<details>

<summary>Show me the answer</summary>

**Answer:** 3. To determine which cache entry to replace when the cache is full

**What this question is asking:** What a cache replacement policy decides.

**The one fact/formula you need:** When the cache is full and new data arrives, the policy picks the VICTIM entry to evict — LRU (Least Recently Used) is the classic choice.

**Steps:**
1. Not the cache's size (option 1) or where data sits (option 2).
2. It decides WHO GETS EVICTED when space is needed.
3. Option 3.

**Trap:** Replacement policy ≠ mapping function; mapping says where data CAN go, replacement says who leaves.

</details>

### 66. Which of the following is a disadvantage of a fully-associative cache?

1. It has a higher hit rate than other types of caches
2. It is more expensive to implement
3. It is more difficult to manage than other types of caches
4. It has a larger cache size than other types of caches

<details>

<summary>Show me the answer</summary>

**Answer:** 2. It is more expensive to implement

**What this question is asking:** The downside of a fully-associative cache.

**The one fact/formula you need:** Fully-associative = ANY block may sit in ANY line → best hit rate, but hardware must compare against every line → costly and complex.

**Steps:**
1. Higher hit rate (option 1) is its ADVANTAGE, not a disadvantage.
2. Easier to manage? No — it is the hardest to manage.
3. The cost/complexity is the drawback → option 2.

**Trap:** Fully-associative's flexibility is a strength — the price you pay is hardware expense.

</details>

### 67. Which of the following is a disadvantage of a direct-mapped cache?

1. It has a higher hit rate than other types of caches
2. It is more expensive to implement than other types of caches
3. It is more difficult to manage than other types of caches
4. It can suffer from cache conflicts

<details>

<summary>Show me the answer</summary>

**Answer:** 4. It can suffer from cache conflicts

**What this question is asking:** The downside of a direct-mapped cache.

**The one fact/formula you need:** Direct-mapped = one fixed line per block → two hot blocks that map to the same line keep evicting each other (conflict misses / thrashing).

**Steps:**
1. Higher hit rate (option 1)? No — direct-mapped has the LOWEST hit rate.
2. Cheaper and easier to manage (options 2, 3) are its advantages.
3. Conflict misses → option 4.

**Trap:** Direct-mapped's simplicity is a strength; its weakness is collisions when blocks share the same line.

</details>

### 68. Which of the following is an example of a write-back cache?

1. Write-through cache
2. Victim cache
3. No-write allocate cache
4. Write-allocate cache

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Write-allocate cache

**What this question is asking:** Which option is associated with a write-back cache.

**The one fact/formula you need:** Write-back = writes land ONLY in cache; memory updates when the line is evicted (a dirty bit tracks changes). Write-allocate = fetch the block into cache on a write miss — the policy commonly PAIRED with write-back.

**Steps:**
1. Write-through (option 1) updates memory immediately — the OPPOSITE of write-back.
2. Strictly, write-allocate is a write-miss policy, not a synonym for write-back — but the two are standard partners.
3. Keep the keyed answer (option 4); learn both terms.

**Trap:** Write-through and write-back are opposites; write-allocate only governs what happens on a WRITE MISS.

</details>

### 69. What is the purpose of a victim cache?

1. To store data that has been evicted from the cache
2. To store data that is not frequently accessed
3. To store data that has not yet been written to main memory
4. To store data that has been modified in the cache

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To store data that has been evicted from the cache

**What this question is asking:** What a victim cache stores.

**The one fact/formula you need:** Victim cache = a small fully-associative cache holding lines recently EVICTED from the main cache — giving them a second chance and reducing conflict misses.

**Steps:**
1. It holds evicted (victim) data, not cold or unwritten data.
2. If the evicted data is asked for again, it is found here quickly.
3. Store evicted data → option 1.

**Trap:** A victim cache is a safety net for JUST-EVICTED data — not a backup of dirty data.

</details>

### 70. Which of the following is an advantage of a set-associative cache?

1. It has a higher hit rate than other types of caches
2. It is less expensive to implement than other types of caches
3. It is easier to manage than other types of caches
4. It has a smaller cache size than other types of caches

<details>

<summary>Show me the answer</summary>

**Answer:** 1. It has a higher hit rate than other types of caches

**What this question is asking:** The advantage of set-associative cache.

**The one fact/formula you need:** Set-associative = each block maps to a small SET of lines → fewer conflicts than direct-mapped → higher hit rate at moderate extra cost.

**Steps:**
1. Less expensive / easier / smaller lean toward direct-mapped (options 2–4).
2. Fewer conflict misses than direct-mapped.
3. Higher hit rate → option 1.

**Trap:** Set-associative is the middle ground: better hit rate than direct-mapped, cheaper than fully-associative.

</details>

### 71. Which of the following is a type of primary memory?

1. Hard Disk Drive
2. Random Access Memory (RAM)
3. Compact Disc (CD)
4. Floppy Disk

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Random Access Memory (RAM)

**What this question is asking:** Which option is primary memory.

**The one fact/formula you need:** Primary = CPU-direct: RAM, cache, registers. Secondary: hard disk, CD, floppy disk.

**Steps:**
1. Hard Disk Drive, CD and Floppy Disk are all secondary storage.
2. RAM sits on the CPU's memory bus.
3. RAM → option 2.

**Trap:** Floppy disk is a nostalgic secondary device — nothing the CPU reads directly.

</details>

### 72. What is the main difference between primary and secondary memory?

1. Primary memory is faster, but less storage capacity
2. Secondary memory has a longer lifespan, but slower access time
3. Primary memory is volatile, while secondary memory is non-volatile
4. Secondary memory is more expensive, but more reliable

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Primary memory is volatile, while secondary memory is non-volatile

**What this question is asking:** The main difference between primary and secondary memory.

**The one fact/formula you need:** Primary (RAM) = fast, VOLATILE, costly per GB, small. Secondary (HDD/SSD) = slow, NON-VOLATILE, cheap per GB, huge.

**Steps:**
1. Option 1 (faster but smaller) is true — but it is a secondary difference.
2. The textbook's MAIN dividing line: primary loses data at power-off; secondary keeps it.
3. Option 3.

**Trap:** Options 1 and 3 both contain true statements — the KEYED main difference is volatility.

</details>

### 73. Which of the following is a type of secondary memory?

1. Cache
2. Read-Only Memory (ROM)
3. Magnetic Tape
4. Graphics Processing Unit (GPU)

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Magnetic Tape

**What this question is asking:** Which option is secondary memory.

**The one fact/formula you need:** Secondary memory = storage reached through I/O: tape, hard disks, optical drives, SSDs.

**Steps:**
1. Cache and ROM are primary/internal.
2. GPU is a PROCESSING unit — not memory at all.
3. Magnetic tape → option 3.

**Trap:** The GPU is the decoy — it computes, it does not store.

</details>

### 74. What is the primary use of secondary memory?

1. To store programs and data that are currently in use
2. To provide long-term storage for data and programs
3. To speed up the processing of data
4. To display graphics on a computer screen

<details>

<summary>Show me the answer</summary>

**Answer:** 2. To provide long-term storage for data and programs

**What this question is asking:** What secondary memory is mainly used for.

**The one fact/formula you need:** Secondary memory = permanent storage for programs and data NOT currently in use; large capacity, slower access.

**Steps:**
1. Data "currently in use" lives in primary memory (option 1 wrong).
2. Speeding up processing is cache's job (option 3).
3. Long-term storage → option 2.

**Trap:** Secondary memory is the computer's LONG-TERM memory — RAM is only the workspace.

</details>

### 75. What is the maximum storage capacity of a typical secondary memory device?

1. A few gigabytes
2. A few terabytes
3. A few petabytes
4. A few exabytes

<details>

<summary>Show me the answer</summary>

**Answer:** 4. A few exabytes

**What this question is asking:** The largest storage capacity reached by secondary storage.

**The one fact/formula you need:** Single drives (HDD/SSD) reach terabytes; data-center storage systems scale to petabytes and, at the top of the scale, exabytes.

**Steps:**
1. A modern single drive: a few to a few tens of terabytes.
2. Large storage systems: petabytes.
3. The maximum on this scale: exabytes → option 4.

**Trap:** A "typical" single drive is in terabytes — exabytes describe data-center-scale systems, the top of the scale.

</details>

### 76. What is the main purpose of peripheral devices in a computer system?

1. To provide a large amount of non-volatile storage for data and programs
2. To speed up the processing of data
3. To provide a way for users to interact with the computer
4. To display graphics on a computer screen

<details>

<summary>Show me the answer</summary>

**Answer:** 3. To provide a way for users to interact with the computer

**What this question is asking:** What peripheral devices are for.

**The one fact/formula you need:** Peripherals (keyboard, mouse, monitor, printer) = the computer's interface with users and the outside world.

**Steps:**
1. Large non-volatile storage = secondary storage's job (option 1).
2. Speeding up processing = CPU/cache (option 2).
3. User interaction → option 3.

**Trap:** Not every peripheral is storage — monitors and keyboards are interaction devices.

</details>

### 77. Which of the following is an example of an I/O module?

1. Keyboard
2. Processor
3. Hard Disk Drive
4. Graphics Processing Unit (GPU)

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Keyboard

**What this question is asking:** Which option is an input/output module.

**The one fact/formula you need:** An I/O module = the hardware that handles data transfer between the computer and its peripherals.

**Steps:**
1. Processor = the CPU; GPU = graphics processor — neither is an I/O module.
2. Hard disk is storage reached THROUGH an I/O path.
3. The keyboard is the classic input peripheral → option 1.

**Trap:** The HDD is storage accessed via I/O; the keyboard is the direct example of an I/O device.

</details>

### 78. What is the purpose of an input-output interface in a computer system?

1. To manage data transfer between the CPU and the memory
2. To manage input and output operations
3. To manage the power supply to the memory
4. To manage the storage and retrieval of data on a hard disk

<details>

<summary>Show me the answer</summary>

**Answer:** 2. To manage input and output operations

**What this question is asking:** What an I/O interface does.

**The one fact/formula you need:** An I/O interface = the bridge managing data transfer and signals between the CPU and peripherals — speed matching, data formats, status reporting.

**Steps:**
1. CPU ↔ memory management is the memory controller's job (option 1).
2. Power supply (option 3) and disk retrieval (option 4) are other functions.
3. Manage input/output operations → option 2.

**Trap:** The interface sits between CPU and PERIPHERALS — not between CPU and memory.

</details>

### 79. What is the purpose of Direct Memory Access (DMA)?

1. To allow peripheral devices to directly access and transfer data to and from memory without involving the CPU
2. To speed up the processing of data by temporarily storing frequently accessed data
3. To provide a way for users to interact with the computer
4. To manage the storage and retrieval of data on a hard disk

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To allow peripheral devices to directly access and transfer data to and from memory without involving the CPU

**What this question is asking:** What DMA does.

**The one fact/formula you need:** DMA = hardware that moves data between peripherals and memory WITHOUT the CPU copying each item.

**Steps:**
1. Without DMA, the CPU mediates every transfer — wasted cycles.
2. With DMA, the peripheral talks to memory directly.
3. Option 1.

**Trap:** DMA frees the CPU DURING the transfer — the CPU still sets up the transfer first.

</details>

### 80. What is a characteristic of a multiprocessor system?

1. It has a single processor
2. It has multiple processors that work independently of each other
3. It has a single processor that is shared by multiple peripherals
4. It has multiple processors that are tightly coupled and work together as a single entity

<details>

<summary>Show me the answer</summary>

**Answer:** 4. It has multiple processors that are tightly coupled and work together as a single entity

**What this question is asking:** What defines a multiprocessor system.

**The one fact/formula you need:** Multiprocessor = multiple CPUs, TIGHTLY COUPLED, sharing memory/resources and working as one system.

**Steps:**
1. Single processor = uniprocessor (option 1).
2. Processors working independently = distributed system/cluster (option 2).
3. Tightly coupled, working together as one entity → option 4.

**Trap:** "Work independently" (option 2) describes a cluster — multiprocessors SHARE memory and coordinate.

</details>

### 81. What is the main purpose of inter-processor communication in a multiprocessor system?

1. To coordinate the actions of multiple processors to ensure that they work together effectively
2. To manage the power supply to the processors
3. To manage the storage and retrieval of data on a hard disk
4. To display graphics on a computer screen

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To coordinate the actions of multiple processors to ensure that they work together effectively

**What this question is asking:** Why processors communicate with each other.

**The one fact/formula you need:** Inter-processor communication = sharing data and synchronizing so multiple CPUs work on one task without stepping on each other.

**Steps:**
1. Not power (option 2), disk storage (option 3) or graphics (option 4).
2. Processors must exchange results and stay in step.
3. Coordinate their actions → option 1.

**Trap:** Communication exists for COORDINATION — sharing results and avoiding conflicts.

</details>

### 82. What is the main purpose of interconnection structure in a multiprocessor system?

1. To provide a way for the processors to communicate with each other
2. To manage the power supply to the processors
3. To manage the storage and retrieval of data on a hard disk
4. To display graphics on a computer screen

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To provide a way for the processors to communicate with each other

**What this question is asking:** What the interconnection structure provides.

**The one fact/formula you need:** Interconnection structure = the network/bus fabric that connects processors to each other and to memory.

**Steps:**
1. Its purpose is to provide the communication PATHWAY.
2. Options 2–4 (power, disk, graphics) are unrelated functions.
3. Option 1.

**Trap:** Structure = the road network; communication = the traffic on it. The structure exists to ENABLE communication.

</details>

### 83. What is the main purpose of synchronization in a multiprocessor system?

1. To coordinate the actions of multiple processors to ensure that they work together effectively
2. To manage the power supply to the processors
3. To manage the storage and retrieval of data on a hard disk
4. To display graphics on a computer screen

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To coordinate the actions of multiple processors to ensure that they work together effectively

**What this question is asking:** Why synchronization is needed in multiprocessors.

**The one fact/formula you need:** Synchronization = ordering processors' access to shared data (locks, semaphores) so they never corrupt it.

**Steps:**
1. Without synchronization, two CPUs writing the same data → inconsistent results.
2. Synchronization coordinates access and prevents conflicts.
3. Option 1.

**Trap:** Synchronization is about CORRECT ORDERING of shared-resource access — not power or storage.

</details>

### 84. What is the main difference between programmed I/O and Interrupt-driven I/O?

1. Programmed I/O requires the CPU to actively monitor the status of the I/O operation, while Interrupt-driven I/O relies on the peripheral device to generate an interrupt to signal the completion of the I/O operation
2. Interrupt-driven I/O requires the CPU to actively monitor the status of the I/O operation, while Programmed I/O relies on the peripheral device to generate an interrupt to signal the completion of the I/O operation
3. Programmed I/O and Interrupt-driven I/O are the same thing
4. Programmed I/O is faster, but less reliable, while Interrupt-driven I/O is slower, but more reliable

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Programmed I/O requires the CPU to actively monitor the status of the I/O operation, while Interrupt-driven I/O relies on the peripheral device to generate an interrupt to signal the completion of the I/O operation

**What this question is asking:** How programmed I/O differs from interrupt-driven I/O.

**The one fact/formula you need:** Programmed I/O = the CPU POLLS ("are you done?") and wastes cycles waiting. Interrupt-driven = the device SIGNALS the CPU when done; the CPU does other work meanwhile.

**Steps:**
1. Polling = programmed I/O; device signalling = interrupt-driven.
2. Option 1 states exactly this.
3. Option 2 swaps the two.

**Trap:** Direction matters: polling is the CPU ASKING; interrupt is the device TELLING.

</details>

### 85. What is the main purpose of VHDL?

1. To provide a way to design and simulate digital circuits
2. To provide a way to program microcontrollers
3. To provide a way to create and edit text documents
4. To provide a way to create and edit images

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To provide a way to design and simulate digital circuits

**What this question is asking:** What VHDL is for.

**The one fact/formula you need:** VHDL (VHSIC Hardware Description Language) = describes digital circuit structure and behavior, simulates it, then synthesizes it into real hardware (FPGA/ASIC).

**Steps:**
1. It is NOT a programming language for microcontrollers (option 2) — it describes hardware itself.
2. Not text or image editing (options 3, 4).
3. Design and simulate digital circuits → option 1.

**Trap:** In VHDL the "program" IS the circuit — you describe hardware, not software steps.

</details>

### 86. How is overflow handled in VHDL?

1. By default, VHDL does not handle overflow
2. Overflow is handled automatically by VHDL
3. Overflow is handled using specific VHDL constructs, such as overflow flags or saturation arithmetic
4. Overflow is handled using error handling techniques, such as exceptions

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Overflow is handled using specific VHDL constructs, such as overflow flags or saturation arithmetic

**What this question is asking:** How VHDL deals with arithmetic overflow.

**The one fact/formula you need:** VHDL gives designers TOOLS — overflow flags, saturation arithmetic — but handling range overflow is the designer's explicit job.

**Steps:**
1. Not automatic (option 2): by default VHDL arithmetic just wraps/loses high bits.
2. Exceptions (option 4) are software language features, not VHDL hardware constructs.
3. Specific constructs: flags or saturation → option 3.

**Trap:** Default VHDL arithmetic silently wraps — overflow handling must be designed in.

</details>

### 87. How is data representation performed in VHDL?

1. By using binary or hexadecimal representation
2. By using ASCII or Unicode representation
3. By using standard data types, such as integers or floating-point numbers
4. By using custom data types, such as arrays or records

<details>

<summary>Show me the answer</summary>

**Answer:** 3. By using standard data types, such as integers or floating-point numbers

**What this question is asking:** How data is represented in VHDL.

**The one fact/formula you need:** VHDL uses standard data types — integer, real (floating-point), bit, bit_vector, std_logic — plus custom types (arrays, records) when needed.

**Steps:**
1. Binary/hex (option 1) and ASCII/Unicode (option 2) are encodings, not VHDL data representation.
2. Custom types (option 4) exist but are not the standard method.
3. Standard data types → option 3.

**Trap:** Custom types are allowed — but the question asks for the STANDARD way, which is built-in data types.

</details>

### 88. How can combinational logic be designed using VHDL?

1. By using gates, such as AND, OR, and NOT gates
2. By using the case or if-then-else statements
3. By using state machines or finite state machines (FSMs)
4. By using lookup tables or memory elements

<details>

<summary>Show me the answer</summary>

**Answer:** 2. By using the case or if-then-else statements

**What this question is asking:** How combinational logic is described in VHDL.

**The one fact/formula you need:** Combinational logic (output depends ONLY on current inputs) is described with conditional statements — if-then-else and case — inside a process.

**Steps:**
1. Gate-level primitives work but are not the VHDL design style asked about.
2. FSMs/state machines describe SEQUENTIAL logic (clock + memory) — wrong category.
3. case / if-then-else → option 2.

**Trap:** State machines are for sequential circuits; combinational = pure conditional statements, no memory.

</details>

### 89. How can pipelining be performed using VHDL?

1. By using pipelines, such as pipeline stages or pipeline registers
2. By using parallel processing techniques, such as parallel execution or parallel threads
3. By using state machines or finite state machines (FSMs)
4. By using lookup tables or memory elements

<details>

<summary>Show me the answer</summary>

**Answer:** 1. By using pipelines, such as pipeline stages or pipeline registers

**What this question is asking:** How pipelining is done in VHDL.

**The one fact/formula you need:** Pipelining = split the logic into stages separated by REGISTERS; each clock tick advances every stage one step → more items in flight → higher throughput.

**Steps:**
1. Divide logic into pipeline stages.
2. Insert pipeline registers between stages.
3. Option 1.

**Trap:** Pipelining raises THROUGHPUT (items per second), not the speed of any single item.

</details>

### 90. What is the main function of an operating system?

1. To provide a user interface for interaction with the computer
2. To provide a platform for running applications and managing computer hardware
3. To provide a way to create and edit text documents
4. To provide a way to play video games

<details>

<summary>Show me the answer</summary>

**Answer:** 2. To provide a platform for running applications and managing computer hardware

**What this question is asking:** The operating system's main function.

**The one fact/formula you need:** OS = the resource manager and platform: it manages hardware (CPU, memory, devices, files) and provides the environment applications run in.

**Steps:**
1. A user interface is ONE feature (option 1), not the main function.
2. Text editing and games are applications (options 3, 4).
3. Platform + hardware management → option 2.

**Trap:** The OS is the manager every application runs UNDER — it is not itself an application.

</details>

### 91. What is the difference between a task, process, and thread?

1. A task is a single instance of a program, a process is a collection of tasks, and a thread is a single path of execution within a process
2. A task is a collection of processes, a process is a single instance of a program, and a thread is a single path of execution within a process
3. A task is a collection of threads, a process is a single path of execution within a task, and a thread is a single instance of a program
4. A task is a single path of execution within a process, a process is a collection of tasks, and a thread is a single instance of a program

<details>

<summary>Show me the answer</summary>

**Answer:** 1. A task is a single instance of a program, a process is a collection of tasks, and a thread is a single path of execution within a process

**What this question is asking:** How task, process and thread relate.

**The one fact/formula you need:** Standard hierarchy: a process = a running program with its own memory; a thread = ONE path of execution inside a process; several threads run concurrently in one process.

**Steps:**
1. The keyed option (1): task = single program instance, process = collection of tasks, thread = single execution path within a process.
2. The durable core to remember: THREADS live INSIDE processes and enable concurrency.
3. Keep the keyed answer; terminology varies between books and OSes.

**Trap:** Definitions of "task" differ across books — anchor on the one constant: a thread is an execution path inside a process.

</details>

### 92. What is the main difference between multiprocessing and multitasking?

1. Multiprocessing refers to the use of multiple processors to run multiple tasks, while multitasking refers to the ability of an operating system to run multiple tasks simultaneously
2. Multitasking refers to the use of multiple processors to run multiple tasks, while multiprocessing refers to the ability of an operating system to run multiple tasks simultaneously
3. Multiprocessing and multitasking are the same thing
4. Multiprocessing refers to the ability of an operating system to run multiple tasks simultaneously, while multitasking refers to the use of multiple processors to run multiple tasks

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Multiprocessing refers to the use of multiple processors to run multiple tasks, while multitasking refers to the ability of an operating system to run multiple tasks simultaneously

**What this question is asking:** How multiprocessing differs from multitasking.

**The one fact/formula you need:** Multiprocessing = using MULTIPLE real processors. Multitasking = ONE CPU switching rapidly between tasks (concurrency by time-slicing).

**Steps:**
1. "Multi-PROCESSING" = multiple processors working in parallel.
2. "Multi-TASKING" = many tasks sharing one CPU via fast switching.
3. Option 1.

**Trap:** Multitasking on one CPU is an ILLUSION of simultaneity — tasks alternate, they do not run in parallel.

</details>

### 93. What is the main purpose of task scheduling in an operating system?

1. To determine which tasks should be run next and allocate resources accordingly
2. To manage the storage and retrieval of data on a hard disk
3. To manage the power supply to the computer
4. To display graphics on a computer screen

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To determine which tasks should be run next and allocate resources accordingly

**What this question is asking:** What task scheduling does.

**The one fact/formula you need:** The scheduler picks WHICH task runs next and allocates CPU time, memory and I/O among tasks.

**Steps:**
1. Not disk management (option 2), power (option 3) or graphics (option 4).
2. It decides the running order and hands out resources.
3. Option 1.

**Trap:** Scheduling is about WHO RUNS WHEN — fairness and responsiveness are its goals.

</details>

### 94. What is the main purpose of task synchronization in an operating system?

1. To coordinate the actions of multiple tasks to ensure that they work together effectively
2. To manage the storage and retrieval of data on a hard disk
3. To manage the power supply to the computer
4. To display graphics on a computer screen

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To coordinate the actions of multiple tasks to ensure that they work together effectively

**What this question is asking:** Why tasks need synchronization.

**The one fact/formula you need:** Task synchronization = coordinating tasks that share data so they never corrupt it (locks, semaphores, mutexes).

**Steps:**
1. Two tasks writing the same shared data without coordination → conflict.
2. Synchronization orders their access.
3. Option 1.

**Trap:** Same idea as processor synchronization (Q83) — identical mechanism, different scale: tasks instead of CPUs.

</details>

### 95. What is the main function of a device driver in an operating system?

1. To provide a standard and consistent interface between the operating system and hardware devices
2. To provide a secure interface between the operating system and hardware devices
3. To provide a fast interface between the operating system and hardware devices
4. To provide a user-friendly interface between the operating system and hardware devices

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To provide a standard and consistent interface between the operating system and hardware devices

**What this question is asking:** What a device driver does.

**The one fact/formula you need:** A device driver = a software layer that translates generic OS requests into the specific commands a hardware device understands — hiding hardware details from the OS.

**Steps:**
1. Security (option 2), speed (option 3) and user-friendliness (option 4) are not its main job.
2. It provides a standard, consistent interface between OS and device.
3. Option 1.

**Trap:** The driver is a TRANSLATOR between generic OS calls and device-specific commands.

</details>

### 96. What is the main difference between an open-loop and closed-loop control system?

1. An open-loop control system does not use feedback to control the output, while a closed-loop control system uses feedback to control the output
2. A closed-loop control system does not use feedback to control the output, while an open-loop control system uses feedback to control the output
3. An open-loop control system is faster, but less accurate, while a closed-loop control system is slower, but more accurate
4. An open-loop control system is slower, but more accurate, while a closed-loop control system is faster, but less accurate

<details>

<summary>Show me the answer</summary>

**Answer:** 1. An open-loop control system does not use feedback to control the output, while a closed-loop control system uses feedback to control the output

**What this question is asking:** How open-loop and closed-loop control differ.

**The one fact/formula you need:** Open-loop = NO feedback — output is never measured or corrected (toaster on a timer). Closed-loop = measures output and adjusts (AC with thermostat).

**Steps:**
1. The defining difference is the PRESENCE of feedback.
2. Open = none; closed = yes, continuously correcting.
3. Option 1.

**Trap:** Option 2 swaps the definitions — feedback is exactly why closed-loop is more accurate.

</details>

### 97. What is the main purpose of control in an operating system?

1. To regulate the behavior of tasks and processes, and to manage the allocation of resources
2. To manage the storage and retrieval of data on a hard disk
3. To manage the power supply to the computer
4. To display graphics on a computer screen

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To regulate the behavior of tasks and processes, and to manage the allocation of resources

**What this question is asking:** What "control" means in an operating system.

**The one fact/formula you need:** OS control = regulating tasks/processes and allocating resources (CPU time, memory, devices) so the system runs efficiently and safely.

**Steps:**
1. Not disk storage (option 2), power (option 3) or graphics (option 4).
2. Control = regulation + resource allocation.
3. Option 1.

**Trap:** Control is the OS's MANAGEMENT umbrella — scheduling, synchronization and protection all live under it.

</details>

### 98. What is virtual memory in an operating system?

1. A feature that enables an operating system to run more applications than the available physical memory by temporarily transferring data to a hard disk
2. A feature that enables an operating system to run more applications than the available physical memory by temporarily transferring data to a cloud storage
3. A feature that enables an operating system to run more applications than the available physical memory by temporarily transferring data to a network storage

<details>

<summary>Show me the answer</summary>

**Answer:** 1. A feature that enables an operating system to run more applications than the available physical memory by temporarily transferring data to a hard disk

**What this question is asking:** What virtual memory is.

**The one fact/formula you need:** Virtual memory = using the HARD DISK as an extension of RAM: inactive pages are swapped out to disk, active pages swapped back in.

**Steps:**
1. The swap destination is the local hard disk — not cloud (option 2) or network storage (option 3).
2. This lets programs larger than physical RAM run.
3. Option 1.

**Trap:** Virtual memory swaps to LOCAL disk — cloud/network storage is a different (distributed) concept.

</details>

### 99. What is the main goal of cache memory in a computer system?

1. To reduce the access time for frequently accessed data
2. To increase the access time for frequently accessed data
3. To provide a low-cost memory for storing large amounts of data
4. To provide a high-capacity memory for storing large amounts of data

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To reduce the access time for frequently accessed data

**What this question is asking:** What cache memory aims to achieve.

**The one fact/formula you need:** Cache's goal = REDUCE average access time by keeping frequently used data in fast memory close to the CPU.

**Steps:**
1. Increasing access time (option 2) is the opposite of a goal.
2. Low-cost/high-capacity bulk storage is secondary memory's domain (options 3, 4).
3. Reduce access time for frequent data → option 1.

**Trap:** Cache trades capacity for speed — small and fast, never big and slow.

</details>

### 100. What is the main function of a control unit in a computer system?

1. To control the flow of data and instructions in the computer system
2. To store and retrieve data from memory
3. To perform arithmetic and logical operations
4. To display output on a screen

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To control the flow of data and instructions in the computer system

**What this question is asking:** What the control unit does.

**The one fact/formula you need:** The CU (control unit) DIRECTS the processor: fetches and decodes instructions and steers data flow between CPU, memory and I/O. It performs no arithmetic.

**Steps:**
1. Storing data = memory; arithmetic = ALU; display = output device.
2. The CU decides what happens when and routes data/instructions.
3. Control the flow → option 1.

**Trap:** The CU is the conductor — it tells every component when to act, but computes nothing itself.

</details>
