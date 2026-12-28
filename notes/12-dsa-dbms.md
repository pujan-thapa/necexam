# 12 — Data Structures & Algorithms, DBMS  (Syllabus Ch 7)

> Covers: arrays/lists, stacks, queues, trees, graphs, sorting/hashing complexity; DBMS (keys, normalization, SQL, ACID, transactions, concurrency, indexing).
> 🎯 = NEC-favourite fact (appeared in official model paper).

---

# PART A — DATA STRUCTURES & ALGORITHMS

## 1. Arrays vs Linked Lists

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

- **Last-In-First-Out (LIFO):** push (add) / pop (remove) at the **top** only.
- Operations: **push, pop, peek/top, isEmpty, isFull**; O(1) each.
- **Applications:**
  - **Recursion** (call stack: each function call = a frame).
  - **Expression evaluation** & conversion (**infix → postfix/prefix**) — via operator/operand stack.
  - **Backtracking** (DFS, maze, parsing).
  - **Balanced parentheses/brackets** checking.
  - **Undo** mechanisms, function-call management, depth-first search.
- **Implementation:** array (fixed, overflow risk) or linked list (dynamic).
- **Postfix (Reverse Polish):** operators after operands (e.g., `A B +` = A+B). **Infix:** `A + B`. Conversion uses a stack (shunting-yard). **Prefix:** `+ A B`.
- **Infix→Postfix rules:** output operands; push operators (respect precedence); pop on `)` or lower-precedence operator; flush at end.

## 3. Queues (FIFO)

- **First-In-First-Out (FIFO):** enqueue (rear) / dequeue (front).
- **Circular queue:** connect last↔first slot to **reuse space** (avoid the "false overflow" of a linear queue). front & rear wrap modulo capacity: `rear = (rear+1) % cap`.
- **Applications:**
  - **CPU/process scheduling** (ready queue, RR).
  - **BFS** (graph traversal uses a queue).
  - **Buffers** (I/O, print spooling, keyboard buffer).
  - **Breadth-first / level-order** traversal.
- **Variants:** deque (double-ended), priority queue (serve by priority), circular.
- Linear queue wastes space after dequeues; **circular fixes it.**

## 4. Trees

- **Tree:** hierarchical, acyclic, connected; **root**, **children**, **leaf** (no children), **parent**, **depth/level**, **height**, **subtree**.
- **Binary tree:** each node ≤ 2 children. **Full** (0 or 2), **complete** (filled left-to-right), **perfect** (all leaves same level), **balanced**.
- **Binary Search Tree (BST):** left subtree < node < right subtree → **fast search**.

> 🎯 **BST average search = O(log n)** (balanced); worst case O(n) if it degenerates into a linked list (insert sorted data). Balanced trees (AVL) keep it O(log n).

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

## 5. Graphs

- **Graph:** vertices (nodes) + edges. **Undirected** (edges no direction) vs **directed** (digraph); **weighted** (edge costs); **cycle**, **path**, **connected**, **complete**, **bipartite**, **tree** (connected, acyclic, n−1 edges).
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

- **O (Big-O):** upper bound (worst case growth). **Ω (Big-Omega):** lower bound. **Θ (Big-Theta):** tight bound.
- Common orders (fast→slow): **O(1) < O(log n) < O(n) < O(n log n) < O(n²) < O(n³) < O(2ⁿ) < O(n!)**.
- **Space complexity** = extra memory used. **Time complexity** = steps as a function of n.
- **Recurrence:** merge/quick → T(n) = 2T(n/2)+O(n) → **O(n log n)** (Master theorem).
- **Best/average/worst** case; **amortized** (average over many ops, e.g., dynamic array append).

---

# PART B — DATABASE MANAGEMENT SYSTEMS (DBMS)

## 1. DBMS Concepts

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
