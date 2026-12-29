> Source: https://nec-license.gitbook.io/books/7.-data-structures-and-algorithm-database-system-and-operating-system/mcqs/mcqs-on-dsa/set-1.md
> What: Computer book ch.7 — DSA MCQ set 1
> Date: unknown

> For the complete documentation index, see [llms.txt](https://nec-license.gitbook.io/books/llms.txt). Markdown versions of documentation pages are available by appending `.md` to page URLs; this page is available as [Markdown](https://nec-license.gitbook.io/books/7.-data-structures-and-algorithm-database-system-and-operating-system/mcqs/mcqs-on-dsa/set-1.md). Agents can also search and read this documentation through its [MCP server](https://nec-license.gitbook.io/books/~gitbook/mcp).

# set-1

#### 1. What is the difference between a primitive data type and an abstract data type in programming?

1. Primitive data types are basic and cannot be changed, while abstract data types can be modified.
2. Primitive data types are simple, while abstract data types are complex.
3. Primitive data types are defined by the programming language, while abstract data types are defined by the programmer.
4. Primitive data types are stored in memory, while abstract data types are stored on disk.

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Primitive data types are defined by the programming language, while abstract data types are defined by the programmer.

**What this question is asking:** The difference between a primitive data type and an abstract data type.

**The one fact/formula you need:** Primitive types (int, float, char) are built into the LANGUAGE; an ADT (stack, queue, list) is defined by the PROGRAMMER as data + its operations.

**Steps:**
1. Primitive = predefined by the language, atomic values, cannot be broken down further.
2. ADT = user-defined type specified by its BEHAVIOR (operations), not its implementation.
3. Language-defined vs programmer-defined → option 3.

**Trap:** "Primitive types cannot be changed" (option 1) — the real distinction is WHO defines them (the language vs the programmer), not mutability.

</details>

#### 2. Which of the following is a linear data structure?

1. Graph
2. Queue
3. Tree
4. Hash Table

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Queue

**What this question is asking:** Which option is a linear data structure.

**The one fact/formula you need:** Linear = elements arranged sequentially, one after another (array, linked list, stack, queue); graphs and trees are non-linear.

**Steps:**
1. A queue stores elements in a straight FIFO line — each has one predecessor and one successor.
2. A graph connects vertices arbitrarily; a tree branches hierarchically; a hash table maps keys to buckets.
3. Queue → option 2.

**Trap:** A hash table can feel "sequential", but it is a key-to-bucket mapping, not a linear arrangement.

</details>

#### 3. In the big O notation, O(1) represents:

1. A constant time algorithm
2. A linear time algorithm
3. A logarithmic time algorithm
4. An exponential time algorithm

<details>

<summary>Show me the answer</summary>

**Answer:** 1. A constant time algorithm

**What this question is asking:** What O(1) means in big-O notation.

**The one fact/formula you need:** O(1) = CONSTANT time — the runtime does not grow with input size, no matter how big n gets.

**Steps:**
1. Big-O classes growth rates: O(1) flat, O(n) linear, O(log n) slow growth, O(2^n) explosive.
2. O(1) work is the same whether n is 10 or 10 million.
3. Constant time → option 1.

**Trap:** O(1) does not mean "fast code" in absolute seconds — it means the time is INDEPENDENT of n.

</details>

#### 4. What does big O notation represent in algorithm analysis?

1. The worst-case time complexity of an algorithm
2. The best-case time complexity of an algorithm
3. The average time complexity of an algorithm
4. The exact time complexity of an algorithm

<details>

<summary>Show me the answer</summary>

**Answer:** 1. The worst-case time complexity of an algorithm

**What this question is asking:** What big-O notation represents in analysis.

**The one fact/formula you need:** Big-O = an UPPER BOUND on growth — by convention it describes the WORST-CASE time complexity.

**Steps:**
1. Big-O answers "how bad can it get as n grows?" — constants and lower-order terms are ignored.
2. That makes it the standard tool for worst-case guarantees.
3. Worst-case time complexity → option 1.

**Trap:** Big-O is not an exact measurement (option 4) — it is a growth-rate bound, not a stopwatch reading.

</details>

#### 5. What does a big O notation of O(n) indicate about an algorithm?

1. The algorithm takes a constant amount of time regardless of the size of the input.
2. The algorithm takes a linear amount of time proportional to the size of the input.
3. The algorithm takes a logarithmic amount of time relative to the size of the input.
4. The algorithm takes an exponential amount of time based on the size of the input.

<details>

<summary>Show me the answer</summary>

**Answer:** 2. The algorithm takes a linear amount of time proportional to the size of the input.

**What this question is asking:** What O(n) tells you about an algorithm.

**The one fact/formula you need:** O(n) = LINEAR — the time grows in direct proportion to input size (double the input, double the work).

**Steps:**
1. Example: visiting each element of an array once = n operations.
2. n = 10 → about 10 steps; n = 10,000 → about 10,000 steps.
3. Time proportional to input size → option 2.

**Trap:** Logarithmic (option 3) grows much slower than linear — it halves the search space each step instead of touching every element.

</details>

#### 6. What is the big O notation for a binary search algorithm?

1. O(1)
2. O(n)
3. O(log n)
4. O(n log n)

<details>

<summary>Show me the answer</summary>

**Answer:** 3. O(log n)

**What this question is asking:** The complexity of binary search.

**The one fact/formula you need:** Binary search = O(log n) — on a SORTED list, each comparison eliminates half of the remaining elements.

**Steps:**
1. Compare with the middle element, then go left or right.
2. The search space shrinks: n → n/2 → n/4 → ... until one element remains.
3. About log n steps → option 3.

**Trap:** Binary search needs sorted data, and it is not O(1) — even 1 million elements take about 20 comparisons, but never zero.

</details>

#### 7. Which of the following algorithms has a big O notation of O(n²)?

1. Binary search
2. Quick sort
3. Bubble sort
4. Linear search

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Bubble sort

**What this question is asking:** Which of these algorithms is O(n²).

**The one fact/formula you need:** Bubble sort = O(n²) — each of n elements gets compared against up to n neighbors across nested passes.

**Steps:**
1. Bubble sort: about n passes, each comparing adjacent pairs across the list → n × n comparisons.
2. Binary search is O(log n); linear search is O(n); quicksort averages O(n log n).
3. Bubble sort → option 3.

**Trap:** Quicksort CAN be O(n²) in its worst case, but the complexity asked for standard practice is O(n log n) — bubble sort is the reliable O(n²) here.

</details>

#### 8. What does big O notation tell us about the efficiency of an algorithm?

1. It gives us an exact measurement of the time complexity of an algorithm.
2. It gives us an approximation of the time complexity of an algorithm, taking into account the worst-case scenario.
3. It gives us an estimate of the space complexity of an algorithm.
4. It gives us a comparison of the time complexity of different algorithms.

<details>

<summary>Show me the answer</summary>

**Answer:** 2. It gives us an approximation of the time complexity of an algorithm, taking into account the worst-case scenario.

**What this question is asking:** What big-O tells us about efficiency.

**The one fact/formula you need:** Big-O gives an APPROXIMATION of growth — a worst-case upper bound — not exact timing.

**Steps:**
1. It describes how runtime scales with n, ignoring machine speed and constant factors.
2. That is exactly why it is an approximation rather than a measurement.
3. Worst-case approximation → option 2.

**Trap:** Option 1 claims an exact measurement — big-O never gives exact times, only how work grows.

</details>

#### 9. What is a linear data structure?

1. A data structure that stores data in a sequential manner
2. A data structure that stores data in a hierarchical manner
3. A data structure that stores data randomly
4. A data structure that stores data in a circular manner

<details>

<summary>Show me the answer</summary>

**Answer:** 1. A data structure that stores data in a sequential manner

**What this question is asking:** The definition of a linear data structure.

**The one fact/formula you need:** Linear = data stored SEQUENTIALLY, each element connected to its predecessor and successor (array, linked list, stack, queue).

**Steps:**
1. One element follows another in a straight line.
2. Hierarchical storage is a tree (non-linear); random storage is hash-like; circular is just a traversal style.
3. Stored in a sequential manner → option 1.

**Trap:** "Circular" (option 4) describes circular queues/linked lists — implementation variations, not the definition of linear.

</details>

#### 10. Which of the following is an example of a linear data structure?

1. Tree
2. Stack
3. Graph
4. Hash Table

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Stack

**What this question is asking:** Which option is a linear data structure.

**The one fact/formula you need:** Stack = linear (LIFO line); tree and graph are non-linear; hash tables are key-based mappings.

**Steps:**
1. A stack arranges elements in a single sequence — push and pop happen at one end.
2. A tree branches parent-to-child; a graph connects vertices arbitrarily; a hash table scatters by key.
3. Stack → option 2.

**Trap:** A tree can feel "ordered", but its branching shape makes it NON-linear.

</details>

#### 11. What is the difference between a stack and a queue in terms of data storage and retrieval?

1. A stack stores and retrieves data in a first-in, first-out (FIFO) manner, while a queue stores and retrieves data in a last-in, first-out (LIFO) manner.
2. A stack stores and retrieves data in a last-in, first-out (LIFO) manner, while a queue stores and retrieves data in a first-in, first-out (FIFO) manner.
3. A stack stores and retrieves data randomly, while a queue stores and retrieves data in a sequential manner.
4. A stack stores and retrieves data in a hierarchical manner, while a queue stores and retrieves data in a circular manner.

<details>

<summary>Show me the answer</summary>

**Answer:** 2. A stack stores and retrieves data in a last-in, first-out (LIFO) manner, while a queue stores and retrieves data in a first-in, first-out (FIFO) manner.

**What this question is asking:** The storage/retrieval difference between a stack and a queue.

**The one fact/formula you need:** Stack = LIFO (last in, first out); queue = FIFO (first in, first out).

**Steps:**
1. Stack: push and pop at the SAME end (the top) — the newest element leaves first.
2. Queue: insert at the rear, remove from the front — the oldest element leaves first.
3. LIFO vs FIFO → option 2.

**Trap:** Option 1 SWAPS the two acronyms — lock in: stack = LIFO, queue = FIFO.

</details>

#### 12. What is the time complexity of inserting or deleting an element from the beginning of a singly linked list?

1. O(1)
2. O(n)
3. O(log n)
4. O(n log n)

> ⚠️ **BROKEN QUESTION — do not memorize the answer.** Inserting or deleting at the BEGINNING of a singly linked list is O(1): you only update the head pointer (insert: node.next = head, then head = node; delete: head = head.next) — no traversal. The explanation's own first bullet says exactly this, yet its second bullet falsely claims the whole list must be traversed, and the printed key is O(n); the correct value O(1) is option 1. Concept tested: **head insert/delete in a singly linked list = O(1); tail insert without a tail pointer = O(n)**. Exam tactic: flag in Pass 1; in Pass 2, trust the fact over the key — the correct value is among the options, so answer O(1) within 60 seconds.

<details>

<summary>Show me the answer</summary>

**Answer:** 2. O(n)

**What this question is asking:** The time complexity of inserting or deleting at the BEGINNING of a singly linked list.

**The one fact/formula you need:** The true complexity is O(1) — head insert/delete only updates the head pointer; no traversal is needed.

**Steps:**
1. Insert at head: create the node, point it at the current head, move head to it — three pointer operations, O(1).
2. Delete at head: head = head.next — also O(1).
3. The explanation's own first bullet admits O(1), yet the printed key says O(n) — this item is broken (see the ⚠️ note above); the correct value is option 1. Do not memorize the key.

**Trap:** The tempting O(n) comes from confusing HEAD with TAIL — inserting at the end does require a traversal; the head does not.

</details>

#### 13. What is the time complexity of inserting or deleting an element from the end of a linked list?

1. O(1)
2. O(n)
3. O(log n)
4. O(n log n)

<details>

<summary>Show me the answer</summary>

**Answer:** 2. O(n)

**What this question is asking:** The time complexity of inserting or deleting at the END of a linked list.

**The one fact/formula you need:** Without a tail pointer you must walk from head to the last node — O(n).

**Steps:**
1. To reach the end of a singly linked list, every node must be visited in turn.
2. n nodes visited → O(n) (a list that keeps a tail pointer would make the append O(1) — the standard question assumes none).
3. O(n) → option 2.

**Trap:** O(1) (option 1) applies to the HEAD of a linked list — the end is the expensive side.

</details>

#### 14. What is a data structure?

1. A collection of related data values
2. A collection of algorithms
3. A way of organizing and storing data in a computer so that it can be accessed and manipulated efficiently
4. A way of organizing and storing data in a database

<details>

<summary>Show me the answer</summary>

**Answer:** 3. A way of organizing and storing data in a computer so that it can be accessed and manipulated efficiently

**What this question is asking:** What a data structure is.

**The one fact/formula you need:** A data structure = a way of ORGANIZING AND STORING data in a computer so it can be accessed and modified EFFICIENTLY.

**Steps:**
1. It is an organization scheme, not a bundle of algorithms.
2. The whole point is efficient access/modification — that is why we choose arrays vs lists vs trees for different jobs.
3. Organizing and storing data for efficient access → option 3.

**Trap:** "Stored in a database" (option 4) is too narrow — data structures exist in every program, database or not.

</details>

#### 15. What are the two main types of data structures?

1. Linear and non-linear
2. Hierarchical and non-hierarchical
3. Primitive and non-primitive
4. Structured and unstructured

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Linear and non-linear

**What this question is asking:** The two main categories of data structures.

**The one fact/formula you need:** The classification is LINEAR (array, list, stack, queue) vs NON-LINEAR (tree, graph).

**Steps:**
1. Linear structures arrange elements sequentially.
2. Non-linear structures arrange them hierarchically or networked.
3. Linear and non-linear → option 1.

**Trap:** "Primitive and non-primitive" (option 3) is a DATA TYPE classification, not a data-structure one.

</details>

#### 16. What is an array in data structures?

1. A collection of data elements stored in a sequential manner
2. A collection of data elements stored in a random manner
3. A collection of data elements stored in a hierarchical manner
4. A collection of data elements stored in a circular manner

<details>

<summary>Show me the answer</summary>

**Answer:** 1. A collection of data elements stored in a sequential manner

**What this question is asking:** How an array stores its elements.

**The one fact/formula you need:** Array = elements stored SEQUENTIALLY in CONTIGUOUS memory, each accessed by its index.

**Steps:**
1. Each slot occupies the next memory location: element i sits at base address + i × element size.
2. That contiguity is exactly what makes index access O(1).
3. Stored in a sequential manner → option 1.

**Trap:** "Hierarchical" (option 3) confuses an array with a tree — an array is a flat, straight line.

</details>

#### 17. What is a linked list in data structures?

1. A collection of data elements stored in a sequential manner
2. A collection of data elements stored in a random manner
3. A collection of data elements stored in a hierarchical manner
4. A linked list consists of nodes where each node contains a data field and a reference (link) to the next node in the list

<details>

<summary>Show me the answer</summary>

**Answer:** 4. A linked list consists of nodes where each node contains a data field and a reference (link) to the next node in the list

**What this question is asking:** What a linked list is.

**The one fact/formula you need:** Linked list = a chain of NODES; each node holds a data field plus a reference (link) to the next node.

**Steps:**
1. Nodes can sit anywhere in memory; the links connect them in sequence.
2. The last node's link is NULL, marking the end.
3. Nodes with data + a link to the next → option 4.

**Trap:** Option 1 ("stored in a sequential manner") describes an ARRAY — a linked list is logically sequential but physically scattered.

</details>

#### 18. What is a stack in data structures?

1. A collection of data elements stored in a sequential manner
2. A collection of data elements stored in a random manner
3. A collection of data elements stored in a hierarchical manner
4. A collection of data elements stored in a last-in, first-out (LIFO) manner

<details>

<summary>Show me the answer</summary>

**Answer:** 4. A collection of data elements stored in a last-in, first-out (LIFO) manner

**What this question is asking:** How a stack stores data.

**The one fact/formula you need:** Stack = LIFO — last in, first out; everything is added to and removed from the TOP.

**Steps:**
1. Push adds to the top; pop removes from the top.
2. The most recently added element is always the first one out.
3. Stored in a last-in, first-out manner → option 4.

**Trap:** "Sequential" storage (option 1) is just any list — a stack's defining trait is the LIFO REVERSAL of order.

</details>

#### 19. Which of the following is/are the application of stack?

1. Backtracking
2. Evaluation of arithmetic expression
3. Function calls
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Where stacks get used.

**The one fact/formula you need:** Stacks power BACKTRACKING, arithmetic EXPRESSION EVALUATION, and FUNCTION CALLS (the call stack) — all three.

**Steps:**
1. Backtracking: the stack remembers previous states to undo back to.
2. Expression evaluation: operators wait on the stack until their operands arrive.
3. Function calls: every call pushes a stack frame; every return pops it.
4. All three are real stack applications → option 4.

**Trap:** People associate function calls with queues — but the call stack is LIFO: the most recently called function returns FIRST.

</details>

#### 20. What is the time complexity of pushing an element onto a stack?

1. O(1)
2. O(n)
3. O(log n)
4. O(n log n)

<details>

<summary>Show me the answer</summary>

**Answer:** 1. O(1)

**What this question is asking:** The time complexity of pushing onto a stack.

**The one fact/formula you need:** Push = O(1) — the element goes to the top and only the top pointer is updated.

**Steps:**
1. No traversal is involved: the insertion end is fixed and already accessible.
2. One pointer update → constant time.
3. O(1) → option 1.

**Trap:** O(n) would fit inserting into the middle of an array that must shift elements — a stack never shifts anything.

</details>

#### 21. What is the time complexity of popping an element from a stack?

1. O(1)
2. O(n)
3. O(log n)
4. O(n log n)

<details>

<summary>Show me the answer</summary>

**Answer:** 1. O(1)

**What this question is asking:** The time complexity of popping from a stack.

**The one fact/formula you need:** Pop = O(1) — remove the top element and move the top pointer down.

**Steps:**
1. The element is already at the accessible end; nothing is searched for.
2. Return the top value, decrement the pointer → constant time.
3. O(1) → option 1.

**Trap:** Popping is not searching — there is no scan, so there is no n to pay for.

</details>

#### 22. What is the use of a stack in computer science?

1. To store and retrieve data in a first-in, first-out (FIFO) manner
2. To store and retrieve data in a last-in, first-out (LIFO) manner
3. To store and retrieve data randomly
4. To store and retrieve data in a circular manner

<details>

<summary>Show me the answer</summary>

**Answer:** 2. To store and retrieve data in a last-in, first-out (LIFO) manner

**What this question is asking:** How a stack retrieves data.

**The one fact/formula you need:** Stack = LIFO retrieval — the last element stored is the first one retrieved.

**Steps:**
1. Push and pop both happen at the same end (the top).
2. That forces retrieval in last-in, first-out order.
3. LIFO → option 2.

**Trap:** FIFO (option 1) is the QUEUE's rule — the stack is its exact mirror image.

</details>

#### 23. What is an example of a problem that can be solved using a stack?

1. Sorting a list of numbers
2. Finding the shortest path between two points
3. Balancing parentheses in a mathematical expression
4. Searching for a specific element in a list

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Balancing parentheses in a mathematical expression

**What this question is asking:** Which problem is naturally solved with a stack.

**The one fact/formula you need:** Parentheses balancing = a stack problem: push every opening bracket, pop and match on each closing one.

**Steps:**
1. Read "(" → push; read ")" → the top must be the matching "(".
2. Nested brackets mirror LIFO perfectly: the most recently opened must close first.
3. Balanced expression = stack empty at the end → option 3.

**Trap:** Shortest path (option 2) is graph work (BFS/Dijkstra), and sorting is not naturally stack work.

</details>

#### 24. What is the difference between a stack and a queue?

1. A stack stores and retrieves data in a last-in, first-out (LIFO) manner, while a queue stores and retrieves data in a first-in, first-out (FIFO) manner.
2. A stack stores and retrieves data randomly, while a queue stores and retrieves data in a sequential manner.
3. A stack is a linear data structure, while a queue is a non-linear data structure.
4. A stack is a dynamic data structure, while a queue is a static data structure.

<details>

<summary>Show me the answer</summary>

**Answer:** 1. A stack stores and retrieves data in a last-in, first-out (LIFO) manner, while a queue stores and retrieves data in a first-in, first-out (FIFO) manner.

**What this question is asking:** The core difference between a stack and a queue.

**The one fact/formula you need:** Stack = LIFO, queue = FIFO — both are linear and both can be dynamic; the ORDER RULE is the difference.

**Steps:**
1. Both are linear structures, so option 3 is out.
2. Both can grow and shrink at runtime, so option 4 is out.
3. The difference is retrieval order: LIFO vs FIFO → option 1.

**Trap:** "A queue is non-linear" (option 3) is false — a queue is a straight line, just like a stack.

</details>

#### 25. What is the advantage of using a stack over other data structures to solve certain problems?

1. Stacks are more efficient in terms of time and space complexity.
2. Stacks are easier to implement and use than other data structures.
3. Stacks allow for efficient retrieval of data in a last-in, first-out (LIFO) manner, making them well-suited for certain problems.
4. Stacks provide better performance in terms of memory usage compared to other data structures.

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Stacks allow for efficient retrieval of data in a last-in, first-out (LIFO) manner, making them well-suited for certain problems.

**What this question is asking:** Why a stack beats other structures for certain problems.

**The one fact/formula you need:** A stack's advantage is efficient LIFO retrieval — ideal when the MOST RECENT item must be handled first.

**Steps:**
1. Push and pop are both O(1), and the newest element is always on top.
2. Undo operations, parentheses checking, and recursion all need exactly that order.
3. Efficient LIFO retrieval suits those problems → option 3.

**Trap:** Stacks are not universally faster or smaller (options 1 and 4) — the advantage is ORDER-SPECIFIC, not raw speed.

</details>

#### 26. What is a stack overflow error in computer programming?

1. An error that occurs when a stack exceeds its maximum size.
2. An error that occurs when a stack is not properly initialized.
3. An error that occurs when a stack is not properly deallocated.
4. An error that occurs when a stack is not properly aligned in memory.

<details>

<summary>Show me the answer</summary>

**Answer:** 1. An error that occurs when a stack exceeds its maximum size.

**What this question is asking:** What a stack overflow error is.

**The one fact/formula you need:** Stack overflow = the stack EXCEEDS ITS MAXIMUM SIZE — typically from runaway or very deep recursion.

**Steps:**
1. Every function call consumes stack space (a stack frame).
2. Recursion that never bottoms out keeps allocating frames until the limit is hit.
3. The stack exceeds its maximum size → option 1.

**Trap:** "Not properly initialized" (option 2) — overflow is about SIZE running out, not about setup mistakes.

</details>

#### 27. What is the difference between a stack and a heap in computer programming?

1. A stack stores data in a last-in, first-out (LIFO) manner, while a heap stores data in a random manner.
2. A stack is a static data structure, while a heap is a dynamic data structure.
3. A stack is used for short-term storage of data, while a heap is used for long-term storage of data.
4. A stack is used for program execution, while a heap is used for memory allocation.

<details>

<summary>Show me the answer</summary>

**Answer:** 4. A stack is used for program execution, while a heap is used for memory allocation.

**What this question is asking:** The difference between the stack and the heap in program memory.

**The one fact/formula you need:** The STACK holds execution state (function calls, local variables — LIFO, automatic); the HEAP holds dynamically allocated memory (malloc/new — manual lifetime).

**Steps:**
1. Stack: frames are pushed and popped as functions run — it manages program execution.
2. Heap: memory requested at runtime with no fixed order — it serves allocation.
3. Program execution vs memory allocation → option 4.

**Trap:** "Heap" here means the dynamic MEMORY POOL, not the heap DATA STRUCTURE (priority queue) used in algorithms — two different meanings of one word.

</details>

#### 28. What is a stack frame in computer programming?

1. A unit of memory that stores data for a single function call in a stack.
2. A unit of memory that stores data for a single data structure in a stack.
3. A unit of memory that stores data for multiple function calls in a stack.
4. A unit of memory that stores data for multiple data structures in a stack.

<details>

<summary>Show me the answer</summary>

**Answer:** 1. A unit of memory that stores data for a single function call in a stack.

**What this question is asking:** What a stack frame is.

**The one fact/formula you need:** Stack frame = the memory block for ONE function call: its local variables, parameters, and return address.

**Steps:**
1. A call pushes one frame; the matching return pops it.
2. Each frame belongs to exactly one invocation — frames are never shared.
3. Data for a single function call → option 1.

**Trap:** Option 3 says "multiple function calls" — each call gets its OWN frame; that separation is what makes recursion work.

</details>

#### 29. What is the push operation in a stack data structure?

1. An operation to remove an element from the top of the stack
2. An operation to add an element to the bottom of the stack
3. An operation to add an element to the top of the stack
4. An operation to remove an element from the bottom of the stack

<details>

<summary>Show me the answer</summary>

**Answer:** 3. An operation to add an element to the top of the stack

**What this question is asking:** What the push operation does.

**The one fact/formula you need:** Push = ADD an element to the TOP of the stack.

**Steps:**
1. A stack is LIFO — new elements must enter where the last one is: the top.
2. Push updates the top pointer to the newly added element.
3. Add to the top → option 3.

**Trap:** "Add to the bottom" (option 2) would break LIFO — the bottom element is the oldest and leaves last.

</details>

#### 30. What is the pop operation in a stack data structure?

1. An operation to remove an element from the top of the stack
2. An operation to add an element to the bottom of the stack
3. An operation to add an element to the top of the stack
4. An operation to remove an element from the bottom of the stack

<details>

<summary>Show me the answer</summary>

**Answer:** 1. An operation to remove an element from the top of the stack

**What this question is asking:** What the pop operation does.

**The one fact/formula you need:** Pop = REMOVE the element from the TOP of the stack.

**Steps:**
1. LIFO: the most recently added element sits at the top — that is the one that leaves.
2. Pop returns the top value and moves the top pointer down.
3. Remove from the top → option 1.

**Trap:** Option 3 is push — pop and push are mirror operations at the SAME end.

</details>

#### 31. What is stack overflow in a stack data structure?

1. An error that occurs when a stack exceeds its maximum size
2. An error that occurs when a stack is not properly initialized
3. An error that occurs when a stack is not properly deallocated
4. An error that occurs when a stack is not properly aligned in memory

<details>

<summary>Show me the answer</summary>

**Answer:** 1. An error that occurs when a stack exceeds its maximum size

**What this question is asking:** What stack overflow means.

**The one fact/formula you need:** Stack overflow = an error when the stack EXCEEDS ITS MAXIMUM SIZE (often from deep recursion).

**Steps:**
1. The stack has a fixed memory limit.
2. Pushing too much — e.g., infinite recursion — blows past that limit.
3. The stack exceeds its maximum size → option 1.

**Trap:** Overflow is not about initialization, deallocation, or alignment — it is purely a CAPACITY problem.

</details>

#### 32. What is stack underflow in a stack data structure?

1. An error that occurs when a stack is empty and an attempt is made to remove an element from it
2. An error that occurs when a stack is full and an attempt is made to add an element to it
3. An error that occurs when a stack is improperly aligned in memory
4. An error that occurs when a stack is not properly initialized

<details>

<summary>Show me the answer</summary>

**Answer:** 1. An error that occurs when a stack is empty and an attempt is made to remove an element from it

**What this question is asking:** What stack underflow means.

**The one fact/formula you need:** Stack underflow = POPPING FROM AN EMPTY STACK — there is nothing to remove.

**Steps:**
1. Mirror image of overflow: overflow = pushing too much; underflow = popping when empty.
2. The stack is empty and a pop is attempted → error.
3. Removing from an empty stack → option 1.

**Trap:** Option 2 ("full and attempting to add") describes OVERFLOW — underflow is the EMPTY side.

</details>

#### 33. What is a queue in data structures?

1. Sequential collection with insertion at one end and deletion at the other end
2. Random collection
3. Hierarchical collection
4. Circular collection with pointers

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Sequential collection with insertion at one end and deletion at the other end

**What this question is asking:** What a queue is.

**The one fact/formula you need:** Queue = a sequential collection where insertion happens at ONE end (rear) and deletion at the OTHER (front) — FIFO.

**Steps:**
1. Elements enter at the rear and leave from the front.
2. First in → first out, like people standing in a line.
3. Insertion at one end, deletion at the other → option 1.

**Trap:** A circular queue (option 4) is an implementation trick for arrays — the DEFINITION is about the two ends.

</details>

#### 34. What is the time complexity of inserting an element into a queue?

1. O(1)
2. O(n)
3. O(log n)
4. O(n log n)

<details>

<summary>Show me the answer</summary>

**Answer:** 1. O(1)

**What this question is asking:** The time complexity of inserting into a queue.

**The one fact/formula you need:** Enqueue = O(1) — append at the rear and update the rear pointer.

**Steps:**
1. No traversal: the insertion end is fixed and accessible.
2. One pointer update → constant time.
3. O(1) → option 1.

**Trap:** O(n) would be inserting in the MIDDLE — queue operations happen only at the ends.

</details>

#### 35. What is the time complexity of removing an element from a queue?

1. O(1)
2. O(n)
3. O(log n)
4. O(n log n)

<details>

<summary>Show me the answer</summary>

**Answer:** 1. O(1)

**What this question is asking:** The time complexity of removing from a queue.

**The one fact/formula you need:** Dequeue = O(1) — remove from the front and update the front pointer.

**Steps:**
1. The front element is already at the accessible end.
2. Return it and advance the front pointer → constant time.
3. O(1) → option 1.

**Trap:** Removing from the front does NOT shift everything the way an array-based list would — a pointer-based queue just moves an index.

</details>

#### 36. What is the use of a queue in computer science?

1. To store and retrieve data in a last-in, first-out (LIFO) manner
2. To store and retrieve data in a first-in, first-out (FIFO) manner
3. To store and retrieve data randomly
4. To store and retrieve data in a circular manner

<details>

<summary>Show me the answer</summary>

**Answer:** 2. To store and retrieve data in a first-in, first-out (FIFO) manner

**What this question is asking:** How a queue retrieves data.

**The one fact/formula you need:** Queue = FIFO — the FIRST element stored is the FIRST one retrieved.

**Steps:**
1. Insert at the rear, remove from the front.
2. The oldest element always leaves first — fair, arrival-order service.
3. First-in, first-out → option 2.

**Trap:** LIFO (option 1) is the STACK's rule — queues preserve arrival order; stacks reverse it.

</details>

#### 37. What is an example of a problem that can be solved using a queue?

1. Sorting a list of numbers
2. Breadth-first search in a graph
3. Balancing parentheses in a mathematical expression
4. Searching for a specific element in a list

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Breadth-first search in a graph

**What this question is asking:** Which problem is naturally solved with a queue.

**The one fact/formula you need:** Breadth-first search (BFS) uses a queue — explore everything at the current distance before moving outward.

**Steps:**
1. BFS processes vertices level by level: the OLDEST discovered vertex goes next.
2. That "oldest first" rule is exactly FIFO.
3. BFS → option 2.

**Trap:** Parentheses (option 3) is STACK work — nesting is LIFO; remember DFS uses a stack, BFS uses a queue.

</details>

#### 38. What is the minimum number of fields in each node of a doubly linked list?

1. 2
2. 3
3. 4
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 3

**What this question is asking:** The minimum number of fields in each node of a doubly linked list.

**The one fact/formula you need:** A node needs THREE fields: data, a pointer to the PREVIOUS node, and a pointer to the NEXT node.

**Steps:**
1. Data holds the value (1 field).
2. prev and next links let you walk both directions (2 fields).
3. 1 + 2 = 3 → option 2.

**Trap:** 2 (option 1) is a SINGLY linked list node (data + next) — "doubly" adds the backward pointer.

</details>

#### 39. What is a graph referred to as when all vertices have equal degree?

1. Complete graph
2. Regular graph
3. Multi graph
4. Simple graph

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Regular graph

**What this question is asking:** What a graph is called when all vertices have equal degree.

**The one fact/formula you need:** Regular graph = every vertex has the SAME degree (a 3-regular graph: every vertex touches exactly 3 edges).

**Steps:**
1. Degree = the number of edges touching a vertex.
2. "Complete" means every PAIR of vertices is connected; "regular" means all degrees are equal.
3. Equal degrees → regular graph → option 2.

**Trap:** "Complete graph" (option 1) is tempting — but complete describes connectivity between all pairs, not equal degrees.

</details>

#### 40. What is a vertex with in-degree zero in a directed graph called?

1. Root vertex
2. Isolated vertex
3. Sink
4. Articulation point

> ⚠️ **BROKEN QUESTION — do not memorize the answer.** Standard terminology (Wikipedia and every discrete-maths text): a vertex with IN-degree 0 is a SOURCE (nothing flows in), and a vertex with OUT-degree 0 is a SINK (nothing flows out). This item keys "sink" for in-degree 0 and its explanation redefines sink accordingly — the reverse of standard usage — and the correct term "source" is not among the options. Concept tested: **in-degree 0 = source; out-degree 0 = sink**. Exam tactic: flag in Pass 1; in Pass 2, do not spend more than 60 seconds — remember the true rule (in-degree 0 = source) and note this book's key is an outlier.

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Sink

**What this question is asking:** What a vertex with in-degree zero in a directed graph is called.

**The one fact/formula you need:** Standard terminology: in-degree 0 = SOURCE (nothing flows in); out-degree 0 = SINK (nothing flows out).

**Steps:**
1. In-degree counts edges arriving at the vertex; zero means nothing enters.
2. By the standard convention (Wikipedia and every discrete-maths text), such a vertex is a SOURCE — and "source" is not among the options.
3. This item keys "sink" and even redefines sink as in-degree 0 — the reverse of standard usage (see the ⚠️ note above). The printed key is option 3; do not memorize it as fact.

**Trap:** The true rule to carry into the exam: in-degree 0 = SOURCE, out-degree 0 = SINK — this book's key inverts them.

</details>

#### 41. What conditions must a graph meet to be considered a tree?

1. It must be a directed graph
2. It must contain no cycles
3. It must be planar
4. It must be completely connected

<details>

<summary>Show me the answer</summary>

**Answer:** 2. It must contain no cycles

**What this question is asking:** The condition a graph must meet to be a tree.

**The one fact/formula you need:** Tree = a CONNECTED graph with NO CYCLES (equivalently: exactly one path between any two vertices).

**Steps:**
1. A tree must be connected — one single piece.
2. And it must contain no cycles — adding any edge would create one.
3. Among the options, the tested defining condition is acyclicity → option 2.

**Trap:** "Completely connected" (option 4) alone is not enough — a fully connected graph full of cycles is NOT a tree; and planarity (option 3) is irrelevant.

</details>

#### 42. Where are the elements of a linked list stored?

1. In a structure
2. In an array
3. Anywhere the computer has space for them
4. In contiguous memory locations

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Anywhere the computer has space for them

**What this question is asking:** Where linked list elements are stored in memory.

**The one fact/formula you need:** Linked list nodes are NOT contiguous — they sit ANYWHERE in memory, joined together by pointers.

**Steps:**
1. Arrays need one contiguous block; linked lists have no such requirement.
2. Each node can land wherever free memory exists; the links connect them logically.
3. Anywhere the computer has space → option 3.

**Trap:** "Contiguous memory locations" (option 4) is the ARRAY property — the classic array-vs-linked-list contrast.

</details>

#### 43. What data structure would be best suited for implementing a parentheses checker program?

1. List
2. Queue
3. Stack
4. Any of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Stack

**What this question is asking:** The best data structure for a parentheses checker.

**The one fact/formula you need:** Stack — LIFO matches nested parentheses exactly: the most recently opened bracket must be the first closed.

**Steps:**
1. Push every opening bracket as it is read.
2. On a closing bracket, pop — it must match the MOST RECENT opener.
3. Balanced = the stack is empty at the end → option 3.

**Trap:** A queue (option 2) would pair the FIRST opener with the FIRST closer — wrong for nesting like (()[).

</details>

#### 44. What data structure is required to perform level-order traversal on a binary tree?

1. Hash table
2. Queue
3. Binary search tree
4. Stack

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Queue

**What this question is asking:** The data structure needed for level-order traversal of a binary tree.

**The one fact/formula you need:** Level-order traversal requires a QUEUE — visit nodes level by level, oldest discovered node first.

**Steps:**
1. Enqueue the root; dequeue it and enqueue its children.
2. The queue's FIFO rule guarantees level-by-level order.
3. (Preorder/inorder/postorder use recursion or a STACK; level-order uses a queue) → option 2.

**Trap:** A stack (option 4) powers DEPTH-first traversals — level-order is BREADTH-first, so it needs a queue.

</details>

#### 45. What data structure is required to convert an arithmetic expression in infix to its equivalent postfix notation?

1. Queue
2. Linked list
3. Binary search tree
4. None of above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. None of above

**What this question is asking:** The data structure required to convert infix to postfix.

**The one fact/formula you need:** The conversion uses a STACK (to hold operators and parentheses by precedence) — and a stack is NOT among the options.

**Steps:**
1. The standard algorithm keeps pending operators on a stack, popping them by precedence.
2. The options are queue, linked list, and binary search tree — none of these is the needed structure.
3. Correct structure absent → "None of above" → option 4.

**Trap:** Don't pick the queue (option 1) just because it is "sequential" — operator precedence handling needs LIFO, i.e., a stack.

</details>

#### 46. What type of binary tree has all levels except the last filled with the maximum number of nodes and all nodes in the last level having only one child, which is its left child?

1. Threaded tree
2. Complete binary tree
3. M-way search tree
4. Full binary tree

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Complete binary tree

**What this question is asking:** The binary tree type where all levels are full except the last, and the last level is filled from the left.

**The one fact/formula you need:** Complete binary tree = all levels completely filled EXCEPT possibly the last, and the last level's nodes are as far LEFT as possible.

**Steps:**
1. "All levels except the last filled with maximum nodes" = every level above the last is full.
2. The last level's nodes cluster at the left (the stem is worded loosely — read it as "left-justified").
3. That is the definition of a complete binary tree → option 2.

**Trap:** "Full binary tree" (option 4) is the tempting distractor — a FULL tree means every node has 0 or 2 children, a completely different condition.

</details>

#### 47. What data structure is most appropriate for implementing quick sort iteratively?

1. Deque
2. Queue
3. Stack
4. Priority queue

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Stack

**What this question is asking:** The data structure for implementing quick sort ITERATIVELY.

**The one fact/formula you need:** Stack — it simulates the recursion by remembering which subarrays still need partitioning.

**Steps:**
1. Recursive quicksort's call stack becomes an explicit stack you manage yourself.
2. Push subarray bounds; pop one, partition it, push the two new bounds.
3. Stack → option 3.

**Trap:** Quick sort's recursion is depth-first — a queue (option 2) would simulate breadth-first partitioning instead, changing the algorithm.

</details>

#### 48. What is the number of edges in a complete graph of n vertices?

1. (n(n+1))/2
2. (n(n-1))/2
3. n²/2
4. n

<details>

<summary>Show me the answer</summary>

**Answer:** 2. (n(n-1))/2

**What this question is asking:** The number of edges in a complete graph with n vertices.

**The one fact/formula you need:** Complete graph = every PAIR of vertices joined by exactly one edge → n(n-1)/2 edges.

**Steps:**
1. Each of the n vertices can connect to n-1 others: n(n-1) ordered pairs.
2. Each edge is counted twice (A-B equals B-A), so divide by 2.
3. n(n-1)/2 → option 2.

**Trap:** n(n+1)/2 (option 1) counts pairs that include self-pairs — a complete graph has no self-loops, so the -1 is correct.

</details>

#### 49. What is the space complexity of bubble sort?

1. O(1)
2. O(n²)
3. O(2)
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. O(1)

**What this question is asking:** The SPACE complexity of bubble sort.

**The one fact/formula you need:** Bubble sort sorts IN PLACE — it needs only one extra variable for swapping, so space = O(1).

**Steps:**
1. All rearranging happens by swapping elements inside the original array.
2. Only a temp variable and loop counters are added — constant extra space.
3. O(1) → option 1.

**Trap:** Do not confuse TIME with SPACE — bubble sort's time is O(n²), but its extra space is O(1).

</details>

#### 50. What are two trees called if they have the same structure and node content?

1. Synonyms trees
2. Joint trees
3. Equivalent trees
4. Similar trees

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Equivalent trees

**What this question is asking:** What two trees with identical structure and node content are called.

**The one fact/formula you need:** Equivalent trees = the SAME shape AND the same data in corresponding nodes.

**Steps:**
1. Structure: identical parent-child arrangement.
2. Content: corresponding nodes hold identical values.
3. Both conditions together → equivalent trees → option 3.

**Trap:** "Similar trees" (option 4) is not a standard term — equivalence demands BOTH shape and content match exactly.

</details>
