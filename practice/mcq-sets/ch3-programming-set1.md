> Source: https://nec-license.gitbook.io/books/3.-programming-language-and-its-applications/mcqs/set-1.md
> What: Computer book ch.3 — Programming language MCQ set 1
> Date: unknown

> For the complete documentation index, see [llms.txt](https://nec-license.gitbook.io/books/llms.txt). Markdown versions of documentation pages are available by appending `.md` to page URLs; this page is available as [Markdown](https://nec-license.gitbook.io/books/3.-programming-language-and-its-applications/mcqs/set-1.md). Agents can also search and read this documentation through its [MCP server](https://nec-license.gitbook.io/books/~gitbook/mcp).

# set-1

#### 1. Which of the following statements is true?

1. We cannot create any program without using tokens in C
2. We can create a program without using tokens in C
3. Can use tokens to create a program if necessary
4. None of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 1) We cannot create any program without using tokens in C

**What this question is asking:** Whether a C program can be written without using tokens.

**The one fact/formula you need:** Tokens are the indivisible building blocks of a C program — keywords, identifiers, constants, operators and special symbols; the compiler reads every program as tokens.

**Steps:**
1. Even the smallest program `int main() { return 0; }` is made entirely of tokens (a keyword, an identifier, symbols).
2. There is no C syntax that exists outside the token system.
3. So no program can be created without tokens → option 1.

**Trap:** Option 3 treats tokens as optional ("if necessary") — they are always required, never skippable.

</details>

#### 2. Which of the following are the types of tokens?

1. Identifiers and Keywords
2. Operators and Strings
3. Special Characters and Constants
4. All of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 4) All of the Above

**What this question is asking:** Which of these groups count as types of C tokens.

**The one fact/formula you need:** C tokens fall into categories: keywords, identifiers, constants (including string literals), operators, and special symbols.

**Steps:**
1. Identifiers and keywords — both are real token types.
2. Operators and strings — operators yes; a string literal like "Hello" is also one token.
3. Special characters and constants — both real.
4. Every group listed is a token category → option 4.

**Trap:** "Strings" alone may make you hesitate — a string literal counts as a token, so this group is valid too.

</details>

#### 3. Which of the following is not a keyword in C?

1. Double
2. Ripple
3. Default
4. Static

<details>

<summary>Show me the answer</summary>

**Answer:** 2) Ripple

**What this question is asking:** Which word is NOT a reserved keyword in C.

**The one fact/formula you need:** C keywords are reserved words the compiler already uses — double, default and static are all genuine keywords.

**Steps:**
1. `double` — declares a floating-point variable: real keyword.
2. `default` — the fallback label inside switch: real keyword.
3. `static` — storage specifier for variables: real keyword.
4. "Ripple" appears nowhere in C → option 2.

**Trap:** You may freely use Ripple as a variable or function name — that is exactly what makes it the odd one out.

</details>

#### 4. We can classify the operator as:

1. Unary and Binary
2. Binary and Ternary
3. Unary and Ternary
4. Unary, Binary, and Ternary

<details>

<summary>Show me the answer</summary>

**Answer:** 4) Unary, Binary, and Ternary

**What this question is asking:** How C operators are classified by the number of operands they take.

**The one fact/formula you need:** Unary = 1 operand (`-x`, `!x`, `++x`), binary = 2 operands (`a + b`), ternary = 3 operands (`a ? b : c`).

**Steps:**
1. Unary operators exist — increment/decrement, negation, address-of.
2. Binary operators exist — all arithmetic, relational and assignment operators.
3. Ternary exists too — C's only one is the conditional operator `? :`.
4. All three classes are present → option 4.

**Trap:** Forgetting the ternary because `? :` looks exotic — it is a real operator, so "Unary and Binary" alone is incomplete.

</details>

#### 5. What are the special characters in C?

1. () and []
2. (.) and {}
3. and #
4. All of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 4) All of the Above

**What this question is asking:** Whether every symbol listed is a special character in C.

**The one fact/formula you need:** Special characters are symbols with fixed meanings in C: ( ) for calls and grouping, [ ] for arrays, { } for blocks, . for member access, # for preprocessor directives.

**Steps:**
1. () and [] — both used constantly in C.
2. The dot and {} — dot reads struct members, braces open code blocks.
3. The hash # introduces preprocessor lines like #include.
4. Every symbol listed has a special meaning → option 4.

**Trap:** Option 3 is a scraping typo (it should read ". and #") — do not let the corrupted text confuse you; the key is "All of the Above".

</details>

#### 6. Which of the following are examples of formatted input and output functions?

1. Print()
2. Scan()
3. Both A & B
4. Getch()

<details>

<summary>Show me the answer</summary>

