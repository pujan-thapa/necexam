> Source: https://nec-license.gitbook.io/books/3.-programming-language-and-its-applications/mcqs/set-2.md
> What: Computer book ch.3 — Programming language MCQ set 2
> Date: unknown

> For the complete documentation index, see [llms.txt](https://nec-license.gitbook.io/books/llms.txt). Markdown versions of documentation pages are available by appending `.md` to page URLs; this page is available as [Markdown](https://nec-license.gitbook.io/books/3.-programming-language-and-its-applications/mcqs/set-2.md). Agents can also search and read this documentation through its [MCP server](https://nec-license.gitbook.io/books/~gitbook/mcp).

# set-2

#### 51. Which of the following statements is correct?

1. Structure elements can be initialized at the time of declaration
2. Structure members cannot be initialized at the time of declaration
3. Only integer members of a structure can be initialized at the time of declaration
4. None of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 1) Structure elements can be initialized at the time of declaration

**What this question is asking:** Whether a structure can be given values at the moment it is declared.

**The one fact/formula you need:** Yes — `struct Student s1 = {101, "John"};` initializes the members in declaration order, right at declaration.

**Steps:**
1. A declaration may include `= {values}` — the braces list initial values.
2. Values are assigned to members in the order the members were declared.
3. There is no restriction to integer members — any member can be initialized.
4. So option 1 is the true statement.

**Trap:** Option 3 ("only integer members") is invented — strings, floats, everything can be initialized.

</details>

#### 52. User-defined data types are also called:

1. Aggregate
2. Derived
3. Secondary
4. All of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 4) All of the Above

**What this question is asking:** The other names textbooks give to user-defined data types.

**The one fact/formula you need:** User-defined types are called AGGREGATE (they combine values), DERIVED (built from basic types) and SECONDARY (made by the user, not built into the language).

**Steps:**
1. Aggregate — struct/union bundle several values into one type.
2. Derived — built on top of basic types (arrays, pointers, typedef names).
3. Secondary — created by the programmer instead of coming with the language.
4. All three names are used → option 4.

**Trap:** Do not pick just one name — the book counts all three as synonyms.

</details>

#### 53. Functions used to read or write a file in Text Mode:

1. fprintf(), fscanf()
2. fread(), fwrite()
3. fprintf(), fscanf()
4. read(), write()

<details>

<summary>Show me the answer</summary>

**Answer:** 1) fprintf(), fscanf()

**What this question is asking:** Which functions read and write files in TEXT mode.

**The one fact/formula you need:** fprintf() and fscanf() are the file versions of printf/scanf — they handle formatted TEXT; fread()/fwrite() move raw bytes (binary).

**Steps:**
1. fprintf writes formatted text into a file.
2. fscanf reads formatted text out of a file.
3. fread/fwrite are the binary pair — not text mode.
4. read()/write() are not the standard C file I/O functions asked about here → option 1.

**Trap:** Options 1 and 3 of this question are IDENTICAL (a scraping glitch) — just take the first occurrence of the correct pair.

</details>

#### 54. Correct syntax for opening a file:

1. FILE *fopen(const char *filename, const char *mode);
2. FILE *fopen(const char filename, const char mode);
3. FILE *open(const *filename, const char *mode);
4. All of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 1) FILE *fopen(const char *filename, const char *mode);

**What this question is asking:** The correct prototype of the fopen function.

**The one fact/formula you need:** `FILE *fopen(const char *filename, const char *mode);` — the name and the mode are STRINGS, so both arrive as pointers to char.

**Steps:**
1. "file.txt" and "r" are string literals → they must be passed as `const char *`.
2. Option 2 passes single characters — wrong types.
3. Option 3 puts the star in an illegal place (`const *filename`) — invalid syntax.
4. Option 1 matches the real prototype.

**Trap:** Star position matters — it goes after the type keyword: `char *filename`, never scrambled.

</details>

#### 55. What is the function of the mode ‘w+’?

1. Write and Open for both reading and writing
2. Open for both reading and writing
3. Open for writing
4. Open for both reading and appending in binary mode

<details>

<summary>Show me the answer</summary>

**Answer:** 2) Open for both reading and writing

**What this question is asking:** What the file mode "w+" does.

**The one fact/formula you need:** "w+" opens a file for BOTH reading and writing — and it truncates (erases) or creates the file first.

**Steps:**
1. "w" alone = write only (old content erased).
2. The "+" adds reading on top → both operations.
3. No appending ("a") and no binary ("b") involved → option 2.

