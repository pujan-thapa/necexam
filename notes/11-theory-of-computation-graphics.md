# 11 — Theory of Computation & Computer Graphics  (Syllabus Ch 6)  🟡  *(Day 4 afternoon)*

> Covers: FA (DFA/NFA), regular expressions, CFL & PDA, Turing machines, Chomsky hierarchy, pumping lemma; graphics (raster, line/circle generation, 2D transforms, clipping, hidden surface).
> 🔴 = high-yield fact (very likely to appear). 🎯 = NEC-favourite fact (appeared in official model paper). ⚡ = exam-trick one-liner.
> 🟡 **MEDIUM priority — the exam tests RECOGNITION, not proofs.** Learn which machine matches which language; skip the formal derivations.

---

## 🟡 TOP 10 MOST-TESTED FACTS IN THIS CHAPTER (memorise first!)

1. **Chomsky hierarchy 🔴:** **Type 3 = Regular (Finite Automaton) ⊂ Type 2 = Context-Free (PDA) ⊂ Type 1 = Context-Sensitive (LBA) ⊂ Type 0 = Recursively Enumerable (Turing Machine).** More memory = more power.
2. **CFG → Pushdown Automaton** (FA + stack, Type 2). NEC asks the machine↔grammar match: FA↔regular, **PDA↔CFG**, LBA↔context-sensitive, **TM↔Type 0**.
3. **DFA ≡ NFA 🔴:** both recognise exactly the **regular languages** (NFA has multiple choices + ε-moves; DFA has one path — subset construction converts between them).
4. **TM is more powerful than an FSM** because of its **infinite tape** — it can remember arbitrarily long sequences. **FSM's basic limitation: cannot remember arbitrarily large amounts of information.**
5. **Halting problem = UNDECIDABLE** (no algorithm can decide for every program whether it halts). ⚡ TM = the ultimate machine: simulates every other automaton.
6. **ε = empty string** (in CFGs, FAs, REs). ⚡ **Pumping lemma = the tool to prove a language is NOT regular** (classic victim: {aⁿbⁿ}).
7. **Regular expressions describe only REGULAR patterns** — they cannot count (no {aⁿbⁿ}); operators: concatenation, union (|), star (*) = zero or more, plus (+) = one or more.
8. **Raster display = frame buffer of pixels; vector display = directly controls the electron-beam position** (draws line-by-line from equations). NEC: "vector display directly controls…" → **electron beam**.
9. **Bresenham = INTEGER decision parameter** (fast, no floating point); **DDA = steps along major axis, max(|Δx|,|Δy|) steps** (uses floats + rounding).
10. **Translation: P′ = P + T; composite transformations = in sequence, ORDER MATTERS (T·R ≠ R·T); shear does NOT preserve angles** (it does preserve parallelism, area, collinearity). Bonus: **Z-buffer = keep nearest depth per pixel; Cohen–Sutherland = outcodes + trivial accept/reject; RGB = additive colour model (#FF0000 = pure red).**

---

# PART A — THEORY OF COMPUTATION

## 1. Alphabets, Strings, Languages

**What is this, really?** Three tiny definitions that everything else is built on:
- **Alphabet (Σ)** = the allowed letters — just a *set of symbols* like {0,1} or {a,b}. It's the keyboard.
- **String** = any finite sequence typed from that keyboard, e.g., "0110", "baab". **ε** = the empty string — typed nothing at all (length 0). ⚡ ε is a *string*, not "no string" — it's the blank card.
- **Language** = a *SET of strings* over Σ. A machine "recognises" a language if it says YES for its members and NO for everyone else. A language can be finite (a list) or infinite (a rule, like "all binary strings").

- **Alphabet (Σ):** finite set of symbols (e.g., {0,1}, {a,b}).
- **String:** finite sequence of symbols from Σ. **ε** = **empty string** (length 0).

> 🎯 **NEC Q84:** "In a CFG, **ε** represents…" → **Empty string** (option c). (Not terminal/non-terminal/start symbol.)

- **Length** |w| = number of symbols. **Σ\*** = all strings (incl. ε); **Σ⁺** = all non-empty strings. ⚡ Difference: **star includes ε, plus does NOT** — one-liner MCQ.
- **Language:** a **set of strings** over Σ. A language can be finite or infinite.
- **Kleene star (L\*):** zero or more concatenations; **L⁺:** one or more.
- **Concatenation:** uv (write u then v). **Reverse:** wᴿ.

## 2. Finite Automata (FA) 🔴

**What is this, really?** A machine with a handful of *states* and arrows between them. Feed it input symbols one at a time; each symbol picks which arrow to follow; after the last symbol, if you're standing in an **accept state** (double circle), the machine says "this string belongs to my language". It has NO memory except *which state it's in* — that's both its simplicity and its weakness.

An FA = 5-tuple **(Q, Σ, δ, q₀, F)**: states, alphabet, transition function, start state, accept states.

### DFA (Deterministic FA)
- **Every** (state, symbol) pair → **exactly one** next state. No ambiguity, no ε-moves. One fixed path per string — like a vending machine: every coin you insert forces exactly one outcome.
- Recognises **regular languages**.

### NFA (Nondeterministic FA)
- A (state, symbol) may go to **zero, one, or many** states; **ε-moves** allowed (move without reading input). Think "guess the right path" — it accepts if **ANY** guessed path lands in an accept state.
- Accepts if **any** path leads to an accept state.

> 🎯 **DFA ≡ NFA 🔴:** every NFA has an **equivalent DFA** (same language). Construction = **subset construction** (each DFA state = a set of NFA states). So DFA and NFA recognise **exactly the same class (regular languages)** — NFA is just easier to draw. ⚡ "DFA is more powerful than NFA?" → **FALSE** — same power.

### Transition diagram — small worked example 🔴 (recognition, not proof)

**Language: strings over {0,1} ending in "01".** The trick: each state remembers *how much of the pattern "01" I've seen so far* — nothing more. Three states is enough:

| State | Meaning | on **0** | on **1** |
|-------|---------|----------|----------|
| **q0** (start) | no useful progress | → q1 ("now I have a 0") | → q0 (a 1 helps nothing) |
| **q1** | last symbol was 0 ("halfway") | → q1 (still "...0") | → **q2** (just saw "01"!) |
| **q2** (ACCEPT ◎) | string ends "...01" | → q1 ("...010" — the 0 restarts the pattern) | → q0 ("...011" — the 1 breaks it) |

- **Every (state, symbol) pair has exactly ONE arrow — that is what "deterministic" means.** Trace any string symbol by symbol; finish inside the double circle = ACCEPT.
- Trace tests:
  - **"1001"**: q0 -1-> q0 -0-> q1 -0-> q1 -1-> q2 = **ACCEPT** ✔ (ends in 01)
  - **"1010"**: q0 -1-> q0 -0-> q1 -1-> q2 -0-> q1 = **REJECT** ✘ (ends in 10)
  - **"011"**: q0 -0-> q1 -1-> q2 -1-> q0 = **REJECT** ✘ (ends in 11)

⚡ Second classic FA example: **"even number of 1s"** needs just TWO states: q0 (even count — start AND accept) and q1 (odd count); **every 1 flips you between them, every 0 keeps you where you are.** Trace "1101": q0 -1-> q1 -1-> q0 -0-> q0 -1-> q1 → finish in q1 = REJECT ✔ (three 1s, odd).

> **Trap:** a DFA can NEVER check "balanced parentheses" or {aⁿbⁿ} — it can't COUNT (only finitely many states). If a language needs counting or nesting, FA is out; you need a PDA (stack). NEC Q31 tests exactly this limitation.

- **ε-move / ε-transition:** transition on empty string (no input consumed); closure of ε-reachable states.
- **Minimisation:** merge equivalent states → minimal DFA (fewest states, same language).

> 🎯 **NEC Q83:** "In an FSM, the **initial state** is also called…" → **Start state** (option b). (Not final/idle/temporary.)

> 🎯 **NEC Q31:** "The basic **limitation of a finite state machine**…" → **"It cannot remember arbitrarily large amounts of information"** (option b). An FA has **finitely many states**, so it cannot count/store unbounded data (e.g., balanced parentheses of arbitrary length, a²ⁿbⁿ).

- **FSM = Finite State Machine** (used in design/protocols/lexical analysis). Moore (output on state) vs Mealy (output on transition).

## 3. Regular Expressions & Regular Languages

**What is this, really?** A regular expression is just a *short recipe for a language* — a pattern you'd type into a search box. **What REs CAN describe:** "starts with", "ends with", "contains", "any number of repeats" — anything a tiny FA can track. **What they CANNOT describe:** anything needing *counting or matching* — {aⁿbⁿ}, balanced brackets are OUT of reach. ⚡ One-liner: **"RE power = FA power = no counting allowed."**

- **Regular expression (RE):** algebraic notation for regular languages.
  - ∅ (empty), ε (empty string — matches "nothing typed"; ⚡ "RE for the language containing ONLY ε?" → **ε**), a (symbol), **concatenation** (ab), **alternation/union** (a|b), **Kleene star** (a\* = zero or more a's), **plus** (a⁺ = aa\* = one or more).
  - Precedence: star > concat > alternation.
- Examples: `(0|1)*` = all binary strings; `ab*` = a followed by zero+ b's; `(0|1)*01` = any string ending in 01 (the DFA example as a formula!).
- **Regular languages** = recognised by FA **or** described by RE **or** generated by **Type-3 (regular) grammars** — all three are the same class 🔴 (the exam tests this equivalence).

## 4. Context-Free Grammars (CFG) & CFL

**What is this, really?** A grammar is a list of *rewrite rules* like "Sentence → Noun Phrase Verb Phrase", applied repeatedly until only real words (terminals) remain. "Context-FREE" means a rule's left side is ONE symbol that you can rewrite ANYWHERE, no matter what surrounds it. The extra power over regular grammars comes from *nesting/recursion* — which is why a **stack** (PDA) is the matching machine.

- **CFG = 4-tuple (V, T, P, S):** variables (non-terminals) V, terminals T, productions P, start symbol S.
- Productions: **A → α** (A is a non-terminal; α = string of terminals/non-terminals).
- **Derivation:** replace a non-terminal by a production's right side. **Parse tree:** derivation tree.
- **Ambiguity:** a grammar is **ambiguous** if a string has **two+ distinct parse trees** (or leftmost + rightmost derivations differ).

> 🎯 **CFG recognizer:** a Context-Free Grammar generates **context-free languages (Type 2)**, recognised by a **Pushdown Automaton (PDA)** — an FA **plus a stack**.

> 🎯 **NEC Q32:** "Which machine is specific for a Context-Free Grammar?" → **Pushdown automaton** (option b). (FA = regular; LBA = context-sensitive; TM = general.)

- **Context-free:** the left side is a **single non-terminal** (replaceable regardless of context). Contrast: **context-sensitive** (A → βαγ with surrounding context) and **regular** (A → aB or A → a).
- **CFL examples:** {aⁿbⁿ | n≥0} (needs a stack to count), balanced parentheses, arithmetic expressions.
- **Chomsky Normal Form (CNF):** productions A→BC or A→a (plus S→ε) — used in parsing algorithms.

## 5. Pushdown Automaton (PDA)

- **PDA = FA + stack** (LIFO memory). Stack gives it **unbounded** (but nested) memory.
- Accepts by **final state** or by **empty stack**.
- Recognises exactly the **context-free languages**.
- **Deterministic PDA (DPDA)** ⊂ **Non-deterministic PDA (NPDA)**; **NPDA can recognise more** (e.g., {aⁿbⁿcⁿ} is not a CFL but some CFLs need nondeterminism). DPDA recognises **deterministic CFLs** (proper subset).

## 6. Chomsky Hierarchy  🎯 (high-yield table — memorise)

| Type | Grammar | Language | Recogniser (automaton) | Example |
|------|---------|----------|------------------------|---------|
| **Type 3** | **Regular** (right-linear: A→aB, A→a, A→ε) | **Regular** | **Finite Automaton** | `a*b`, identifiers |
| **Type 2** | **Context-Free** (A→α) | **Context-Free** | **Pushdown Automaton** 🎯 | {aⁿbⁿ}, expressions |
| **Type 1** | **Context-Sensitive** (αAβ→αγβ) | **Context-Sensitive** | **Linear-Bounded Automaton** | {aⁿbⁿcⁿ} |
| **Type 0** | **Unrestricted** (any α→β) | **Recursively Enumerable** | **Turing Machine** | halting-related, general |

- **Hierarchy (nested) 🔴 — picture to memorise:** Regular ⊂ Context-Free ⊂ Context-Sensitive ⊂ Recursively Enumerable.

```
 ┌───────────────────────────────────────────────┐
 │  Recursively Enumerable  ←  Turing Machine    │  outermost: EVERYTHING a TM can list
 │  ┌─────────────────────────────────────────┐  │
 │  │  Context-Sensitive  ←  LBA              │  │  rewrite with context, bounded tape
 │  │  ┌─────────────────────────────────┐    │  │
 │  │  │  Context-Free  ←  PDA (stack)   │    │  │  {aⁿbⁿ}, balanced brackets live HERE
 │  │  │  ┌───────────────────────────┐  │    │  │
 │  │  │  │  Regular ← FA             │  │    │  │  a*b, "ends in 01" — smallest class
 │  │  │  └───────────────────────────┘  │    │  │
 │  │  └─────────────────────────────────┘    │  │
 │  └─────────────────────────────────────────┘  │
 └───────────────────────────────────────────────┘
      each inner circle is a PROPER SUBSET of the one around it
```

⚡ Read it bottom-up: **FA < PDA < LBA < TM** — each machine gets MORE memory, so it recognises MORE languages. NEC direction: "Which machine recognises CFG?" → PDA; "most powerful?" → TM.

- Each type is a **subset** of the next; the recogniser gets **more powerful** going down (FA < PDA < LBA < TM).
- **Type 0** grammars have **no restriction** → most powerful; recognised by a **Turing machine**.

## 7. Turing Machines (TM)  🎯

- **TM = most powerful** model: finite control + **infinite tape** (read/write) + **head** that moves **left/right** and reads/writes symbols.
- 7-tuple (Q, Σ, Γ, δ, q₀, accept, reject): states, input alphabet, tape alphabet, transition, start, accept/reject states.
- Transition: δ(state, symbol) → (new state, write symbol, move L/R).

> 🎯 **NEC Q33:** "A Turing Machine is **more powerful than an FSM** because…" → **"it has the capability to remember arbitrarily long sequences of input symbols"** (option c). The infinite tape = unbounded memory (FSM has only finitely many states).

- TM can **simulate** any other automaton (FA, PDA, LBA) → universal model of computation.
- **Decidable / Recursively Enumerable:**
  - **Decidable (recursive):** a TM that **always halts** (accept/reject) for every input.
  - **Recognizable (RE):** a TM that accepts members but may **loop** on non-members.
- **Halting problem:**

> 🎯 **NEC Q85:** "The **Halting Problem** for Turing Machines is…" → **Undecidable** (option b). No general algorithm can decide, for every (program, input), whether it halts. (Proved by diagonalisation/contradiction — Turing.)

- **Reducibility:** problem A reduces to B (A ≤ B) if solving B solves A. **NP-complete / NP-hard** (brief): hardest problems in NP; if any NP-complete is in P, then P = NP.

## 8. Pumping Lemma (idea) 🎯

**Intuition paragraph (all you need for recognition questions):** A finite automaton has only finitely many states, so the moment it reads a LONG string, it MUST revisit some state — it has no choice. The part of the input between "first visit" and "second visit" of that state can therefore be repeated any number of times ("pumped") and the machine will behave identically — it can't tell the difference. So for EVERY regular language, every sufficiently long string contains a chunk that can be pumped forever and still stay in the language. Now flip it into a weapon: if you can find a language where pumping ANY chunk inevitably breaks the language (like adding more a's than b's in {aⁿbⁿ}), then no FA could have handled it — the language is NOT regular. That's the whole idea: **finite memory ⇒ forced repetition ⇒ pumpable chunk ⇒ contradiction for languages that can't be pumped.**

- Used to **prove a language is NOT regular** (or not context-free) — a proof technique by **contradiction**.
- **Regular pumping lemma:** for every regular L, ∃ a pumping length **p** such that any string w ∈ L with |w| ≥ p can be split **w = xyz** with:
  1. |xy| ≤ p,  2. |y| ≥ 1 (y non-empty),  3. **xyⁱz ∈ L for all i ≥ 0** (pump y any number of times).
- **Method:** assume L is regular → lemma gives a split → choose a clever w → show pumping breaks membership → **contradiction** → L is not regular.
- Classic: **L = {aⁿbⁿ | n≥0} is NOT regular** (pump the a's or b's → counts unbalance). Use the pumping lemma to prove it.
- There's an analogous **CFL pumping lemma** (for context-free languages, e.g., {aⁿbⁿcⁿ} is not CFL).

## 9. Closure & decidability (bonus)

- **Regular languages** are closed under: union, intersection, complement, concatenation, star, reversal, homomorphism.
- **CFLs** closed under union, concatenation, star, reversal — but **NOT** under intersection or complement.
- **Closure properties** help combine languages; **decidability** asks "can an algorithm always answer yes/no?"

## 9.5 Compiler Phases — where TOC meets real life 🔴 (recognition map)

**What is this, really?** A compiler turns source code into machine code in an assembly line. EVERY phase you'll be asked about is just "which TOC machine do we borrow?":

| Phase | Job | TOC connection |
|-------|-----|----------------|
| **1. Lexical analysis** | chop code into tokens (identifiers, keywords, operators) | **Regular expressions + FA** 🔴 (patterns like `identifier = letter(letter|digit)*`) |
| **2. Syntax analysis** | check token order forms valid sentences (parse tree) | **CFG + parser** (Type-2 grammars) 🔴 |
| **3. Semantic analysis** | check meaning (types match, variables declared) | symbol tables — no automata needed |
| **4. Code generation / optimisation** | emit assembly/machine code | hardware territory |

⚡ One-liner pair the exam loves: **"Lexical analyser = regular expression/FA; syntax analyser = context-free grammar/PDA."** If asked "which phase uses DFAs?" → **lexical**.

---

# PART B — COMPUTER GRAPHICS

## 10. Raster vs Vector — Displays & Images  🎯

**What is this, really?** Two ways to store/draw a picture. **Raster** = a GRID of coloured dots (pixels) — every dot's colour sits in memory (frame buffer), like a giant Excel sheet of colours. **Vector** = MATH: each shape stored as equations/coordinates ("circle at (5,5) radius 3"), and the screen redraws it by tracing the equation.

| | **Raster 🖼️** | **Vector 📐** |
|---|---|---|
| Stored as | pixels in a **frame buffer** | **equations/coordinate pairs** (line-by-line) |
| Zoom | degrades — pixels get chunky | **smooth at ANY zoom** (recomputed) 🔴 |
| File size | depends on resolution | tiny (just formulas) |
| Speed to render | fast, hardware-friendly | beam must trace each line |
| Wins when | **photographs, complex scenes, games** (millions of colours) | **CAD diagrams, logos, maps** (few shapes, need zoom-independence) 🔴 |
| Used in | monitors, GPUs, JPEG/PNG | old CRT displays, AutoCAD/SVG |

⚡ When-each-wins one-liner: **"Pixels for photos, equations for drawings — vector zooms clean, raster doesn't."**

> 🎯 **NEC Q86:** "Vector displays directly control the…" → **"Position of the electron beam"** (option b). A vector (CRT) display steers the electron beam from point to point along a drawn line (no frame buffer).

- **Pixel:** picture element (smallest addressable dot); **resolution** = pixels (width×height), e.g. 1920×1080. **Frame buffer:** memory holding all pixel values → read repeatedly to refresh the screen. ⚡ Frame-buffer memory = width × height × bytes-per-pixel (e.g., 100×100 with 1 byte/pixel = 10,000 bytes — they love this multiplication).
- **Resolution/DPI intuition:** screen resolution = dots on the screen; **DPI (dots per inch)** = density — more DPI = sharper/more detailed at the same physical size. Printers are judged in DPI; phones ~300+ DPI.
- **Colour models 🔴:** **RGB** (additive — screens: start dark, ADD light), **HSV/HSB** (hue-saturation-value — how humans think about colour), **CMY** (subtractive — printing: ink REMOVES light from paper). ⚡ "Screens = RGB (additive); printers = CMY (subtractive)."
  - **RGB worked example:** #FF0000 → pair by pair: **FF** = red at full (255), **00** = green zero, **00** = blue zero → **pure RED** 🔴. Similarly #00FF00 = pure green, #0000FF = pure blue, #FFFFFF = white, #000000 = black, #808080 = grey. ⚡ Rule: each pair is 00–FF (0–255) of R, then G, then B.
- **Anti-aliasing:** smooth jagged edges (staircase pixels on diagonals) by blending edge pixels grey (supersampling, area sampling). ⚡ One-liner: **"Anti-aliasing = blurring edges so jagged lines look smooth."**
- **Clipping (one-liner, detail in §14):** keep only the part of an object inside the window; Cohen–Sutherland = outcodes for lines, Sutherland–Hodgman for polygons.
- **CAD/CAM one-liners 🔴:** **CAD** (Computer-Aided Design) = drawing/designing on computer — typically VECTOR-based (precision shapes for engineering); **CAM** (Computer-Aided Manufacturing) = turning that design into machine instructions (CNC, 3D printers). ⚡ "Design = CAD, manufacture = CAM."
- **GUI basics:** graphical user interface = windows, icons, menus, pointer (WIMP); **cursor** = pointer position; windows managed by the OS/window manager; click/drag interactions = events. (Bonus one-liners if the paper asks.)

## 11. Line Generation Algorithms

Draw a line from (x₁,y₁) to (x₂,y₂), slope m = Δy/Δx.

### DDA (Digital Differential Analyzer)
- **Idea:** step along the **major axis** (the one with the larger change), compute the other coordinate incrementally.
- steps = **max(|Δx|, |Δy|)**; Δx_inc = Δx/steps, Δy_inc = Δy/steps; round each step to nearest integer pixel.
- Simple but uses **floating-point** + rounding (slower, accumulation error).

### Bresenham's Line Algorithm  🎯
- **Idea:** uses **only integers** and a **decision parameter** to pick the nearer pixel — fast, no floating point.

> 🎯 **NEC (graphics) — Bresenham's core:** it is driven by a **decision parameter (p)** / **midpoint** test that decides, at each step, whether to move to the **next pixel directly** or the **diagonal** one (whichever is closer to the true line).

- For slope 0<m<1 (dx>dy): decision parameter **p₀ = 2Δy − Δx**;
  - if p_k < 0 → choose lower pixel (y stays), **p_{k+1} = p_k + 2Δy**;
  - if p_k ≥ 0 → choose upper pixel (y+1), **p_{k+1} = p_k + 2Δy − 2Δx**.
- Handles all octants by symmetry (swap x/y, use signs). **Integer-only, efficient** → hardware-friendly.

## 12. Circle (and Arc) Generation

- Circle: x² + y² = r². Draw one octant (0°–45°), mirror for the rest (8-way symmetry).
- **DDA circle:** step x, compute y = √(r²−x²) (uses sqrt — slower).
- **Bresenham circle (midpoint):**

> 🎯 **Bresenham's circle** also uses a **decision parameter / midpoint** test (integer arithmetic) to decide the next pixel — same "integer decision parameter" idea as the line algorithm.

- Decision parameter starts from a value derived from r; choose the pixel closer to the true circle at each step. No floating point → fast.
- **Arc:** portion of a circle (start/stop angles); filled circle/ellipse via scan-line.

## 13. 2D Transformations (matrices)  🎯

Use **homogeneous coordinates** (add a 1: point (x,y) → (x,y,1)) so translations become matrix multiplies. Transformations use **3×3 matrices** acting on column vectors.

### Basic transforms
| Transform | Matrix (homogeneous) | Effect |
|-----------|----------------------|--------|
| **Translation** 🎯 | **P′ = P + T** | move by (tₓ,t_y); 🎯 Q35 |
| **Scaling** | diag(Sₓ, S_y, 1) | resize; S>1 enlarge, S<1 shrink |
| **Rotation** (about origin, angle θ) | [[cosθ,−sinθ,0],[sinθ,cosθ,0],[0,0,1]] | rotate by θ |
| **Shear** | [[1,k,0],[m,1,0],[0,0,1]] | slant; 🎯 **does NOT preserve angles** |

> 🎯 **NEC Q35:** "A straight line segment is translated by applying…" → **P′ = P + T** (option a). (Translation adds a translation vector T.)

> 🎯 **NEC Q87:** "Which property is **NOT preserved under shear**?" → **Angles** (option c). Shear **preserves** parallelism, area, and collinearity — but **changes angles** (it slants shapes).

- **Reflection:** mirror about an axis (x→−x, y→−y).
- Transformations are **linear** (scaling, rotation, shear, reflection) except **translation** (affine — needs homogeneous coords).

### Composite transformations  🎯 (order matters!)
> 🎯 **NEC Q36:** "Composite transformations means…" → **"transformations that can be done in sequence"** (option a). Apply several transforms one after another.

- **Order matters:** matrix multiplication is **NOT commutative** → **T·R ≠ R·T** (translate-then-rotate ≠ rotate-then-translate).
- **To combine:** multiply in **reverse order of application** (if you apply A then B then C, the combined matrix = **C·B·A** acting on the point).
- **Rotation about an arbitrary point (x₀,y₀):**
  1. **Translate** (x₀,y₀) → origin (T(−x₀,−y₀)),
  2. **Rotate** about origin (R(θ)),
  3. **Translate back** (T(x₀,y₀)).
  Combined = T(x₀,y₀) · R(θ) · T(−x₀,−y₀).
- **Scaling about a fixed point** similarly (translate to origin, scale, translate back).

## 14. Clipping  🎯

Clipping = keep only the part of an object **inside** a clipping region (window); discard the rest.

### Cohen–Sutherland (point/line clipping)
- Assign each point a **4-bit outcode** describing its position relative to the window:
  | Bit | Region |
  |-----|--------|
  | 1 | **above** (y > y_max) |
  | 2 | **below** (y < y_min) |
  | 4 | **left** (x < x_min) |
  | 8 | **right** (x > x_max) |
- **Trivial accept:** outcode = 0000 (fully inside) → draw.
- **Trivial reject:** logical-AND of both endpoints' outcodes ≠ 0 (both share an outside region) → discard.
- Else: clip at the window boundary (compute intersection), recompute outcodes, repeat until accept/reject.

> 🎯 **Cohen–Sutherland** uses **outcodes** (region codes) + trivial accept/reject + boundary intersection.

### Sutherland–Hodgman (polygon clipping)
- Clip a **polygon** against **one edge** of the window at a time, **repeatedly** for all 4 edges.
- For each window edge, walk the polygon's vertices: keep **inside** vertices; when crossing the boundary, emit the **intersection** point; handle in→out and out→in crossings.
- Output = list of vertices of the clipped polygon.

- Other clipping: **Liang–Barsky** (parametric, efficient for lines), **midpoint subdivision**.

## 15. Hidden-Surface Removal & Rendering  🎯 (idea)

When 3D objects overlap, only the **nearest (visible)** surfaces should show.

### Z-buffer (Depth-buffer) algorithm
- For each **pixel**, store the **depth (z)** of the surface closest to the viewer (initialised to the farthest/back value).
- For each object's fragment: if its **z < stored z** (closer) → **update** the pixel colour and depth; else discard.
- **Per-pixel**, order-independent; simple & robust; needs a **depth buffer** (extra memory).

> 🎯 **Z-buffer idea:** keep the **closest depth per pixel**; a new surface replaces the pixel only if it is **nearer** (smaller z).

- **Painter's algorithm:** draw back-to-front (later objects overwrite) — simple but can need re-drawing.
- **Back-face culling:** discard polygons facing away.
- **Scan-line / area-coherence:** exploit pixel coherence along scan lines.
- **Ray tracing / rasterisation:** rendering approaches (ray tracing = realistic, slow; rasterisation = fast, GPU standard).
- **3D transforms:** rotation about axes, perspective projection (project 3D → 2D), viewing pipeline (model → view → clip → project → rasterise).

## 16. 🎯 NEC-Favourite Facts (Ch 6) — memorise

1. **FSM limitation = cannot remember arbitrarily large information** (finite states).
2. **CFG → Pushdown Automaton** (Type 2, CFL). **Chomsky:** Type 3=Regular(FA), 2=CFL(PDA), 1=CS(LBA), 0=RE(TM).
3. **TM more powerful than FSM** = can remember **arbitrarily long sequences** (infinite tape).
4. **Halting problem = undecidable.**
5. **ε in CFG = empty string**; **FSM initial state = start state.**
6. **DFA ≡ NFA** (same languages, via subset construction); NFA allows ε-moves/multiple transitions.
7. **Pumping lemma** → prove a language is **not regular** (contradiction; e.g., {aⁿbⁿ}).
8. **Translation: P′ = P + T**; **composite transformations applied in sequence** (order matters, T·R ≠ R·T).
9. **Shear does NOT preserve angles** (preserves parallelism, area, collinearity).
10. **Rotation about arbitrary point** = translate→origin, rotate, translate back.
11. **Vector display = controls electron-beam position** (vs raster = frame buffer/pixels).
12. **Bresenham = integer decision parameter** (line & circle); **DDA = max(|Δx|,|Δy|) steps.**
13. **Cohen–Sutherland = outcodes + trivial accept/reject**; **Sutherland–Hodgman = polygon, clip per edge.**
14. **Z-buffer = keep nearest depth per pixel**; painter's = back-to-front.
15. **Colour models: RGB (additive), CMY (subtractive), HSV.**
16. **Compiler: lexical analyser = RE/FA; syntax analyser = CFG/PDA.**

---

### Quick self-test before you move on (cover the answers!)

1. Which machine recognises a context-free grammar? → **PDA (pushdown automaton = FA + stack).** And regular? → **FA.** TM? → **Type 0 / recursively enumerable.**
2. Is an NFA more powerful than a DFA? → **NO — same languages (regular).** NFA just allows multiple choices + ε-moves; subset construction converts.
3. Basic limitation of a finite automaton? → **Cannot remember arbitrarily large amounts of information** (finite states → can't count; {aⁿbⁿ} is out).
4. DFA for "even number of 1s" — how many states, and what does each symbol do? → **2 states** (q0 = even, q1 = odd); **every 1 flips, every 0 stays.**
5. What does ε mean, and is ε ∈ Σ*? → **Empty string (length 0); YES — Σ* includes ε, Σ⁺ does NOT.**
6. The pumping lemma proves a language is…? → **NOT regular** (contradiction: pumping breaks it; classic: {aⁿbⁿ}). Halting problem? → **Undecidable.**
7. #00FF00 in RGB — what colour? → **Pure GREEN** (R=00, G=FF, B=00). What is #FFFFFF? → **White.**
8. Vector display directly controls…? → **The position of the electron beam** (line-by-line from equations). Which wins for zooming a CAD drawing? → **Vector** (smooth at any zoom); photos → **raster**.
9. Bresenham vs DDA — which uses only integers? → **Bresenham (integer decision parameter).** DDA = steps along the major axis, max(|Δx|,|Δy|) steps, uses floats + rounding.
10. Shear preserves parallelism and area — what does it NOT preserve? → **ANGLES.** And translation's formula? → **P′ = P + T** (composite transforms: order matters, T·R ≠ R·T).

---

*Read top-to-bottom: §1 alphabet/string/language → §2 DFA/NFA + worked diagram → §3 REs (can/cannot) → §4 CFG → §5 PDA → §6 hierarchy picture → §7 TM + halting → §8 pumping intuition → §9 closure → §9.5 compiler map → §10 raster/vector/RGB → §11 line drawing → §12 circles → §13 transforms → §14 clipping → §15 hidden surface → §16 final memorise list. Recognition, not proofs — everything the exam asks is above.*