**Answer:** 3) Both A & B

**What this question is asking:** Which functions handle formatted input and output.

**The one fact/formula you need:** Formatted I/O functions take format specifiers: printf() writes formatted output, scanf() reads formatted input.

**Steps:**
1. Print() = printf — formatted output: yes.
2. Scan() = scanf — formatted input: yes.
3. getch() reads one raw character with no format at all — not a formatted function.
4. So both A and B → option 3.

**Trap:** Do not include getch() — it is an unformatted I/O function.

</details>

#### 7. Which of the following is false?

1. Unformatted I/O functions are used for storing data more compactly.
2. Formatted input and output functions contain format specifiers in their syntax.
3. getch(), getche(), getchar(), gets(), puts(), putchar() are examples of unformatted input/output functions.
4. None of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 4) None of the Above

**What this question is asking:** Finding the FALSE statement about formatted vs unformatted I/O.

**The one fact/formula you need:** Formatted I/O (printf/scanf) uses specifiers like %d; unformatted I/O (getchar, puts, getch...) moves characters raw, with no format.

**Steps:**
1. Statement 1: unformatted I/O stores data compactly — true.
2. Statement 2: formatted functions contain format specifiers — true.
3. Statement 3: getch(), getche(), getchar(), gets(), puts(), putchar() are all unformatted — true.
4. No statement is false → "None of the Above" → option 4.

**Trap:** "None of the Above" here means "there is no false statement" — all three claims are correct, so this is the answer, not a dodge.

</details>

#### 8. Which of the following is not a looping structure?

1. While
2. If Else
3. Do-While
4. For

<details>

<summary>Show me the answer</summary>

**Answer:** 2) If Else

**What this question is asking:** Which construct does NOT repeat code.

**The one fact/formula you need:** Loops (while, do-while, for) repeat a block; if-else only selects one path and runs at most once.

**Steps:**
1. While — repeats while a condition stays true: a loop.
2. Do-while — repeats, and guarantees the body runs at least once: a loop.
3. For — repeats a set number of times: a loop.
4. If-else chooses a branch, never repeats → option 2.

**Trap:** if-else controls flow but never iterates — that is the difference between a branch and a loop.

</details>

#### 9. Which of the following is an unconditional control structure?

1. Goto
2. While
3. For
4. Do-while

<details>

<summary>Show me the answer</summary>

**Answer:** 1) Goto

**What this question is asking:** Which control structure jumps without testing any condition.

**The one fact/formula you need:** goto transfers control to a label unconditionally; while, for and do-while all repeat only while a condition holds.

**Steps:**
1. goto: when executed, the jump happens — no test at all → unconditional.
2. While, for, do-while each check a condition before/after every pass → conditional.
3. Only goto qualifies → option 1.

**Trap:** The three loops look like "control structures", but every one of them is conditional — unconditional means no test whatsoever.

</details>

#### 10. The main function of the continue statement is:

1. Starts from the beginning of the program
2. Does not break the loop but starts a new iteration
3. Exits the program
4. Breaks the loop and goes to the next statement after the loop

<details>

<summary>Show me the answer</summary>

**Answer:** 2) Does not break the loop but starts a new iteration

**What this question is asking:** What the continue statement does inside a loop.

**The one fact/formula you need:** continue skips the remaining statements of the CURRENT iteration and starts the next one — the loop itself keeps running.

**Steps:**
1. When continue executes, the rest of that pass is thrown away.
2. The loop counter is updated and the next iteration begins.
3. The loop is not broken → option 2.

**Trap:** Confusing continue with break — break exits the loop entirely; continue only skips one pass.

</details>

#### 11. In the program, if we use a switch case:

1. The default case must be present
2. The default case need not be present
3. The default case, if used, should be the last case
4. All of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 3) The default case, if used, should be the last case

**What this question is asking:** The rule about the default label in a switch statement.

**The one fact/formula you need:** default is optional; the convention is to place it last, where it catches any value that matches no case.

**Steps:**
1. "Must be present" — false; a switch compiles and runs fine without default.
2. "Need not be present" — technically true, but the key is testing the placement convention.
3. Convention: if you use default, put it as the last case → option 3.

**Trap:** Option 2 also sounds correct (default IS optional) — the book's key wants the convention answer: default goes last when used.

</details>

#### 12. How long does the for(x=0; x=5; x++) loop run?

1. 3 times
2. 5 times
3. 6 times
4. 2 times

