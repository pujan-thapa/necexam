# 12 — Data Structures & Algorithms, DBMS  (Syllabus Ch 7) 🔴🟡

> Covers: arrays/lists, stacks, queues, trees, graphs, sorting/hashing complexity; DBMS (keys, normalization, SQL, ACID, transactions, concurrency, indexing).
> 🔴 = high-yield (very likely to appear). 🎯 = NEC-favourite fact (appeared in official model paper). ⚡ = exam trick one-liner.
> 🔴 DSA + DBMS is **HIGH priority per the Day-5 plan — heavy MCQ territory.**

---

## 🔴 TOP 10 MOST-TESTED FACTS IN THIS CHAPTER (memorise first!)

1. **Array = contiguous & fixed** → O(1) access by index, costly insert/delete (shifting). **Linked list = scattered & dynamic** → O(1) insert (given pointer), O(n) access (must traverse). 🔴
2. **Stack = LIFO** (push/pop at TOP): recursion, infix→postfix, backtracking, undo. **Queue = FIFO** (enqueue rear, dequeue front): BFS, CPU scheduling, buffers. **Circular queue** reuses freed space (modulo wrap). 🔴
3. **BST: left < node < right. Inorder traversal of a BST = sorted ascending.** Average search O(log n); degenerates to O(n) if you insert sorted data. 🔴
4. **Traversal names:** Inorder = **L**eft-**D**ata-**R**ight; Preorder = **D**ata-L-R; Postorder = L-R-**D**; Level-order = BFS (uses a queue).
5. **BFS = queue = shortest path in an UNWEIGHTED graph** 🎯 (NEC Q50). **DFS = stack/recursion = exhaustive** — finds *a* path, not necessarily shortest; incomplete on infinite graphs.
6. **Growth race:** O(1) < O(log n) < O(n) < O(n log n) < O(n²) < O(2ⁿ). **Binary search = O(log n) but REQUIRES a sorted array**; linear search = O(n). 🔴
7. **O(n log n) sorts:** merge 🎯, heap, quick (average). **O(n²) sorts:** bubble, insertion, selection. **Quick worst = O(n²)** (bad pivots). **Merge sort = O(n log n) ALWAYS.** Stable sorts: bubble, insertion, merge. 🔴
8. **Keys:** superkey ⊇ candidate key (minimal superkey); **primary key = the chosen candidate (unique, NOT NULL)**; **foreign key = references another table's PK** (relates tables, enforces referential integrity). 🔴
9. **Normalization ladder:** 1NF (atomic values) → 2NF (no partial dependency) → 3NF (no transitive dependency) → BCNF (every determinant is a candidate key). Kills **insert/update/delete anomalies**. 🎯 NEC Q39: normalization reduces redundancy.
10. **ACID:** Atomicity (all-or-nothing transaction), Consistency (valid → valid), Isolation (concurrency doesn't interfere), Durability (committed = survives crash). **Store the LOG before applying changes (WAL)** 🎯 NEC Q40. **WHERE filters rows; HAVING filters groups.** 🔴

---

# PART A — DATA STRUCTURES & ALGORITHMS

## 1. Arrays vs Linked Lists

**What is this, really?** An array is a row of numbered lockers built side-by-side in one straight corridor — locker #7 is reachable instantly (you just compute the address). A linked list is a treasure hunt — each note tells you where the next note hides, so adding a note is easy (rewire two arrows), but to reach note #7 you must walk through notes 1–6 first.

> ⚡ **Memory/layout trade-off one-liner:** array = **contiguous, fixed size, O(1) random access, O(n) insert/delete**; linked list = **scattered nodes + pointers, dynamic size, O(1) insert/delete (given the pointer), O(n) access**.

| Operation | **Array** | **Linked List** |
|-----------|-----------|-----------------|
| **Access by index** | **O(1)** (direct, contiguous) | **O(n)** (traverse) |
| **Insert/delete at front** | O(n) (shift) | **O(1)** |
| **Insert/delete at end** | O(1) amortized (if capacity) / O(n) | O(1) if tail known, else O(n) |
| **Insert in middle** | O(n) (shift) | O(1) *if* you have the node pointer |
| **Memory** | contiguous, fixed size | scattered, dynamic (node = data + pointer) |
| **Search** | O(n) linear (O(log n) if sorted+binary) | O(n) linear |

- **Array:** fixed size, contiguous; fast random access; costly insert/delete (shifting).
- **Linked list:** node = (data, next pointer); dynamic size; no random access; easy insert/delete (pointer rewire).
- **Singly linked list (SLL):** one `next`. **Doubly (DLL):** `next` + `prev`. **Circular:** last points to first (or head).

> 🎯 **NEC Q88:** "In a **circular doubly linked list**, the **previous pointer of the first node** points to…" → **the last node** (option b). (In a circular DLL, first.prev = last, and last.next = first — fully circular both ways.)

- Advantages of LL: dynamic growth, O(1) insert given pointer. Disadvantage: no O(1) access, extra pointer memory.

## 2. Stacks (LIFO)

**What is this, really?** A stack is a pile of plates — you can only add or remove from the **top**. The last plate you put on is the first one you take off: **Last-In-First-Out (LIFO)**.

- **Last-In-First-Out (LIFO):** push (add) / pop (remove) at the **top** only.
- Operations: **push, pop, peek/top, isEmpty, isFull**; O(1) each.
- **Applications:**
  - **Recursion** (call stack: each function call = a frame).
  - **Expression evaluation** & conversion (**infix → postfix/prefix**) — via operator/operand stack.
  - **Backtracking** (DFS, maze, parsing).
  - **Balanced parentheses/brackets** checking.
  - **Undo** mechanisms, function-call management, depth-first search.
- **Implementation:** array (fixed, overflow risk) or linked list (dynamic).

### Worked push/pop trace  🔴 (every step shown)

```
push(10)  → stack: [10]        top = 10
push(20)  → stack: [10, 20]    top = 20
push(30)  → stack: [10, 20, 30]  top = 30
pop()     → returns 30, stack: [10, 20]   ← LAST IN came FIRST OUT
push(40)  → stack: [10, 20, 40]  top = 40
pop()     → returns 40, stack: [10, 20]
pop()     → returns 20, stack: [10]
pop()     → returns 10, stack: [ ]  (empty)
```

Notice: 30 (entered 3rd) popped BEFORE 20 and 10 — LIFO in action. ⚡ If a trace question asks "what is popped next?", it's always the most recent push that hasn't been removed.
- **Postfix (Reverse Polish):** operators after operands (e.g., `A B +` = A+B). **Infix:** `A + B`. Conversion uses a stack (shunting-yard). **Prefix:** `+ A B`.
- **Infix→Postfix rules:** output operands; push operators (respect precedence); pop on `)` or lower-precedence operator; flush at end.

## 3. Queues (FIFO)

**What is this, really?** A queue is a line at a ticket counter — the first person in line is the first one served: **First-In-First-Out (FIFO)**. Add at the back (enqueue at REAR), serve from the front (dequeue at FRONT).

- **First-In-First-Out (FIFO):** enqueue (rear) / dequeue (front).

### Worked enqueue/dequeue trace  🔴

```
enqueue(A) → queue: [A]           front=A, rear=A
enqueue(B) → queue: [A, B]        rear=B
enqueue(C) → queue: [A, B, C]     rear=C
dequeue()  → returns A, queue: [B, C]   front=B   ← FIRST IN, FIRST OUT
enqueue(D) → queue: [B, C, D]     rear=D
dequeue()  → returns B, queue: [C, D]
dequeue()  → returns C, queue: [D]
dequeue()  → returns D, queue: [ ]
```

### Why circular queue?  🎯
- **Circular queue:** connect last↔first slot to **reuse space** (avoid the "false overflow" of a linear queue). front & rear wrap modulo capacity: `rear = (rear+1) % cap`.
- **Applications:**
  - **CPU/process scheduling** (ready queue, RR).
  - **BFS** (graph traversal uses a queue).
  - **Buffers** (I/O, print spooling, keyboard buffer).
  - **Breadth-first / level-order** traversal.
- **Variants:** deque (double-ended), priority queue (serve by priority), circular.
- Linear queue wastes space after dequeues (front slides forward but those slots become unusable — "false overflow": rear hits capacity while empty slots sit at the front); **circular fixes it** by wrapping indices: `rear = (rear+1) % cap`, `front = (front+1) % cap`.

## 4. Trees

**What is this, really?** A tree is a family chart of data: one **root** at the top, each node branching downward. No loops allowed (acyclic), and every node hangs off exactly one parent. Trees are how computers store things hierarchically — folders, org charts, HTML, indexes.

- **Tree:** hierarchical, acyclic, connected; **root**, **children**, **leaf** (no children), **parent**, **depth/level**, **height**, **subtree**.
- **Binary tree:** each node ≤ 2 children. **Full** (0 or 2), **complete** (filled left-to-right), **perfect** (all leaves same level), **balanced**.
- **Binary Search Tree (BST):** left subtree < node < right subtree → **fast search**.

> 🎯 **BST average search = O(log n)** (balanced); worst case O(n) if it degenerates into a linked list (insert sorted data). Balanced trees (AVL) keep it O(log n).

### Balanced vs unbalanced — one line each ⚡
- **Balanced:** every node's subtrees have similar heights → search stays **O(log n)** (like a phone book: halve the pages each step).
- **Unbalanced/degenerate:** tree skews into a zig-zag chain → search degrades to **O(n)** (like a list). Inserting 10, 20, 30, 40 in order into a naive BST creates exactly this disaster.

### Worked BST insert trace  🔴 — insert 50, 30, 70, 20, 40

```
insert 50: 50 < nothing → 50 becomes ROOT
insert 30: 30 < 50 → go LEFT  → 30 = left child of 50
insert 70: 70 > 50 → go RIGHT → 70 = right child of 50
insert 20: 20 < 50 → LEFT;  20 < 30 → LEFT → 20 = left child of 30
insert 40: 40 < 50 → LEFT;  40 > 30 → RIGHT → 40 = right child of 30

          50
         /  \
       30    70
      /  \
    20    40
```

> ⚡ The comparison path is always: start at root, go left if smaller, right if bigger, until you fall off an empty spot — that's where the new node lands.

### Worked traversal trace on this 5-node tree  🔴 (step by step)

| Traversal | Rule | Visit order (shown step by step) |
|-----------|------|----------------------------------|
| **Inorder (LDR)** | Left → Root → Right | 20 (left of 30) → **30** → 40 (right of 30) → **50** → 70 = **20, 30, 40, 50, 70** ✅ sorted! |
| **Preorder (DLR)** | Root → Left → Right | **50** → **30** → 20 → 40 → 70 = **50, 30, 20, 40, 70** |
| **Postorder (LRD)** | Left → Right → Root | 20 → 40 → **30** → 70 → **50** = **20, 40, 30, 70, 50** |
| **Level-order (BFS)** | top→bottom | **50** → 30, 70 → 20, 40 = **50, 30, 70, 20, 40** |

> ⚡ Check: inorder gave **ascending** numbers → proof this is a valid BST (inorder of ANY BST = sorted).

- **Traversals (order of visiting):**
  | Traversal | Order | Use |
  |-----------|-------|-----|
  | **Inorder (LDR)** | Left → Root → Right | **BST → sorted order** |
  | **Preorder (DLR)** | Root → Left → Right | copy/serialize tree |
  | **Postorder (LRD)** | Left → Right → Root | delete tree, evaluate expressions |
  | **Level-order** | top→bottom, left→right | **BFS** (uses a queue) |
- **Memory trick:** inorder of a BST gives keys in **ascending order.**
- **AVL tree:** self-balancing BST; every node's **balance factor** (height of left − right subtree) ∈ {−1,0,+1}; rebalance via **rotations** (LL, RR, LR, RL). Search/insert/delete **O(log n)**.
- **B-tree / B+-tree:** multi-way balanced trees for **disk/database** indexing (many keys per node, low height). B+-tree: all data in leaves, leaves linked → good for range queries.
- **Heap:** complete binary tree; **max-heap** (parent ≥ children) / **min-heap**; used in **heap sort** & **priority queues**; insert/extract O(log n).

**Heap intuition  ⚡:** don't think "sorted tree" — think "**no node beats its parent** (max-heap)". The MAXIMUM is always parked at the root, so "give me the biggest" = O(1), and after removing it you just sift the root down = O(log n). That's why priority queues use heaps, not sorted arrays (sorting everything costs O(n log n) upfront; heaps pay per operation).

## 5. Graphs

**What is this, really?** A graph is a map of cities and roads: nodes = cities, edges = roads. Unlike trees, loops ARE allowed and any node can connect to any other — this is how networks, road maps, and social networks are modelled.

- **Graph:** vertices (nodes) + edges. **Undirected** (edges no direction) vs **directed** (digraph); **weighted** (edge costs); **cycle**, **path**, **connected**, **complete**, **bipartite**, **tree** (connected, acyclic, n−1 edges).

> ⚡ **BFS vs DFS intuition:** BFS = **ripples spreading outward** from a pond — it reaches everything at its minimum distance, so it gives the **shortest path (fewest edges)** in an unweighted graph. DFS = **one explorer walking as deep as possible, backtracking when stuck** — exhaustive, finds *a* path but maybe a long one. "Shortest route? BFS. Just find me ANY route / check everything? DFS."
- **Representation:**
  | | Adjacency **matrix** | Adjacency **list** |
  |-|----------------------|--------------------|
  | Space | O(V²) | O(V+E) |
  | Edge check | O(1) | O(deg) |
  | Best for | dense graphs | sparse graphs |
  | Traversal | scan row | follow lists |

### Traversals
- **BFS (Breadth-First):** uses a **queue**; explores level by level.

> 🎯 **NEC Q50:** "Which search finds the **optimal solution** assuming **no path costs** (unweighted)?" → **Breadth-First Search (BFS)** (option b). BFS finds the **shortest path in an unweighted graph** (fewest edges); it's complete & optimal when all edge costs are equal.

- **DFS (Depth-First):** uses a **stack/recursion**; goes deep then backtracks. **Incomplete** on infinite graphs (can loop); finds *a* path, not necessarily shortest.

### Shortest path & MST
| Algorithm | Solves | Notes |
|-----------|--------|-------|
| **BFS** | shortest path (**unweighted**) 🎯 | queue |
| **Dijkstra** | shortest path (**non-negative** weights) | greedy, priority queue; O((V+E)log V) |
| **Bellman-Ford** | shortest path (allows **negative** weights) | detects negative cycles; O(VE) |
| **Kruskal** | **Minimum Spanning Tree** | sort edges, add if no cycle (union-find); O(E log E) |
| **Prim** | **Minimum Spanning Tree** | grow from a vertex, cheapest edge; O(E log V); good for dense |
| **Floyd-Warshall** | all-pairs shortest path | O(V³), DP |

- **MST:** subset of edges connecting all vertices with **minimum total weight**, no cycles (V−1 edges). Kruskal = edge-based; Prim = vertex-based.
- **Topological sort:** order vertices of a **DAG** (directed acyclic) so every edge goes forward (uses in-degrees/DFS).

## 6. Sorting — Complexity Table  🎯 (memorise)

**What is this, really?** Sorting = putting data in order so you can *search fast later*. The whole chapter is really one race: how many comparisons does the algorithm need as n grows? The slow pokes (bubble/insertion/selection) compare n² times; the smart divide-and-conquer sorts (merge/quick/heap) compare n log n times.

> ⚡ **One-liner split:** **O(n log n) = merge, heap, quick** (avg). **O(n²) = bubble, insertion, selection** (and quick in its worst case).

| Algorithm | Best | Avg | **Worst** | Space | Stable? | Idea |
|-----------|------|-----|-----------|-------|---------|------|
| **Bubble** | O(n) | O(n²) | O(n²) | O(1) | ✅ | swap adjacent if out of order |
| **Insertion** | O(n) | O(n²) | O(n²) | O(1) | ✅ | insert into sorted prefix |
| **Selection** | O(n²) | O(n²) | O(n²) | O(1) | ❌ | select min, swap to front |
| **Merge** | 🎯**O(n log n)** | O(n log n) | O(n log n) | O(n) | ✅ | divide & conquer (merge halves) |
| **Heap** | O(n log n) | O(n log n) | O(n log n) | O(1) | ❌ | build heap, extract max |
| **Quick** | O(n log n) | O(n log n) | 🎯**O(n²)** | O(log n) | ❌ | partition around pivot |
| **Counting** | O(n+k) | O(n+k) | O(n+k) | O(k) | ✅ | non-comparison (count keys) |
| **Radix/Shell** | — | <O(n²) | — | — | — | special/improvement |

> 🎯 **NEC Q89:** "Time complexity of **Merge Sort in the best case**?" → **O(n log n)** (option b). Merge sort is **O(n log n) in ALL cases** (best/avg/worst) — it always divides in half.

> 🎯 **Quicksort worst case = O(n²)** (when pivot is always min/max, e.g., already-sorted array with first-element pivot). Avg O(n log n). Fix: randomised/median-of-three pivot.

- **Stable sort** = preserves original order of **equal** keys: **bubble, insertion, merge** (and counting). **Not stable:** selection, heap, quick, shell.
- **Comparison sorts** lower bound = **O(n log n)**; counting/radix beat it (non-comparison) for special cases.
- **In-place:** heap, quick, selection, insertion, bubble (O(1) extra). Merge needs O(n).
- **Binary search** 🎯 = **O(log n)** (on a **sorted** array): halve the range each step. (Linear search = O(n).)

## 7. Hashing & Hash Tables  🎯

- **Hash function** maps a key → an index/slot in a table of size m. Good hash → **uniform distribution**, few collisions.
- **Load factor α = n/m** (keys / slots). Keep α low (< ~0.75) → fewer collisions; **rehash** (grow table) when α high.

> 🎯 **NEC Q38:** "The hash function used in the **division method** is…" → **h(k) = k mod m** (option b). (Division/modulo method: hash = key **modulo** table size; m often prime to reduce clustering.)

### Collision-resolution methods
| Method | Idea | Notes |
|--------|------|-------|
| **Chaining (separate chaining)** | each slot → a **linked list** of colliding keys | simple; table can exceed m; O(1+α) avg |
| **Open addressing** | all keys stored **in the table**; probe on collision | table must be bigger than n |
| — **Linear probing** | step +1 (slot+1, +2, …) | simple; **clustering** |
| — **Quadratic probing** | step +1², +2², … | less clustering |
| — **Double hashing** | second hash for step size | best distribution |

- **Average search = O(1)** (good hash, low load); **worst = O(n)** (all keys collide).
- **Hash functions:** division (mod m), **multiplication**, mid-square, folding.
- **Perfect hashing:** no collisions (static sets). **Dynamic (extendible) hashing:** grows.

## 8. Asymptotic Notation & Complexity

**What is this, really?** Big-O is a **growth race** between algorithms: forget exact seconds, just ask "when the input n doubles, whose running time explodes fastest?" The slowest grower (flattest curve) wins at scale. O(n) means "time grows in lockstep with n"; O(n²) means "double n → time quadruples"; O(2ⁿ) means "double n → time squares" (disaster).

- **O (Big-O):** upper bound (worst case growth). **Ω (Big-Omega):** lower bound. **Θ (Big-Theta):** tight bound.
- Common orders (fast→slow): **O(1) < O(log n) < O(n) < O(n log n) < O(n²) < O(n³) < O(2ⁿ) < O(n!)**.

### What each class looks like in real life 🔴

| Class | Real algorithm | Feel (n = 10, n = 1000, n = 1000000) |
|-------|---------------|--------------------------------------|
| **O(1)** | array index `a[i]` | same time forever (10, 10, 10) |
| **O(log n)** | **binary search** (halve each step, needs SORTED data) | 3, 10, 20 steps — barely grows |
| **O(n)** | linear search, scan a list | 10, 1000, 1,000,000 steps |
| **O(n log n)** | **merge sort, quick sort (avg), heap sort** | 33, 10,000, 20,000,000 — practical |
| **O(n²)** | **bubble sort, nested loops** | 100, 1,000,000 — dies past ~10⁵ |
| **O(2ⁿ)** | naive recursive Fibonacci | 1024, ~10³⁰⁰ — explodes instantly |

> ⚡ Bubble vs merge in one breath: bubble keeps swapping neighbours (n² swaps); merge **splits the list in half recursively** (log n splits × n work per split = n log n). Same problem, 50,000× gap at n = 100,000.

- **Space complexity one-liner:** how much **extra** memory beyond the input — merge sort needs O(n) helper space, in-place sorts (bubble/heap/quick/insertion/selection) need O(1)…O(log n). Time and space usually trade off.
- **Space complexity** = extra memory used. **Time complexity** = steps as a function of n.
- **Recurrence:** merge/quick → T(n) = 2T(n/2)+O(n) → **O(n log n)** (Master theorem).
- **Best/average/worst** case; **amortized** (average over many ops, e.g., dynamic array append).

---

# PART B — DATABASE MANAGEMENT SYSTEMS (DBMS)

## 1. DBMS Concepts

**What is this, really?** A file system is a cabinet of folders where each program keeps its OWN files — two programs storing "student names" means two separate copies that can drift apart (redundancy, inconsistency). A **DBMS** is a central warehouse with strict rules (schema, keys, constraints): one source of truth, enforced integrity, safe sharing. That's why databases win over files.

- **Database:** organised, related data. **DBMS:** software to create/manage/access it (MySQL, PostgreSQL, Oracle, SQL Server).
- **Advantages over files:** data **redundancy control**, **integrity**, **sharing/concurrency**, **security**, **backup/recovery**, **data independence**, **standards**.
- **Schema:** logical structure (tables, columns, keys, relations). **Instance:** snapshot of data at a moment.
- **Data independence:** **logical** (change schema without changing apps) & **physical** (change storage without changing apps).
- **DDL** (create/alter/drop), **DML** (select/insert/update/delete), **DCL** (grant/revoke), **TCL** (commit/rollback).
- **Relational model:** tables (**relations**), rows (**tuples**), columns (**attributes**), **domain** (allowed values), **degree** (# attributes), **cardinality** (# tuples).

## 2. Keys  🎯

| Key | Definition |
|-----|------------|
| **Super key** | set of attributes that **uniquely** identifies a tuple (may include extra) |
| **Candidate key** | **minimal** super key (no redundant attribute); each can be a primary key |
| **Primary key** | the **one chosen** candidate key to identify tuples (**unique, not NULL**) |
| **Alternate key** | candidate keys **not** chosen as primary |
| **Foreign key** | attribute(s) that **reference the primary key of another table** (link tables; enforces referential integrity) |
| **Composite key** | primary key made of **two+ attributes** |
| **Partial key** | (in weak entity) part of its identifier |

- **Primary key:** uniquely identifies each row; **no duplicates, no NULL**.
- **Foreign key:** creates a **relationship**; must match a referenced primary/unique key (or be NULL). Enforces **referential integrity.**
- **Candidate key uniqueness:** every tuple distinguishable by a candidate key.

### Worked relation showing EVERY key type  🔴

```
STUDENT(RollNo, Email, Name, DeptID)          DEPARTMENT(DeptCode, DeptName)

RollNo  Email              Name    DeptID     DeptCode  DeptName
─────   ─────────────      ─────   ──────     ────────  ──────────
 01     ram@x.com          Ram     C1         C1        Computer
 02     sita@y.com         Sita    C1         C2        Civil
 03     hari@z.com         Hari    C2         C3        ECE
```

- **Super keys:** any attribute-set that uniquely ID's a row — e.g. {RollNo}, {Email}, {RollNo, Name}, {RollNo, DeptID} … all of them qualify.
- **Candidate keys:** the MINIMAL super keys — **{RollNo}** and **{Email}** (remove one attribute from either and uniqueness breaks).
- **Primary key:** the one candidate key we **choose** → **RollNo** (unique, not NULL).
- **Alternate keys:** candidate keys not chosen → **Email**.
- **Foreign key:** **DeptID** in STUDENT → references **DeptCode** (PK of DEPARTMENT). It links the tables and guarantees you can't store a DeptID that no department has (referential integrity).
- **Composite key:** a PK made of 2+ attributes — e.g., in ENROLL(StudID, CourseID) the key {StudID, CourseID}.

> ⚡ One-liner ladder: **super ⊇ candidate; primary = chosen candidate; alternate = the leftovers; foreign = borrowed from another table.**

## 3. Normalization  🎯 (reduces redundancy)

> 🎯 **NEC Q39:** "Redundancy is reduced in a database table by using the ______ form." → **Normal** form (option b). Normalization decomposes tables to **remove redundancy** and anomalies.

### Functional Dependency (FD)
- **X → Y:** value of X determines value of Y (X is determinant). E.g., StudentID → Name.
- **Partial dependency:** an attribute depends on **part** of a composite key. **Transitive dependency:** A → B → C (A → C via B).

### Normal forms (each fixes the previous)
| NF | Requirement | Fixes |
|----|-------------|-------|
| **1NF** | **atomic** values (no multi-valued/composite attributes; each cell one value) | repeating groups |
| **2NF** | 1NF + **no partial dependency** (non-key attrs depend on the **whole** key) | partial-dependency redundancy (composite keys) |
| **3NF** | 2NF + **no transitive dependency** (non-key attrs depend **only** on the primary key) | transitive redundancy |
| **BCNF** (Boyce-Codd) | every determinant is a **candidate key** | stronger than 3NF (resolves some anomalies 3NF misses) |
| **4NF** | no multi-valued dependencies | (advanced) |

- **Mnemonic:** 1NF atomic → 2NF whole-key → 3NF only-key → BCNF determinant-is-key.
- **Anomalies** normalization prevents: **insertion, deletion, update (modification)** anomalies.
- **Denormalization:** intentionally add redundancy back for **read performance** (trade-off) — used in analytics/data warehouses.
- **Normalization goal:** minimal redundancy, integrity, no anomalies; **decomposition** should be **lossless** (no info lost) & dependency-preserving.

### Worked example: one messy table → 3NF  🔴 (the NEC classic)

**UNNORMALIZED** StudentEnroll (Courses crammed into one cell, department details repeated):

```
StudID | StudName | DeptID | DeptName | DeptChair | Courses
   1   |   Ram    |   C1   | Computer |  Dr. A    |  Math, Physics
   2   |   Sita   |   C1   | Computer |  Dr. A    |  Math
   3   |   Hari   |   C2   | Civil    |  Dr. B    |  Structural
```

Problems: multi-valued cell (Math, Physics) violates atomicity; Dr. A repeated 3 times; can't add "ECE dept" without a student; delete Hari's row and Civil/Dr. B info vanishes.

**Step 1 → 1NF (make every cell atomic):** one course per row:

```
ENROLL(StudID, StudName, DeptID, DeptName, DeptChair, CourseID, CourseName)
  1  Ram   C1  Computer  Dr.A  M1  Math
  1  Ram   C1  Computer  Dr.A  P1  Physics
  2  Sita  C1  Computer  Dr.A  M1  Math
  3  Hari  C2  Civil     Dr.B  S1  Structural
```

**Step 2 → 2NF (kill partial dependencies):** with composite key {StudID, CourseID}, notice StudName/DeptID/DeptName/DeptChair depend only on **StudID** (part of the key!), and CourseName only on **CourseID**. Split into three tables so everything depends on the WHOLE key:

```
STUDENT(StudID, StudName, DeptID, DeptName, DeptChair)   ← key: StudID
COURSE(CourseID, CourseName)                             ← key: CourseID
ENROLL(StudID, CourseID)                                 ← key: {StudID, CourseID} (pure link)
```

**Step 3 → 3NF (kill transitive dependencies):** in STUDENT we have StudID → DeptID → DeptName, DeptChair (DeptID determines them, not StudID directly — transitive!). Split the department facts out:

```
STUDENT(StudID, StudName, DeptID)              ← PK StudID, FK DeptID
DEPARTMENT(DeptID, DeptName, DeptChair)        ← PK DeptID
COURSE(CourseID, CourseName)
ENROLL(StudID, CourseID)                       ← PK {StudID, CourseID}, FKs to both
```

Now: "Dr. A" stored ONCE (no update anomaly), a department can exist with zero students (no insert anomaly), deleting a student never erases the department (no delete anomaly). ⚡ Exam pattern: **partial dependency → split (2NF); "A→B→C" chain → split (3NF); repeating values = you skipped a normal form.**

### Anomalies — what normalization prevents 🔴
- **Insert anomaly:** can't add data without unrelated data (e.g., new department with no students yet).
- **Delete anomaly:** deleting a row accidentally loses other facts (last student of a dept → dept info gone).
- **Update anomaly:** same fact stored in many rows; update one, miss others → inconsistency.

## 4. SQL  🎯

```sql
SELECT column, ... FROM table
WHERE condition          -- filters ROWS (before grouping)
GROUP BY column          -- groups rows
HAVING group_condition   -- filters GROUPS (after grouping)
ORDER BY column ASC/DESC;
```

> 🎯 **WHERE vs HAVING:** **WHERE** filters **individual rows** (before grouping, cannot use aggregates). **HAVING** filters **groups** (after GROUP BY, can use aggregates like COUNT/SUM).

### Joins  🎯

**What is this, really?** Tables are scattered facts; JOINs re-stitch related rows back together using a shared column. Think of matching two lists by a common ID card.

**Worked mini-tables (the NEC classic setup):**

```
STUDENTS                          DEPARTMENTS
─────────────────────             ──────────────────
ID | Name | DeptID                DeptID | DeptName
 1 | Ram  |   C1                  C1     | Computer
 2 | Sita |   C1                  C2     | Civil
 3 | Hari |  (NULL)               C3     | ECE
```

| Query | Returns | Why |
|-------|---------|-----|
| `INNER JOIN` on DeptID | Ram–Computer, Sita–Computer | only rows matching in BOTH tables (Hari, ECE dropped) |
| `LEFT JOIN` (students left) | Ram–Computer, Sita–Computer, **Hari–NULL** | ALL students kept; Hari gets NULL where no match |
| `RIGHT JOIN` (departments right) | Ram–Computer, Sita–Computer, **NULL–ECE** | ALL departments kept; ECE has no student |

> ⚡ Read the join name as the promise: **INNER = matches only; LEFT = never lose the left table; RIGHT = never lose the right table; FULL = never lose either.**

| Join | Returns |
|------|---------|
| **INNER JOIN** | rows with **matching** values in **both** tables |
| **LEFT (OUTER) JOIN** | **all** rows from left table + matching right (NULL if no match) |
| **RIGHT (OUTER) JOIN** | **all** rows from right table + matching left (NULL if none) |
| **FULL (OUTER) JOIN** | **all** rows from **both** (NULL where no match) |
| **CROSS JOIN** | **Cartesian product** (every row × every row) |
| **SELF JOIN** | table joined **to itself** (e.g., hierarchy) |
| **NATURAL JOIN** | join on **all same-named** columns (auto) |
| **EQUI/theta join** | join on equality/inequality condition |

- **Subquery (nested query):** query inside another.
  - **Scalar** (one value), **row**, **table** subqueries.
  - In WHERE: `=, >, IN, ANY, ALL, EXISTS`. e.g., `SELECT name FROM emp WHERE salary > (SELECT AVG(salary) FROM emp);`
  - **Correlated subquery** references the outer query (evaluated per row).
- **Aggregate functions:** COUNT, SUM, AVG, MIN, MAX (with GROUP BY).
- **Views:** virtual tables (saved queries; security/simplification). **Indexes:** speed up lookups (B-tree).
- **Set ops:** UNION (distinct combine), UNION ALL (with dupes), INTERSECT, EXCEPT/MINUS.
- **Constraints:** PRIMARY KEY, FOREIGN KEY, UNIQUE, NOT NULL, CHECK, DEFAULT.
- **DML:** INSERT, UPDATE, DELETE, SELECT. **TCL:** COMMIT (save), ROLLBACK (undo), SAVEPOINT.

## 5. Transactions & ACID  🎯

- **Transaction:** logical unit of work (all-or-nothing): e.g., transfer = debit + credit (both or neither).
- **ACID properties:**

> 🎯 **ACID (memorise):**
> - **A — Atomicity:** all operations of a transaction happen, or **none** do (all-or-nothing; rollback on failure).
> - **C — Consistency:** a transaction takes the DB from one **valid** state to another (integrity rules preserved).
> - **I — Isolation:** concurrent transactions don't interfere (each sees a consistent snapshot).
> - **D — Durability:** once committed, changes **survive** crashes (persisted to disk).

- **Mnemonic:** **A**tomality, **C**onsistency, **I**olation, **D**urability.
- **Schedule:** order of operations of concurrent transactions. **Serial** (one after another) = safe. **Serializable** = equivalent to some serial schedule.
- **Serializability:** a schedule is **serializable** if it produces the same result as some **serial** execution (tested via **conflict serializability** — precedence graph has no cycles; or view serializability).
- **Recoverability:** a schedule is recoverable if no transaction reads uncommitted (dirty) data of a transaction that later aborts (**cascadeless/strict** are stronger).

## 6. Concurrency Control & Recovery  🎯

> 🎯 **NEC Q40:** "It is advisable to store the ______ before applying the actual transaction to the database." → **Logs** (option b). **Write-Ahead Logging (WAL):** record the log (before-image/after-image) **before** applying changes → enables **undo/redo** recovery.

### Locking & 2PL
- **Locks:** **shared (S/read)** lock (many readers) vs **exclusive (X/write)** lock (one writer).
- **Two-Phase Locking (2PL):** a transaction has a **growing phase** (acquire locks) then a **shrinking phase** (release locks, no new acquisitions) → guarantees **serializability**.
  - **Strict 2PL:** hold **exclusive** locks until commit/abort → cascading-free, recoverable.
  - **Rigorous 2PL:** hold **all** locks until end.
- **Deadlock:** two transactions wait for each other's locks (circular). Prevent via **wait-die / wound-wait** (timeout, ordering), or detect & abort one.
- **Intention locks:** signal that a subtree is locked (for hierarchy locking).
- **Timestamp ordering:** assign timestamps; older wins conflicts (no locks).
- **Optimistic / MVCC** (multi-version concurrency control): readers don't block writers.

### Recovery
- **Log-based:** WAL → **UNDO** (rollback aborted, using before-images) & **REDO** (redo committed, using after-images).
- **Checkpoints:** periodic snapshot to limit redo work.
- **Shadow paging:** alternate page tables (no undo log).
- **Deferred/immediate modification:** log-only vs update-in-place.

## 7. Indexing  🎯

- **Index:** extra structure to **speed up searches** (like a book index) — trade-off: faster reads, slower writes, extra storage.
- **B-tree / B+-tree index:** balanced multi-way tree; range + equality queries; standard in RDBMS.
- **Hash index:** O(1) equality (not range).
- **Clustered index:** rows physically ordered by the index key (one per table). **Non-clustered:** separate structure (many per table).
- **Primary/unique index** on keys; **composite index** on multiple columns.
- **Query optimizer** chooses indexes/plans; **EXPLAIN** shows the plan.

## 8. 🎯 NEC-Favourite Facts (Ch 7) — memorise

1. **Merge sort best case = O(n log n)** (always O(n log n)); **quicksort worst = O(n²)**; bubble/insertion/selection = O(n²); binary search = **O(log n)**.
2. **Hash division method: h(k) = k mod m**; load factor α = n/m; chaining & open addressing (linear/quadratic/double) resolve collisions.
3. **Circular DLL: first node's prev → last node.**
4. **BFS = queue, optimal for unweighted (no path cost)**; DFS = stack, incomplete; Dijkstra (non-negative); Kruskal/Prim = MST.
5. **BST avg search O(log n)**; **inorder traversal of BST = sorted**; AVL keeps it balanced (rotations).
6. **Stack (LIFO):** recursion, infix→postfix, backtracking, undo. **Queue (FIFO):** scheduling, BFS, buffering; **circular** reuses space.
7. **Keys:** super ⊇ candidate; **primary = chosen candidate (unique, not null)**; **foreign = references another table's PK**; composite = multi-attribute.
8. **Normalization reduces redundancy:** 1NF atomic → 2NF no partial dep → 3NF no transitive dep → BCNF determinant-is-key; prevents insert/update/delete anomalies.
9. **WHERE filters rows (pre-group); HAVING filters groups (post-group, allows aggregates).**
10. **Joins:** INNER (match both), LEFT (all left), RIGHT (all right), FULL (all both), CROSS (product), SELF (to itself).
11. **ACID:** Atomicity (all-or-nothing), Consistency (valid states), Isolation (no interference), Durability (committed persists).
12. **Store LOGS before applying the transaction (WAL)** → undo/redo recovery.
13. **2PL** (grow→shrink phase) guarantees serializability; deadlock via circular lock wait; strict 2PL avoids cascading aborts.
14. **Stable sorts:** bubble, insertion, merge; **not stable:** selection, heap, quick.
15. **Serializable schedule = equivalent to a serial one** (no cycles in precedence graph).

---

## 🧪 10-Q SELF-TEST (Day 5 morning) — answer from memory, then check above

1. Array vs linked list: which gives O(1) access, which gives O(1) insert (given pointer), and WHY (memory layout)?
2. Trace: push 5, push 10, pop, push 15, pop → which values pop out, in what order?
3. In a circular queue of capacity 4 with rear = 3, what does enqueue make rear? Why does a circular queue exist at all?
4. BST: insert 40, 20, 60, 10, 30. Draw it, then write the inorder, preorder, and postorder sequences. What special property does the inorder sequence have?
5. Which graph search guarantees the shortest path in an unweighted graph, and which data structure does it use? What about the exhaustive one?
6. Rank fastest→slowest: O(n²), O(log n), O(n log n), O(1), O(2ⁿ), O(n). Which sort is O(n log n) in ALL cases? Which sort is O(n²) in its worst case? Binary search needs what precondition?
7. In table STUDENT(RollNo, Email, Name), which are candidate keys, which could be primary, and what makes a foreign key different from both?
8. A table has key {StudID, CourseID} and attribute StudName depending only on StudID. Which normal form does this violate, and what's the fix? What would a DeptID → DeptChair chain violate?
9. Write the SELECT skeleton in execution order and explain WHERE vs HAVING in one line. Which join returns ALL rows from the left table?
10. Spell ACID and give each property's one-line intuition. What must be stored BEFORE applying a transaction, and for what?

> Scoring: 9–10 correct = 🔴 exam-ready on Ch 7 DSA/DBMS. Below 7 → re-read the TOP-10 box and the worked traces once more tonight.