**Trap:** Do not mix up w+ with a+ — w+ wipes the file clean, a+ preserves it.

</details>

#### 56. What is the function of the mode ‘a+’?

1. Write and Open for both reading and writing
2. Open for both reading and writing
3. Open for reading and appending
4. Open for both reading and appending in binary mode

<details>

<summary>Show me the answer</summary>

**Answer:** 3) Open for reading and appending

**What this question is asking:** What the file mode "a+" does.

**The one fact/formula you need:** "a+" opens for reading and APPENDING — writes always go to the end and old content is preserved.

**Steps:**
1. "a" = append: every write lands at the end of the file.
2. "+" adds the ability to read as well.
3. So: reading + appending → option 3.

**Trap:** The tempting wrong answer is "both reading and writing" like w+ — the special part of a+ is that writes only ADD at the end.

</details>

#### 57. If the mode includes 'b' after the initial letter, what does it indicate?

1. Text file
2. Binary file
3. Big file
4. None of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 2) Binary file

**What this question is asking:** What the letter "b" means in a file mode like "rb" or "wb".

**The one fact/formula you need:** b = BINARY mode — the file is treated as raw bytes (images, executables), with no text conversions.

**Steps:**
1. Modes come in a text family (r, w, a, ...) and a binary family (rb, wb, ab, ...).
2. The "b" tells C to handle the file byte-for-byte → binary.
3. → option 2.

**Trap:** "Big file" is a joke option — b stands for binary, never "big".

</details>

#### 58. What does tmpfile() return when it could not create the file?

1. Stream
2. NULL
3. Both Stream and NULL
4. No result

<details>

<summary>Show me the answer</summary>

**Answer:** 2) NULL

**What this question is asking:** What tmpfile() returns when it FAILS to create the file.

**The one fact/formula you need:** On success tmpfile() returns a stream pointer (FILE*); on failure it returns NULL.

**Steps:**
1. tmpfile() creates a temporary file that deletes itself when closed.
2. Success → you get a usable FILE* stream.
3. Failure → NULL → option 2.

**Trap:** Always check the result for NULL before using it — "Both Stream and NULL" (option 3) is impossible: one call returns one thing.

</details>

#### 59. fwrite() can be used only with files that are opened in binary mode:

1. True
2. False
3. Depends on the Situation
4. All of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 1) True

**What this question is asking:** The book's claim: fwrite() is used with binary-mode files.

**The one fact/formula you need:** fwrite()/fread() are the BINARY I/O pair — they move raw bytes; the TEXT pair is fprintf()/fscanf().

**Steps:**
1. fwrite copies a block of raw memory straight into the file — no formatting.
2. That raw-byte behavior is binary-style I/O, used with modes like "wb"/"ab".
3. The book's statement → True → option 1.

**Trap:** Strictly, C lets fwrite write to any stream — but the exam's tested pairing is fwrite = binary, fprintf/fscanf = text; answer True as keyed.

</details>

#### 60. What are the functions that help to randomly access the file?

1. fseek()
2. ftell()
3. rewind()
4. All of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 4) All of the Above

**What this question is asking:** Which functions enable random (direct) access to a file.

**The one fact/formula you need:** fseek() jumps the file pointer, ftell() reports the current position, rewind() resets to the start — together they give random access.

**Steps:**
1. fseek — move to any byte position you want.
2. ftell — ask "where are we now?"
3. rewind — go back to byte 0.
4. All three serve random access → option 4.

**Trap:** Don't pick only fseek — the whole trio (jump, ask, reset) is the answer.

</details>

#### 61. Data stored in a file can be accessed in:

1. Sequential and Random
2. Semi-Sequential and Random
3. Random only
4. All of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 1) Sequential and Random

**What this question is asking:** The ways data in a file can be accessed.

**The one fact/formula you need:** Two real ways: SEQUENTIAL (byte after byte from the start) and RANDOM (jump anywhere with fseek).

**Steps:**
1. Sequential access reads/writes in order — simple streams.
2. Random access uses fseek/ftell to reach any position directly.
3. "Semi-Sequential" is not a real category → option 1.

**Trap:** Options 2–4 invent categories ("Semi-Sequential", "Random only") — the true pair is sequential + random.

</details>

#### 62. The causes of function overloading are:

1. Type Conversion
2. Function with Default Arguments
3. Function with pass by reference
4. All of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 4) All of the Above

**What this question is asking:** What makes function overloading possible.