> ⚠️ **BROKEN QUESTION — do not memorize the answer.** As written, the middle clause `x=5` is an **assignment**, not a comparison — it assigns 5 and evaluates true (non-zero), so the condition is never false and the loop runs **indefinitely**. The keyed "6 times" only holds if the stem meant `x<=5` (x = 0,1,2,3,4,5). The explanation itself notices the assignment, then assumes the fix and answers 6 anyway. Concept tested: **for-loop semantics: the middle clause is the condition — assignment vs comparison**. Exam tactic: flag in Pass 1; in Pass 2, if the middle clause is an assignment the loop is infinite — pick within 60 seconds and move on.

<details>

<summary>Show me the answer</summary>

**Answer:** 3) 6 times

**What this question is asking:** How many times the loop `for(x=0; x=5; x++)` runs.

**The one fact/formula you need:** The rule being tested: the middle clause of a for loop is the CONDITION — and `x=5` (single =) is an assignment that is always true, not the comparison `x<=5`.

**Steps:**
1. As printed: x starts at 0; the condition `x=5` assigns 5 to x, and 5 is non-zero, so the condition is TRUE.
2. x++ bumps x, but the condition re-assigns 5 every pass — it can never become false → infinite loop as written.
3. The keyed "6 times" only holds if the clause was meant to be `x<=5`: then x = 0,1,2,3,4,5 → six passes.
4. The question is broken (see the ⚠️ note above) — do not memorize "6 times" as a rule; the real rule is assignment vs comparison.

**Trap:** Spot the single `=` — a for loop whose middle clause is a pure assignment never ends; "6 times" requires the intended `x<=5`.

</details>

#### 13. Skip the rest of the loop and carry on from the top of the loop again?

1. Break
2. If-else
3. Continue
4. None of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 3) Continue

**What this question is asking:** Which statement skips the rest of the current iteration and restarts the loop.

**The one fact/formula you need:** continue = skip to the next iteration; break = leave the loop completely; if-else is not loop control at all.

**Steps:**
1. Break exits the loop entirely — the opposite of what is asked.
2. If-else only selects a branch.
3. Continue skips the remaining code and jumps to the top of the loop for the next pass → option 3.

**Trap:** In the example code, when i == 2 the printf is skipped — the value 2 never gets printed; that skip-and-continue behavior is the definition.

</details>

#### 14. Which of the following is used to transfer control from a function back to the calling function?

1. Return
2. Back
3. Goto
4. Break

<details>

<summary>Show me the answer</summary>

**Answer:** 1) Return

**What this question is asking:** Which statement sends control back to the function that called the current function.

**The one fact/formula you need:** return ends the current function and hands control (and optionally a value) back to the caller.

**Steps:**
1. goto jumps elsewhere in the program — not back to the caller.
2. break only exits loops and switches.
3. return inside a function returns to the point of call → option 1.

**Trap:** "Back" is not a C keyword — it is a made-up option to catch skimmers.

</details>

#### 15. Which of the following statements is true?

1. No value is passed to the function during the function call
2. Value is passed to the function during the function call
3. Function with argument is declared and defined with a parameter list
4. All of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 3) Function with argument is declared and defined with a parameter list

**What this question is asking:** Which statement about functions and arguments is correct.

**The one fact/formula you need:** A function that takes arguments must have a parameter list in BOTH its declaration and its definition, e.g. `int add(int a, int b);` and `int add(int a, int b) { ... }`.

**Steps:**
1. Statement 1 ("no value is passed") is false — a call like add(5, 10) passes values.
2. Statement 2 sounds plausible but is not the rule being keyed.
3. The parameter-list rule — declare and define with parameters — is what the question tests → option 3.

**Trap:** Statement 2 also reads like truth — the book's intended fact is the declaration/definition rule; follow the key.

</details>

#### 16. Which of the following data structures is used to implement recursive function calls?

1. Array
2. Stack
3. Linked List
4. Circular List

<details>

<summary>Show me the answer</summary>

**Answer:** 2) Stack

**What this question is asking:** Which data structure supports recursive function calls.

**The one fact/formula you need:** Every function call pushes an activation frame (local variables + return address) onto the call stack; recursion works by stacking these frames.

**Steps:**
1. A recursive call must remember where to come back to — that is the return address.
2. Each nested call adds its own frame; the last call to finish is the first to return (LIFO).
3. LIFO management of calls = the stack → option 2.

**Trap:** Arrays and linked lists store data but do not manage return addresses — only the call stack does that.

</details>

#### 17. The following error can arise if there is an absence of an exit condition in a recursive function:

1. Compile Time Error
2. Run Time Error
3. Depends on the program
4. Logical Error

<details>

<summary>Show me the answer</summary>

**Answer:** 2) Run Time Error

**What this question is asking:** What happens when a recursive function has no base (exit) case.

**The one fact/formula you need:** No base case → the function calls itself forever; every call consumes stack space until the stack overflows — a run-time failure.

