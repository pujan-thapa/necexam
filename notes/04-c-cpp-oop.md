# 04 — C, C++ & Object-Oriented Programming  (Syllabus Ch 3) 🔴

> Covers: C basics, data types & sizes, printf/scanf, POINTERS, arrays, strings, functions & recursion, struct/union/enum, storage classes; C++ features; OOP (class, encapsulation, inheritance, polymorphism, abstraction), operator overloading, templates, exceptions, file I/O.
> 🔴 = high-yield fact (very likely to appear). 🎯 = NEC-favourite fact (appeared in official model paper). ⚡ = exam trick one-liner.
> 🎯 **Ch 3–4 are HIGH priority — heavy MCQ counts.** Output-prediction MCQs (what does this print?) are the NEC's favourite weapon in this chapter.

---

## 🔴 TOP 10 MOST-TESTED FACTS IN THIS CHAPTER (memorise first!)

1. **String is NOT a C data type** — a C "string" is just a char array ending with `\0`. 🔴 (Trap: `char s[] = "hi";` takes **3 bytes** — h, i, and the invisible `\0`.)
2. **Pointer size depends on the machine**, not the language: 2 bytes (16-bit), 4 bytes (32-bit), 8 bytes (64-bit). Never answer a fixed number. 🔴
3. **`*` has two jobs:** in a declaration (`int *p;`) it says "p is a pointer"; in an expression (`*p`) it means "the value stored at that address" (dereference). `&x` = "address of x".
4. **`a[i]` is exactly the same as `*(a+i)`** — an array name decays to a pointer to its first element, and arrays start at index **0**.
5. **Post vs pre increment:** `i++` uses the OLD value, then adds 1; `++i` adds 1 first, then uses the NEW value. `printf("%d", i++)` prints the old value. 🔴
6. **`*p++` moves the pointer; `(*p)++` changes the value.** Postfix `++` binds tighter than `*`. Classic output-prediction MCQ. 🔴
7. **union = shared bytes:** size = size of the LARGEST member, only one member is valid at a time. struct = members side by side (sum of sizes + padding). 🔴
8. **static local variable keeps its value between function calls** (initialised once only). A normal (auto) local dies when the function returns; a global lives for the whole program.
9. **Compile-time polymorphism = overloading** (same name, different parameters — functions, operators, templates). **Run-time polymorphism = overriding a `virtual` function** in a derived class.
10. **`private` = accessible only within the same class.** Constructor runs when an object is created (same name as class, no return type); destructor `~ClassName` runs when it dies.

---

## 1. C Program Structure — the skeleton every program has

**What is this, really?** Every C program is a list of instructions the CPU will run top to bottom, starting at one special function called `main()`. Before running, a "compiler" translates your human-readable code into machine code.

```c
#include <stdio.h>      /* preprocessor: paste in printf's declaration */
                        /* /* */ are C comments — ignored by the compiler */
int main() {            /* execution ALWAYS starts here */
    int x = 5;          /* statement: make an integer box called x, put 5 in it */
    printf("%d", x);    /* call library function: print x as a decimal */
    return 0;           /* tell the OS "finished without error" */
}
```

- **Preprocessor directives** start with `#` and run BEFORE compiling: `#include` (pull in a header file), `#define` (text substitution).
- **Header files** declare library functions: `<stdio.h>` = printf/scanf, `<stdlib.h>` = malloc, `<string.h>` = strlen/strcpy.
- Every statement ends with `;` — forget it and the program won't compile (classic MCQ bait).
- ⚡ Memory picture while a program runs: **code + global variables** sit at fixed places, **local variables** live on the **stack** (automatic), **malloc'd memory** lives on the **heap** (manual).

## 2. Data types & sizes 🔴

**What is this, really?** A data type tells the computer two things: HOW BIG a box to reserve, and WHAT kind of value goes in it (whole number? decimal? one character?). Wrong size = wasted memory or overflow.

| Type | Typical size | Range (approx) | Stores |
|------|--------------|----------------|--------|
| `char` | 1 byte | −128…127 (signed) / 0…255 | ONE character (really a small integer!) |
| `int` | 2 bytes (16-bit systems) or 4 bytes (32/64-bit) | ±32,767 / ±2,147,483,647 | whole numbers |
| `float` | 4 bytes | ~7 significant digits | decimals |
| `double` | 8 bytes | ~15 significant digits | decimals, more precision |
| `void` | — | no value | "no type" (used for `void*`, `void f()`) |

> 🎯 **NEC Q13:** "Which is **NOT** a data type in C?" → **String** (option c). C has `int, float, char, double, ...` but **no `String` type** — strings are **char arrays** (with `\0` terminator) handled via `<string.h>`. (C++ has a `std::string` class, but plain **C** does not.)
> **Trap:** `char` is secretly a number. `printf("%c", 65)` prints `A` because char IS an integer code (ASCII).

