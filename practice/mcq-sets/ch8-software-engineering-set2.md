> Source: https://nec-license.gitbook.io/books/8.-software-engineering-and-object-oriented-analysis-and-design/mcqs/set-2.md
> What: Computer book ch.8 — Software engineering MCQ set 2
> Date: unknown

> For the complete documentation index, see [llms.txt](https://nec-license.gitbook.io/books/llms.txt). Markdown versions of documentation pages are available by appending `.md` to page URLs; this page is available as [Markdown](https://nec-license.gitbook.io/books/8.-software-engineering-and-object-oriented-analysis-and-design/mcqs/set-2.md). Agents can also search and read this documentation through its [MCP server](https://nec-license.gitbook.io/books/~gitbook/mcp).

# set-2

#### 51. ______is non-functional requirements of software?

1. Functionality
2. Performance
3. Supportability
4. All of above

> ⚠️ BROKEN QUESTION — do not memorize the answer. The key is All of above, but functionality is a FUNCTIONAL requirement (what the system does) — only performance and supportability are non-functional. Concept tested: **non-functional requirements = quality attributes (performance, supportability, reliability...); functional requirements = behaviors the system must perform**. Exam tactic: flag in Pass 1; in Pass 2, if forced by the grader pick 4, but answer performance and supportability as the genuinely non-functional ones within 60 seconds.

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of above

**What this question is asking:** Which option is a non-functional requirement of software.

**The one fact/formula you need:** Non-functional requirements are quality attributes — performance, supportability; functionality is functional.

**Steps:**
1. Performance and supportability describe HOW WELL the system behaves — genuinely non-functional.
2. Functionality describes WHAT the system does — a functional requirement, not a non-functional one.
3. The key is All of above, yet functionality does not belong in the set — the question is broken (see the warning note above).

**Trap:** Do not memorize that functionality is non-functional; the true non-functional items here are performance and supportability.

</details>

#### 52. Good software design should exhibit ______.

1. Firmness
2. Commodity
3. Delight
4. All of them

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of them

**What this question is asking:** What good software design should exhibit.

**The one fact/formula you need:** Good design exhibits firmness (reliability), commodity (usability), and delight (user satisfaction).

**Steps:**
1. Firmness means the design is robust and reliable.
2. Commodity means it is usable and useful to its purpose.
3. Delight means it pleases the user beyond bare requirements — all three are key design principles, so option 4.

**Trap:** The three words sound invented, but firmness/commodity/delight are the classic textbook trio for good design.

</details>

#### 53. Choose the best option that is software design principle?

1. Should not suffer from “Tunnel Vision”
2. Not traceable to design model
3. Should not “Reinvent the Wheel”
4. Both (A) and (C)

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Both (A) and (C)

**What this question is asking:** Which options are software design principles.

**The one fact/formula you need:** Design principles include avoiding tunnel vision and not reinventing the wheel (reuse existing solutions).

**Steps:**
1. Avoiding tunnel vision means not focusing too narrowly on one part of the design.
2. Not reinventing the wheel means reusing proven solutions instead of rebuilding them.
3. Option 2 (not traceable to the design model) is a defect, not a principle, so the answer is option 4 (A and C).

**Trap:** Option 2 reads like a principle but describes bad practice — design elements SHOULD be traceable to the design model.

</details>

#### 54. What are the 2 dimension of software design models?

1. Process Dimension and Abstraction
2. Dimension
3. Process Dimension and Interface Dimension
4. Attribute Dimension and Interface Dimension

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Process Dimension and Abstraction

**What this question is asking:** What the two dimensions of software design models are.

**The one fact/formula you need:** Design models have a process dimension and an abstraction dimension.

**Steps:**
1. The process dimension covers how the design is carried out step by step.
2. The abstraction dimension covers the level of detail the design shows.
3. The other pairs are not the standard dimensions, so the answer is option 1.

**Trap:** Interface and attribute options sound technical but are not the two recognized design-model dimensions.

</details>

#### 55. Which of the following is the fundamental S/W design concepts?

1. Abstraction
2. Architecture
3. Both (A) and (B)
4. Low Cohesion and High Coupling

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Both (A) and (B)

**What this question is asking:** Which are fundamental software design concepts.

**The one fact/formula you need:** Abstraction (hiding detail) and architecture (system structure) are fundamental design concepts.

**Steps:**
1. Abstraction simplifies a complex system by exposing only essentials.
2. Architecture defines the overall structure of the system.
3. Low cohesion and high coupling is the anti-goal of design, so the answer is option 3 (A and B).

**Trap:** Option 4 inverts good design — designers aim for HIGH cohesion and LOW coupling.

</details>

#### 56. Software design defines ______.

1. Software design is an activity subjected to constraints
2. Software Design satisfies clients changing requirements
3. Software Design specifies the nature and composition of software product
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** What software design defines.

**The one fact/formula you need:** Software design specifies the nature and composition of the product under constraints and changing client requirements.

**Steps:**
1. Design specifies the nature and composition of the software product.
2. It must satisfy clients' changing requirements.
3. It works under constraints (budget, technology, deadlines) — all listed aspects apply, so option 4.

**Trap:** Options 1 and 2 each sound partial; the textbook defines design by all three at once.

</details>

#### 57. ______solves the Structural design of the software.

1. The specification model following the data flow diagram
2. Specification model is a structure chart showing procedure calling hierarchy and flow of data in and out of procedures
3. Emphasizing only on procedural decomposition
4. Emphasizing Algorithmic or Procedural decomposition

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Specification model is a structure chart showing procedure calling hierarchy and flow of data in and out of procedures

**What this question is asking:** What solves the structural design of the software.

**The one fact/formula you need:** Structural design is expressed as a structure chart: procedure calling hierarchy plus data flow in and out of procedures.

**Steps:**
1. Structural design shows how procedures call each other and what data they exchange.
2. A structure chart captures exactly that hierarchy and data flow.
3. Pure procedural or algorithmic decomposition ignores the data-flow view, so the answer is option 2.

**Trap:** Options 3 and 4 describe algorithmic design — the question asks for STRUCTURAL design, which needs the calling hierarchy plus data flow.

</details>

#### 58. Which one is false?

1. A software design method is an orderly procedure for providing software design solutions
2. A design notation is a symbolic representational system
3. A design heuristic is a rule proceeding guidance, with a guarantee for achieving some end
4. A process is a collection of related tasks that transforms a set of inputs to the set of output

<details>

<summary>Show me the answer</summary>

**Answer:** 3. A design heuristic is a rule proceeding guidance, with a guarantee for achieving some end

**What this question is asking:** Which statement about design vocabulary is false.

**The one fact/formula you need:** A design heuristic gives guidance WITHOUT any guarantee of achieving the end.

**Steps:**
1. A design method is indeed an orderly procedure for design solutions — statement 1 is true.
2. A design notation is a symbolic representational system, and a process transforms inputs to outputs — statements 2 and 4 are true.
3. A heuristic offers guidance but NO guarantee, so the statement claiming a guarantee is false — option 3.

**Trap:** The word guarantee slips past readers — heuristics guide, algorithms guarantee.

</details>

#### 59. Architectural design only meets the system’s functional requirement.

1. True
2. False

<details>

<summary>Show me the answer</summary>

**Answer:** 2. False

**What this question is asking:** Whether architectural design only meets the system's functional requirement.

**The one fact/formula you need:** Architectural design addresses BOTH functional and non-functional requirements.

**Steps:**
1. Architecture defines the system's overall structure and behavior.
2. It must also satisfy quality goals like performance, security, and scalability — non-functional requirements.
3. The word only makes the statement false, so the answer is option 2.

**Trap:** Reading past the word only — architecture is explicitly driven by non-functional concerns too.

</details>

#### 60. A ______view shows the system hardware and how software components are distributed across the processors in the system.

1. Physical
2. Logical
3. Virtual
4. Procedure

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Physical

**What this question is asking:** Which view shows system hardware and how software components are distributed across processors.

**The one fact/formula you need:** The physical view maps software onto hardware and processors.

**Steps:**
1. The physical view focuses on deployment and physical architecture.
2. It shows hardware and the distribution of components across processors.
3. Logical and virtual views deal with software abstractions instead, so the answer is option 1.

**Trap:** Logical view (option 2) shows what the system does, not where its pieces run.

</details>

#### 61. ______is an architectural conflict.

1. Using large-grain components improves performance but reduces maintainability
2. Introducing redundant data improves availability but makes security more difficult
3. Localizing safety-related features usually means more communication so degraded performance
4. All of above options.

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of above options.

**What this question is asking:** Which of these is an architectural conflict.

**The one fact/formula you need:** An architectural conflict is a trade-off: improving one system attribute degrades another.

**Steps:**
1. Large-grain components: better performance but worse maintainability.
2. Redundant data: better availability but harder security.
3. Localized safety features: more communication and degraded performance — all three are trade-offs, so option 4.

**Trap:** Each option alone looks like a benefit; the conflict is the COST attached to each benefit.

</details>

#### 62. ______is not included in Architectural design decisions?

1. Application types
2. System distribution
3. Architectural styles or patterns
4. Testing the system

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Testing the system

**What this question is asking:** Which item is NOT included in architectural design decisions.

**The one fact/formula you need:** Architectural decisions cover application type, system distribution, and architectural styles — not testing.

**Steps:**
1. Application types, system distribution, and architectural styles are all architecture-level decisions.
2. Testing the system belongs to the testing phase.
3. The item not included is testing the system, option 4.

**Trap:** Testing decisions feel architectural because they shape quality goals, but as a phase activity it is excluded here.

</details>

#### 63. Can already established architecture be applied to other products as well?

1. Yes
2. No
3. Might be
4. None of above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Yes

**What this question is asking:** Whether an already established architecture can be applied to other products.

**The one fact/formula you need:** Established architectures are reusable and adaptable across products with similar requirements.

**Steps:**
1. Architecture capture lets proven structures be reused.
2. Products sharing characteristics can adopt the same architecture.
3. The answer is yes, option 1.

**Trap:** Might be (option 3) feels safer, but the textbook point is that reuse of established architecture is a core benefit.

</details>

#### 64. What describes how a set of interacting components can share data?

1. Model-view-controller
2. Debug pattern
3. Shared database or repository pattern
4. Architectural pattern

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Shared database or repository pattern

**What this question is asking:** What describes how a set of interacting components share data.

**The one fact/formula you need:** The shared database or repository pattern centralizes data so components can access it.

**Steps:**
1. Components need a common place to exchange data.
2. The shared database/repository pattern centralizes storage and access.
3. Model-view-controller and debug pattern do not address data sharing, so the answer is option 3.

**Trap:** Architectural pattern (option 4) is too generic — the specific name is the shared database/repository pattern.

</details>

#### 65. ______is a type of Architectural Model.

1. Static structural model
2. Dynamic process model
3. Distribution model
4. All of the mentioned

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the mentioned

**What this question is asking:** Which of these is a type of architectural model.

**The one fact/formula you need:** Architectural models include static structural, dynamic process, and distribution models.

**Steps:**
1. A static structural model shows components and their relationships.
2. A dynamic process model shows behavior over time.
3. Distribution models show deployment across nodes — all are architectural model types, so option 4.

**Trap:** People recognize structural models only; the dynamic and distribution types are equally valid.

</details>

#### 66. The advantage of Explicit Architecture is ______.

1. Stakeholder communication
2. System Analysis
3. Large scale-reuse
4. All of the mentioned

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the mentioned

**What this question is asking:** What the advantage of explicit architecture is.

**The one fact/formula you need:** Explicit architecture aids stakeholder communication, system analysis, and large-scale reuse.

**Steps:**
1. Documented architecture lets stakeholders discuss the system concretely.
2. It supports analysis of the system's properties.
3. It enables large-scale reuse of design knowledge — all benefits apply, so option 4.

**Trap:** Large-scale reuse sounds like a component-engineering benefit, but explicit architecture enables it at design level too.

</details>

#### 67. The architecture and system characteristics is ______.

1. Performance
2. Latency
3. Delay
4. Jitter

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Performance

**What this question is asking:** Which is the key system characteristic associated with architecture (the stem is garbled in the source).

**The one fact/formula you need:** Performance is the key system characteristic of architecture — speed, efficiency, responsiveness.

**Steps:**
1. The stem is garbled, but it asks which characteristic belongs to architecture and system quality.
2. Performance measures how well the system meets its requirements in speed and efficiency.
3. Latency, delay, and jitter are specific timing issues, not the overarching characteristic, so the answer is option 1.

**Trap:** Latency and jitter are sub-aspects of performance — the broad characteristic the key wants is performance.

</details>

#### 68. ______is the system organization styles which is widely used today.

1. A shared data repository style
2. A shared services and servers style
3. An abstract machine or layered style
4. All of them

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of them

**What this question is asking:** Which system organization styles are widely used today.

**The one fact/formula you need:** Widely used organization styles: shared data repository, shared services and servers, abstract machine/layered.

**Steps:**
1. Shared data repositories organize systems around central data.
2. Shared services and servers organize around offered services.
3. Abstract machine/layered styles stack components in layers — all three are common, so option 4.

**Trap:** Each style alone is correct; the trap is picking just one familiar style instead of all of them.

</details>

#### 69. In repository model, Sub-systems making up a system must exchange information so that they work together effectively. This can be done by:

1. Shared data is held in a central database or repository and may be accessed by all sub-systems
2. Each sub-system maintains its own database and passes data explicitly to other sub-systems.
3. Both (A) and (B)
4. None

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Both (A) and (B)

**What this question is asking:** How subsystems in a repository-based system exchange information.

**The one fact/formula you need:** Subsystems can exchange data either through a shared central repository or by explicit passing between their own databases.

**Steps:**
1. Option A describes the classic repository: central shared data accessed by all sub-systems.
2. Option B describes explicit data passing between sub-system databases.
3. Both methods are valid ways to make sub-systems work together, so the answer is option 3.

**Trap:** Option 4 (none) is wrong because both described mechanisms are legitimate.

</details>

#### 70. ______is one of the important characteristics of repository model.

1. Hascle free to share large amounts of data;
2. Sub-systems need not be concerned with how data is produced Centralised management e.g. backup, security, etc.
3. Sharing model is published as the repository schema.
4. All of them

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of them

**What this question is asking:** Which is an important characteristic of the repository model.

**The one fact/formula you need:** Repository model: hassle-free large data sharing, centralized management, and a published sharing model (schema).

**Steps:**
1. Large amounts of data can be shared without hassle.
2. Management tasks like backup and security are centralized.
3. The sharing model is published as the repository schema — all three are characteristics, so option 4.

**Trap:** Centralized management sounds like a drawback (single point of failure), but here it is listed as a characteristic benefit.

</details>

#### 71. ______is the major components of the client server model?

1. A set of servers that offer services to other subsystems such as retrieving content, data management, web contents etc.
2. A set of clients that call on services offered by the servers
3. A network that allows clients to access these services.
4. All of them

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of them

**What this question is asking:** What the major components of the client-server model are.

**The one fact/formula you need:** Client-server = servers offering services, clients calling those services, and a network connecting them.

**Steps:**
1. Servers offer services like content retrieval and data management.
2. Clients call on the services servers offer.
3. A network lets clients reach those services — all three components are essential, so option 4.

**Trap:** The network (option 3) feels like infrastructure rather than a component, but the model counts it as one.

</details>

#### 72. ______is not included in Architectural design decisions?

1. Type of application
2. Distribution of the system
3. Architectural styles
4. Testing the system

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Testing the system

**What this question is asking:** Which item is NOT included in architectural design decisions.

**The one fact/formula you need:** Architectural decisions cover application type, system distribution, and architectural styles — not testing.

**Steps:**
1. Type of application, distribution of the system, and architectural styles are architecture-level decisions.
2. Testing the system is part of the testing phase.
3. The item not included is testing the system, option 4.

**Trap:** This repeats Q62 with reordered options — same reasoning, same answer; watch option positions.

</details>

#### 73. ______is not real-time architectural patterns that are commonly used.

1. Asynchronous communication
2. Observe and React
3. Environmental Control
4. Process Pipeline

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Asynchronous communication

**What this question is asking:** Which is NOT a commonly used real-time architectural pattern.

**The one fact/formula you need:** Real-time patterns per this book: observe and react, environmental control, and process pipeline.

**Steps:**
1. Observe and react, environmental control, and process pipeline are the recognized real-time patterns.
2. Asynchronous communication is a general communication mechanism, not listed among them.
3. The one not included is asynchronous communication, option 1.

**Trap:** Asynchronous sounds very real-time (events, interrupts), but the book's pattern list is the one to memorize.

</details>

#### 74. What kind of investments does organization have in order to make most of by the software architects in their design?

1. Skill full peoples
2. Well known frameworks
3. Software tools
4. All of the mentioned

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the mentioned

**What this question is asking:** What investments an organization makes so software architects can design effectively.

**The one fact/formula you need:** Organizations invest in skilled people, well-known frameworks, and software tools.

**Steps:**
1. Skilled people bring architectural expertise.
2. Well-known frameworks give proven building blocks.
3. Software tools support analysis and documentation — all investments count, so option 4.

**Trap:** Tools-only or people-only answers each capture a third of the investment picture.

</details>

#### 75. Choose the correct option?

1. The input of architectural design process is Milestones
2. The output of architectural design process is Blueprint
3. The input of architectural design process is SRS
4. The output of architectural design process is SAD

<details>

<summary>Show me the answer</summary>

**Answer:** 3. The input of architectural design process is SRS

**What this question is asking:** Which statement about the architectural design process is correct.

**The one fact/formula you need:** The input to architectural design is the SRS; the output is the architecture/SAD.

**Steps:**
1. Milestones are project-management artifacts, not design inputs.
2. The SRS — the requirements document — feeds the architectural design process.
3. Blueprint/SAD is the OUTPUT, so the correct statement about inputs is option 3.

**Trap:** Options 2 and 4 name outputs as if inputs; read the input/output direction of each statement carefully.

</details>

#### 76. ______steps are followed in architectural design process.

1. Analyze SRS
2. Evaluate Candidate Architectures
3. Select architecture and finalize architecture
4. All of the mentioned

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the mentioned

**What this question is asking:** Which steps are followed in the architectural design process.

**The one fact/formula you need:** The process analyzes the SRS, evaluates candidate architectures, then selects and finalizes one.

**Steps:**
1. First, analyze the SRS to extract architectural concerns.
2. Next, evaluate candidate architectures against those concerns.
3. Finally, select and finalize the architecture — all steps apply, so option 4.

**Trap:** Each option alone is a real step; the trap is picking one instead of all of the mentioned.

</details>

#### 77. ______is the content for Software Architecture and Design (SAD)?

1. Product Overview
2. Architectural Models
3. Architectural design rationale
4. All of the mentioned

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the mentioned

**What this question is asking:** What is content of the Software Architecture and Design (SAD) document.

**The one fact/formula you need:** The SAD contains product overview, architectural models, and design rationale.

**Steps:**
1. A product overview orients readers.
2. Architectural models show structure and behavior.
3. Design rationale explains WHY decisions were made — all are SAD content, so option 4.

**Trap:** Rationale feels optional, but explaining decisions is a required part of the SAD.

</details>

#### 78. ______is a feature of CBSE?

1. It increases quality of software
2. CBSE shortens delivery time
3. CBSE increases productivity
4. All of the mentioned

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the mentioned

**What this question is asking:** Which is a feature of component-based software engineering (CBSE).

**The one fact/formula you need:** CBSE reuses pre-built components: higher quality, shorter delivery, higher productivity.

**Steps:**
1. Reused components are already tested, raising quality.
2. Assembly beats writing from scratch, shortening delivery time.
3. Productivity rises because less code is written — all features apply, so option 4.

**Trap:** CBSE can add integration overhead, but the textbook features listed here are quality, speed, and productivity.

</details>

#### 79. A component model defines standards for

1. Properties
2. Methods
3. Mechanisms
4. All of the mentioned

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the mentioned

**What this question is asking:** What a component model defines standards for.

**The one fact/formula you need:** A component model sets standards for properties, methods, and mechanisms of components.

**Steps:**
1. Properties define what a component exposes.
2. Methods define how it is used.
3. Mechanisms define interaction rules — all three are standardized, so option 4.

**Trap:** Methods alone (option 2) feels like the answer, but the model standardizes properties and mechanisms too.

</details>

#### 80. Which of the following is not an example of component technology?

1. EJB
2. COM+
3. .NET
4. None of the mentioned

<details>

<summary>Show me the answer</summary>

**Answer:** 4. None of the mentioned

**What this question is asking:** Which is NOT an example of component technology.

**The one fact/formula you need:** EJB, COM+, and .NET are ALL component technologies.

**Steps:**
1. EJB is Java's component model.
2. COM+ is Microsoft's component architecture.
3. .NET supports components as well — none of the three is excluded, so the answer is option 4.

**Trap:** The question is phrased as a negative, but every named technology qualifies — read carefully before eliminating.

</details>

#### 81. A ______defines a set of standards for components, including interface standards, usage standards, and deployment standards.

1. CBSE
2. CASE Tools
3. Component model
4. Component interfaces

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Component model

**What this question is asking:** What defines a set of standards for components — interface, usage, and deployment standards.

**The one fact/formula you need:** A component model defines interface, usage, and deployment standards.

**Steps:**
1. Interface standards say how components expose services.
2. Usage and deployment standards govern integration and placement.
3. CBSE is the practice; the component model is the standards definition — so the answer is option 3.

**Trap:** CBSE (option 1) is the engineering approach, not the standards document — the component model plays that role.

</details>

#### 82. ______is a Reference Model?

1. It is a division of functionality together with data flow between the pieces
2. It is a description of component types
3. It is standard decomposition of a known problem into parts that cooperatively solve a problem
4. It is a division of functionality together with data flow between the pieces, It is standard decomposition of a known problem into parts that cooperatively solve a problem

<details>

<summary>Show me the answer</summary>

**Answer:** 1. It is a division of functionality together with data flow between the pieces

**What this question is asking:** What a reference model is.

**The one fact/formula you need:** A reference model is a division of functionality together with data flow between the pieces.

**Steps:**
1. A reference model splits functionality into pieces.
2. It shows how data flows between those pieces.
3. Descriptions of component types or problem decompositions are different concepts, so the answer is option 1.

**Trap:** Option 4 merges the reference-model definition with the decomposition definition — the precise single answer is option 1.

</details>

#### 83. ______Reference architecture?

1. It is a reference model in which software components are mapped
2. It provided data flow with comments
3. It provides data flow with pieces
4. It is a reference model mapped onto software components & data flow with comments

<details>

<summary>Show me the answer</summary>

**Answer:** 4. It is a reference model mapped onto software components & data flow with comments

**What this question is asking:** What a reference architecture is.

**The one fact/formula you need:** A reference architecture is a reference model mapped onto software components, with data flow and comments.

**Steps:**
1. Start from the reference model of functionality and data flow.
2. Map it onto concrete software components.
3. Add data flow and comments to complete the blueprint — the full combination is option 4.

**Trap:** Options 1-3 each capture a fragment; the reference architecture is the full mapping plus flow and comments.

</details>

#### 84. ______is incorrect for Reference model, architectural styles and reference architecture?

1. They are not architectures
2. They are useful steps towards an architecture
3. They are set of early design decisions
4. None of the mentioned

<details>

<summary>Show me the answer</summary>

**Answer:** 4. None of the mentioned

**What this question is asking:** Which statement is incorrect about reference models, architectural styles, and reference architectures.

**The one fact/formula you need:** None of the statements is incorrect — these artifacts are useful steps toward a full architecture and represent early design decisions.

**Steps:**
1. They are indeed not full architectures — statement 1 is accurate.
2. They are useful steps toward an architecture and encode early design decisions — statements 2 and 3 are accurate too.
3. Since no statement is incorrect, the answer is option 4 (none of the mentioned).

**Trap:** The double negative (incorrect + none of the mentioned) trips readers — verify each statement's truth first.

</details>

#### 85. Which of the following can be considered regarding client and server?

1. Client and server is an architectural style
2. Client and server may be considered as an architectural style
3. Client and server is not an architectural style
4. None of the mentioned

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Client and server may be considered as an architectural style

**What this question is asking:** Which statement about client-server and architectural styles is correct.

**The one fact/formula you need:** Client-server MAY be considered an architectural style — a widely used distributed-systems pattern.

**Steps:**
1. The style organizes systems as clients requesting services from servers.
2. It is widely used, but classification as a formal style is stated as may be considered.
3. The hedged statement is the correct one, option 2.

**Trap:** Options 1 and 3 state it flatly (is / is not); the textbook's careful wording is may be considered.

</details>

#### 86. Which of the statements truly concludes client and server relation with architectural styles?

1. They are component types and their coordination is described in terms of protocols that server uses to communicate with each of its clients
2. Multiple client cannot exist at an instance
3. Architecture are countless for client and server but their architectural styles are different
4. All of the mentioned

<details>

<summary>Show me the answer</summary>

**Answer:** 1. They are component types and their coordination is described in terms of protocols that server uses to communicate with each of its clients

**What this question is asking:** Which statement truly describes the client-server relation within architectural styles.

**The one fact/formula you need:** Clients and servers are component types coordinated by the protocols servers use to communicate with clients.

**Steps:**
1. Servers and clients are component types in the style.
2. Coordination happens through protocols between the server and each client.
3. Multiple clients CAN exist simultaneously, and the style is well-defined, so options 2-3 are false — the answer is option 1.

**Trap:** Option 2 claims multiple clients cannot exist — plainly false; client-server systems serve many clients at once.

</details>

#### 87. ______is not a design heuristic.

1. Evaluate Last iteration to reduce coupling & improve cohesion
2. Minimize structures with high fan-out
3. Keep scope of effect of a module within scope of control of that module
4. Evaluate interfaces to reduce complexity and improve consistency

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Evaluate Last iteration to reduce coupling & improve cohesion

**What this question is asking:** Which option is NOT a design heuristic.

**The one fact/formula you need:** Recognized heuristics include minimizing high fan-out, keeping effect scope within control scope, and evaluating interfaces.

**Steps:**
1. Minimize structures with high fan-out is a classic heuristic.
2. Keeping a module's scope of effect within its scope of control is another.
3. Evaluating interfaces for complexity and consistency is also a heuristic — evaluating the LAST iteration is not, so the answer is option 1.

**Trap:** Coupling and cohesion language makes option 1 sound heuristic-like, but evaluating the last iteration is not a recognized heuristic.

</details>

#### 88. The architecture is not the operational software. Rather, it is a representation that enables a software engineer to:

1. Analyze the effectiveness of the design in meeting its stated requirements
2. Consider architectural alternatives at stage when making design changes is still relatively easy
3. Reduce the risks associated with the construction of the software
4. All of above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of above

**What this question is asking:** What the architecture representation enables a software engineer to do.

**The one fact/formula you need:** Architecture lets engineers analyze design effectiveness, consider alternatives early, and reduce construction risk.

**Steps:**
1. It shows whether the design meets stated requirements.
2. It allows alternatives to be weighed while changes are still cheap.
3. It reduces risk before construction — all three apply, so option 4.

**Trap:** Architecture is a representation, not the software itself — none of the listed abilities is excluded.

</details>

#### 89. ______term describes testing.

1. Finding incomplete code
2. Evaluating deliverable to find errors
3. SDLC stage of all projects
4. None of the mentioned

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Evaluating deliverable to find errors

**What this question is asking:** Which term describes testing.

**The one fact/formula you need:** Testing = evaluating deliverables to find errors.

**Steps:**
1. Finding incomplete code is an outcome, not the definition.
2. Evaluating deliverables (code, modules, systems) to find errors is the definition.
3. Testing is an SDLC stage in all projects, but the term asked for describes the activity — option 2.

**Trap:** Option 3 is also true-sounding; the question asks which TERM DESCRIBES testing, i.e., its definition.

</details>

#### 90. ______is also known as Cyclomatic complexity.

1. Black box testing
2. White box testing
3. Grey box testing
4. Blue box testing

<details>

<summary>Show me the answer</summary>

**Answer:** 2. White box testing

**What this question is asking:** Which testing approach cyclomatic complexity belongs to.

**The one fact/formula you need:** Cyclomatic complexity is a white box metric counting independent paths through control flow.

**Steps:**
1. Cyclomatic complexity measures the control-flow graph of code.
2. Working with code structure makes it a white box technique.
3. Black, grey, and blue box testing do not use it, so the answer is option 2.

**Trap:** Blue box testing (option 4) is not a real category — pure distractor.

</details>

#### 91. In ______chart, lower and upper limits are present.

1. Run chart
2. Bar chart
3. Pie chart
4. PERT chart

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Run chart

**What this question is asking:** In which chart lower and upper limits are present.

**The one fact/formula you need:** A run chart plots data over time with lower and upper control limits.

**Steps:**
1. A run chart tracks a metric over time.
2. Control limits (lower and upper) mark acceptable ranges.
3. Bar, pie, and PERT charts do not carry such limits, so the answer is option 1.

**Trap:** PERT charts (option 4) have time estimates but no lower/upper control limits.

</details>

#### 92. Maintenance testing is performed using ______.

1. Retesting
2. Integration testing
3. Breadth test and depth test
4. Acceptance testing

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Breadth test and depth test

**What this question is asking:** What maintenance testing is performed using.

**The one fact/formula you need:** Maintenance testing uses breadth testing (whole system, high level) and depth testing (specific areas in detail).

**Steps:**
1. Changes can ripple everywhere, so breadth testing checks the whole system.
2. Closely touched areas need depth testing.
3. Retesting and integration testing are other categories, so the answer is option 3.

**Trap:** Retesting (option 1) sounds right for maintenance, but the book's named techniques are breadth and depth tests.

</details>

#### 93. ______testing is related to the boundary value analysis.

1. White box and black box testing
2. White-box testing
3. Black box testing
4. Grey box testing

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Black box testing

**What this question is asking:** Which testing boundary value analysis is related to.

**The one fact/formula you need:** Boundary value analysis is a black box technique testing input-domain edges.

**Steps:**
1. Boundary value analysis designs tests at input range boundaries.
2. It works from specifications, not code — a black box technique.
3. White box needs internal logic, so the answer is option 3.

**Trap:** Boundaries sound like code paths, but BVA derives tests purely from input specifications — black box.

</details>

#### 94. Functional testing is a ______?

1. Random testing
2. Test level
3. STLC Model
4. Test type

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Test type

**What this question is asking:** What kind of thing functional testing is.

**The one fact/formula you need:** Functional testing is a test TYPE — it verifies behavior against requirements.

**Steps:**
1. Test levels are unit, integration, system — functional testing is not a level.
2. STLC is a lifecycle model, and random testing is a different approach.
3. Functional testing classifies WHAT is tested, making it a test type — option 4.

**Trap:** Test level (option 2) is the confusing pair — levels say WHEN/HOW MUCH, types say WHAT.

</details>

#### 95. What are the different levels of Testing?

1. Integration testing
2. Unit testing
3. System testing
4. All of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the above

**What this question is asking:** Which are levels of testing.

**The one fact/formula you need:** Testing levels include unit, integration, and system testing.

**Steps:**
1. Unit testing checks individual components.
2. Integration testing checks interactions between components.
3. System testing checks the complete system — all are testing levels, so option 4.

**Trap:** Acceptance testing is another level not listed here; among the given options, all three count.

</details>

#### 96. Which of the following is not a part of STLC (Software Testing Life Cycle)?

1. Testing and debugging Planning
2. Requirement Gathering
3. Test Design and deploy
4. Testing closure

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Requirement Gathering

**What this question is asking:** Which item is NOT part of the software testing life cycle (STLC).

**The one fact/formula you need:** STLC covers test planning, test design, execution, and closure; requirement gathering belongs to the SDLC.

**Steps:**
1. Testing and debugging planning, test design and deploy, and testing closure are STLC phases.
2. Requirement gathering is an SDLC activity upstream of testing.
3. The item not part of STLC is requirement gathering, option 2.

**Trap:** Testers analyze requirements as input, but requirement gathering as a phase belongs to development, not STLC.

</details>

#### 97. ______is a Sanity testing.

1. Test specification
2. Test Execution Level
3. Test Implementation Level
4. Test process level

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Test Execution Level

**What this question is asking:** At which level sanity testing sits.

**The one fact/formula you need:** Sanity testing is performed at the test execution level — a quick check after minor changes.

**Steps:**
1. Sanity checks verify core functions still work after small changes.
2. It is a subset of regression testing done during execution.
3. Test specification and implementation levels come before execution, so the answer is option 2.

**Trap:** Sanity feels like a planning artifact, but it is an EXECUTION-level quick check.

</details>

#### 98. Exhaustive testing can be ______.

1. Practically possible
2. Impractical but possible
3. Impractical and impossible
4. Always possible

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Impractical and impossible

**What this question is asking:** What is true about exhaustive testing.

**The one fact/formula you need:** Exhaustive testing — trying all input combinations — is impractical and impossible for real systems.

**Steps:**
1. Input combinations grow astronomically with program size.
2. No realistic time or resources cover every case.
3. So exhaustive testing is impractical and impossible, option 3.

**Trap:** Impractical but possible (option 2) is the tempting middle — for any real system it is impossible, not merely impractical.

</details>

#### 99. Black box testing is only functional testing.

1. True
2. False

<details>

<summary>Show me the answer</summary>

**Answer:** 2. False

**What this question is asking:** Whether black box testing is only functional testing.

**The one fact/formula you need:** Black box testing covers non-functional aspects too — performance, usability, security.

**Steps:**
1. Black box testing checks behavior without seeing code.
2. Usability, performance, and security testing are also black box in nature.
3. The word only makes the statement false, so the answer is option 2.

**Trap:** Black box is strongly associated with functional tests, but it extends to non-functional testing as well.

</details>

#### 100. ______techniques is applied for usability testing.

1. White box
2. Black box
3. Grey box
4. Yellow box

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Black box

**What this question is asking:** Which technique is applied for usability testing.

**The one fact/formula you need:** Usability testing uses black box techniques — user experience without regard to internal code.

**Steps:**
1. Usability testing evaluates the interface from the user's side.
2. Internal structure is irrelevant, so black box applies.
3. White and grey box need code knowledge, and yellow box does not exist — option 2.

**Trap:** Yellow box (option 4) is invented; usability is judged black-box style.

</details>