**Steps:**
1. The code compiles without complaint — missing logic is not a syntax error.
2. At run time, frames pile up: f() calls f() calls f()...
3. Stack memory runs out → crash → run-time error → option 2.

**Trap:** It is not a compile-time error — the compiler cannot see that the stopping condition is missing; the program dies while running.

</details>

#### 18. A loop is similar to which of the following?

1. Switch Case
2. Recursion
3. If-else
4. None of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 2) Recursion

**What this question is asking:** Which construct repeats work the way a loop does.

**The one fact/formula you need:** Loops and recursion both REPEAT until a stopping condition — loops iterate, recursion re-calls the function.

**Steps:**
1. Switch and if-else only select a path — they never repeat.
2. Recursion repeats the function body through repeated calls until the base case.
3. Same job (repetition), different mechanism → option 2.

**Trap:** Recursion is not a loop in code, but its purpose — repetition — is what the question matches.

</details>

#### 19. Which of the following statements is true?

1. Recursion is always better than iteration
2. Iteration is always better than recursion
3. Recursion uses more memory
4. Iteration uses more memory

<details>

<summary>Show me the answer</summary>

**Answer:** 3) Recursion uses more memory

**What this question is asking:** A true statement comparing recursion and iteration.

**The one fact/formula you need:** Recursion keeps one stack frame per pending call; iteration reuses a single set of variables — so recursion costs more memory.

**Steps:**
1. "Always better" claims (options 1–2) are never true — the better choice depends on the problem.
2. A loop for 1..n needs one counter; recursion at depth n needs n stacked frames at once.
3. More frames → more memory → option 3.

**Trap:** Option 4 inverts the truth — iteration is the leaner one; recursion pays for its call frames.

</details>

#### 20. An array is:

1. A collection of similar types of elements
2. A collection of different types of elements
3. A collection of both types of elements
4. None of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 1) A collection of similar types of elements

**What this question is asking:** What kind of collection an array is.

**The one fact/formula you need:** An array holds elements of ONE data type, stored back-to-back in memory.

**Steps:**
1. `int arr[5]` — five integer slots, all the same type.
2. Mixing types inside one array is illegal; for mixed data you use a structure.
3. So an array = similar types → option 1.

**Trap:** A collection of DIFFERENT types is a structure, not an array.

</details>

#### 21. Initialization of an array is done through:

1. int publication[3]={1,2,3};
2. int publication[3]={1,2,3};
3. int publication[3]={1,2,3};
4. int publication[3]={1,2,3}

<details>

<summary>Show me the answer</summary>

**Answer:** 1) int publication[3]={1,2,3};

**What this question is asking:** Which line correctly initializes an array in C.

**The one fact/formula you need:** Standard initialization is: type name[size] = {values}; — e.g. `int publication[3]={1,2,3};`

**Steps:**
1. The declaration gives the size (3); the braces list values in order: [0]=1, [1]=2, [2]=3.
2. Note: all four options in this question are IDENTICAL (a scraping glitch), so the question only tests whether you recognize the correct syntax.
3. The syntax shown is exactly right → option 1.

**Trap:** Do not hunt for differences between the identical options; also remember the size can be dropped: `int publication[]={1,2,3};` is legal too.

</details>

#### 22. The index of the first element in an array is:

1. 0
2. 1
3. -1
4. 2

<details>

<summary>Show me the answer</summary>

**Answer:** 1) 0

**What this question is asking:** The index of the first element of a C array.

**The one fact/formula you need:** C arrays are zero-based: the first element sits at index 0 and the last at index n−1.

**Steps:**
1. `int arr[3] = {10, 20, 30};` → arr[0] is 10, arr[1] is 20, arr[2] is 30.
2. First element → index 0 → option 1.

**Trap:** Choosing 1 because some languages start counting at 1 — C starts at 0, and arr[3] would be out of bounds.

</details>

#### 23. Elements in an array are accessed:

1. Sequentially
2. Randomly
3. Both
4. None

<details>

<summary>Show me the answer</summary>

**Answer:** 2) Randomly

**What this question is asking:** How array elements are accessed.

**The one fact/formula you need:** Arrays give RANDOM (direct) access: the address of element i is computed as base + i × size, so any element can be reached instantly, in any order.

**Steps:**
1. `arr[1]` jumps straight to the second element — no need to walk through arr[0] first.
2. Any index, any order, same speed → random access → option 2.

**Trap:** Storage is sequential but ACCESS is direct — linked lists, by contrast, must be traversed in order.

</details>

#### 24. Array elements are stored:

1. Randomly
2. Sequentially
3. Both
4. As Necessary

<details>

<summary>Show me the answer</summary>

**Answer:** 2) Sequentially

**What this question is asking:** How array elements are stored in memory.