**The one fact/formula you need:** Overloading = one name, several versions — versions are told apart by parameter TYPES, default arguments, or reference vs value parameters.

**Steps:**
1. Different parameter types (add(int,int) vs add(double,double)) — the classic overload.
2. Default arguments let one name cover several call shapes.
3. Reference vs value parameters also create distinct versions.
4. All the listed causes apply → option 4.

**Trap:** Overloading is a C++ feature — plain C forbids two functions with the same name.

</details>

#### 63. Which of the following is true?

1. Existing operators can only be overloaded, but new operators cannot be overloaded
2. The overloaded operator contains at least one operand of the user-defined data type
3. We cannot use a friend function to overload certain operators
4. All of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 2) The overloaded operator contains at least one operand of the user-defined data type

**What this question is asking:** Which statement about operator overloading is true.

**The one fact/formula you need:** The core rule: an overloaded operator MUST have at least one operand of a user-defined type (class/struct) — you cannot invent brand-new operators.

**Steps:**
1. Statement 3 is false — friend functions ARE used for overloading (operator<< is the famous example).
2. Statement 1 is awkwardly worded and not the clean rule.
3. Statement 2 is the textbook rule: at least one user-defined operand → option 2.

**Trap:** Statement 1 sounds half-true; the unambiguous rule the key wants is "at least one operand of a user-defined type".

</details>

#### 64. Which of the following operators cannot be overloaded?

1. Scope operator (::) and Sizeof
2. Member selector(.) and member pointer selector(*)
3. Ternary operator(?:)
4. All of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 4) All of the Above

**What this question is asking:** Which operators C++ forbids you to overload.

**The one fact/formula you need:** Five operators cannot be overloaded: :: (scope), sizeof, . (member), .* (member pointer), and ?: (ternary).

**Steps:**
1. Option 1 lists :: and sizeof — both on the forbidden list.
2. Option 2 lists . and .* — also forbidden.
3. ?: (ternary) — forbidden too.
4. Every listed group is non-overloadable → option 4.

**Trap:** Most operators CAN be overloaded (+, -, *, ==, <<...); memorize the five exceptions instead of assuming everything works.

</details>

#### 65. Which of the following can be overloaded?

1. Methods
2. Constructors
3. Indexed Properties
4. All of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 4) All of the Above

**What this question is asking:** What can be overloaded in C++.

**The one fact/formula you need:** Functions (same name, different parameters), constructors (several initialization forms), and the [] subscript operator ("indexed properties") can all be overloaded.

**Steps:**
1. Methods — yes, function overloading by parameter list.
2. Constructors — yes: default, parameterized, copy versions.
3. Indexed properties — that is overloading operator[] (as string/vector do).
4. All three → option 4.

**Trap:** "Indexed Properties" sounds like C#/Java jargon — here it simply means overloading the [] operator.

</details>

#### 66. The function whose definition can be substituted at a place where its function call is made is:

1. Inline Function
2. Offline Function
3. Friend Function
4. Normal Function

<details>

<summary>Show me the answer</summary>

**Answer:** 1) Inline Function

**What this question is asking:** Which function's body gets substituted at each place it is called.

**The one fact/formula you need:** An INLINE function — the compiler pastes the function's code in place of every call, removing call overhead.

**Steps:**
1. Declaring a function `inline` asks the compiler to substitute its definition at the call site.
2. No call machinery (push/return) is needed → faster for small functions.
3. Friend, normal and "offline" functions are never substituted → option 1.

**Trap:** "Offline Function" is not a C++ term at all — a pure distractor.

</details>

#### 67. How many ways are there to invoke a function in C++?

1. 1
2. 3
3. 2
4. 4

<details>

<summary>Show me the answer</summary>

**Answer:** 3) 2

**What this question is asking:** How many ways there are to invoke (pass arguments to) a function.

**The one fact/formula you need:** Two ways: CALL BY VALUE (a copy travels) and CALL BY REFERENCE (the address travels).

**Steps:**
1. By value: the function gets a copy; the original is safe from changes.
2. By reference: the function gets the address; the original can be modified.
3. That is 2 ways → the count is "2".

**Trap:** The options are NUMBERS, not names — the count "2" hides behind option 3; read the option text, not its number.

</details>

#### 68. At what time does the inline function get expanded?

1. Compile time
2. Run time
3. At the end
4. Depends on the program

<details>

<summary>Show me the answer</summary>

**Answer:** 1) Compile time

