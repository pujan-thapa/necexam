# 13 — Software Engineering & Object-Oriented Analysis/Design  (Syllabus Ch 8)

> Covers: SDLC models, requirements, design (coupling/cohesion), testing, cost estimation, SQA/config mgmt; OOAD (encapsulation/inheritance/polymorphism, UML, SOLID, patterns).
> 🎯 = NEC-favourite fact (appeared in official model paper).

---

# PART A — SOFTWARE ENGINEERING

## 1. Software Engineering Basics

- **Software engineering (SE):** systematic, disciplined application of engineering to **develop, maintain, and manage** software. Goal: reliable, efficient, maintainable software within cost/schedule.
- **Software = program + documentation + data.** Characteristics: **complexity, invisibility, conformity** (follows existing interfaces), changeability.
- **Software categories:** system (OS), application, scientific, web/mobile, embedded, AI.
- **Legacy software:** old, hard-to-maintain code.

## 2. SDLC Models (Software Development Life Cycle)  🎯

> 🎯 **NEC Q92:** "Agile model is most suitable for…" → **"projects with changing requirements"** (option b). Agile embraces change; waterfall needs fixed requirements.

| Model | Idea | When to use |
|-------|------|-------------|
| **Waterfall** | linear phases: req → design → implement → test → maintain; each phase **completed before next** | **fixed, well-understood** requirements |
| **Incremental** | build & deliver in **increments** (each adds functionality) | partial delivery OK |
| **Iterative** | refine through repeated cycles | evolving understanding |
| **Spiral** | iterations + **risk analysis** at each loop | **risk-driven**, large/expensive |
| **Agile** | short **sprints**, continuous delivery, customer collaboration | **changing requirements** 🎯 |
| **V-model** | waterfall + testing at each dev phase (req↔acceptance, design↔integration…) | verification-heavy |
| **RUP / XP / Scrum** | iterative / specific agile methods | — |

- **Waterfall:** rigid, no going back; good for stable requirements; risk at the end.
- **Spiral = risk-driven:** each cycle plans → **risk analysis** → engineer → evaluate; good for high-risk/large projects.
- **Agile principles:** iterative, incremental, **customer collaboration**, welcome change, working software over documentation, short iterations (**sprints**), daily standups (**Scrum**), pair programming/extreme programming (**XP**).
- **Agile manifests:** Scrum, XP, Kanban, Lean. **Agile vs waterfall:** agile adapts; waterfall fixed.

> 🎯 **Waterfall phases order (memorise):** Requirements → Design → Implementation (Coding) → Testing → Deployment → Maintenance.

## 3. Requirements Engineering  🎯

> 🎯 **NEC Q43:** "The process to **gather software requirements from a client, analyze and document** them is known as…" → **Requirement Engineering** (option c). (Requirement *gathering* is just one step; **engineering** = gather + analyse + document + validate + manage.)

- **Requirements:**
  - **Functional (FR):** **what** the system does — features, behaviour (e.g., "system shall allow login"). Specific functions/inputs/outputs.
  - **Non-functional (NFR):** **how well** — quality attributes: **performance, speed, security, reliability, availability, usability, scalability, maintainability**. (Constraints, not features.)
- **Requirements Engineering process:** **discovery/gathering → analysis → specification (SRS) → validation → management** (evolution).
- **SRS (Software Requirements Specification):** the document listing FRs & NFRs; the contract between client & developer. Should be **unambiguous, complete, verifiable, traceable.**
- **Stakeholders:** users, clients, developers, testers. **Use cases:** scenarios of user–system interaction.
- **Requirement sources:** client, users, existing systems, domain constraints.
- **Traceability:** link requirements → design → code → tests.

## 4. Design Concepts: Coupling & Cohesion  🎯

> 🎯 **NEC (Ch 8) — the golden rule:** **LOW coupling is preferred; HIGH cohesion is preferred.**
> - **Coupling** = degree of **inter-dependence between modules**. **Low coupling = good** (modules independent → easy to change/test/reuse).
> - **Cohesion** = how **related/stuffable** a module's internal elements are (single purpose). **High cohesion = good** (module does one thing well).