**The one fact/formula you need:** Arrays occupy CONTIGUOUS memory — element 0, then element 1 right after it, and so on.

**Steps:**
1. If arr starts at address 1000 (4-byte ints): arr[0]@1000, arr[1]@1004, arr[2]@1008.
2. Back-to-back blocks = sequential storage → option 2.

**Trap:** Do not mix up the pair: stored SEQUENTIALLY, accessed RANDOMLY — the previous question was the other half.

</details>

#### 25. If we pass an array as an argument to a function, what actually gets passed?

1. First element of the array
2. Value of elements in the array
3. Address of elements
4. Base address of the array

<details>

<summary>Show me the answer</summary>

**Answer:** 4) Base address of the array

**What this question is asking:** What actually gets passed when an array is given to a function.

**The one fact/formula you need:** An array name decays to the address of its first element — the function receives the BASE ADDRESS, not a copy of the data.

**Steps:**
1. `printArray(arr, 3)` really passes &arr[0].
2. The function reads (and can even modify) the ORIGINAL array through that address.
3. Only one address travels, not every value → option 4.

**Trap:** Option 2 (copying all values) is what some other languages do — C never copies an array on a call.

</details>

#### 26. In a two-dimensional array, the number of elements can be determined by:

1. Multiplying the number of rows and the number of rows
2. Multiplying the number of columns and the number of columns
3. Multiplying the number of rows and the number of columns
4. Adding the number of rows and the number of columns

<details>

<summary>Show me the answer</summary>

**Answer:** 3) Multiplying the number of rows and the number of columns

**What this question is asking:** How to count the cells of a two-dimensional array.

**The one fact/formula you need:** Total elements = rows × columns.

**Steps:**
1. `int arr[3][4]` → 3 rows, each row holding 4 values.
2. 3 × 4 = 12 cells → option 3.

**Trap:** Option 1 says "rows × rows" (a typo in the option list) — the rule is rows × columns.

</details>

#### 27. The row and column subscripts start at:

1. 0
2. 1
3. -1
4. 2

<details>

<summary>Show me the answer</summary>

**Answer:** 1) 0

**What this question is asking:** The first row and column subscripts in C.

**The one fact/formula you need:** Zero-based indexing applies to BOTH dimensions of a 2D array.

**Steps:**
1. `int arr[2][3]` has rows 0–1 and columns 0–2.
2. The first cell is arr[0][0] → option 1.

**Trap:** The largest valid subscripts are rows−1 and columns−1 — never rows or columns themselves.

</details>

#### 28. Two loops that are required to traverse a two-dimensional array are named:

1. Inner and Nested Loop
2. Outer and Nested Loop
3. Inner and Outer Loop
4. None of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 3) Inner and Outer Loop

**What this question is asking:** The names of the two loops used to walk a 2D array.

**The one fact/formula you need:** The OUTER loop picks the row; the INNER loop walks the columns of that row.

**Steps:**
1. Outer loop: i runs over rows (0 to rows−1).
2. Inner loop: j runs over the columns of the current row.
3. The standard names are inner and outer loop → option 3.

**Trap:** Option 1 pairs "inner" with "nested loop" — the accepted pair of names is inner and outer.

</details>

#### 29. Copying a string to another is done by which function?

1. Strcpy()
2. Strcmp()
3. Strcat()
4. Strcopy()

<details>

<summary>Show me the answer</summary>

**Answer:** 1) Strcpy()

**What this question is asking:** Which function copies one string into another.

**The one fact/formula you need:** strcpy(dest, src) copies src into dest; strcmp compares; strcat concatenates.

**Steps:**
1. strcpy → copy: exactly what is asked → option 1.
2. strcmp only compares two strings (returns 0 if equal) — no copying.
3. strcat appends one string to the end of another.
4. "Strcopy" is not a real function.

**Trap:** The cmp/cat mix-up — remember: py COPIES, cmp COMPARES, cat CONCATENATES.

</details>

#### 30. The gets() and puts() functions are defined in:

1. Conio.h
2. String.h
3. Stdio.h
4. All of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 3) Stdio.h

**What this question is asking:** Which header file declares gets() and puts().

**The one fact/formula you need:** gets and puts are standard input/output functions, so they live in stdio.h.

**Steps:**
1. They read and write whole lines → I/O functions → stdio.h → option 3.
2. string.h holds string-handling functions (strlen, strcpy...), not gets/puts.
3. conio.h is a non-standard, DOS-era header.

**Trap:** The names sound like "string" work, tempting string.h — but they are I/O, so stdio.h.

</details>

#### 31. Which of the following is true in the case of pointer declaration?

1. Int p*;
2. Int *p;
3. Int *p*;
4. None of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 2) Int *p;

**What this question is asking:** The correct way to declare a pointer to an int.