**What this question is asking:** When an inline function is expanded (substituted).

**The one fact/formula you need:** At COMPILE time — the compiler pastes the body in before the program ever runs.

**Steps:**
1. Inline substitution is a compiler action, done while building the program.
2. Because it happens before running, inline calls have zero call overhead at run time.
3. → option 1.

**Trap:** Not run time — if substitution happened while running, inline would offer no speed advantage at all.

</details>

#### 69. In a Function Prototype, where should default parameters appear?

1. Leftmost side
2. Rightmost side
3. In the middle
4. Anywhere

<details>

<summary>Show me the answer</summary>

**Answer:** 2) Rightmost side

**What this question is asking:** Where default parameters must be placed in a function prototype.

**The one fact/formula you need:** Defaults go on the RIGHT — arguments fill in from the left, so a default anywhere else makes calls ambiguous.

**Steps:**
1. `void print(int a, int b = 10, int c = 20);` — defaults sit at the right end.
2. A default before a non-default parameter would scramble which value goes where.
3. → option 2.

**Trap:** "Anywhere" feels flexible but breaks argument matching — defaults must be trailing (rightmost).

</details>

#### 70. Which one of the following is correct?

1. Only one parameter of a function can be a default parameter
2. A minimum of one parameter of a function must be a default parameter
3. All the parameters of a function can be default parameters
4. No parameter of a function can be default

<details>

<summary>Show me the answer</summary>

**Answer:** 3) All the parameters of a function can be default parameters

**What this question is asking:** How many parameters of a function may have default values.

**The one fact/formula you need:** ALL of them — `void print(int a = 1, int b = 2, int c = 3);` then print() works with no arguments at all.

**Steps:**
1. "Only one" — false; several defaults are fine.
2. "At least one required" — false; a function may have zero defaults.
3. "None can be default" — false.
4. All parameters can be default → option 3.

**Trap:** This is only legal because all the defaults line up at the right end (previous question's rule).

</details>

#### 71. Execution of the program starts from:

1. Main
2. Void
3. User Defined
4. Loop

<details>

<summary>Show me the answer</summary>

**Answer:** 1) Main

**What this question is asking:** Where execution of a C/C++ program begins.

**The one fact/formula you need:** Execution always starts at main() — the operating system enters the program through it.

**Steps:**
1. No matter how many functions the program has, main() is the entry point.
2. Every other function runs only when main (or a function it calls) invokes it.
3. → option 1.

**Trap:** There is exactly one main() per program — "Void", "User Defined" and "Loop" are not entry points.

</details>

#### 72. In the program, if user and default values are given, the program will take:

1. Default Value
2. User Value
3. NULL Value
4. Own Value

<details>

<summary>Show me the answer</summary>

**Answer:** 2) User Value

**What this question is asking:** Which value is used when both a default and a user-supplied value exist.

**The one fact/formula you need:** The USER value wins — a default is only a fallback for arguments that were not supplied.

**Steps:**
1. `void print(int a = 10);` then `print(20);` → a becomes 20.
2. The default (10) is used only when you call print() with nothing.
3. → option 2.

**Trap:** The default never "overrides" anything — it just fills gaps the caller left.

</details>

#### 73. The default return type of a function is:

1. INT
2. FLOAT
3. CHAR
4. VOID

> ⚠️ **BROKEN QUESTION — do not memorize the answer.** The keyed answer is VOID, yet the explanation itself concedes "the default return type is `int` in C" — the key contradicts its own explanation. The classic C rule (C89 implicit int): omitting the return type made the compiler assume **int**; in C++ there is no silent default at all — omitting the type is a compile error, not "void". VOID appears in no standard rule as a default return type. Concept tested: **implicit return type: old C assumed int when none was written**. Exam tactic: flag in Pass 1; in Pass 2, pick within 60 seconds (the standard textbook answer is INT, this file's key says VOID) and move on.

<details>

<summary>Show me the answer</summary>

**Answer:** 4) VOID

**What this question is asking:** The default return type of a function when none is written.

**The one fact/formula you need:** The rule being tested: in OLD C, omitting the return type made the compiler assume **int** (the implicit-int rule); in C++ the return type must always be written.

**Steps:**
1. Classic C rule: no return type written → the compiler treats it as int (option 1 by the standard rule).
2. The printed key says VOID — but the explanation itself admits "the default return type is int in C", contradicting its own key.
3. In C++ there is no silent default at all — omitting the type is a compile error.
4. The question is broken (see the ⚠️ note above) — do not memorize "VOID" as a rule.

