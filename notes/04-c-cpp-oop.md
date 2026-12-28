# 04 — C, C++ & Object-Oriented Programming  (Syllabus Ch 3)

> Covers: C basics, pointers, memory; C++ features; OOP (classes, inheritance, polymorphism), templates, exceptions, file I/O.
> 🎯 = NEC-favourite fact (appeared in official model paper).

---

## 1. C Basics

### Data types
| Type | Typical size | Range (approx) |
|------|--------------|----------------|
| `char` | 1 byte | −128…127 (signed) / 0…255 |
| `int` | 2 or 4 bytes | implementation-defined |
| `float` | 4 bytes | ~7 digits |
| `double` | 8 bytes | ~15 digits |
| `void` | — | no type |

> 🎯 **NEC Q13:** "Which is **NOT** a data type in C?" → **String** (option c). C has `int, float, char, double, ...` but **no `String` type** — strings are **char arrays** (with `\0` terminator) handled via `<string.h>`. (C++ has a `std::string` class, but plain **C** does not.)

- **Qualifiers:** `const` (read-only), `signed/unsigned`, `short/long`, `static`, `extern`, `volatile`.
- **Storage classes:** auto (stack, local), register (CPU register hint), static (persistent across calls), extern (global, declared elsewhere).
- **`sizeof`** operator → bytes of a type/variable.

### Operators & control
- Arithmetic `+ - * / %`; relational `< > <= >= == !=`; logical `&& || !`; bitwise `& | ^ << >> ~`; assignment `= += ...`; conditional `?:`; comma.
- **Increment:** `i++` (post) vs `++i` (pre) differ in expression value.
- **Precedence:** `()` > unary > `* / %` > `+ -` > shifts > relational > equality > `&&` > `||` > assignment.
- Control: `if/else`, `switch` (integer/char; `break`, `default`), `for`, `while`, `do-while`, `goto`, `break`, `continue`.

### Arrays & strings
- `int a[5];` → 5 ints, contiguous; index 0…4; `a[i]` = `*(a+i)`.
- Array name = address of element 0 (pointer constant).
- Strings: `char s[] = "hi";` → stored with trailing `\0`; `strlen(s)` = 2 (excludes `\0`), `sizeof(s)` = 3.
- `<string.h>`: `strcpy, strcat, strcmp, strlen, strchr`; `<stdio.h>`: `printf, scanf, fopen...`.

### Pointers  🎯
- A pointer **stores an address**: `int *p = &x;` → `*p` dereferences (value at that address).
- `&x` = address-of; `*p` = value-at; pointer arithmetic (`p+1` → next element).
- `NULL` = null pointer; `void *` = generic pointer.
- **Pointer to pointer:** `int **pp`.
- Arrays & pointers: `a[i]` ≡ `*(a+i)`; array decays to pointer.
- `const int *p` (pointer to const) vs `int * const p` (const pointer).

> 🎯 **NEC Q14:** "What is the size of a pointer in C?" → **"It depends on the system architecture"** (option d). On 16-bit systems → 2 bytes; 32-bit → 4 bytes; 64-bit → 8 bytes. Not a fixed number.

### Dynamic memory  🎯
- **`malloc(size)`** → allocates `size` bytes, returns `void*` (uninitialised).
- **`calloc(n, size)`** → allocates n blocks, **zero-initialised**.
- **`realloc(ptr, size)`** → resize; **`free(ptr)`** → release.
- These need **`<stdlib.h>`**.

> 🎯 **NEC Q71:** "Which header is required to use `malloc()`?" → **`<stdlib.h>`** (option b).

- Heap (dynamic) vs stack (automatic). Dangling pointer (after free), memory leak (no free).

### Functions & recursion
- `return_type name(params)`; pass-by-value (default in C) vs pass-by-reference (via pointers).
- **Recursion:** function calls itself; needs **base case** + recursive case.
  - **Direct recursion:** X calls **X**.
  - **Indirect recursion:** **X calls Y, and Y calls X** (mutual recursion).

> 🎯 **NEC Q69 (shared):** "Example of **indirect recursion**?" → **"Function X calls function Y, which calls function X"** (option b). (Direct = X calls itself.)

- **Static local variable:** retains value between calls. Stack frame per call.

### Structures, unions, enums, typedef
- **`struct`**: grouped different types; `.` member access; `->` via pointer.
- **`union`**: shared memory, only one member active at a time (size = largest member).
- **`enum`**: named integer constants.
- **`typedef`**: alias for a type.

## 2. C++ Features (over C)