- **Qualifiers (they tweak a type):** `const` (read-only — compiler refuses changes), `signed/unsigned` (may I store negatives?), `short` (smaller int), `long` (bigger int), `static`, `extern`, `volatile` ("don't optimise this away — it can change outside the code, e.g. hardware").
- **Storage classes:** `auto` (default: local, stack, dies at function end), `register` (hint: keep in a CPU register — faster), `static` (persists between calls — see §8), `extern` (variable declared somewhere else).
- **`sizeof` operator** → number of BYTES a type/variable occupies: `sizeof(int)` = 4 (on a typical exam machine; 2 on 16-bit compilers — if the question doesn't say, "implementation-defined" is the safe idea).
- ⚡ Size chain to memorise: `char` (1) ≤ `short` (2) ≤ `int` (2 or 4) ≤ `float` (4) ≤ `double` (8).

## 3. printf / scanf — format specifiers 🔴

**What is this, really?** `printf` and `scanf` can't know by themselves what kind of value you're handing them, so you give them a **format code** (specifier) that says "treat this argument AS a number / text / character". The specifier inside the string and the argument after it are matched **in order, left to right**.

| Specifier | For this | Example output/input |
|-----------|----------|----------------------|
| `%d` | signed int | `printf("%d", 21)` → `21` |
| `%f` | float | `printf("%f", 9.99f)` → `9.990000` |
| `%c` | ONE char | `printf("%c", 'A')` → `A` |
| `%s` | string (char array) | `printf("%s", name)` → `Sita` |
| `%u` | unsigned int | for counts that are never negative |
| `%x` / `%o` | hex / octal | neat for memory dumps |
| `%lf` | double (scanf) / long double (printf) | doubles need `long` in scanf |

**Worked example — every substitution shown:**

```c
int   age   = 21;
float price = 9.99f;
char  grade = 'A';
char  name[] = "Sita";

printf("%d %f %c %s\n", age, price, grade, name);
/*        |   |   |   |
   %d <- 21 (age)
   %f <- 9.99 (price)      -- %f prints SIX decimals by default!
   %c <- A  (grade)
   %s <- Sita (name)
Output: 21 9.990000 A Sita      */
```

> **Trap:** `printf("%f", 9.99)` prints `9.990000`, NOT `9.99`. Use `%.2f` to force 2 decimals: `printf("%.2f", 9.99)` → `9.99`.
> ⚡ Width/precision trick: `%5d` = print in a field 5 wide (right-aligned); `%.2f` = 2 decimals; `%-5d` = left-aligned.

**scanf — the mirror image (reading input):**

```c
int   age;
scanf("%d", &age);       /* & is REQUIRED for int/float/char — "where should I put it?" */
char name[20];
scanf("%s", name);       /* NO & here — the array name is ALREADY an address */
```

> 🎯 **NEC trap:** `scanf("%d", &x);` needs the `&` (address-of), because scanf must WRITE into your variable. But `scanf("%s", name);` does NOT take `&` — an array name already decays to a pointer (§5). Mixing these up is a favourite wrong option.
> ⚡ `scanf` also STOPS at whitespace for `%s` — to read a full line with spaces use `fgets` or `%[^\n]`.


## 4. POINTERS 🔴🔴 — the chapter's favourite MCQ factory

**What is this, really?** Imagine memory is one long street and every byte has a **house number** (its address). A variable is a house that stores a value. A **pointer** is not a house — it is a **note stuck on a wall saying "the thing you want is at house #1000"**. The note itself sits somewhere else, and the note holds a house number.

### Declaration — reading `int *p = &x;` right to left

```c
int x = 5;        /* x lives at some address — say house #1000, holding the value 5 */
int *p = &x;      /* &x  = "address of x" = 1000.  p is a note that holds 1000.
                   *  in  int *p  means: "p is a note holding an int's address"   */
printf("%d", *p); /* *p  = "the value at the house the note points to" = 5 */
printf("%d", &x); /* prints 1000 (the address) */
printf("%d", &p); /* prints p's OWN address (notes also live somewhere!) */
```

- 🔴 **`&` (address-of):** "give me the house number of x".
- 🔴 **`*` (dereference / indirection):** "follow the note, go to that house, give me what's inside".
- `NULL` = a note pointing at NO house (empty). `void *` = a generic note ("points somewhere, type unknown") — `malloc` returns one.
- **Pointer to pointer:** `int **pp;` — a note that holds the address of ANOTHER note. `**pp` = the final value. Used when a function must modify a pointer itself.

### Pointer arithmetic 🔴 — `p+1` does NOT mean "next byte"

**What is this, really?** Adding 1 to a pointer means "move to the NEXT ELEMENT of that type", so the compiler adds `sizeof(type)` bytes, not 1:

| Pointer type | `p + 1` moves |
|--------------|---------------|
| `char *` | 1 byte |
| `int *` (32-bit machine) | 4 bytes |
| `float *` | 4 bytes |

**Worked example — every number shown:**

```c
int arr[] = {10, 20, 30, 40};   /* suppose arr starts at address 2000 */
int *p = arr;                   /* p = 2000 (points at arr[0] = 10) */
printf("%d", *p);       /* house 2000 → 10 */
printf("%d", *(p+1));   /* 2000 + 4 = 2004 → 20  */
printf("%d", *(p+3));   /* 2000 + 3x4 = 2012 → 40 */
p = p + 2;              /* p now = 2008 */
printf("%d", *p);       /* → 30 */
```

- Arrays and pointers are twins: **`a[i]` ≡ `*(a+i)`** — this is not a coincidence, it is literally how C defines indexing.
- ⚡ So `3[arr]` would even compile and mean `arr[3]` (yes, really — the exam loves asking "which is equivalent to a[i]?" → `*(a+i)`).

### 🔴 THE classic trap: `*p++` vs `(*p)++` vs `++*p`

Postfix `++` has HIGHER precedence than `*`, so:

- **`*p++`  =  `*(p++)`** → "read the value p points to, THEN move the note to the next element". The value itself is unchanged; the pointer walks forward.
- **`(*p)++`** → "go to the house the note points to, and INCREASE the value inside". The pointer does not move.
- **`++*p`  =  `++(*p)`** → "increase the value inside the house" (same effect as `(*p)++`, but the expression's value is the NEW number).

**Worked output prediction — step by step:**

```c
int arr[] = {10, 20, 30};
int *p = arr;

printf("%d ", *p++);   /* step 1: *(p++) → reads arr[0] = 10, prints 10; p now → arr[1] */
printf("%d ", *p);     /* step 2: p points at arr[1] → prints 20 */
                        /* Output: 10 20 */
```

and the value-changing version:

```c
int v = 10;
int *p = &v;

(*p)++;   /* the VALUE at v becomes 11; p still points at v */
printf("%d %d", v, *p);   /* 11 11 */

*p++;     /* reads *p (11) and prints... wait, no output here — it just
             evaluates 11 and moves p to the next int. v is STILL 11. */
printf("%d", v);          /* 11 — *p++ did NOT change v, it moved p! */
```

> **Trap:** if an MCQ asks "what is printed" and offers answers that differ only by 1, check FIRST whether the `++` is inside or outside the `*`. Outside (`*p++`) = pointer moves. Inside (`(*p)++`) = value grows.

### const pointers — three flavours (know the one-liners)

| Declaration | Can change the VALUE via p? | Can p point ELSEWHERE? |
|-------------|-----------------------------|------------------------|
| `const int *p;`    | **NO** (read-only view) | yes |
| `int * const p;`   | yes | **NO** (p is locked to one address; must be initialised at declaration) |
| `const int * const p;` | NO | NO |

> ⚡ Reading trick: the `const` protects whatever is written **next to it**. `const int` → the int (value) is protected. `int * const` → the pointer itself is protected.

> 🎯 **NEC Q14:** "What is the size of a pointer in C?" → **"It depends on the system architecture"** (option d). On 16-bit systems → 2 bytes; 32-bit → 4 bytes; 64-bit → 8 bytes. Not a fixed number.

## 5. Dynamic memory (heap) 🔴

**What is this, really?** Stack locals die when the function returns. Sometimes you need memory that OUTLIVES the function (a list built by a function, data shared everywhere) — so you ask the OS for heap memory at RUN time, and free it when done.

| Function | What it does | Initialised? |
|----------|--------------|--------------|
| `malloc(size)` | allocates `size` bytes | **NO — garbage inside** |
| `calloc(n, size)` | allocates n blocks of `size` bytes | **YES — all zeros** |
| `realloc(ptr, size)` | resize an existing block | keeps old data |
| `free(ptr)` | release the memory back | — |

```c
int *arr = (int *)malloc(5 * sizeof(int));  /* room for 5 ints on the heap */
arr[0] = 10;                                 /* use it like an array */
free(arr);                                  /* MUST free, or you leak */
arr = NULL;                                 /* avoid a DANGLING pointer */
```

> 🎯 **NEC Q71:** "Which header is required to use `malloc()`?" → **`<stdlib.h>`** (option b).
> **Trap:** forgetting `free()` = **memory leak** (heap grows until crash); using memory after `free()` = **dangling pointer** (points to a house the OS took back).
> ⚡ In C++, `new`/`delete` do the same job but also run constructors/destructors — that's the C++-only difference.

## 6. Arrays & strings 🔴

**What is this, really?** An array is a ROW OF IDENTICAL BOXES placed side by side in memory — one box per element, each big enough for one element's type. The array name is the address of the first box.

### 1D arrays — index starts at 0

```c
int a[5] = {10, 20, 30, 40, 50};
/*  index:    0   1   2   3   4     <- NO index 5! Boxes are 0..4 */
a[0] = 10;   a[4] = 50;
a[2] = *(a+2) = 30;          /* indexing IS dereferencing */
```

- 🔴 **`a[i]` ≡ `*(a+i)`** and the **array name decays to a pointer** to element 0 whenever used in an expression: `int *p = a;` works because `a` = `&a[0]`.
- **Trap:** `a[5]` is OUT OF BOUNDS — C does not check, it just reads whatever sits past the row (undefined behaviour). The exam loves "what happens if a[i] with i = size?" → no error, garbage/crash.
- ⚡ Size facts: `sizeof(a)` = 5 × sizeof(int) = 20 bytes (on 32-bit); `a` itself is one pointer (4 bytes).

### 2D arrays — stored ROW by ROW (row-major) 🔴

**What is this, really?** Memory is one long line, so a 2D array is flattened: fill row 0 completely, then row 1, and so on. That is called **row-major order** (C does this; Fortran does column-major — classic "which language stores column-major?" trap).

```c
int m[2][3] = {{1, 2, 3},
               {4, 5, 6}};
/* Memory (one line):  1  2  3  4  5  6
                        ^row0         ^row1        */
m[0][0]=1  m[0][1]=2  m[0][2]=3  m[1][0]=4  m[1][1]=5  m[1][2]=6
/* Formula: m[i][j] lives at  base + (i × 3 + j) × sizeof(int)
   e.g. m[1][2] → base + (1×3 + 2)×4 = base + 20 → value 6 ✔ */
```

### Strings — the null terminator is EVERYTHING 🔴

**What is this, really?** C has no string type — a string is a char array where the LAST character is `\0` (the NULL character, code 0). That `\0` is how functions know where the text ends. Forget it and functions read past the end.

```c
char s[] = "hi";
/* Memory:  'h' 'i' '\0'   →  3 bytes stored! */
strlen(s)  = 2    /* counts characters, STOPS at \0 — does NOT count it */
sizeof(s)  = 3    /* counts the ARRAY's bytes — \0 included */
```

> **Trap (top-10 list #1!):** `sizeof` counts `\0`, `strlen` does not. If an MCQ says "how many bytes does `char s[] = "Nepal"` take?" → **6** (5 letters + `\0`). "What does strlen give?" → **5**.
> ⚡ Also: string LITERALS like `"hi"` are `const` — you cannot write into them (`char *p = "hi"; *p = 'H';` is wrong). Use arrays: `char p[] = "hi";`.

- `<string.h>` toolkit: `strcpy(a,b)` copy, `strcat(a,b)` join, `strcmp(a,b)` compare (0 = equal), `strlen(s)` length, `strchr` find a char.
- ⚡ Comparing strings with `==` compares ADDRESSES, not text — always use `strcmp(a,b) == 0`. Another classic MCQ.


## 7. Functions — call by value vs call by reference 🔴

**What is this, really?** A function is a NAMED RECIPE: write it once, use it many times. It takes ingredients (parameters), cooks (body), and serves a result (return value).

```c
int add(int a, int b) {   /* signature: returns int, takes two ints */
    return a + b;         /* hand the result back to the caller */
}
int main() {
    int s = add(3, 4);    /* s = 7 */
}
```

### Call by VALUE — the default in C: the callee gets a PHOTO COPY

```c
void swap(int x, int y) {   /* x, y are COPIES of the caller's variables */
    int t = x; x = y; y = t;
}
int main() {
    int a = 1, b = 2;
    swap(a, b);
    printf("%d %d", a, b);   /* STILL "1 2" — the swap happened on copies! */
}
```

### Call by REFERENCE (in C, done with POINTERS) — the callee gets the ORIGINAL

```c
void swap(int *x, int *y) {   /* pass the ADDRESSES of the real variables */
    int t = *x; *x = *y; *y = t;   /* change the values INSIDE those houses */
}
int main() {
    int a = 1, b = 2;
    swap(&a, &b);            /* note the & — pass addresses */
    printf("%d %d", a, b);   /* "2 1" — the REAL variables changed ✔ */
}
```

> **Trap:** MCQ: "C passes arguments ___ by default?" → **value**. "How do you get call-by-reference in C?" → **pass pointers**. (C++ has real references `int &r = x;` — an alias, must be initialised at declaration.)

### Recursion — a function that calls ITSELF 🔴

**What is this, really?** Recursion = solving a big problem by doing a smaller copy of the SAME problem, until the copy is so small you can answer it instantly. Every recursive function needs TWO parts:
1. **Base case** — the "stop, I can answer this myself" condition (without it → infinite recursion → stack overflow crash).
2. **Recursive case** — the "shrink the problem and call myself again" step.

- **Direct recursion:** X calls **X**.
- **Indirect recursion:** **X calls Y, and Y calls X** (mutual recursion).

> 🎯 **NEC Q69 (shared):** "Example of **indirect recursion**?" → **"Function X calls function Y, which calls function X"** (option b). (Direct = X calls itself.)

**Worked example — factorial, traced line by line 🔴:**

```c
int fact(int n) {
    if (n <= 1) return 1;        /* BASE CASE: 0! = 1! = 1 */
    return n * fact(n - 1);      /* RECURSIVE CASE: n! = n × (n−1)! */
}
```

Trace `fact(4)` — calls pile up (push), then answers come back (pop):

```
fact(4) = 4 * fact(3)
fact(3) = 3 * fact(2)
fact(2) = 2 * fact(1)
fact(1) = 1                    <- base case reached; nothing more to call
Now unwind, substituting EVERY level:
fact(2) = 2 * 1   = 2
fact(3) = 3 * 2   = 6
fact(4) = 4 * 6   = 24         <- answer
```

> ⚡ Every recursive call gets its OWN stack frame (its own copy of n). That is why `n` keeps its value at each level. Deep recursion = many frames = stack overflow.
> ⚡ Exam shortcut: recursion questions are usually "what does this print / return?" — build the pile-up list first, then unwind with substitutions shown, exactly like above.

## 8. struct vs union vs enum 🔴 (memory difference = the MCQ)

**What is this, really?** All three GROUP data, but they spend memory differently:

| Type | Memory idea | Size |
|------|-------------|------|
| **struct** | members in SEPARATE boxes, side by side | **sum** of member sizes (+ padding for alignment) |
| **union** | members SHARE one box — only one is valid at a time | size of the **LARGEST** member |
| **enum** | a set of NAMED integers | an int (values start at 0) |

**Worked comparison — same members, different sizes:**

```c
struct S { char c; int i; };   /* c:1 + i:4 = 5 bytes... but padding aligns
                                  i to a 4-byte boundary → typically 8 bytes */
union  U { char c; int i; };   /* ONE shared 4-byte box = size of largest = 4 */
enum Color { RED, GREEN, BLUE };  /* RED=0, GREEN=1, BLUE=2 automatically */
```

- 🔴 **union rule:** writing one member DESTROYS the others (they're the same bytes). Perfect when you know only one field is active at a time (saves memory) — e.g. an integer that might sometimes be re-read as raw bytes.
- **struct:** `.` to reach members (`s.i`), `->` through a pointer (`sp->i` ≡ `(*sp).i`).
- **enum:** just friendly names for constants — `Color c = RED;` stores 0. ⚡ `sizeof(enum)` = sizeof(int).
- **`typedef`** = giving a type a nickname: `typedef unsigned int uint;` then `uint x;`.
- **Trap:** "union size = sum of members" is FALSE (that's struct). "union size = largest member" is TRUE. The exam swaps these two lines.

## 9. Storage classes & scope — where does a variable LIVE? 🔴

**What is this, really?** Every variable has a **scope** (where in the code can I SEE its name?) and a **lifetime** (how long does its memory EXIST?). These are different questions — that's the trap.

| Class | Where it lives | Lifetime | Default value if not initialised |
|-------|----------------|----------|----------------------------------|
| **auto** (normal local) | stack, inside a function | dies at `}` | garbage |
| **static local** | stack frame? NO — global area | **survives between calls** | 0 |
| **global** (file scope) | global data area | whole program | 0 |
| **register** | CPU register (hint) | like auto | garbage |
| **extern** | declared here, DEFINED elsewhere | whole program | 0 |

**Worked example — call f() three times and watch:**

```c
int g = 10;              /* global: lives whole program */

void f() {
    int l = 5;           /* auto: REBORN as 5 on every call */
    static int s = 0;    /* static: initialised ONCE, keeps old value */
    l++;  s++;  g++;
    printf("l=%d s=%d g=%d\n", l, s, g);
}

/* Call 1:  l=6  s=1  g=11    <- l starts fresh from 5
   Call 2:  l=6  s=2  g=12    <- s REMEMBERED 1 and grew
   Call 3:  l=6  s=3  g=13    <- g kept growing the whole time */
```

> **Trap:** MCQ: "A static local variable inside a function is initialised ___?" → **once, at compile/load time (not every call)**. And: "static globals default to ___?" → **0**. Locals (auto) default to **garbage**.
> ⚡ Scope vs lifetime one-liner: **scope = where the NAME is visible; lifetime = how long the MEMORY exists.** A static local has function scope but program lifetime — the classic mismatch they test.
> Also: **static data member** in a class (§11) is shared by ALL objects — same "one copy for everyone" idea.


## 10. Classic output-prediction MCQ patterns — step by step 🔴🔴

**What is this, really?** The NEC's favourite question shape: a 5-line snippet, four close answers, one off-by-one trap. The method is ALWAYS the same: (1) label every variable with its current value, (2) execute line by line, updating labels, (3) read the printed numbers. Never guess.

### Pattern 1 — post/pre increment

```c
int i = 5;
printf("%d ", i++);   /* uses OLD value 5, prints "5 ";  i becomes 6 */
printf("%d\n", ++i);  /* i becomes 7 FIRST, prints "7 " */
/* Output: 5 7 */
```

> **Trap:** in ONE printf with several increments — `printf("%d %d", i++, ++i)` — the ORDER the compiler evaluates arguments is *unspecified*, so avoid it; but know the per-operator rule cold: **post = use then bump; pre = bump then use.**

### Pattern 2 — pointer aliasing (two notes, one house)

```c
int x = 5;
int *p = &x;      /* p points at x */
int *q = p;       /* q points at the SAME house */
*p = 10;          /* change through p */
printf("%d %d", x, *q);   /* "10 10" — q sees it too! */
```

> ⚡ Rule: pointers to the same address are ALIASES — any change through ANY of them is visible through all. If an MCQ offers "5 10" vs "10 10", the answer is "10 10".

### Pattern 3 — sizeof traps

| Expression | Answer (32-bit machine) | Why people get it wrong |
|------------|-------------------------|-------------------------|
| `sizeof(int)` | 4 | on 16-bit compilers it's 2 — "architecture-dependent" is the safe MCQ answer |
| `sizeof("Nepal")` | **6** | 5 letters + hidden `\0` |
| `sizeof(int[5])` | 20 | 5 × 4, not 4 |
| `sizeof(char*)` | 4 (2/8 on other machines) | a pointer is ONE address, not the data — NEC Q14 |
| `sizeof(struct)` | ≥ sum of members | padding can make it bigger |

### Pattern 4 — the array/pointer twin

```c
int a[] = {10, 20, 30};
int *p = a;        /* legal: array name decays to &a[0] */
printf("%d %d", *p, a[1]);   /* "10 20" */
printf("%d %d", *(p+1), *(a+2));  /* "20 30" — same machine, two spellings */
```

> ⚡ If an MCQ asks "which is NOT equivalent to a[i]?" hunt for `a+1` (missing `*` and wrong index) or `*(a+i-1)`.

## 11. C++ features over C

- **`cin`/`cout`** (streams) replace `scanf/printf`; `<<` insertion (send out), `>>` extraction (bring in): `cout << x;` `cin >> x;` — no format specifiers, no `&`.
- **References** `int &r = x;` — a permanent alias; MUST be initialised; cannot be reseated. (Pointer = a note you can re-stick.)
- **Function overloading:** same name, different parameter lists — resolved at COMPILE time.
- **Default arguments:** `void f(int a = 5);` — callers may omit a.
- **Inline functions:** `inline` → the compiler pastes the body at the call site (skip the call overhead — good for tiny functions).
- **Namespace** `namespace ... {}`, `using namespace std;` — avoids name clashes.
- **`new` / `delete`** replace `malloc/free` (constructor-aware).
- **Scope resolution `::`**, **`this` pointer** (points to the object calling the member function).

## 12. OOP core — classes, objects, encapsulation 🔴

**What is this, really?** OOP is a way to package data AND the operations on it into one unit, so the outside world can't mess up the internals. Think **capsule**: data sealed inside, buttons sticking out.

- **Class** = blueprint (data members + member functions). **Object** = a real instance built from the blueprint. Blueprint : object :: design : house.

```cpp
class Student {
private:
    int marks;            /* sealed inside */
public:
    void setMarks(int m) { marks = m; }   /* the buttons */
    int getMarks() { return marks; }
};
Student s1;               /* object created from the blueprint */
s1.setMarks(90);          /* use the public button, not the private data */
```

- **Encapsulation** = wrapping data + functions together and HIDING the data (private) behind public functions. Benefits: safety, easy changes, no accidental corruption.
- **Abstraction** = showing only WHAT is done, hiding HOW. (User presses a "login" button; the password-hashing mess inside is invisible.) ⚡ Encapsulation = implementation hiding + bundling; abstraction = hiding complexity of detail.
- **Static data member:** ONE copy shared by ALL objects of the class (e.g. a counter of how many objects exist). **`this` pointer:** points to the calling object — `this->marks = m;`.

### Access specifiers 🔴

| Specifier | Accessible from |
|-----------|-----------------|
| **`private`** | **only the same class** (and friends) |
| `protected` | same class + derived classes |
| `public` | everywhere |

> 🎯 **NEC Q15:** "Which access specifier makes members accessible **only within the same class**?" → **private** (option b).
> 🎯 **NEC Q47 (shared):** "In OOD, what does **visibility** refer to?" → **the accessibility of class members from other parts of the program** (option b). Visibility = which parts of the code can "see"/use a member (governed by public/private/protected).
> ⚡ Default in a `class` = **private**; default in a `struct` = **public**. (One-word MCQ favourite.)

### Constructor & destructor 🔴

**What is this, really?** A constructor is the object's BIRTH certificate: it runs AUTOMATICALLY the moment an object is created, setting up initial values. The destructor is its DEATH certificate: runs automatically when the object is destroyed, cleaning up.

- **Constructor:** same name as the class, NO return type, called once per object at creation.
  - **Default constructor** (no arguments), **parameterised**, **copy constructor** `Class(const Class &obj)` (copies an existing object).
  - **Constructor overloading:** several constructors with different parameter lists.
- **Destructor:** `~ClassName()`, no arguments, no return type, called once at destruction (when object goes out of scope, or `delete`).
- Order in inheritance: **base constructed FIRST, derived after; destruction is the exact reverse** (derived dies first). 🔴

> 🎯 **NEC Q70:** "Allocation of memory to objects at the time of their construction is known as … of objects." → **Dynamic construction** (option d). Objects created at run-time with `new` (heap) vs **static** construction (compile-time, on stack). Dynamic → use `new`/`delete`.
> 🎯 **NEC Q72:** "Constant function in C++ can be declared as…" → **`void display() const`** (option a). The `const` goes **after** the parameter list, before the body. It promises: "this function will NOT modify the object."

## 13. Inheritance 🔴

**What is this, really?** Inheritance = a new class REUSES an existing class and adds its own extras — the child "is a" kind of the parent. `class Derived : public Base { ... };` — Derived gets Base's members for free. Gives **reusability** and the **"is-a" relationship** (Car is-a Vehicle).

Types (learn the picture of each):

| Type | Picture |
|------|---------|
| **Single** | one base → one derived |
| **Multiple** | TWO bases → one derived (C++ only; C has no inheritance) |
| **Multilevel** | A → B → C (grandparent chain) |
| **Hierarchical** | one base → SEVERAL derived |
| **Hybrid** | mix of the above |

- **Access:** public/protected/private inheritance controls what stays visible in the child.
- 🔴 **Constructor/destructor order:** base first on construction; reverse order on destruction (Derived's destructor runs BEFORE Base's).
- ⚡ "Is-a" test: if "X is a kind of Y" is true, inheritance is appropriate. (Composition is "has-a" — a Car HAS an Engine.)


## 14. Polymorphism — "one name, many behaviours" 🔴🎯

**What is this, really?** Poly = many, morph = forms. One function/operator name should behave DIFFERENTLY depending on the object/type using it. Two flavours, decided at different times:

| | **Compile-time** | **Run-time** |
|---|---|---|
| How | **Overloading** (same name, different parameters) | **Overriding via `virtual` functions** |
| Who decides | the COMPILER (it sees the call, picks the match) | the CPU AT RUN TIME (via the vtable) |
| Also includes | operator overloading, templates | inheritance + base pointer to derived object |
| Speed | fast (no lookup) | slightly slower (dynamic dispatch) |

> 🎯 **NEC Q71:** "What happens when a derived class **overrides** a base class method?" → **"Derived class method replaces base class method"** (option b). (When called via a base pointer/reference with `virtual`, the derived version runs.)
> 🎯 **NEC Q72:** "How do you declare a virtual function in C++?" → **`virtual void func();`** (option a). The keyword `virtual` goes **first**.

**Worked example — virtual vs non-virtual, step by step:**

```cpp
class Base  { virtual void speak() { cout << "base"; } };
class Derived : public Base { void speak() { cout << "derived"; } };

Base  *p;
Derived d;
p = &d;              /* base pointer aimed at a derived object */
p->speak();          /* virtual  → "derived"  (run-time picks the REAL object's version)
                      non-virtual → "base"   (run-time picks the POINTER's type — TRAP!) */
```

> **Trap:** WITHOUT `virtual`, the compiler uses the POINTER's type (Base) → base version runs. WITH `virtual`, C++ checks the OBJECT's real type at run time → derived version runs. "When is a virtual function's version chosen?" → **at run time (dynamic dispatch via vtable).**

### Override vs overload — never mix these words 🔴

- **Overload** = same name, DIFFERENT parameters, same scope → **compile-time**.
- **Override** = derived class REDEFINES a **virtual** base function with the SAME signature → **run-time**.

### Abstraction done properly — abstract classes

- **Pure virtual:** `virtual void f() = 0;` → the function has NO body; every derived class MUST override it.
- A class with at least one pure virtual = **abstract class** → you CANNOT create objects of it (`Abstract a;` = compile error). It exists only as a blueprint/template.

## 15. Operator overloading 🎯

> 🎯 **NEC Q16:** "What is operator overloading in C++?" → **"Changing the behaviour of an existing operator"** (option c). You give an existing operator (`+`, `-`, `<<`, `==`, ...) a **user-defined meaning** for a class type. You cannot create *new* operators.

- Syntax: `ReturnType operator+(args) { ... }` as a member or friend.
- Cannot overload: `::`, `.`, `.*`, `?:`, `sizeof`.
- Examples: overload `+` for Complex numbers, `<<`/`>>` for a class, `=` for assignment, `[]` for index.
- 🔴 **Overloading = compile-time polymorphism** (same operator, different types/contexts).

## 16. Friend function & friend class 🎯

> 🎯 **NEC Q70 (shared):** "How is a friend function declared inside a class?" → **with the keyword `friend` before the declaration** (option a).

```cpp
class A {
    int secret;
    friend void reveal(A &a);   // friend function
};
```

- A **friend function** is **not a member** but can access **private/protected** members of the class.
- Declared with `friend` **inside** the class; defined outside (usually).
- Friendship is **not inherited, not mutual, not transitive**. (A friend of B is NOT automatically a friend of C; if B friends A, A does not automatically friend B.)
- **Friend class:** grants access to all members of another class.
- Common use: operator overloading needing private access, `<<` streaming.

## 17. Templates 🎯

> 🎯 **NEC Q18:** "What is a class template in C++?" → **"A class that can be used to create objects of different types"** (option a). A template is a **blueprint with a type parameter**, instantiated for each type used.

```cpp
template <class T>
class Box { T item; public: ... };
Box<int> b1;  Box<double> b2;   // objects of different types
```

- **Function template:** `template <class T> T max(T a, T b){...}`.
- **Class template:** parameterised class → `Stack<int>`, `Stack<string>`.
- Compiler generates a separate class/function per type used (**generic programming**).
- STL (vector, list, map...) is built on templates.

## 18. Exception handling 🎯

**What is this, really?** When something goes wrong mid-calculation (divide by zero, file missing), instead of crashing ugly, the code THROWS a signal upward; the nearest matching CATCH block handles it. Like passing a note "I can't do this, you handle it" up the call chain.

```cpp
try {
    // code that may throw
    throw std::runtime_error("bad");
} catch (const std::exception &e) {
    // handle
}
```

- **`throw`** raises an exception; **`try`** block contains risky code; **`catch`** handles it.
- Multiple `catch` blocks for different types; `catch(...)` = catch-all.
- **Stack unwinding:** on throw, local objects are destructed as the stack unwinds.
- **Constructors/destructors**, **RAII** tie resources to object lifetime.

> 🎯 **NEC Q73 / Q68(shared):** "By default, what does a program do when it detects an **exception that is thrown but not caught**?" → **"Results in the termination of the program"** (option d). An **uncaught exception** → `std::terminate()` is called → program crashes/terminates. (It is NOT ignored, NOT logged-and-continued.)

## 19. File handling (Streams) 🎯

> 🎯 **NEC Q17:** "Difference between `ifstream` and `ofstream`?" → **"`ifstream` is used for input, while `ofstream` is used for output"** (option a).

| Stream class | Direction | Header |
|--------------|-----------|--------|
| **`ifstream`** | **input** (read from file) | `<fstream>` |
| **`ofstream`** | **output** (write to file) | `<fstream>` |
| `fstream` | both (read+write) | `<fstream>` |

- `ofstream fout("file.txt");` → open for writing; `ifstream fin("file.txt");` → open for reading.
- `fout << data;` / `fin >> data;` (insertion/extraction).
- Modes: `ios::in, ios::out, ios::app, ios::binary`.
- Close with `.close()` (or auto on destruction).
- **Mnemonic:** `i`**n**put = ifstream, `o`**ut**put = ofstream.

## 20. 🎯 NEC-Favourite Facts (Ch 3) — memorise

1. **String is NOT a C data type** (char array instead; ends with `\0`).
2. **Pointer size = architecture-dependent** (2/4/8 bytes).
3. **`private` = accessible only within the same class.**
4. **Operator overloading = changing the behaviour of an existing operator** (cannot create new operators).
5. **`ifstream` = input, `ofstream` = output** (`fstream` = both).
6. **Class template = class that creates objects of different types** (type parameter `T`).
7. **`const` member function:** `void display() const` (const after param list).
8. **Dynamic construction of objects** = memory allocated at construction time (via `new`).
9. **`malloc()` needs `<stdlib.h>`**; `calloc` zeroes, `malloc` doesn't.
10. **Uncaught exception → program terminates** (`std::terminate`).
11. **`friend` keyword** grants private/protected access; friend is not a member, not inherited.
12. **`virtual void func();`** declares a virtual function (run-time polymorphism).
13. **Override → derived method replaces base method**; overload = same name different params.
14. **Visibility = accessibility of class members** from other parts of the program.
15. **Indirect recursion:** X→Y→X (direct = X→X).
16. 🔴 **Output traps:** `printf("%d", i++)` prints OLD value; `*p++` moves the pointer, `(*p)++` changes the value; `sizeof("abc")` = 4 (includes `\0`), `strlen("abc")` = 3.
17. 🔴 **union size = largest member** (shared bytes); struct = sum + padding; enum values start at 0.
18. 🔴 **static local = initialised once, survives between calls; auto local = garbage, dies at `}`; static/global default = 0.**
19. **`a[i]` ≡ `*(a+i)`; arrays 0-indexed; 2D arrays stored row-major; `a[i]` in 2D = `*(base + i×cols + j)`.**
20. **Constructor/destructor order with inheritance: base built first, destroyed last (reverse).**

---

### Quick self-test before you move on (cover the answers!)

1. How many bytes does `char s[] = "hello";` need, and what does `strlen(s)` return? → **6 bytes** (5 chars + `\0`); **strlen = 5**.
2. `int i = 5; printf("%d %d", i++, i);` — what prints? → **"5 6"** (post-increment prints old value, then i becomes 6).
3. What's the difference between `*p++` and `(*p)++`? → `*p++` = read value then MOVE the pointer; `(*p)++` = INCREMENT the value, pointer stays.
4. `union { char c; int i; }` on a 32-bit machine — how many bytes? → **4** (largest member). Same members in a struct → 5+ (padding may make 8).
5. `fact(3)` with base case `n<=1 return 1` → trace? → fact(3)=3×fact(2)=3×(2×fact(1))=3×2×1 = **6**.
6. Which polymorphism is function overloading — compile-time or run-time? → **compile-time**. Virtual function overriding? → **run-time**.
7. Access specifier that allows only the same class (and friends)? → **private**. (protected also lets derived classes in.)
8. A static local variable inside a function called 5 times — how many times is it initialised? → **ONCE** (it keeps its value between calls).
9. Which header do you need for `malloc()`, and does malloc zero the memory? → **`<stdlib.h>`**; **NO — garbage** (calloc zeroes).
10. Can you create an object of a class with `virtual void f() = 0;`? → **NO — it's an abstract class**; every derived class must override f().