**The one fact/formula you need:** The star sits between the type and the name: `int *p;`

**Steps:**
1. "int p*;" — star after the name: invalid syntax.
2. "int *p;" — p will hold the address of an int → correct → option 2.
3. "int *p*;" — two stars: garbage.

**Trap:** Position matters — the * belongs right after the type keyword, never after the variable name.

</details>

#### 32. A pointer variable can be:

1. Returned by a function
2. Passed to a function
3. Changed to a function
4. None of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 1) Returned by a function

**What this question is asking:** What can be done with a pointer variable.

**The one fact/formula you need:** A pointer is an ordinary variable — it can be RETURNED from a function, e.g. a function that returns memory obtained from malloc.

**Steps:**
1. `int* createArray(int size) { int* arr = malloc(size * sizeof(int)); return arr; }` — perfectly legal → option 1.
2. "Changed to a function" is meaningless as written.

**Trap:** In real C a pointer can also be PASSED to a function (option 2 is technically true as well) — a flawed question; follow the key and pick "Returned by a function".

</details>

#### 33. Which of the following is true?

1. To pass large structures so that a complete copy of the structure can be avoided
2. Pointers enable complex data structures like linked lists and binary trees
3. Pointers allow different functions to share and modify their local variables
4. All of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 4) All of the Above

**What this question is asking:** Which of these are genuine advantages of pointers.

**The one fact/formula you need:** Pointers avoid copying large structures, make linked data structures (lists, trees) possible, and let functions modify the caller's variables.

**Steps:**
1. Pass an address instead of a whole struct → no expensive copy.
2. Linked lists and trees are built entirely out of pointers.
3. Passing &x lets the function change x itself.
4. All three are true → option 4.

**Trap:** Do not pick just one because the others "sound" wrong — all three are standard, textbook pointer benefits.

</details>

#### 34. A wild pointer is:

1. Which is wild in nature
2. Which has no value
3. Which is not initialized
4. None of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 3) Which is not initialized

**What this question is asking:** The definition of a wild pointer.

**The one fact/formula you need:** A wild pointer is declared but NEVER initialized — it holds leftover garbage and points to a random memory location.

**Steps:**
1. `int *p;` with no assignment → p contains whatever junk was sitting in that memory cell.
2. Using it (dereferencing) = undefined behavior — crash or corruption.
3. Definition: not initialized → option 3.

**Trap:** Do not confuse with a NULL pointer — NULL is deliberately set to point at nothing; a wild pointer was never set at all.

</details>

#### 35. What is a pointer?

1. A keyword used to create variables
2. A variable that stores the address of an instruction
3. A variable that stores the address of another variable
4. All of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 3) A variable that stores the address of another variable

**What this question is asking:** The definition of a pointer.

**The one fact/formula you need:** A pointer is a variable that stores the MEMORY ADDRESS of another variable.

**Steps:**
1. `int x = 10; int *p = &x;` — p stores the address of x, not the value 10.
2. `*p` then fetches the value stored at that address.
3. So: a variable holding another variable's address → option 3.

**Trap:** & gives the address and * fetches the value — do not reverse the two operators.

</details>

#### 36. The operator used to get the value at the address stored in a pointer variable is:

1. *
2. **
3. &
4. ->

<details>

<summary>Show me the answer</summary>

**Answer:** 1) *

**What this question is asking:** Which operator fetches the value stored at the address a pointer holds.

**The one fact/formula you need:** The * (indirection/dereference) operator goes THROUGH the address to get the value; & goes the other way.

**Steps:**
1. `int x = 10; int *p = &x;`
2. `*p` → follows p's address → 10 → option 1.
3. &x would give the address itself, not the value.

**Trap:** ** is not an operator in C, and -> is only for reaching struct members through a pointer.

</details>

#### 37. A void pointer points to:

1. Int
2. Float
3. Double
4. All of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 4) All of the Above

**What this question is asking:** What a void pointer can point to.

**The one fact/formula you need:** void* is type-less — it can hold the address of ANY data type; you cast it before dereferencing.

**Steps:**
1. `void *p = &x;` works when x is an int.
2. The same p can then hold &y (float) or &z (double).
3. Any type is allowed → option 4.

**Trap:** You cannot dereference a void* directly — cast first: `*(int*)p`.

</details>

#### 38. Which of the following are types of pointers?

1. Null, Void, and Wild
2. Near, Far, and Huge
3. Complex and Dangling
4. All of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 4) All of the Above

**What this question is asking:** Which pointer classifications are real.

**The one fact/formula you need:** Pointer kinds include null, void and wild; near, far and huge (memory-model qualifiers); and dangling.