- **`cin`/`cout`** (streams) replace `scanf/printf`; `<<` extraction/insertion.
- **References** `int &r = x;` (alias, must be initialised) vs pointers.
- **Function overloading:** same name, different parameter lists (compile-time).
- **Default arguments:** `void f(int a = 5);`.
- **Inline functions:** `inline` → expand at call site (small functions).
- **Namespace** `namespace ... {}`, `using namespace std;`.
- **`new` / `delete`** replace `malloc/free` (constructor-aware).
- **scope resolution `::`**, **`this`** pointer (current object).

## 3. OOP — Classes & Objects

- **Class** = blueprint (data members + member functions); **object** = instance.
- **Access specifiers:**
  | Specifier | Accessible from |
  |-----------|-----------------|
  | **`private`** | **only the same class** (and friends) |
  | `protected` | same class + derived classes |
  | `public` | everywhere |

> 🎯 **NEC Q15:** "Which access specifier makes members accessible **only within the same class**?" → **private** (option b).

> 🎯 **NEC Q47 (shared):** "In OOD, what does **visibility** refer to?" → **the accessibility of class members from other parts of the program** (option b). Visibility = which parts of the code can "see"/use a member (governed by public/private/protected).

- **Member functions**, constructors (default/parameterised/copy), destructors (`~Class`).
- **Constructor overloading**; **copy constructor** (`Class(const Class &obj)`).
- **`const` member function:** promises not to modify the object.

> 🎯 **NEC Q72:** "Constant function in C++ can be declared as…" → **`void display() const`** (option a). The `const` goes **after** the parameter list, before the body.

- **Static data member:** shared by all objects of the class.
- **`this` pointer:** points to the calling object.

### Object construction  🎯
> 🎯 **NEC Q70:** "Allocation of memory to objects at the time of their construction is known as … of objects." → **Dynamic construction** (option d). Objects created at run-time with `new` (heap) vs **static** construction (compile-time, on stack). Dynamic → use `new`/`delete`.

## 4. Operator Overloading  🎯

> 🎯 **NEC Q16:** "What is operator overloading in C++?" → **"Changing the behaviour of an existing operator"** (option c). You give an existing operator (`+`, `-`, `<<`, `==`, ...) a **user-defined meaning** for a class type. You cannot create *new* operators.

- Syntax: `ReturnType operator+(args) { ... }` as a member or friend.
- Cannot overload: `::`, `.`, `.*`, `?:`, `sizeof`.
- Examples: overload `+` for Complex numbers, `<<`/`>>` for a class, `=` for assignment, `[]` for index.
- **Overloading = compile-time polymorphism** (same operator, different types/contexts).

## 5. Friend Function & Friend Class

> 🎯 **NEC Q70 (shared):** "How is a friend function declared inside a class?" → **with the keyword `friend` before the declaration** (option a).

```cpp
class A {
    int secret;
    friend void reveal(A &a);   // friend function
};
```
- A **friend function** is **not a member** but can access **private/protected** members of the class.
- Declared with `friend` **inside** the class; defined outside (usually).
- Friendship is **not inherited, not mutual, not transitive**.
- **Friend class:** grants access to all members of another class.
- Common use: operator overloading needing private access, `<<` streaming.

## 6. Inheritance & Polymorphism

- **Inheritance:** derived class acquires base class members (`class Derived : public Base`). Reusability + "is-a" relationship.
- Types: **single, multiple, multilevel, hierarchical, hybrid**.
- Access: public/protected/private inheritance (affects what stays accessible).
- **Constructor/destructor order:** base constructed first, derived after; destruction reverse.

### Overriding & virtual functions  🎯
> 🎯 **NEC Q71:** "What happens when a derived class **overrides** a base class method?" → **"Derived class method replaces base class method"** (option b). (When called via a base pointer/reference with `virtual`, the derived version runs.)

> 🎯 **NEC Q72:** "How do you declare a virtual function in C++?" → **`virtual void func();`** (option a). The keyword `virtual` goes **first**.

- **`virtual` function:** enables **run-time polymorphism**; base pointer/reference calls the **derived** version (dynamic dispatch via vtable).
- **Pure virtual:** `virtual void f() = 0;` → makes an **abstract class** (cannot instantiate; derived must override).
- **Override vs overload:**
  - **Overload** = same name, different params (same scope) → compile-time.
  - **Override** = derived redefines a **virtual** base function (same signature) → run-time.

### Polymorphism summary
- **Compile-time:** function overloading, operator overloading, templates.
- **Run-time:** virtual functions (inheritance + virtual).

## 7. Templates  🎯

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

## 8. Exception Handling  🎯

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

## 9. File Handling (Streams)  🎯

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

## 10. 🎯 NEC-Favourite Facts (Ch 3) — memorise

1. **String is NOT a C data type** (char array instead).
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