### Coupling types (best → worst)
| Level | Meaning | Quality |
|-------|---------|--------|
| **Data coupling** | pass simple data (parameters) | **best** |
| **Stamp coupling** | pass a whole structure (use part) | ok |
| **Control coupling** | pass a flag that controls logic | poor |
| **Common coupling** | share global data | poor |
| **Content coupling** | one module modifies another's code | **worst** |

### Cohesion types (best → worst)
| Level | Meaning | Quality |
|-------|---------|--------|
| **Functional** | all elements do **one** task | **best** |
| **Sequential** | output of one → input of next | good |
| **Communicational** | elements share/access same data | ok |
| **Procedural** | elements follow a order/branch | weak |
| **Temporal** | elements done at same time | weak |
| **Logical** | elements do similar ops (toggled by flag) | weak |
| **Coincidental** | unrelated elements grouped | **worst** |

- **Goal:** **high cohesion + low coupling** → modular, maintainable, reusable software.
- **Modularization:** divide software into **modules** (functions/classes) → manage complexity.
- **Information hiding (Parnas):** hide internal implementation; expose only what's needed (→ encapsulation). **Abstraction:** hide complexity, show essential interface.
- **Refactoring:** restructure code without changing behaviour (improve design).
- **Design principles:** separation of concerns, DRY (don't repeat yourself), KISS, single responsibility.

## 5. Software Architecture  🎯

> 🎯 **NEC Q44:** "What is a **reference architecture**?" → the most complete option: **"a reference model mapped onto software components & data flow with comments"** (option d). A reference architecture = a generic, reusable **template/blueprint** mapping components and their data flow for a class of systems.

- **Architecture styles/patterns:** **layered** (n-tier: presentation/business/data), **client-server**, **peer-to-peer**, **microkernel**, **microservices**, **repository**, **event-based**, **MVC** (Model-View-Controller).
- **Levels of abstraction:** high-level design (**architecture**: modules/structure) → middle (**component/detail**) → low (**implementation**: code).
- **Implementation level:**

> 🎯 **NEC Q37:** "……… level is where the model becomes compatible and executable code." → **Implementation level** (option c). (Abstract = design models; Application = user-facing; **Implementation** = where it becomes running code.)

- **Architectural patterns:** MVC, MVP, MVVM; **pipes-and-filters**; **blackboard**; **broker**.
- **4+1 view:** logical, process, physical (deployment), development + scenarios (use cases).

## 6. Testing  🎯

> 🎯 **NEC Q45:** "Which testing is sometimes called **Acceptance testing**?" → **Beta testing** (option d). (Beta = end-user acceptance testing before official release; Alpha = internal/in-house before beta.)

### Testing by knowledge
| Type | Based on | Techniques |
|------|----------|------------|
| **White-box (structural/logic)** | **internal code/logic** | **statement coverage**, **branch (decision) coverage**, **path coverage**, basis-path, cyclomatic complexity |
| **Black-box (functional/spec)** | **specifications (no code)** | **equivalence class partitioning**, **boundary value analysis**, decision table, cause-effect graph |
| **Grey-box** | mix of both | — |

- **Statement coverage:** every statement executed. **Branch/decision:** every true/false branch taken. **Path:** every path through the code. (Stronger: statement < branch < path.)
- **Equivalence class partitioning:** divide inputs into valid/invalid classes; test one from each (fewer tests, same coverage).
- **Boundary value analysis (BVA):** test at **edges** of equivalence classes (min, min+, max, max−) — bugs cluster at boundaries.
- **Cyclomatic complexity** V(G) = E − N + 2P → number of independent paths (basis for path coverage).

### Testing by level
| Level | Tests | Notes |
|-------|-------|-------|
| **Unit** | individual functions/modules | isolated (uses **stubs/drivers**) |
| **Integration** | combined modules | **top-down (stubs)** or **bottom-up (drivers)**; also big-bang |
| **System** | whole system | env-level |
| **Acceptance (UAT)** | against requirements; **beta** 🎯 | client sign-off |

> 🎯 **NEC Q93:** "Which testing is performed **after fixing defects** to ensure previous functionality still works?" → **Regression testing** (option d). Re-run tests to confirm changes didn't break existing features.

- **Integration strategies:** **top-down** (start from top, use **stubs** for lower modules) vs **bottom-up** (start from bottom, use **drivers**); sandwich/hybrid.
- **V & V:**
  - **Verification:** "are we building the product **right**?" (process — reviews, inspections, static analysis; no execution).
  - **Validation:** "are we building the **right** product?" (meets user needs; dynamic/testing with execution).
- **Debugging:** locate & fix the defect (after testing finds it). **Smoke test:** quick check of critical functions. **Sanity/regression:** stability checks.
- **Test cases:** inputs, execution conditions, expected results. **Test harness, test data.**
- **Static vs dynamic:** static = no execution (reviews, lint); dynamic = execute (test runs).

## 7. Cost Estimation & Metrics  🎯

- **Lines of Code (LOC/KLOC):** size measure (manual LOC vs function points).
- **Function Points (FP):** measure based on **user-visible functionality** (inputs, outputs, inquiries, files, interfaces) — language-independent.
- **COCOMO (Constructive Cost Model):** effort estimate from **KLOC**:
  - **Basic:** E = a·(KLOC)^b (e.g., organic/semi-detached/embedded modes).
  - **Intermediate / Detailed:** add cost-driver multipliers (product, hardware, personnel, attributes).
  - Effort in **person-months**; schedule via **Rayleigh curve / schedule distribution.**
- **Effort vs schedule:** effort (person-months) ≠ elapsed time; **Brooks's law** ("adding manpower to a late project makes it later").
- **Other metrics:** **CO(n)** complexity, **defect density** (defects/KLOC), **MTBF** (reliability), **McCabe/cyclomatic** complexity.
- **Estimation techniques:** analogous (past projects), parametric (COCOMO/FP), expert judgment (Delphi), bottom-up (per-module).
- **CMM/CMMI:** Capability Maturity Model — process maturity levels 1–5 (Initial → Managed → Defined → Quantitatively Managed → Optimizing).

## 8. SQA & Configuration Management  🎯

- **SQA (Software Quality Assurance):** process-focused — ensure quality via **standards, reviews, audits, process definition**. **QC (Quality Control):** product-focused (testing, defect finding).
- **Reviews (peer):**
  | Review type | Formality |
  |-------------|-----------|
  | **Walkthrough** | informal, presenter-led, team asks questions |
  | **Technical review** | peer evaluation (moderate) |
  | **Inspection** | **most formal**, checklist-driven, trained roles (moderator, author, tester) |
  | Pair programming | 2 devs, 1 screen |
- **Software configuration management (SCM):** manage changes to software artifacts.
  - **Baseline:** a frozen, stable snapshot (milestone) of artifacts.
  - **Version control:** track changes/history (Git, SVN); **branches, merges, tags.**
  - **Change control:** formal process to approve changes (change request → evaluate → approve → implement).
  - **Configuration items:** documents, code, specs under version control.

> 🎯 **CM key terms:** **baseline** (frozen snapshot), **version** (revision), **change control** (approval process), **checkout/commit/merge** (VCS operations).

---

# PART B — OBJECT-ORIENTED ANALYSIS & DESIGN (OOAD)

## 1. OO Fundamentals

Four pillars:
> 🎯 **Encapsulation, Inheritance, Polymorphism, Abstraction** (the 4 pillars of OOP).

- **Encapsulation:** **bundle** data + methods into a class; **hide internals** (private), expose via public interface. (Data hiding + abstraction.)
- **Inheritance:** derived class **inherits** base class properties → **reusability** & "is-a" hierarchy.
- **Polymorphism:** one interface, **many forms** (same operation behaves differently per type) — overloading (compile) + overriding (runtime/virtual).
- **Abstraction:** show **essential** features, hide complexity (abstract classes/interfaces).

- **Object:** instance of a class; has **state** (attributes), **behaviour** (methods), **identity**.
- **Class:** template/blueprint; members (data + methods).
- **Message passing:** objects communicate by sending messages (method calls).
- **Overloading vs overriding:**
  - **Overload** (compile-time): same name, different params (same scope).
  - **Override** (runtime): derived redefines a **virtual** base method (same signature).

## 2. OOD Relationships & Visibility  🎯

> 🎯 **NEC Q47:** "In OOD, **visibility** refers to…" → **the accessibility of class members from other parts of the program** (option b). Governed by public/private/protected.

> 🎯 **NEC Q48:** "How are **relationships between classes** represented when mapping design to code?" → **"through inheritance and implementation of interfaces"** (option a). (Inheritance = generalization; interfaces = "can-do"/realization.)

- **Relationship types (UML associations):**
  | Relationship | Meaning | Notation |
  |--------------|---------|----------|
  | **Inheritance / Generalization** | **is-a** (Dog **is a** Animal) | hollow triangle arrow to parent |
  | **Association** | **has-a/knows-about** (simple link) | plain line |
  | **Aggregation** | **has-a** (weak whole-part; part can exist alone) — e.g., Department–Professor | **hollow diamond** |
  | **Composition** | **part-of** (strong; part can't exist without whole) — e.g., House–Room | **filled diamond** |
  | **Dependency** | **uses-a** (temporary; changes if other changes) | dashed arrow |
  | **Realization** | class **implements an interface** | dashed line + hollow triangle |
- **Visibility (access):** public (+), private (−), protected (#), package (~).

## 3. Reusability & OOD principles  🎯

> 🎯 **NEC Q95:** "Which OOD principle promotes **code reusability**?" → **Inheritance** (option b). Inheritance lets derived classes **reuse** base code (extend without rewriting).

- **SOLID principles** (design guidelines):
  | Letter | Principle | Idea |
  |--------|-----------|------|
  | **S** | **Single Responsibility** | one class = one reason to change (one job) |
  | **O** | **Open/Closed** | open for **extension**, closed for **modification** |
  | **L** | **Liskov Substitution** | subtypes **replaceable** for base types without breaking |
  | **I** | **Interface Segregation** | many **specific** interfaces > one general |
  | **D** | **Dependency Inversion** | depend on **abstractions/interfaces**, not concrete classes |
- **Other OOD principles:** **DRY** (don't repeat), **KISS** (simple), **Separation of Concerns**, **composition over inheritance**, **program to an interface**, **encapsulate what varies**, **Law of Demeter** (talk to friends, not strangers).
- **Reuse mechanisms:** inheritance, composition, interfaces, generics/templates, design patterns, libraries/frameworks.

## 4. UML Diagrams  🎯

> 🎯 **NEC Q94:** "Which UML diagram shows **system functionality from a user's perspective**?" → **Use Case Diagram** (option d). (Use cases capture **what** users/system do — actors & scenarios.)

### Static (structural) vs Dynamic (behavioural)
| Category | Diagrams | Shows |
|----------|----------|-------|
| **Static / Structural** | **Class** 🎯, **Object**, Component, Deployment, (Structure) | structure: classes, attributes, relations |
| **Dynamic / Behavioural** | **Sequence**, **Activity**, **State (StateMachine)**, **Use Case** 🎯, Communication | behaviour over time / interaction |

> 🎯 **Static = Class & Object diagrams** (structure). **Dynamic = Sequence, Activity, State, Use Case** (behaviour/interaction).

- **Class diagram:** classes, attributes, methods, relationships (most used in OOD). **Object diagram:** instance snapshot.
- **Sequence diagram:** message flow **over time** (objects, lifelines). **Activity diagram:** workflow/flowchart (actions, decisions). **State diagram:** states & transitions of an object. **Use case diagram:** actors + use cases (scope of system).
- **UML = Unified Modelling Language** (standard notation for OO design).
- **Analysis vs Design:** **analysis** = *what* the system does (requirements, use cases, domain model); **design** = *how* (classes, architecture, detailed design).

> 🎯 **NEC Q46:** "Purpose of representing **system behaviour** in OOAD?" → **"to understand and model the dynamic aspects of the system"** (option c). Behavioural models (sequence/activity/state/use-case) capture the **dynamic** runtime behaviour.

## 5. Design Patterns (GoF)  🎯

> 🎯 Commonly-tested patterns: **Singleton, Factory, Observer, Strategy.**

| Pattern | Category | Idea |
|---------|----------|------|
| **Singleton** | Creational | **exactly one instance**; global access point (lazy creation) |
| **Factory (Method)** | Creational | **create objects without specifying exact class** (subclass decides) |
| **Observer** | Behavioural | **one-to-many dependency**; notify all dependents on state change (publish/subscribe; event handling) |
| **Strategy** | Behavioural | **define a family of algorithms**, pick one at runtime (interchangeable) |
| Adapter | Structural | convert one interface to another |
| Decorator | Structural | add behaviour dynamically (wrap) |
| Command | Behavioural | encapsulate a request as an object |
| Facade | Structural | simplified interface to a subsystem |
| Proxy | Structural | surrogate/intermediary for another object |
| Iterator | Behavioural | traverse a collection without exposing internals |

- **GoF (Gang of Four) patterns** catalog: 23 patterns in 3 categories — **Creational** (object creation: Singleton, Factory, Abstract Factory, Builder, Prototype), **Structural** (composition: Adapter, Decorator, Facade, Proxy, Composite, Bridge), **Behavioural** (interaction: Observer, Strategy, Command, Iterator, State, Template Method…).
- **Patterns = reusable solutions** to common design problems (not code, but templates).
- **MVC** = Model (data/logic) + View (UI) + Controller (input handling) — an architectural pattern.

## 6. CRC Cards  🎯

- **CRC = Class–Responsibility–Collaborator** cards: lightweight design tool (index cards).
  - **Class:** the object's name.
  - **Responsibility:** what it **does/knows** (its duties).
  - **Collaborator:** other classes it **interacts with** to fulfill responsibilities.
- Used in **design workshops** to brainstorm class assignments & interactions before detailed UML/code.
- Benefits: identify classes, distribute responsibilities, find collaborators; quick & collaborative.

## 7. 🎯 NEC-Favourite Facts (Ch 8) — memorise

1. **Agile = for changing requirements**; **waterfall = fixed requirements**; **spiral = risk-driven**; V-model pairs dev with test phases.
2. **Requirement Engineering = gather + analyse + document requirements** (SRS is the output).
3. **Functional** = what system does; **non-functional** = performance/security/reliability (how well).
4. **LOW coupling preferred; HIGH cohesion preferred** (cohesion types: functional best; coupling: data best).
5. **Reference architecture = reference model mapped to components & data flow** (blueprint).
6. **Implementation level = where the model becomes executable code.**
7. **Beta testing = acceptance testing** (user-side); **alpha = internal**.
8. **White-box:** statement/branch/path coverage (logic). **Black-box:** equivalence class, boundary value (spec).
9. **Regression testing = after fixes, re-verify old functionality.** Integration: top-down (stubs) / bottom-up (drivers).
10. **Verification** = building the product **right** (no exec); **Validation** = building the **right** product (exec/testing).
11. **COCOMO** (effort from KLOC), **function points** (user-visible features), **LOC** (size).
12. **CM:** baseline (frozen snapshot), version, change control; reviews: walkthrough (informal) → inspection (formal).
13. **OOD visibility = accessibility of members;** relationships mapped via **inheritance + interfaces.**
14. **OOD reusability → inheritance;** 4 pillars = encapsulation, inheritance, polymorphism, abstraction.
15. **UML static:** class/object/component/deployment; **dynamic:** sequence, activity, state, **use case** (user-perspective functionality).
16. **SOLID** = SRP, OCP, LSP, ISP, DIP. **Patterns:** singleton (one instance), factory (create), observer (notify many), strategy (swap algorithms).
17. **CRC cards = Class–Responsibility–Collaborator** (lightweight design brainstorming).