**Steps:**
1. Null, void, wild — all genuine categories.
2. Near, far, huge — real qualifiers from 16-bit segmented memory models.
3. Dangling — a pointer left pointing at memory that was freed.
4. Every list is legitimate → option 4.

**Trap:** Near/far/huge sound exotic but are genuine C pointer qualifiers — do not eliminate option 2 just because it looks unfamiliar.

</details>

#### 39. Which of the following are a few operations that are allowed to perform on pointers in C?

1. Increment/Decrement and Addition of Integer
2. Subtracting two pointers and comparison of pointers
3. Both A and B
4. Count of Integer

<details>

<summary>Show me the answer</summary>

**Answer:** 3) Both A and B

**What this question is asking:** Which operations are legal on pointers.

**The one fact/formula you need:** You can increment/decrement a pointer, add an integer to it, subtract two pointers of the same type, and compare them.

**Steps:**
1. p++ moves to the next element (scaled by element size); p + n skips n elements — group A is legal.
2. p − q gives the element distance between two pointers; p < q compares positions — group B is legal.
3. Both groups → option 3.

**Trap:** "Count of Integer" (option 4) is not a pointer operation — ignore it.

</details>

#### 40. User-defined data types can be derived by:

1. Struct
2. Enum
3. Typedef
4. All of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 4) All of the Above

**What this question is asking:** Which tools create user-defined data types in C.

**The one fact/formula you need:** struct bundles variables, enum names integer constants, and typedef aliases a type — all three serve this purpose.

**Steps:**
1. `struct Student { int id; char name[50]; };` — a new composite type.
2. `enum Color { RED, GREEN };` — named constants used as a type.
3. `typedef unsigned int u32;` — a new name for an existing type.
4. All three → option 4.

**Trap:** typedef does not invent a new type (it renames one) — but it is still counted as a way to create user-defined types.

</details>

#### 41. Which of the following can be a structure member?

1. Function
2. Array
3. Another Structure
4. Both B & C

<details>

<summary>Show me the answer</summary>

**Answer:** 4) Both B & C

**What this question is asking:** What can be a member of a structure.

**The one fact/formula you need:** A struct can contain arrays and other structs as members; a function cannot be a member directly (only a pointer to a function can be).

**Steps:**
1. `int marks[5];` — an array member: allowed.
2. `struct Date dob;` — a nested struct: allowed.
3. A plain function inside a struct: not allowed.
4. So B and C → option 4.

**Trap:** Function POINTERS are legal, but the option says "Function" — the function itself is never a member.

</details>

#### 42. The size of a union is determined by the size of the:

1. Biggest member in the union
2. First member in the union
3. Last member in the union
4. Sum of the sizes of all members

<details>

<summary>Show me the answer</summary>

**Answer:** 1) Biggest member in the union

**What this question is asking:** How much memory a union occupies.

**The one fact/formula you need:** All union members share one block of memory, so the union is exactly as large as its BIGGEST member.

**Steps:**
1. `union Data { int x; char y; double z; };`
2. The single block must fit the double — the largest member.
3. Size = biggest member → option 1.

**Trap:** Do not ADD the sizes — that is the struct rule; a union takes the maximum, not the sum.

</details>

#### 43. To create a structure, which keyword is used?

1. Structure
2. Structs
3. Struct
4. Str

<details>

<summary>Show me the answer</summary>

**Answer:** 3) Struct

**What this question is asking:** The keyword that defines a structure in C.

**The one fact/formula you need:** The keyword is `struct` — e.g. `struct Student { int id; char name[50]; };`

**Steps:**
1. "Structure", "Structs" and "Str" are not C keywords.
2. struct is the one → option 3.

**Trap:** Capitalized "Structure" looks plausible, but C keywords are lowercase — and the word is struct, not structure.

</details>

#### 44. We can use a structure if the number of variables is:

1. Fixed
2. Not Fixed
3. Both
4. None of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 2) Not Fixed

**What this question is asking:** When a structure is the useful choice, per the book's key.

**The one fact/formula you need:** The intended idea: arrays fit a FIXED number of same-type values, while a struct bundles a mixed set of related variables under one name.

**Steps:**
1. The key says "Not Fixed" (option 2): structs suit situations where you are not just storing a fixed count of identical values.
2. Example: one struct holding id + name + marks groups three different variables that belong together.
3. Note the wording is loose — a struct's members are actually fixed once you define it; learn the concept (mixed grouping), not the phrasing.

**Trap:** This question is poorly worded — strictly, a struct's member count IS fixed at definition; the exam wants "Not Fixed", so answer that and move on.

</details>

#### 45. Which of the following is correct?

1. A collection of variables of different data types in the same memory location
2. Allows data members which are mutually exclusive to share the same memory
3. Can define with many members, only one member can contain a value at a given point in time
4. All of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 4) All of the Above

