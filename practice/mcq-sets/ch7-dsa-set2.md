> Source: https://nec-license.gitbook.io/books/7.-data-structures-and-algorithm-database-system-and-operating-system/mcqs/mcqs-on-dsa/set-2.md
> What: Computer book ch.7 — DSA MCQ set 2
> Date: unknown

> For the complete documentation index, see [llms.txt](https://nec-license.gitbook.io/books/llms.txt). Markdown versions of documentation pages are available by appending `.md` to page URLs; this page is available as [Markdown](https://nec-license.gitbook.io/books/7.-data-structures-and-algorithm-database-system-and-operating-system/mcqs/mcqs-on-dsa/set-2.md). Agents can also search and read this documentation through its [MCP server](https://nec-license.gitbook.io/books/~gitbook/mcp).

# set-2

#### 51. What is the process of finding the location of a given item in a collection of items called?

1. Discovering
2. Finding
3. Searching
4. Mining

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Searching

**What this question is asking:** The name for finding an item's location in a collection.

**The one fact/formula you need:** Searching = the process of locating a specific item in a collection (linear search, binary search).

**Steps:**
1. You check elements one by one (or via a smarter strategy) until the target's position is found.
2. Sorting arranges, traversal visits all, "mining" extracts patterns — none is this.
3. Finding the location of an item → searching → option 3.

**Trap:** Traversal (not offered, but related) visits EVERY element; searching stops once the target is found.

</details>

#### 52. What is the time complexity of quicksort?

1. O(n)
2. O(log n)
3. O(n²)
4. O(n log n)

<details>

<summary>Show me the answer</summary>

**Answer:** 4. O(n log n)

**What this question is asking:** The time complexity of quicksort.

**The one fact/formula you need:** Quicksort = O(n log n) average — partitioning halves the problem each level, and there are about log n levels.

**Steps:**
1. Pick a pivot, partition the array around it: n work per level.
2. A balanced split gives about log n levels of recursion.
3. n × log n levels of work → O(n log n) → option 4.

**Trap:** O(n²) (option 3) IS quicksort's worst case (bad pivots, e.g., already-sorted input) — but the standard complexity quoted for the algorithm is O(n log n).

</details>

#### 53. What is quicksort also known as?

1. Merge sort
2. Tree sort
3. Shell sort
4. Partition and exchange sort

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Partition and exchange sort

**What this question is asking:** Another name for quicksort.

**The one fact/formula you need:** Quicksort is also called PARTITION-EXCHANGE sort — it partitions around a pivot and exchanges elements.

**Steps:**
1. The algorithm's whole mechanism: partition the array around a chosen pivot.
2. Elements are exchanged (swapped) into their correct halves during partitioning.
3. Merge sort and tree sort are DIFFERENT algorithms; partition and exchange sort → option 4.

**Trap:** "Tree sort" sounds tree-related but is a separate algorithm built from BSTs — don't confuse names.

</details>

#### 54. What sorting method is good for alphabetizing a large list of names?

1. Merge
2. Heap
3. Radix
4. Bubble

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Radix

**What this question is asking:** Which sort suits alphabetizing a large list of names.

**The one fact/formula you need:** Radix sort = NON-COMPARATIVE; it distributes items into buckets by digit/character — ideal for long strings like names.

**Steps:**
1. Comparing names pairwise (merge/heap/bubble) is slower for large text lists.
2. Radix sort processes characters in fixed positions — no comparisons at all.
3. Great for strings/numbers with fixed-width keys → option 3.

**Trap:** Merge sort is the general-purpose champion, but for ALPHABETIZING large name lists the bucket-by-character radix approach is the intended answer.

</details>

#### 55. What is the total number of comparisons in a bubble sort?

1. O(n log n)
2. O(2n)
3. O(n²)
4. O(n)

<details>

<summary>Show me the answer</summary>

**Answer:** 3. O(n²)

**What this question is asking:** Total comparisons in bubble sort.

**The one fact/formula you need:** Bubble sort = O(n²) — about n passes, each comparing up to n adjacent pairs.

**Steps:**
1. Pass 1 compares all adjacent pairs: n-1 comparisons.
2. Pass 2 nearly as many, and so on for about n passes.
3. n × n total → O(n²) → option 3.

**Trap:** O(2n) (option 2) looks like "2n = linear-ish" — but the NESTED passes multiply, giving n², not 2n.

</details>

#### 56. What form of access is used to add and remove nodes from a queue?

1. LIFO, Last In First Out
2. FIFO, First In First Out
3. Both A and B
4. None of these

<details>

<summary>Show me the answer</summary>

**Answer:** 2. FIFO, First In First Out

**What this question is asking:** The access order used by a queue.

**The one fact/formula you need:** Queue = FIFO — first in, first out; insertion at the rear, removal from the front.

**Steps:**
1. Elements wait in arrival order, like people standing in a line.
2. The oldest element at the front is always the next one out.
3. First In First Out → option 2.

**Trap:** LIFO (option 1) is the STACK's rule — queues preserve arrival order, stacks reverse it.

</details>

#### 57. Enqueue is the process of ………..

1. Removing data from queue
2. Adding item into a queue
3. Searching item in queue
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Adding item into a queue

**What this question is asking:** What "enqueue" means.

**The one fact/formula you need:** Enqueue = ADD an item to the queue (at the rear); dequeue = remove (from the front).

**Steps:**
1. "En-" suggests entering; the item enters at the rear.
2. Removal has its own name (dequeue), so options about removing/searching are out.
3. Adding an item into a queue → option 2.

**Trap:** Don't mix up the pair: enqueue ADDS, dequeue REMOVES — each is O(1).

</details>

#### 58. What is the term "push and pop" related to?

1. Array
2. Lists
3. Stacks
4. Trees

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Stacks

**What this question is asking:** Which structure uses the terms "push" and "pop".

**The one fact/formula you need:** Push (add to top) and pop (remove top) are STACK operations.

**Steps:**
1. Push places an element at the top; pop takes the top element out.
2. Both happen at the SAME end — the LIFO signature.
3. Queues say enqueue/dequeue; arrays index; trees recurse → stacks → option 3.

**Trap:** Queues also "add and remove", but with enqueue/dequeue vocabulary and FIFO order — push/pop names belong to stacks.

</details>

#### 59. What is an application of stack?

1. Finding factorial
2. Tower of Hanoi
3. Infix to postfix
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Known applications of a stack.

**The one fact/formula you need:** Stack applications: recursion/factorial, Tower of Hanoi, infix-to-postfix conversion, expression evaluation, function calls, backtracking.

**Steps:**
1. Factorial via recursion: each call's frame waits on the stack (LIFO).
2. Tower of Hanoi: the classic recursive solution — stack-driven.
3. Infix to postfix: operator-precedence handling needs a stack.
4. All three are genuine stack uses → option 4.

**Trap:** Each individual option is true — that is exactly why "All of the above" is correct here; check every option before rejecting one.

</details>

#### 60. What is the operation of processing each element in a list called?

1. Sorting
2. Merging
3. Inserting
4. Traversal

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Traversal

**What this question is asking:** The name for processing each element of a list once.

**The one fact/formula you need:** Traversal = visiting every element of a data structure exactly once, in order.

**Steps:**
1. Sorting rearranges, merging combines, inserting adds — none means "visit each".
2. Walking through the list element by element (e.g., a for loop over indices) is traversal.
3. Processing each element in order → option 4.

**Trap:** Searching also touches elements, but it STOPS at the target; traversal visits ALL of them.

</details>

#### 61. What is the situation when in a linked list, START=NULL called?

1. Underflow
2. Overflow
3. Houseful
4. Saturated

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Underflow

**What this question is asking:** The condition called when a linked list's START pointer is NULL.

**The one fact/formula you need:** START = NULL means the list is EMPTY — trying to remove from it is an UNDERFLOW condition.

**Steps:**
1. No nodes exist, so any delete attempt has nothing to remove.
2. Overflow is the opposite (structure FULL); "houseful"/"saturated" are not terms.
3. Empty-list removal attempt → underflow → option 1.

**Trap:** Overflow = adding when full; underflow = removing when empty — mirror images, easy to swap under pressure.

</details>

#### 62. What are two-way lists?

1. Grounded header list
2. Circular header list
3. Linked list with header and trail nodes
4. List traversed in two directions

<details>

<summary>Show me the answer</summary>

**Answer:** 4. List traversed in two directions

**What this question is asking:** What "two-way lists" means.

**The one fact/formula you need:** Two-way list = doubly linked list — each node has next AND previous pointers, so it can be traversed BOTH directions.

**Steps:**
1. "Two-way" refers to walking: forward via next, backward via prev.
2. Header/trail node options describe bookkeeping variants, not the meaning of "two-way".
3. Traversable in two directions → option 4.

**Trap:** "Circular header list" (option 2) mixes two unrelated concepts — circularity is about the last node looping to the first.

</details>

#### 63. What is the pointer associated with the availability list?

1. FIRST
2. AVAIL
3. TOP
4. REAR

<details>

<summary>Show me the answer</summary>

**Answer:** 2. AVAIL

**What this question is asking:** The pointer used with the availability list.

**The one fact/formula you need:** AVAIL pointer = head of the list of FREE (available) nodes ready for allocation in dynamic memory management.

**Steps:**
1. When a program needs a node, it takes one from the availability list.
2. Freed nodes are returned to that list via the AVAIL chain.
3. FIRST/REAR/TOP belong to queues/stacks → AVAIL → option 2.

**Trap:** The name gives it away — AVAILability list uses the AVAIL pointer.

</details>

#### 64. What data structure cannot store non-homogeneous data elements?

1. Arrays
2. Records
3. Pointers
4. Stacks

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Arrays

**What this question is asking:** Which structure cannot store mixed-type (non-homogeneous) data.

**The one fact/formula you need:** Arrays are HOMOGENEOUS — every element must be the SAME data type.

**Steps:**
1. An array's memory layout assumes each slot has identical size and type.
2. Records group different fields by design; pointers/stacks can hold any node type.
3. Same-type-only restriction → arrays → option 1.

**Trap:** "Records" (option 2) is exactly the heterogeneous container — it stores different types side by side.

</details>

#### 65. What is a non-linear data structure?

1. Stacks
2. List
3. Strings
4. Trees

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Trees

**What this question is asking:** Which option is a non-linear data structure.

**The one fact/formula you need:** Non-linear = not arranged sequentially: TREES and GRAPHS branch; stacks, lists, strings are linear.

**Steps:**
1. Stack, list, and string each form a single straight sequence.
2. A tree branches from a root into multiple children — one element can have several successors.
3. Branching structure → trees → option 4.

**Trap:** Strings can feel complex, but each character has exactly one neighbor on each side — strictly linear.

</details>

#### 66. What data structure is suitable for representing hierarchical relationships between elements?

1. Dequeue
2. Priority
3. Tree
4. Graph

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Tree

**What this question is asking:** The structure that represents hierarchical relationships.

**The one fact/formula you need:** Tree = the hierarchy structure: one root, parent-child levels (org charts, file systems, company structures).

**Steps:**
1. Hierarchies need levels: a root with children, grandchildren, etc.
2. Dequeues and priority queues are flat; a graph allows arbitrary connections (no strict hierarchy).
3. Root + child levels → tree → option 3.

**Trap:** Graphs (option 4) connect things too, but WITHOUT a required hierarchy — a graph can have cycles and multiple roots.

</details>

#### 67. What data structure allows deletions at both ends of the list but only allows insertion at one end?

1. Input restricted dequeue
2. Output restricted queue
3. Priority queues
4. Stack

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Input restricted dequeue

**What this question is asking:** The structure allowing deletion at both ends but insertion at only one end.

**The one fact/formula you need:** Input-restricted dequeue = insertions at ONE end only, deletions at BOTH ends.

**Steps:**
1. Read the question by its verbs: deletion is free at both ends; insertion is restricted.
2. "Input restricted" names exactly that limitation (insert = input).
3. Output-restricted is the mirror (insert both ends, delete one) → option 1.

**Trap:** Option 2 (output-restricted) FLIPS the restriction — remember: INPUT-restricted limits where data goes IN.

</details>

#### 68. What is the order of visiting nodes in a pre-order tree traversal?

1. Root, Left, Right
2. Left, Root, Right
3. Right, Root, Left
4. Left, Right, Root

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Root, Left, Right

**What this question is asking:** The visiting order of pre-order traversal.

**The one fact/formula you need:** Pre-order = ROOT, then LEFT subtree, then RIGHT subtree — the root is visited FIRST.

**Steps:**
1. "Pre" means before the subtrees — the root comes first.
2. Within each subtree the same rule recurses: root, left, right.
3. Root, Left, Right → option 1.

**Trap:** "Left, Root, Right" (option 2) is IN-order — pre-order's signature is the root leading.

</details>

#### 69. What is the order of visiting nodes in a post-order tree traversal?

1. Root, Left, Right
2. Left, Root, Right
3. Right, Left, Root
4. Left, Right, Root

> ⚠️ **BROKEN QUESTION — do not memorize the answer.** Standard post-order traversal visits the LEFT subtree, then the RIGHT subtree, then the ROOT — i.e., "Left, Right, Root" (option 4). This item's printed key says "Right, Left, Root" (option 3), and the block's own explanation concludes "Left, Right, Root" — the key contradicts both the explanation and the standard definition. Concept tested: **pre-order = Root, Left, Right; in-order = Left, Root, Right; post-order = Left, Right, Root**. Exam tactic: flag in Pass 1; in Pass 2, trust the fact over the key — the correct value is among the options, so answer Left, Right, Root within 60 seconds.

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Right, Left, Root

**What this question is asking:** The visiting order of post-order traversal.

**The one fact/formula you need:** Post-order = LEFT subtree, then RIGHT subtree, then the ROOT — the root is visited LAST.

**Steps:**
1. "Post" means after the subtrees — the root waits until both are done.
2. Standard order: Left, Right, Root (this is option 4, and the block's own explanation says exactly this).
3. The printed key instead marks "Right, Left, Root" (option 3) — the key contradicts the explanation and the standard definition; see the ⚠️ note above. Do not memorize the key.

**Trap:** The real rule to carry into the exam: post-order = Left, Right, ROOT — the root always leaves last.

</details>

#### 70. What is the order of visiting nodes in an in-order tree traversal?

1. Root, Left, Right
2. Left, Root, Right
3. Right, Root, Left
4. Left, Right, Root

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Left, Root, Right

**What this question is asking:** The visiting order of in-order traversal.

**The one fact/formula you need:** In-order = LEFT subtree, then ROOT, then RIGHT subtree — the root is visited IN THE MIDDLE.

**Steps:**
1. "In" means between the subtrees — left first, root second, right last.
2. On a BST, in-order output comes out sorted — its signature use.
3. Left, Root, Right → option 2.

**Trap:** "Root, Left, Right" (option 1) is PRE-order — in-order's signature is the root in the MIDDLE.

</details>

#### 71. What is the average time complexity of searching for an element in a binary search tree?

1. O(1)
2. O(n)
3. O(log n)
4. O(n log n)

<details>

<summary>Show me the answer</summary>

**Answer:** 3. O(log n)

**What this question is asking:** Average-case search time in a binary search tree.

**The one fact/formula you need:** Balanced BST search = O(log n) — each comparison halves the remaining subtree, like binary search.

**Steps:**
1. At each node, decide left or right by comparing — one comparison per level.
2. A balanced tree's height is about log n, so the path is about log n long.
3. Average case → O(log n) → option 3.

**Trap:** O(n) (option 2) is the WORST case — when insertions are in sorted order the tree degenerates into a chain.

</details>

#### 72. What is the worst-case time complexity of searching for an element in a binary search tree?

1. O(1)
2. O(n)
3. O(log n)
4. O(n log n)

<details>

<summary>Show me the answer</summary>

**Answer:** 2. O(n)

**What this question is asking:** Worst-case search time in a binary search tree.

**The one fact/formula you need:** Worst case = O(n) — inserting sorted data makes the tree degenerate into a linked list (height n).

**Steps:**
1. Each new value larger than all previous ones attaches as a right child.
2. The "tree" becomes a straight chain — searching it is linear scanning.
3. Height n → O(n) → option 2.

**Trap:** O(log n) (option 3) is the AVERAGE/balanced case — the question asks for the worst case, so think "degenerated chain".

</details>

#### 73. What is the average time complexity of inserting an element into a binary search tree?

1. O(1)
2. O(n)
3. O(log n)
4. O(n log n)

<details>

<summary>Show me the answer</summary>

**Answer:** 3. O(log n)

**What this question is asking:** Average-case insertion time in a binary search tree.

**The one fact/formula you need:** Balanced BST insert = O(log n) — walk down one root-to-leaf path (about log n steps), then attach.

**Steps:**
1. Compare and descend: left if smaller, right if larger — one node per level.
2. Balanced height ≈ log n, so the descent is short.
3. Attach the new node at the leaf → O(log n) → option 3.

**Trap:** Same average-vs-worst split as search: O(n) is the degenerate case, but "average" is what is asked.

</details>

#### 74. In a linked list, what is the time complexity of inserting an element at the beginning of the list?

1. O(1)
2. O(n)
3. O(log n)
4. O(n log n)

<details>

<summary>Show me the answer</summary>

**Answer:** 1. O(1)

**What this question is asking:** Complexity of inserting at the beginning of a linked list.

**The one fact/formula you need:** Head insertion in a linked list = O(1) — only the head pointer changes; no traversal.

**Steps:**
1. Create the node, set node.next = current head, then head = node.
2. Three pointer assignments regardless of list size.
3. Constant time → O(1) → option 1.

**Trap:** O(n) belongs to END insertion (or any operation needing a traversal) — this very fact is keyed WRONG in set 1's Q12; here it is keyed right. Head = O(1), always.

</details>

#### 75. What is the time complexity of deleting an element from the middle of a linked list?

1. O(1)
2. O(n)
3. O(log n)
4. O(n log n)

<details>

<summary>Show me the answer</summary>

**Answer:** 2. O(n)

**What this question is asking:** Complexity of deleting an element from the middle of a linked list.

**The one fact/formula you need:** Finding the middle element first requires traversal = O(n); only the pointer relink is O(1).

**Steps:**
1. Walk from the head until you reach the target (and its predecessor) — up to n steps.
2. Then fix two pointers to bypass the node — cheap.
3. The traversal dominates → O(n) → option 2.

**Trap:** The relinking itself is O(1), but "delete element X" implicitly includes FINDING X — the scan is the cost.

</details>

#### 76. What is a circular linked list?

1. A linked list where the last node points to the first node
2. A linked list where the first node points to the last node
3. A linked list where the last node points to the second node
4. A linked list where the first node points to the second node

<details>

<summary>Show me the answer</summary>

**Answer:** 1. A linked list where the last node points to the first node

**What this question is asking:** The definition of a circular linked list.

**The one fact/formula you need:** Circular linked list = the LAST node points back to the FIRST node — no NULL terminator.

**Steps:**
1. Traversal never hits an empty link; it loops around (stop when you return to the start).
2. First → second → ... → last → FIRST forms a ring.
3. Last node points to the first node → option 1.

**Trap:** "First node points to the last" (option 2) reverses the direction — the loop closes from the END back to the START.

</details>

#### 77. What is a doubly linked list?

1. A linked list where each node points to the next node
2. A linked list where each node points to the previous node
3. A linked list where each node points to the next and previous nodes
4. A linked list where the first and last nodes are connected

<details>

<summary>Show me the answer</summary>

**Answer:** 3. A linked list where each node points to the next and previous nodes

**What this question is asking:** The definition of a doubly linked list.

**The one fact/formula you need:** Doubly linked list = each node stores BOTH a next and a previous pointer.

**Steps:**
1. One pointer (next only) gives a singly linked list — one-way.
2. Two pointers let you walk forward AND backward.
3. Next + previous in every node → option 3.

**Trap:** Option 4 (first and last connected) describes a CIRCULAR list — a different variation; "doubly" refers to the two pointers per node.

</details>

#### 78. What is the advantage of using a doubly linked list over a singly linked list?

1. A doubly linked list requires less memory
2. A doubly linked list is faster for inserting and deleting elements
3. A doubly linked list allows for traversal in both directions
4. A doubly linked list has better cache performance

<details>

<summary>Show me the answer</summary>

**Answer:** 3. A doubly linked list allows for traversal in both directions

**What this question is asking:** The main advantage of a doubly linked list.

**The one fact/formula you need:** Doubly linked list advantage = bidirectional traversal (prev pointers); it costs MORE memory, not less.

**Steps:**
1. Extra prev pointers let you move backward — e.g., previous element in O(1).
2. Memory is worse (2 pointers per node) and cache behavior is not better.
3. Traversal in both directions → option 3.

**Trap:** "Less memory" (option 1) is backwards — a doubly linked list uses strictly MORE memory than a singly one.

</details>

#### 79. What is the time complexity of reversing a linked list?

1. O(1)
2. O(n)
3. O(log n)
4. O(n log n)

<details>

<summary>Show me the answer</summary>

**Answer:** 2. O(n)

**What this question is asking:** Complexity of reversing a linked list.

**The one fact/formula you need:** Reversal = O(n) — every node's pointer must be flipped exactly once (three-pointer iterative method).

**Steps:**
1. Walk the list once, reversing next-links as you go (prev, current, next).
2. n nodes each get touched once — no way around visiting them all.
3. Single full pass → O(n) → option 2.

**Trap:** Reversal is linear, not logarithmic — there is no halving trick here; every node must be visited.

</details>

#### 80. What is the time complexity of finding an element in a binary tree?

1. O(1)
2. O(n)
3. O(log n)
4. O(n log n)

<details>

<summary>Show me the answer</summary>

**Answer:** 3. O(log n)

**What this question is asking:** Time complexity of finding an element in a binary tree.

**The one fact/formula you need:** The book's answer assumes a BALANCED tree (or BST): search follows one root-to-leaf path = O(log n).

**Steps:**
1. In a balanced tree, height ≈ log n — the search path is that long.
2. Each level eliminates one branch by comparison.
3. Balanced/BST assumption → O(log n) → option 3.

**Trap:** On a general (skewed) binary tree there is NO ordering to exploit — searching is O(n). The key assumes balance; note that Q83/84 in this set key O(n) for min/max on the same assumption-free wording.

</details>

#### 81. What is the time complexity of inserting an element in a binary tree?

1. O(1)
2. O(n)
3. O(log n)
4. O(n log n)

<details>

<summary>Show me the answer</summary>

**Answer:** 3. O(log n)

**What this question is asking:** Time complexity of inserting into a binary tree.

**The one fact/formula you need:** Balanced assumption again: insertion walks one root-to-leaf path ≈ O(log n), then attaches the node.

**Steps:**
1. Descend comparing keys (or following the tree's insertion rule) — one node per level.
2. Balanced height ≈ log n bounds the descent.
3. O(log n) → option 3.

**Trap:** Worst case (sorted insertions → degenerate chain) is O(n); the key follows the balanced-tree convention.

</details>

#### 82. What is the time complexity of deleting an element in a binary tree?

1. O(1)
2. O(n)
3. O(log n)
4. O(n log n)

<details>

<summary>Show me the answer</summary>

**Answer:** 3. O(log n)

**What this question is asking:** Time complexity of deleting from a binary tree.

**The one fact/formula you need:** Balanced assumption: find the node (O(log n)), then relink (handling the 0/1/2-children cases locally) = O(log n).

**Steps:**
1. Search the balanced tree for the target — about log n steps.
2. Replacement cases (leaf / one child / two children → in-order successor) are all local work.
3. O(log n) → option 3.

**Trap:** As with search/insert here, O(n) is the skewed worst case — the key assumes a balanced tree.

</details>

#### 83. What is the time complexity of searching for the minimum element in a binary tree?

1. O(1)
2. O(n)
3. O(log n)
4. O(n log n)

<details>

<summary>Show me the answer</summary>

**Answer:** 2. O(n)

**What this question is asking:** Complexity of finding the minimum element in a binary tree.

**The one fact/formula you need:** A plain binary tree has NO ordering rule, so the minimum may hide anywhere — worst case visits all n nodes = O(n).

**Steps:**
1. Unlike a BST (where min = leftmost chain, O(log n) balanced), an unordered tree gives no shortcut.
2. To be SURE you have the minimum, every node may need checking.
3. Skewed/unordered worst case → O(n) → option 2.

**Trap:** If the question said BINARY SEARCH tree, the answer would lean O(log n) — here "binary tree" alone means no exploitable order.

</details>

#### 84. What is the time complexity of searching for the maximum element in a binary tree?

1. O(1)
2. O(n)
3. O(log n)
4. O(n log n)

<details>

<summary>Show me the answer</summary>

**Answer:** 2. O(n)

**What this question is asking:** Complexity of finding the maximum element in a binary tree.

**The one fact/formula you need:** Mirror of Q83: no ordering in a plain binary tree, so worst case scans all n nodes = O(n).

**Steps:**
1. The maximum could sit at any node; nothing tells you to look left or right.
2. Certainty requires checking every node in the worst case.
3. O(n) → option 2.

**Trap:** Same BST caveat as Q83 — in a BINARY SEARCH tree max would be the rightmost chain, but this question says plain binary tree.

</details>

#### 85. What is the time complexity of performing an in-order traversal of a binary tree?

1. O(1)
2. O(n)
3. O(log n)
4. O(n log n)

<details>

<summary>Show me the answer</summary>

**Answer:** 2. O(n)

**What this question is asking:** Complexity of an in-order traversal.

**The one fact/formula you need:** Any full traversal = O(n) — every one of the n nodes is visited exactly once.

**Steps:**
1. In-order, pre-order, post-order all touch each node once and only once.
2. n nodes × constant work per node = linear.
3. O(n) → option 2.

**Trap:** O(log n) describes SEARCHING a balanced tree, not traversing it — traversal has no choosing to do; it visits everything.

</details>

#### 86. What is the time complexity of performing a pre-order traversal of a binary tree?

1. O(1)
2. O(n)
3. O(log n)
4. O(n log n)

<details>

<summary>Show me the answer</summary>

**Answer:** 2. O(n)

**What this question is asking:** Complexity of a pre-order traversal.

**The one fact/formula you need:** Every traversal visits each node exactly once = O(n), regardless of order (pre/in/post).

**Steps:**
1. The ROOT-LEFT-RIGHT order changes the sequence, not the count of visits.
2. n nodes, one visit each → linear time.
3. O(n) → option 2.

**Trap:** The recursion depth may be log n (balanced) or n (skewed), but TOTAL work is always n node-visits.

</details>

#### 87. What is the advantage of using the array data structure among the following options?

1. The entities of mixed type of data types can be easily stored
2. Access to elements in the array is relatively easy
3. The index number of the first element always starts from 1
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Access to elements in the array is relatively easy

**What this question is asking:** The advantage of arrays among the options.

**The one fact/formula you need:** Array advantage = O(1) access by index — base address + i × element size gives direct access.

**Steps:**
1. Contiguous memory makes any index computable in one step.
2. Mixed types are NOT allowed (arrays are homogeneous), and indexing starts at 0, not 1.
3. Easy random access → option 2.

**Trap:** Option 3 is a classic false statement — array indices start at 0 (in C/Java/Python and most languages this book covers).

</details>

#### 88. Which among the following is an application of the queue data structure?

1. When a resource is shared among multiple users
2. Load balancing
3. Asynchronous data transfer
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Known applications of the queue data structure.

**The one fact/formula you need:** Queues serve ANY first-come-first-served sharing: shared resources, load balancing, asynchronous data transfer (buffers, print spoolers, BFS).

**Steps:**
1. Shared resource among users: requests wait in arrival order.
2. Load balancing: tasks queue up and get served in order.
3. Asynchronous transfer: producer/consumer buffers are queues.
4. All three are real applications → option 4.

**Trap:** Each option alone looks plausible but narrow — "All of the above" is correct because every listed use is genuine FIFO work.

</details>

#### 89. Which type of data structure can be used to implement queues among the following options?

1. Linked List
2. Array
3. Stack
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Which structures can be used to implement a queue.

**The one fact/formula you need:** Queues can be built on arrays, linked lists — and even TWO stacks (two-stack queue technique).

**Steps:**
1. Array: fixed buffer with front/rear indices (circular array solves wrap-around).
2. Linked list: nodes with front/rear pointers — natural FIFO.
3. Two stacks: one for input, one for output; transfer on empty output — a known trick.
4. All work → option 4.

**Trap:** "Stack" (option 3) looks wrong since a stack is LIFO — but the two-stack construction IS a valid queue implementation; the trick question tests exactly that.

</details>

#### 90. Which type of data structure allows for insertion and deletion from both ends?

1. String
2. Queue
3. Stack
4. Dequeue

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Dequeue

**What this question is asking:** The structure allowing insertion and deletion at BOTH ends.

**The one fact/formula you need:** Deque (double-ended queue) = insert AND delete at both front and rear.

**Steps:**
1. Queue: one end in, other end out — not both-ways everywhere.
2. Stack: one end only.
3. Deque: free movement at both ends → option 4.

**Trap:** A plain queue deletes at ONE end only (and a stack operates at one end only) — "insert AND delete at both ends" is the exact definition of a DEQUE.

</details>

#### 91. Which sorting algorithm is used to achieve the best time complexity in the worst-case scenario?

1. Bubble sort
2. Selection sort
3. Quick sort
4. Merge sort

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Merge sort

**What this question is asking:** Which sort has the best WORST-CASE complexity.

**The one fact/formula you need:** Merge sort = O(n log n) guaranteed worst case — the only option with that guarantee.

**Steps:**
1. Bubble and selection sorts: O(n²) worst case.
2. Quicksort: O(n log n) average but O(n²) worst case (bad pivots).
3. Merge sort splits in halves every time — worst case stays O(n log n) → option 4.

**Trap:** Quick sort feels fastest because of its great average — but the question says WORST case, where merge sort's guarantee wins.

</details>

#### 92. What term is used to describe the scenario when a user tries to remove an element from an empty stack?

1. Underflow
2. Empty collection
3. Overflow
4. Garbage Collection

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Underflow

**What this question is asking:** The term for removing from an empty stack.

**The one fact/formula you need:** Underflow = pop/attempt-removal on an EMPTY stack (overflow = push on a FULL one).

**Steps:**
1. Nothing is there to remove — the operation cannot proceed.
2. This empty-side error is called underflow.
3. Overflow is the full-side twin → option 1.

**Trap:** Option 3 (overflow) is the mirror error — remember: EMPTY + remove = underflow; FULL + add = overflow.

</details>

#### 93. What is the maximum number of non-zero values that can exist in an adjacency matrix of a simple graph with n vertices?

1. (n(n+1))/2
2. (n(n-1))/2
3. n(n-1)
4. n(n+1)

<details>

<summary>Show me the answer</summary>

**Answer:** 3. n(n-1)

**What this question is asking:** Maximum non-zero entries in the adjacency matrix of a simple graph with n vertices.

**The one fact/formula you need:** Simple undirected graph: at most n(n-1)/2 edges, and each edge fills TWO matrix cells (both [i][j] and [j][i]) → n(n-1) non-zeros.

**Steps:**
1. No self-loops (simple graph) and no multi-edges: max edges = n(n-1)/2.
2. The matrix is symmetric — every edge lights up two cells.
3. 2 × n(n-1)/2 = n(n-1) → option 3.

**Trap:** n(n-1)/2 (option 2) counts EDGES, not matrix entries — the question asks for non-zero CELLS, which is double.

</details>

#### 94. What is the time complexity of the selection sort algorithm in the best and worst cases?

1. Best: O(n²), Worst: O(n)
2. Best: O(n log n), Worst: O(n²)
3. Best: O(n), Worst: O(n²)
4. Best: O(n²), Worst: O(n²)

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Best: O(n²), Worst: O(n²)

**What this question is asking:** Selection sort's complexity in best AND worst cases.

**The one fact/formula you need:** Selection sort = O(n²) ALWAYS — it performs all n(n-1)/2 comparisons regardless of input order.

**Steps:**
1. Each pass scans the unsorted part to find the minimum — that scan always happens.
2. Already-sorted input saves no comparisons (unlike insertion or bubble sort).
3. Fixed n² work in every case → option 4.

**Trap:** "Best: O(n)" (option 3) describes insertion/bubble sort's already-sorted shortcut — selection sort has NO such luck.

</details>

#### 95. What type of sorting algorithm is the bubble sort algorithm?

1. Linear
2. Non-linear
3. Logarithmic
4. Exponential

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Linear

**What this question is asking:** How bubble sort is classified among the given choices.

**The one fact/formula you need:** The intended answer: bubble sort works by LINEAR passes comparing ADJACENT elements — that is the "linear" classification here.

**Steps:**
1. The options are linear / non-linear / logarithmic / exponential — complexity-style labels.
2. Bubble sort's mechanism is straight sequential sweeps of adjacent pairs.
3. "Linear" in this question's sense → option 1.

**Trap:** Careful — bubble sort's actual TIME complexity is O(n²), not linear growth. "Linear" here describes its adjacent-comparison mechanism, not its growth rate; do not let this word replace the O(n²) fact in your memory.

</details>

#### 96. What is the space complexity of the merge sort algorithm?

1. O(n)
2. O(1)
3. O(n log n)
4. O(n²)

<details>

<summary>Show me the answer</summary>

**Answer:** 1. O(n)

**What this question is asking:** Space complexity of merge sort.

**The one fact/formula you need:** Merge sort = O(n) extra space — it needs temporary arrays proportional to the input for merging.

**Steps:**
1. Merging two sorted halves requires a buffer to hold the combined result.
2. The buffers total about n elements at the deepest recursion level.
3. O(n) auxiliary space → option 1.

**Trap:** O(1) (option 2) belongs to bubble/insertion/selection sort (in-place); merge sort's whole cost profile includes that O(n) buffer — its trade-off for the O(n log n) guarantee.

</details>

#### 97. What is the time complexity of the quick sort algorithm in the average case?

1. O(n)
2. O(n²)
3. O(n log n)
4. O(1)

<details>

<summary>Show me the answer</summary>

**Answer:** 3. O(n log n)

**What this question is asking:** Average-case complexity of quick sort.

**The one fact/formula you need:** Quick sort average = O(n log n) — good pivot splits keep the recursion about log n levels deep.

**Steps:**
1. Partitioning costs O(n) per level.
2. Random pivots balance the splits on average → about log n levels.
3. n × log n → O(n log n) → option 3.

**Trap:** O(n²) (option 2) is the worst case (e.g., sorted input with a bad pivot choice) — "average case" is what the question asks.

</details>

#### 98. Which sorting algorithm is used to sort linked lists?

1. Insertion sort
2. Quick sort
3. Merge sort
4. Bubble sort

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Merge sort

**What this question is asking:** Which sort suits linked lists.

**The one fact/formula you need:** Merge sort on linked lists = O(n log n) with NO random access needed — split by counting/mid-finding, merge by relinking pointers.

**Steps:**
1. Quick sort wants index-based partitioning — awkward on lists.
2. Bubble/insertion sort are O(n²) anyway.
3. Merge sort only walks sequentially and rewires pointers → option 3.

**Trap:** Merge sort's O(n) extra space disappears on linked lists — merging just rearranges existing nodes, so it is the ideal list sort.

</details>

#### 99. Which sorting algorithm is most efficient for small data sets?

1. Quick sort
2. Bubble sort
3. Insertion sort
4. Merge sort

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Insertion sort

**What this question is asking:** The most efficient sort for SMALL data sets.

**The one fact/formula you need:** Insertion sort wins on small/nearly-sorted data — tiny constants, no recursion overhead, O(n) best case.

**Steps:**
1. For small n, quadratic growth barely matters; per-operation overhead dominates.
2. Insertion sort's inner loop is as simple as it gets — in-place, minimal setup.
3. Even real algorithms (like Timsort) use it for small runs → option 3.

**Trap:** Quick/merge sort asymptote better, but for tiny lists their recursion and buffer overhead make insertion sort the practical champion.

</details>

#### 100. What is the time complexity of the insertion sort algorithm in the best case?

1. O(n²)
2. O(n log n)
3. O(n)
4. O(1)

<details>

<summary>Show me the answer</summary>

**Answer:** 3. O(n)

**What this question is asking:** Insertion sort's best-case complexity.

**The one fact/formula you need:** Insertion sort best case = O(n) — already-sorted input needs n-1 comparisons and ZERO swaps.

**Steps:**
1. Each element is already in place: one comparison confirms it, no shifting.
2. n-1 comparisons total, linear.
3. O(n) → option 3.

**Trap:** O(n²) (option 1) is the worst/reverse-sorted case — best case is the already-sorted scenario where nothing moves.

</details>