**Trap:** The textbook rule is implicit int; this file's key says VOID against its own explanation — flag it and move on in 60 seconds.

</details>

#### 74. Which of the following is correct?

1. An object is a runtime entity and created at runtime
2. An object is an entity that has state and behavior
3. An object is an instance of a class
4. All of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 4) All of the Above

**What this question is asking:** Which statements about objects are correct.

**The one fact/formula you need:** An object is a RUN-TIME entity (created while the program runs), it has STATE (data members) + BEHAVIOR (member functions), and it is an INSTANCE of a class.

**Steps:**
1. Objects come into existence at run time, when the code creates them.
2. State = the data it carries; behavior = the functions it offers.
3. "Instance of a class" is the standard definition.
4. All three statements are true → option 4.

**Trap:** Don't stop at "instance of a class" — all three descriptions are standard textbook facts about objects.

</details>

#### 75. Which of the following entities can be connected by the dot operator?

1. A class object and a member of that class
2. A class object and a class
3. A class member and a class object
4. All of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 1) A class object and a member of that class

**What this question is asking:** What the dot operator connects.

**The one fact/formula you need:** The dot links an OBJECT to one of ITS members: `s1.id = 101;`

**Steps:**
1. s1 is the object; id is its member — the dot reaches from object to member.
2. It does not connect two classes, nor a member to a class.
3. → option 1.

**Trap:** Through a POINTER you must use the arrow -> instead; the dot is for actual object variables.

</details>

#### 76. Which of the following is also known as an instance of a class?

1. Member Functions
2. Class
3. Object
4. Member Variables

<details>

<summary>Show me the answer</summary>

**Answer:** 3) Object

**What this question is asking:** The other name for an instance of a class.

**The one fact/formula you need:** OBJECT — the class is the blueprint, the object is the built thing with its own memory.

**Steps:**
1. `class Student { ... };` — the blueprint (no memory used yet).
2. `Student s1;` — one concrete object, an instance, with its own state.
3. → option 3.

**Trap:** Member functions and member variables are PARTS of a class — an instance is a whole new object.

</details>

#### 77. How many objects can be created from an abstract class?

1. 0
2. 1
3. 2
4. 3

<details>

<summary>Show me the answer</summary>

**Answer:** 1) 0

**What this question is asking:** How many objects can be created directly from an abstract class.

**The one fact/formula you need:** ZERO — an abstract class (one with at least one pure virtual function) is an incomplete blueprint; the compiler refuses to instantiate it.

**Steps:**
1. "Abstract" means the class leaves something undefined on purpose.
2. Any attempt to create an object of it is a compile error.
3. Its purpose is to be a BASE class for derived classes → 0 objects → option 1.

**Trap:** You CAN create objects of a derived class that implements the pure virtual functions — never of the abstract class itself.

</details>

#### 78. We can overload:

1. Operator
2. Function
3. Both A & B
4. Object

<details>

<summary>Show me the answer</summary>

**Answer:** 3) Both A & B

**What this question is asking:** What can be overloaded in C++.

**The one fact/formula you need:** Both OPERATORS (give +, -, etc. a custom meaning for your types) and FUNCTIONS (same name, different parameter lists).

**Steps:**
1. Function overloading: add(int,int), add(double,double), ...
2. Operator overloading: + defined for Complex objects.
3. "Object" itself is not overloaded → Both A & B → option 3.

**Trap:** Option 4 ("Object") is word-play — objects are created and destroyed, never overloaded.

</details>

#### 79. How many types of access specifiers are there?

1. 2
2. 3
3. 4
4. 5

<details>

<summary>Show me the answer</summary>

**Answer:** 2) 3

**What this question is asking:** How many access specifiers C++ has.

**The one fact/formula you need:** Three: PUBLIC (everywhere), PRIVATE (inside the class only), PROTECTED (inside the class + derived classes).

**Steps:**
1. public — accessible from outside the class.
2. private — hidden from outside code.
3. protected — the middle ground for inheritance.
4. Count = 3 → option 2.

**Trap:** The options are numbers and the count "3" hides behind option 2 — match the VALUE, not the option number.

</details>

#### 80. In a single class, which of the following can be used together?

1. Private Only
2. Public Only
3. Protected Only
4. All

<details>

<summary>Show me the answer</summary>

**Answer:** 4) All

**What this question is asking:** Whether one class can mix private, public and protected sections.