**What this question is asking:** Which statements correctly describe a union.

**The one fact/formula you need:** In a union all members share the same memory, so only one member holds a valid value at a time, and the union is as big as its largest member.

**Steps:**
1. "Different data types in the same memory location" — true.
2. "Mutually exclusive members share the same memory" — true.
3. "Only one member can contain a value at a given time" — true.
4. All of the above → option 4.

**Trap:** Do not stop at statement 1 — all three statements describe the same sharing rule from different angles, so "All of the Above" wins.

</details>

#### 46. In the case of a union, which is correct?

1. Shared by individual members
2. Several members can be initialized at once
3. Each member is assigned a unique storage area of location
4. None of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 1) Shared by individual members

**What this question is asking:** What is true about the members of a union.

**The one fact/formula you need:** Union members SHARE one memory location — writing to one member overwrites the others.

**Steps:**
1. `d.x = 10` puts 10 into the shared bytes.
2. `d.y = 'A'` overwrites those same bytes — d.x no longer holds 10 (it is garbage now).
3. So members are shared by individual members → option 1.
4. Initializing several members at once is not allowed (only the first member may be initialized).

**Trap:** In a struct each member has its own space; in a union they share — writing one destroys the others.

</details>

#### 47. Which of the following is true about call by value?

1. The value of the actual parameters is copied into the formal parameters
2. Cannot modify the value of the actual parameter by the formal parameter
3. Can modify the value of the actual parameter by the formal parameter
4. Both A & B

<details>

<summary>Show me the answer</summary>

**Answer:** 4) Both A & B

**What this question is asking:** What is true about call by value.

**The one fact/formula you need:** In call by value the caller's value is COPIED into the parameter; the function works on the copy, so the caller's variable never changes.

**Steps:**
1. `modify(a)` copies a's value (5) into the formal parameter x.
2. `x = x + 10` changes only the copy.
3. Back in main, a is still 5.
4. Both "value is copied" (A) and "actual parameter cannot be modified" (B) are true → option 4.

**Trap:** Option 3 (CAN modify the actual parameter) describes call by reference — the exact opposite behavior.

</details>

#### 48. Which of the following is true about call by reference?

1. The value of the actual parameters is copied into the formal parameters
2. Cannot modify the value of the actual parameter by the formal parameter
3. The address of the variable is passed into the function call as the actual parameter
4. Both A & B

<details>

<summary>Show me the answer</summary>

**Answer:** 3) The address of the variable is passed into the function call as the actual parameter

**What this question is asking:** What is true about call by reference.

**The one fact/formula you need:** In call by reference the ADDRESS of the variable is passed (&a), so the function works on the original and changes are visible to the caller.

**Steps:**
1. `modify(&a)` sends a's address, not a copy of the value.
2. `*x = *x + 10` writes through that address into the real a.
3. Back in main, a is 15 → option 3.

**Trap:** "The value is copied" (option 1) is call by value — in call by reference nothing is copied, only the address travels.

</details>

#### 49. Which of the following is used for invoking a function?

1. Call by Reference
2. Call by Value
3. Call by Functions
4. Both A and B

<details>

<summary>Show me the answer</summary>

**Answer:** 4) Both A and B

**What this question is asking:** The mechanisms by which a function can be invoked.

**The one fact/formula you need:** C functions are called either by VALUE (a copy of the data travels) or by REFERENCE (the address travels).

**Steps:**
1. Call by value: f(a) — a copy of a's value is passed.
2. Call by reference: f(&a) — the address is passed so the original is reachable.
3. Both are valid invocation styles → option 4.

**Trap:** "Call by Functions" is a made-up phrase — no such mechanism exists.

</details>

#### 50. Which of the following are two ways to access the members of a structure with the help of a structure pointer?

1. (*) asterisk or indirection operator and (.) dot operator
2. (-) asterisk or indirection operator and (.) dot operator
3. (+) asterisk or indirection operator and (.) dot operator
4. All of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 1) (*) asterisk or indirection operator and (.) dot operator

**What this question is asking:** The two ways to access a structure's members through a structure pointer.

**The one fact/formula you need:** Dereference then dot — `(*ptr).member` — or the arrow shorthand `ptr->member`, which means exactly the same thing.

**Steps:**
1. `(*ptr).id` — the asterisk reaches the struct, the dot picks the member.
2. The parentheses matter: `*ptr.id` alone would parse wrongly (as *(ptr.id)).
3. `ptr->id` is the shorthand for the same access.
4. The option naming the asterisk + dot operator → option 1.

**Trap:** Options 2 and 3 replace (*) with (−) and (+) — corrupted text; the real operators are the asterisk * and the dot ..

</details>