**The one fact/formula you need:** Yes — a class may switch access specifiers as many times as it wants, in any order.

**Steps:**
1. `class Student { private: int id; public: string name; protected: float marks; };` — legal C++.
2. Sections can alternate freely; each block's rules apply until the next specifier.
3. → option 4.

**Trap:** A class is NOT limited to one specifier — mixing all three is normal, tidy practice.

</details>

#### 81. Which of the following can restrict class members from being inherited?

1. Private Only
2. Public Only
3. Protected Only
4. All

<details>

<summary>Show me the answer</summary>

**Answer:** 1) Private Only

**What this question is asking:** Which class members are NOT inherited (not usable) by a derived class.

**The one fact/formula you need:** PRIVATE members — they stay hidden inside the base class; the derived class cannot see or use them directly.

**Steps:**
1. Public members → inherited and accessible everywhere.
2. Protected members → inherited and usable inside the derived class.
3. Private → inaccessible in the derived class → option 1.

**Trap:** Private members still occupy space in the derived object — "not inherited" here means "not directly accessible", which is why base classes expose them via public functions.

</details>

#### 82. Which access specifier is used for data members of a class?

1. Private
2. Default
3. Protected
4. Public

<details>

<summary>Show me the answer</summary>

**Answer:** 1) Private

**What this question is asking:** The access specifier data members should normally use.

**The one fact/formula you need:** PRIVATE — encapsulation hides the data; outside code must go through member functions instead of touching fields directly.

**Steps:**
1. Public data would let any code mutate it freely → bugs and no control.
2. The convention: data private, the functions that work on it public.
3. → option 1.

**Trap:** Pair this with the next question — member FUNCTIONS (the interface) are public; the DATA is private.

</details>

#### 83. Which access specifier should be used for member functions of a class?

1. Private
2. Default
3. Protected
4. Public

<details>

<summary>Show me the answer</summary>

**Answer:** 4) Public

**What this question is asking:** The access specifier for a class's member functions (its interface).

**The one fact/formula you need:** PUBLIC — the functions outside code needs to call form the class's public interface.

**Steps:**
1. Helper functions used only inside the class may be private.
2. Functions meant for outside use — like display() — are declared public.
3. → option 4.

**Trap:** Some member functions CAN be private helpers — but the question asks about the class's usable interface: public.

</details>

#### 84. In which access specifier can all the parent class members be inherited and accessed from outside the class?

1. Private
2. Default
3. Protected
4. Public

<details>

<summary>Show me the answer</summary>

**Answer:** 4) Public

**What this question is asking:** Which inheritance style keeps the parent's members usable from outside the class.

**The one fact/formula you need:** PUBLIC inheritance — the parent's public members stay public in the derived class.

**Steps:**
1. Public inheritance: public stays public, protected stays protected.
2. Private or protected inheritance DEMOTES them, hiding or limiting access.
3. → option 4.

**Trap:** The specifier here describes the INHERITANCE relationship, not the members' own labels — "public struct/class inheritance" keeps everything reachable.

</details>

#### 85. Which access specifier should be used in a class where the instances can’t be created?

1. Private default constructor
2. All private constructors
3. Public
4. Protected

<details>

<summary>Show me the answer</summary>

**Answer:** 2) All private constructors

**What this question is asking:** How to make a class impossible to instantiate from outside.

**The one fact/formula you need:** Make ALL constructors private — outside code cannot call any constructor, so no object can be created.

**Steps:**
1. Creating an object requires calling one of the class's constructors.
2. All private → nobody outside can call any → zero instances.
3. This is exactly the trick behind the Singleton pattern → option 2.

**Trap:** One private default constructor (option 1) is not enough — other constructors would still be callable; ALL must be private.

</details>

#### hich of the following is the scope resolution operator?

1. ::
2. :::
3. &
4. &&

<details>

<summary>Show me the answer</summary>

**Answer:** 1) ::

**What this question is asking:** Which symbol is the C++ scope resolution operator.

**The one fact/formula you need:** `::` — exactly two colons. Used as Class::member, std::cout, and to define member functions outside the class.

**Steps:**
1. Two colons together form the scope resolution operator.
2. Three colons do not exist in C++; & is address-of and && is logical-AND.
3. → option 1.

**Trap:** One colon is not an operator by itself — the scope operator is precisely TWO colons.

</details>

#### 88. Which of the following is the address operator?

1. @
2. &
3. #
4. %

<details>

<summary>Show me the answer</summary>

**Answer:** 2) &

**What this question is asking:** Which operator gives a variable's memory address.

**The one fact/formula you need:** `&` — the address-of operator: `int *p = &x;` stores x's address in p.

**Steps:**
1. &x means "the address of x".
2. @, # and % do something else entirely (or nothing) in C/C++.
3. → option 2.

**Trap:** Do not reverse the mirror pair: & gives the ADDRESS, * fetches the VALUE at an address.

</details>

#### 89. To become a pure object-oriented programming language, which features must be supported?

1. Encapsulation
2. Inheritance
3. Polymorphism
4. All of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 4) All of the Above

**What this question is asking:** What a language must support to be called purely object-oriented.

**The one fact/formula you need:** The three pillars: ENCAPSULATION (bundle data + methods), INHERITANCE (reuse via derived classes), POLYMORPHISM (one interface, many behaviors).

**Steps:**
1. Encapsulation hides data behind functions.
2. Inheritance lets a new class reuse and extend an old one.
3. Polymorphism lets the same call behave differently per object.
4. All three are required → option 4.

**Trap:** None of the three alone is enough — "pure OOP" means all pillars together.

</details>

#### 90. The scope resolution operator is used to:

1. Overload a function in inheritance
2. Override a function in inheritance
3. Both of the Above
4. None of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 3) Both of the Above

**What this question is asking:** What the scope resolution operator does in the context of overloading/overriding.

**The one fact/formula you need:** `::` names EXACTLY which version of a function you mean — e.g. `Base::show()` calls the parent's version from inside the derived class.

**Steps:**
1. It resolves which scope's function to run when names clash (overloading contexts).
2. It lets a derived class reach the base version it overrode: Base::show().
3. Both uses listed → option 3.

**Trap:** The wording is loose — the concrete fact to memorize: :: selects WHICH class's function runs.

</details>

#### 91. The scope resolution operator is used for:

1. To specify a particular class
2. Provides a conceptual framework
3. Addition
4. All of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 1) To specify a particular class

**What this question is asking:** The main job of the scope resolution operator.

**The one fact/formula you need:** To pin a name to a SPECIFIC scope/class — `Class::member` or `std::cout` removes ambiguity about whose member is meant.

**Steps:**
1. When two scopes contain the same name, :: says which one to use.
2. It also defines member functions outside the class body: `void Student::display() { ... }`.
3. "Addition" and "conceptual framework" are nonsense options → option 1.

**Trap:** The everyday example is std::cout — :: is telling the compiler that cout lives in namespace std.

</details>

#### 92. Which class allows declaring only one object of it?

1. Abstract Class
2. Singleton class
3. Friend class
4. All of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 2) Singleton class

**What this question is asking:** Which class design allows exactly ONE object.

**The one fact/formula you need:** The SINGLETON class — a private constructor plus one static access point guarantee a single instance.

**Steps:**
1. Private constructor blocks creation from outside.
2. A static method hands out the one and only instance.
3. An abstract class allows ZERO objects; a friend class has nothing to do with counting → option 2.

**Trap:** Do not confuse with abstract — abstract = zero objects allowed; singleton = exactly one allowed.

</details>

#### 93. Which of the following is a member of a class?

1. Static function
2. Constant function
3. Virtual function
4. All of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 4) All of the Above

**What this question is asking:** Which of these are kinds of class members.

**The one fact/formula you need:** Static functions, const functions and virtual functions are ALL member functions — the adjectives only change HOW they behave.

**Steps:**
1. static — belongs to the class itself, no object needed.
2. const — promises not to modify the object.
3. virtual — enables run-time polymorphism in derived classes.
4. All are members → option 4.

**Trap:** The qualifiers (static/const/virtual) sound exotic — but every one of them is still a member function of the class.

</details>

#### 94. The other name used for functions inside a class is:

1. Own Functions
2. Member Functions
3. Inside Functions
4. None of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 2) Member Functions

**What this question is asking:** The official name for functions defined inside a class.

**The one fact/formula you need:** MEMBER functions — they operate on the class's data members.

**Steps:**
1. "Own Functions" and "Inside Functions" are not real terms.
2. Any function declared inside a class body is a member function.
3. → option 2.

**Trap:** The word "member" is the key — these functions are members of the class, just like its variables.

</details>

#### 95. Generally, how many types of member functions are there in C++?

1. 2
2. 3
3. 4
4. 5

<details>

<summary>Show me the answer</summary>

**Answer:** 3) 4

**What this question is asking:** How many types of member functions the book counts.

**The one fact/formula you need:** Four: SIMPLE (ordinary), STATIC (class-level), CONST (non-modifying), VIRTUAL (overridable).

**Steps:**
1. Simple — the regular member function.
2. Static — belongs to the class, callable without an object.
3. Const — cannot change the object's data.
4. Virtual — can be overridden in a derived class.
5. Count = 4 → option 3.

**Trap:** The options are numbers and the count "4" hides behind option 3 — match the VALUE, not the option number.

</details>

#### 96. In the main function, how can a static member function be called?

1. Using the Dot Operator
2. Using the Arrow Operator
3. Using the Dot or Arrow Operator
4. Using the Dot, Arrow, or using the 'scope resolution operator with class name'

<details>

<summary>Show me the answer</summary>

**Answer:** 4) Using the Dot, Arrow, or using the 'scope resolution operator with class name'

**What this question is asking:** How a static member function can be called from main().

**The one fact/formula you need:** All three ways work: through an object (dot), through a pointer (arrow), and — most naturally — ClassName::function, since a static needs NO object.

**Steps:**
1. obj.myFunction() — dot operator works.
2. ptr->myFunction() — arrow through a pointer works.
3. MyClass::myFunction() — the canonical static call, no object at all.
4. All valid → option 4.

**Trap:** Static functions need no object — the class-name way ALWAYS works; the other two are just conveniences.

</details>

#### 97. Which of the following is correct?

1. If no constructor is explicitly declared, the compiler automatically creates a default constructor with no data members (variables) or initialization
2. A constructor is used in classes to initialize data members of the class to avoid errors/segmentation faults.
3. A copy constructor is a constructor to initialize an object with the values of another object
4. All of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 4) All of the Above

**What this question is asking:** Which statements about constructors are true.

**The one fact/formula you need:** All three: the compiler supplies a default constructor if you write none; a constructor initializes data members; a copy constructor builds one object from another of the same class.

**Steps:**
1. No constructor written → the compiler generates a default one automatically.
2. Constructors set initial values at creation, preventing garbage data.
3. Copy constructor: `Student b(a);` copies a into b.
4. All true → option 4.

**Trap:** Statement 1's wording ("no data members... or initialization") is sloppy — the compiler's default constructor initializes nothing — but the statement is still counted true.

</details>

#### 98. A constructor is used to:

1. Modify the data whenever required
2. Destroy an object
3. Initialize the data members of an object when it is created
4. None of the Above

<details>

<summary>Show me the answer</summary>

**Answer:** 3) Initialize the data members of an object when it is created

**What this question is asking:** What a constructor is for.

**The one fact/formula you need:** It INITIALIZES an object's data members — and it runs AUTOMATICALLY the moment the object is created.

**Steps:**
1. A constructor has the same name as the class and no return type.
2. The compiler calls it at creation — you never call it yourself.
3. Destroying objects is the DESTRUCTOR's job → option 3.

**Trap:** Constructor = birth (initialize); destructor = death (clean up) — do not swap them.

</details>

#### 99. What will happen if we forget to define a constructor inside a class?

1. Error Occurs
2. Segmentation faults
3. The compiler provides a default constructor
4. Destructor called

<details>

<summary>Show me the answer</summary>

**Answer:** 3) The compiler provides a default constructor

**What this question is asking:** What happens if a class defines no constructor at all.

**The one fact/formula you need:** The compiler quietly provides a DEFAULT constructor — the code still compiles and objects can still be created.

**Steps:**
1. No error occurs — the compiler fills the gap for you.
2. The generated constructor does nothing: members are left uninitialized (garbage for plain types).
3. → option 3.

**Trap:** The compiler's default constructor does NOT zero the memory — that is why you should initialize explicitly.

</details>

#### 100. How many types of constructors exist in C++?

1. 2
2. 3
3. 4
4. 5

<details>

<summary>Show me the answer</summary>

**Answer:** 2) 3

**What this question is asking:** How many types of constructors exist in C++.

**The one fact/formula you need:** Three: DEFAULT (no arguments), PARAMETERIZED (takes values), COPY (copies another object).

**Steps:**
1. Default: `Student s1;`
2. Parameterized: `Student s1(101, "John");`
3. Copy: `Student s2(s1);`
4. Count = 3 → option 2.

**Trap:** The options are numbers and the count "3" hides behind option 2 — read the option VALUES, not their numbers.

</details>
