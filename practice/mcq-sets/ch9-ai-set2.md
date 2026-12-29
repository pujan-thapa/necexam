> Source: https://nec-license.gitbook.io/books/9.-artificial-intelligence-and-neural-networks/mcqs/set-2.md
> What: Computer book ch.9 — AI/NN MCQ set 2
> Date: unknown

> For the complete documentation index, see [llms.txt](https://nec-license.gitbook.io/books/llms.txt). Markdown versions of documentation pages are available by appending `.md` to page URLs; this page is available as [Markdown](https://nec-license.gitbook.io/books/9.-artificial-intelligence-and-neural-networks/mcqs/set-2.md). Agents can also search and read this documentation through its [MCP server](https://nec-license.gitbook.io/books/~gitbook/mcp).

# set-2

#### 51. If the next state of the environment is completely determined by the current state and the actions of the agent, then the environment is ______.

1. Deterministic
2. Non-Deterministic
3. Random
4. Static

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Deterministic

**What this question is asking:** What the environment is called when the next state is completely determined by the current state and the agent's actions.

**The one fact/formula you need:** Deterministic: next state = f(current state, action), with no randomness.

**Steps:**
1. Full determination by current state plus action leaves no uncertainty.
2. Random and non-deterministic both allow multiple possible outcomes.
3. Static describes time-independence, not outcome certainty — the answer is deterministic, option 1.

**Trap:** Static (option 4) confuses time-independence with outcome-determinism — different axes.

</details>

#### 52. Tic-Tac-Toe game is the example of ______environment.

1. Random
2. Dynamic
3. Deterministic
4. Non-Deterministic

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Deterministic

**What this question is asking:** What kind of environment Tic-Tac-Toe is.

**The one fact/formula you need:** Tic-Tac-Toe: every move's outcome is fully determined by the board state — deterministic.

**Steps:**
1. The board state plus a move fixes the next state exactly.
2. No dice, no hidden information, no chance.
3. The answer is deterministic, option 3.

**Trap:** Random (option 1) tempts skimmers who think games involve chance — Tic-Tac-Toe has none.

</details>

#### 53. Self-driving vehicles are an example of ______AI processes.

1. Non-deterministic/Stochastic
2. Deterministic
3. Fully observable
4. Partially observable

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Non-deterministic/Stochastic

**What this question is asking:** What kind of AI process environment self-driving vehicles exemplify.

**The one fact/formula you need:** Self-driving cars face unpredictable drivers, pedestrians, and weather — stochastic (non-deterministic).

**Steps:**
1. Other road users and weather make outcomes uncertain.
2. The vehicle's sensors also give only partial state information.
3. The environment is non-deterministic/stochastic, option 1.

**Trap:** Fully observable (option 3) is wrong — sensors cannot see everything (occlusions, hidden objects).

</details>

#### 54. In Episodic Environment, Experience is divided into ______of agents perceiving then acting. Action taken in one ______does not affect next one at all.

1. Epochs
2. Episodes
3. Time frames
4. Half

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Episodes

**What this question is asking:** In an episodic environment, what experience is divided into, where each piece's actions do not affect the next.

**The one fact/formula you need:** Episodic environments divide experience into episodes — independent perceive-then-act pieces.

**Steps:**
1. Each episode is a separate perceive-then-act cycle.
2. Actions in one episode have zero effect on the next.
3. The term is episodes, option 2.

**Trap:** Epochs (option 1) is a time-marker word, not the episodic-environment unit.

</details>

#### 55. E-mail sorting system is an example of ______.

1. Episodic Environment
2. Static Environment
3. Non-Deterministic Environment
4. None of above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Episodic Environment

**What this question is asking:** What kind of environment an e-mail sorting system is.

**The one fact/formula you need:** Each e-mail is sorted independently — one episode per e-mail — an episodic environment.

**Steps:**
1. Sorting one e-mail does not influence sorting the next.
2. Every e-mail is a separate, independent episode.
3. The answer is episodic environment, option 1.

**Trap:** Static (option 2) seems right because e-mails do not change the world — the textbook axis here is episode independence.

</details>

#### 56. Chess Game is an example of ______.

1. Episodic Environment
2. Static Environment
3. Non-Episodic Environment
4. None of above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Non-Episodic Environment

**What this question is asking:** What kind of environment a chess game is.

**The one fact/formula you need:** Each chess move changes the board and shapes future moves — non-episodic (sequential).

**Steps:**
1. Moves are connected: today's move constrains tomorrow's options.
2. History matters throughout the game.
3. The environment is non-episodic, option 3.

**Trap:** Static (option 2) is tempting since the board changes only on moves — but chess's defining trait here is move-to-move dependence.

</details>

#### 57. The environment is ______if current decisions affect future decisions, or rely on previous ones.

1. Sequential/Non-Episodic
2. Static
3. Dynamic
4. None of above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Sequential/Non-Episodic

**What this question is asking:** What the environment is called when current decisions affect future ones or rely on previous ones.

**The one fact/formula you need:** Sequential (non-episodic) environments couple present and past decisions.

**Steps:**
1. Decisions that depend on history define sequentiality.
2. Games and planning tasks are classic examples.
3. Static and dynamic describe time, not coupling — the answer is option 1.

**Trap:** Dynamic (option 3) is about external change over time, not about decision history.

</details>

#### 58. If the environment does not change while an agent is acting, then it is ______; otherwise, it is ______.

1. Static, Dynamic
2. Static, Deterministic
3. Dynamic, Static
4. Dynamic, Deterministic

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Static, Dynamic

**What this question is asking:** What to call an environment that does not change while the agent acts, and what to call one that does.

**The one fact/formula you need:** Static = no change during agent action; dynamic = change over time.

**Steps:**
1. No change while acting is the definition of static.
2. Change during deliberation or action is dynamic.
3. The pair is static, dynamic — option 1.

**Trap:** The reversed pair (option 3) is the classic misordering trap.

</details>

#### 59. Consider an example, if we add 2+2=4 this will remain same they will never be change. Which environment is this?

1. Static
2. Dynamic
3. Sequential
4. Deterministic

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Static

**What this question is asking:** What environment type 2+2=4 remaining always the same exemplifies.

**The one fact/formula you need:** A quantity that never changes over time is a static environment.

**Steps:**
1. The equation's truth value never shifts with time or action.
2. Unchanging world state = static.
3. The answer is static, option 1.

**Trap:** Deterministic (option 4) also fits the math, but the stem stresses NEVER CHANGE over time — the static axis.

</details>

#### 60. Consider an example of playing football game, in every action there will be new reaction. Which environment is this?

1. Static
2. Dynamic
3. Sequential
4. Deterministic

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Dynamic

**What this question is asking:** What environment type a football game with a new reaction to every action exemplifies.

**The one fact/formula you need:** Continuous change of state as the game is played is a dynamic environment.

**Steps:**
1. Each action triggers new reactions from the world.
2. The state keeps changing while play continues.
3. The answer is dynamic, option 2.

**Trap:** Sequential (option 3) also applies to games, but the stem highlights reactions CHANGING the state — the dynamic axis.

</details>

#### 61. If there are a limited number of distinct, clearly defined, states of the environment, the environment is ______.

1. Discrete
2. Continuous
3. Static
4. Dynamic

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Discrete

**What this question is asking:** What the environment is called when it has a limited number of distinct, clearly defined states.

**The one fact/formula you need:** Finite, clearly defined states = discrete environment.

**Steps:**
1. Discrete means a finite, countable set of states.
2. Continuous means infinitely varying states.
3. The answer is discrete, option 1.

**Trap:** Static/dynamic options are time axes — the question is about state COUNT, not change.

</details>

#### 62. Consider an example of a game of chess or checkers where there are a set number of moves. Which environment is this?

1. Discrete
2. Continuous
3. Static
4. Dynamic

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Discrete

**What this question is asking:** What environment type chess or checkers with a set number of moves exemplifies.

**The one fact/formula you need:** A finite set of moves and states makes an environment discrete.

**Steps:**
1. Chess has finitely many positions and moves.
2. The game jumps between distinct, countable states.
3. The answer is discrete, option 1.

**Trap:** Dynamic (option 4) is wrong on the count axis — chess states are finite, not continuous.

</details>

#### 63. Signals constantly coming into sensors, actions continually changing is ______environment.

1. Discrete
2. Continuous
3. Static
4. Deterministic

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Continuous

**What this question is asking:** What environment type constantly incoming sensor signals and continually changing actions describe.

**The one fact/formula you need:** Continuously varying signals and actions define a continuous environment.

**Steps:**
1. Signal values vary smoothly rather than in steps.
2. Actions change continually rather than discretely.
3. The answer is continuous, option 2.

**Trap:** Discrete (option 1) is the mirror distractor — the stem says CONSTANTLY/CONTINUALLY, i.e., continuous.

</details>

#### 64. Consider an example, Taxi driving. In which there could be a route from to anywhere to anywhere else. Which environment is this?

1. Discrete
2. Continuous
3. Static
4. Deterministic

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Continuous

**What this question is asking:** What environment type taxi driving with routes from anywhere to anywhere exemplifies.

**The one fact/formula you need:** Infinitely many possible positions and routes = continuous environment.

**Steps:**
1. Locations on a road network vary continuously.
2. No finite set of states covers all routes.
3. The answer is continuous, option 2.

**Trap:** Discrete road maps feel countable, but the stem stresses ANYWHERE to ANYWHERE — unbounded variation.

</details>

#### 65. ______is not Properties of Environment.

1. Discrete / Continuous
2. Static / Dynamic
3. Deterministic / Non-deterministic
4. No agent / Multiple agents

<details>

<summary>Show me the answer</summary>

**Answer:** 4. No agent / Multiple agents

**What this question is asking:** Which option is NOT a property of environment.

**The one fact/formula you need:** Environment properties per this book: discrete/continuous, static/dynamic, deterministic/non-deterministic.

**Steps:**
1. The three listed pairs are the standard environment properties.
2. Agent count is treated as outside the environment's own properties in this book.
3. The answer is no agent / multiple agents, option 4.

**Trap:** Standard AI texts do list multi-agent as an environment property — answer per this book's key and note the tension.

</details>

#### 66. What kind of environment is crossword puzzle?

1. Dynamic
2. Static
3. Semi Dynamic
4. Observable

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Static

**What this question is asking:** What kind of environment a crossword puzzle is.

**The one fact/formula you need:** The puzzle does not change while the solver works — static.

**Steps:**
1. Letters and clues stay fixed during solving.
2. The solver's actions do not alter the puzzle.
3. The answer is static, option 2.

**Trap:** Semi-dynamic (option 3) is not a standard category the puzzle needs — it is flatly static.

</details>

#### 67. ______environment is called as semi dynamic.

1. Environment does not change with the passage of time
2. Agent performance changes
3. Environment does not change with the passage of time, but Agent performance changes
4. Environment will be changed

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Environment does not change with the passage of time, but Agent performance changes

**What this question is asking:** When an environment is called semi-dynamic.

**The one fact/formula you need:** Semi-dynamic: the environment does not change with time, but agent performance changes.

**Steps:**
1. Option 1 describes fully static behavior.
2. Option 2 alone drops the environment half of the definition.
3. The combination — unchanged environment, changing performance — is option 3.

**Trap:** Options 1 and 2 each capture half; the definition needs both halves together.

</details>

#### 68. An agent's sensors give it access to the complete state of the environment at each point in time is ______.

1. Fully observable environment
2. Partially observable environment
3. Stochastic Environment
4. Dynamic Environment

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Fully observable environment

**What this question is asking:** What the environment is called when sensors give access to the complete state at each point in time.

**The one fact/formula you need:** Complete state access at all times = fully observable environment.

**Steps:**
1. Full access means nothing is hidden from the agent.
2. Partial observability would mean gaps in information.
3. Stochastic and dynamic describe other axes — the answer is fully observable, option 1.

**Trap:** Stochastic (option 3) concerns randomness of outcomes, not information access.

</details>

#### 69. Environment can change while agent is thinking is ______.

1. Static Environment
2. Dynamic Environment
3. Deterministic Environment
4. Sequential Environment

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Dynamic Environment

**What this question is asking:** What the environment is called when it can change while the agent is thinking.

**The one fact/formula you need:** Change during the agent's deliberation or action = dynamic environment.

**Steps:**
1. External change during thinking is exactly dynamic's definition.
2. Static would freeze the world during deliberation.
3. The answer is dynamic environment, option 2.

**Trap:** Sequential (option 4) concerns decision history, not world-change during thinking.

</details>

#### 70. Environment does not change with time but, but performance score does is ______.

1. Dynamic Environment
2. Semi-Dynamic Environment
3. Deterministic Environment
4. Sequential Environment

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Semi-Dynamic Environment

**What this question is asking:** What the environment is called when it does not change with time but the performance score does.

**The one fact/formula you need:** Unchanged environment plus changing performance score = semi-dynamic environment.

**Steps:**
1. The world state stays fixed.
2. The score/performance still moves, so it is not fully static.
3. The hybrid label is semi-dynamic, option 2.

**Trap:** Dynamic (option 1) is wrong — nothing in the environment itself changes; only the score moves.

</details>

#### 71. An agent operating by itself in an environment is ______.

1. Single Agent
2. Multi-Agent
3. Intelligent Agent
4. Rational Agent

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Single Agent

**What this question is asking:** What an agent operating by itself in an environment is called.

**The one fact/formula you need:** One agent acting independently = single agent.

**Steps:**
1. Operating by itself excludes interaction with others.
2. Multi-agent systems involve several interacting agents.
3. The answer is single agent, option 1.

**Trap:** Intelligent or rational (options 3-4) describe agent QUALITY, not agent COUNT.

</details>

#### 72. What kind of agent is a Web Crawler?

1. Table-driven agent
2. Utility-based agent
3. Learning agent
4. Intelligent goal-based agent

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Intelligent goal-based agent

**What this question is asking:** What kind of agent a web crawler is.

**The one fact/formula you need:** A web crawler pursues the goal of indexing pages — an intelligent goal-based agent.

**Steps:**
1. Crawlers act toward a clear objective: covering/indexing the web.
2. They use intelligent navigation, not fixed tables.
3. The answer is intelligent goal-based agent, option 4.

**Trap:** Learning agent (option 3) tempts on the adaptivity point, but the defining trait is goal-directedness.

</details>

#### 73. ______is the main task of a problem-solving agent.

1. Solve the given problem and reach to goal
2. To find out which sequence of action will get it to the goal state
3. All of the mentioned
4. None of the mentioned

<details>

<summary>Show me the answer</summary>

**Answer:** 3. All of the mentioned

**What this question is asking:** What the main task of a problem-solving agent is.

**The one fact/formula you need:** A problem-solving agent both reaches the goal and finds the action sequence that gets there.

**Steps:**
1. Reaching the goal state is the outcome.
2. Finding the sequence of actions is the method.
3. Both descriptions apply, so the answer is option 3 (all of the mentioned).

**Trap:** The options are ordered oddly — All of the mentioned is option 3 and None is option 4; read positions carefully.

</details>

#### 74. ______is a process of generating solution from an observed data.

1. Problem generating
2. Problem Solving
3. Problem Identifying
4. None of above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Problem Solving

**What this question is asking:** What the process of generating a solution from observed data is called.

**The one fact/formula you need:** Generating solutions from observed data is problem solving.

**Steps:**
1. Observation feeds the process; a solution comes out.
2. Generating and identifying problems are different activities.
3. The answer is problem solving, option 2.

**Trap:** Problem generating (option 1) creates problems — the stem asks about producing SOLUTIONS.

</details>

#### 75. Problem solving is characterized by ______.

1. A set of goals
2. Set of objects
3. Set of operations
4. All of the mentioned above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of the mentioned above

**What this question is asking:** What problem solving is characterized by.

**The one fact/formula you need:** Problem solving is characterized by a set of goals, a set of objects, and a set of operations.

**Steps:**
1. Goals define what counts as success.
2. Objects are what the operations act upon.
3. Operations transform states toward goals — all three apply, so option 4.

**Trap:** Each single set (options 1-3) is a fragment; the characterization needs all three.

</details>

#### 76. Problem space is an ______space.

1. Virtual
2. Abstract
3. Search
4. None of above

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Abstract

**What this question is asking:** What kind of space the problem space is.

**The one fact/formula you need:** The problem space is an abstract space of states and actions.

**Steps:**
1. It represents the problem abstractly, not physically.
2. Virtual and search describe other roles.
3. The answer is abstract, option 2.

**Trap:** Search space (option 3) is what you explore WITHIN — the problem space itself is the abstract representation.

</details>

#### 77. The solution to the problem space is ______.

1. Combination of operations and objects that achieve the goals.
2. Combination of Abstract space and objects that achieve the goals.
3. Combination of Problem and solution that achieve the goals.
4. Combination of Operation and Abstract space that achieve the goals.

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Combination of operations and objects that achieve the goals.

**What this question is asking:** What the solution to a problem space is.

**The one fact/formula you need:** The solution is a combination of operations and objects that achieves the goals.

**Steps:**
1. Solutions are built from the operations available.
2. They act on objects to reach the goals.
3. The other mixes involve abstract space or problems themselves — the answer is option 1.

**Trap:** Options 2-4 smuggle abstract space or problem into the solution — solutions are concrete operation-object combinations.

</details>

#### 78. Search refers to the search for a ______in a problem space.

1. Problem
2. Solution
3. Idea
4. Knowledge

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Solution

**What this question is asking:** Search refers to searching for what in a problem space.

**The one fact/formula you need:** Search = finding a solution within the problem space.

**Steps:**
1. The agent explores states looking for the goal-reaching path.
2. What is sought is the solution.
3. Problems and ideas are not what search targets — the answer is solution, option 2.

**Trap:** Problem (option 1) is what you START with; the SOLUTION is what you search FOR.

</details>

#### 79. To build a system to solve a particular problem, we need to ______.

1. Define the problem
2. Analyze the problem
3. Isolate and represent task knowledge necessary to solve the problem
4. Choose the best problem-solving technique and apply to the particular problem
5. All of above mentioned

<details>

<summary>Show me the answer</summary>

**Answer:** 5. All of above mentioned

**What this question is asking:** What is needed to build a system that solves a particular problem.

**The one fact/formula you need:** Building a problem-solving system requires defining, analyzing, representing task knowledge, and choosing the best technique.

**Steps:**
1. Define and analyze the problem first.
2. Isolate and represent the necessary task knowledge.
3. Then choose and apply the best problem-solving technique — all steps count, so option 5.

**Trap:** With five options, readers stop at three — all four activities are genuinely required.

</details>

#### 80. A ______is defined by its elements and their relations.

1. Solution
2. Problem
3. Reason
4. Idea

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Problem

**What this question is asking:** What is defined by its elements and their relations.

**The one fact/formula you need:** A problem is defined by its elements and the relations between them.

**Steps:**
1. Elements are the objects and goals involved.
2. Relations constrain how they interact.
3. Solutions and ideas are outputs, not element-relation definitions — the answer is problem, option 2.

**Trap:** Solution (option 1) also involves elements, but the DEFINITION-by-elements-and-relations framing is the problem's.

</details>

#### 81. ______is a representation of element at given moment.

1. State
2. Space
3. Search
4. Problem

<details>

<summary>Show me the answer</summary>

**Answer:** 1. State

**What this question is asking:** What is a representation of elements at a given moment.

**The one fact/formula you need:** A state is a snapshot of the elements at a given moment.

**Steps:**
1. State freezes the configuration at one point in time.
2. Space and search are structures and processes, not snapshots.
3. The answer is state, option 1.

**Trap:** Space (option 2) holds many states; a single moment's representation is one state.

</details>

#### 82. ______is needed for state change.

1. Successor function
2. Compressor function
3. Generalization function
4. Abstract function

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Successor function

**What this question is asking:** What is needed for a state change.

**The one fact/formula you need:** The successor function generates new states by applying actions.

**Steps:**
1. State changes come from actions applied to current states.
2. The successor function computes exactly those new states.
3. The other functions are not real state-transition tools — the answer is successor function, option 1.

**Trap:** Compressor and generalization functions are invented distractors.

</details>

#### 83. A ______is a set of all states, reachable from initial state.

1. Search space
2. State space
3. Problem space
4. None

<details>

<summary>Show me the answer</summary>

**Answer:** 2. State space

**What this question is asking:** What is the set of all states reachable from the initial state.

**The one fact/formula you need:** That set is the state space.

**Steps:**
1. Reachability from the initial state defines the state space.
2. Search space and problem space are related but differently framed terms.
3. The answer is state space, option 2.

**Trap:** Search space (option 1) sounds identical — the book's precise term for reachable states is state space.

</details>

#### 84. The structure of state space is ______and ______.

1. Root node and leaf nodes
2. Tree and Graph
3. Tree and Forest
4. Forest and Graph

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Tree and Graph

**What this question is asking:** What the structure of a state space is.

**The one fact/formula you need:** State spaces are structured as trees and graphs.

**Steps:**
1. Trees capture hierarchical, loop-free structures.
2. Graphs capture shared states and cycles.
3. Roots/leaves and forests are parts or variants, not the pair — the answer is tree and graph, option 2.

**Trap:** Forest (options 3-4) is a collection of trees — the standard pair taught is tree and graph.

</details>

#### 85. ______explores the state space.

1. State process
2. Search process
3. Problem process
4. Successor function

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Search process

**What this question is asking:** What explores the state space.

**The one fact/formula you need:** The search process explores the state space.

**Steps:**
1. Search moves from state to state via actions.
2. Its goal is a path to the goal state.
3. State and problem processes are not standard terms — the answer is search process, option 2.

**Trap:** Successor function (option 4) generates states but does not itself explore — the search process does.

</details>

#### 86. In ______the search explores, all possible path between the initial state and the goal state.

1. Best case
2. Worst case
3. Average case
4. All case

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Worst case

**What this question is asking:** In which case the search explores all possible paths between initial and goal state.

**The one fact/formula you need:** Worst case: without heuristics, every possible path gets explored.

**Steps:**
1. Best and average cases assume favorable or typical conditions.
2. Worst case assumes nothing helps — full exploration.
3. The answer is worst case, option 2.

**Trap:** All case (option 4) sounds like the literal reading, but the textbook term is worst case.

</details>

#### 87. In the state space, a ______is a path from the initial state to the goal state or sometime just the goal state.

1. Problem
2. Solution
3. Search
4. Process

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Solution

**What this question is asking:** In the state space, what is a path from the initial state to the goal state.

**The one fact/formula you need:** That path is the solution.

**Steps:**
1. The path is a sequence of actions from start to goal.
2. Reaching the goal completes the problem.
3. Search and process name activities, not the path — the answer is solution, option 2.

**Trap:** Search (option 3) is the ACTIVITY; the resulting path is the SOLUTION.

</details>

#### 88. A problem consists of description of ______.

1. Current state
2. Action
3. Desired state
4. All of them

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of them

**What this question is asking:** What a problem consists of a description of.

**The one fact/formula you need:** A problem describes the current state, the actions, and the desired state.

**Steps:**
1. The current state is where the agent starts.
2. Available actions define what can be done.
3. The desired state defines success — all three apply, so option 4.

**Trap:** Any single element (options 1-3) is incomplete; a problem formulation needs all three.

</details>

#### 89. What is Initial state + Goal state in Search Terminology?

1. Problem Space
2. Problem Instance
3. Search Space Graph
4. Admissibility

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Problem Instance

**What this question is asking:** What initial state plus goal state is called in search terminology.

**The one fact/formula you need:** A specific initial-plus-goal combination is a problem instance.

**Steps:**
1. The general formulation is the problem; a concrete pairing is an instance.
2. Pinning down initial and goal states makes it specific.
3. Search space and admissibility are different concepts — the answer is problem instance, option 2.

**Trap:** Problem space (option 1) is the general abstract space, not the specific instance.

</details>

#### 90. Which of the following is the process of eliminating the detail from a given state representation?

1. Extraction
2. Exploration
3. Association
4. Abstraction

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Abstraction

**What this question is asking:** What the process of eliminating detail from a state representation is called.

**The one fact/formula you need:** Abstraction removes unneeded detail to simplify the problem.

**Steps:**
1. Dropping details focuses on what matters.
2. Extraction and association are different operations.
3. The answer is abstraction, option 4.

**Trap:** Extraction (option 1) pulls things OUT for use; abstraction REMOVES detail to simplify.

</details>

#### 91. A ______is Deterministic, fully observable, known, discrete in nature.

1. Search space problem
2. State space problem
3. Conformant Problem
4. Contingency Problem

<details>

<summary>Show me the answer</summary>

**Answer:** 2. State space problem

**What this question is asking:** What kind of problem is deterministic, fully observable, known, and discrete.

**The one fact/formula you need:** Per this book, those properties define a state space problem.

**Steps:**
1. All four properties together describe the cleanest problem class.
2. Conformant and contingency problems add uncertainty.
3. The answer is state space problem, option 2.

**Trap:** Search space problem (option 1) is the near-twin distractor — the book's term is state space problem.

</details>

#### 92. A ______is non-observable in nature.

1. Search space problem
2. State space problem
3. Conformant Problem
4. Contingency Problem

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Conformant Problem

**What this question is asking:** What kind of problem is non-observable in nature.

**The one fact/formula you need:** Per this book, a problem the agent cannot observe directly is a conformant problem.

**Steps:**
1. The agent lacks direct state observation.
2. It must act on incomplete information.
3. Contingency adds non-determinism on top — the answer per this book is conformant problem, option 3.

**Trap:** Standard AIMA defines conformant as fully-observable-but-nondeterministic; answer per this book's framing and note the tension.

</details>

#### 93. A ______is non-deterministic and/or partially observable in nature.

1. Search space problem
2. State space problem
3. Conformant Problem
4. Contingency Problem

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Contingency Problem

**What this question is asking:** What kind of problem is non-deterministic and/or partially observable.

**The one fact/formula you need:** Uncertainty in outcomes and/or observation defines a contingency problem.

**Steps:**
1. Non-determinism means actions have uncertain results.
2. Partial observability means hidden information.
3. Either or both force contingency — the answer is contingency problem, option 4.

**Trap:** Conformant (option 3) is the simpler class; the and/or uncertainty marks contingency.

</details>

#### 94. A ______is unknown state space.

1. Exploration problem
2. State space problem
3. Conformant Problem
4. Contingency Problem

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Exploration problem

**What this question is asking:** What kind of problem has an unknown state space.

**The one fact/formula you need:** An unknown state space that the agent must explore and learn is an exploration problem.

**Steps:**
1. Unknown means the agent cannot precompute the space.
2. Exploration and learning happen while acting.
3. The answer is exploration problem, option 1.

**Trap:** State space problem (option 2) presumes the space is known — the stem says UNKNOWN.

</details>

#### 95. ______are the components of well-defined problems.

1. Initial state and available actions given by the successor functions.
2. Goal test
3. Path cost
4. All of above

<details>

<summary>Show me the answer</summary>

**Answer:** 4. All of above

**What this question is asking:** What are the components of a well-defined problem.

**The one fact/formula you need:** A well-defined problem has initial state + successor-defined actions, a goal test, and a path cost.

**Steps:**
1. Initial state and available actions anchor the problem.
2. The goal test decides success.
3. Path cost ranks solutions — all components apply, so option 4.

**Trap:** Goal test alone (option 2) feels like the answer, but path cost and actions are equally required.

</details>

#### 96. Search algorithm are commonly evaluated in terms of:

1. Completeness, Time Complexity, Space Complexity, Optimality
2. Preparedness, Time Complexity, Space Complexity, Admissibility
3. Completeness, Constant Complexity, Logarithmic Complexity, Optimality
4. Preparedness, Time Complexity, Quadratic Complexity, Admissibility

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Completeness, Time Complexity, Space Complexity, Optimality

**What this question is asking:** In what terms search algorithms are commonly evaluated.

**The one fact/formula you need:** The four criteria: completeness, time complexity, space complexity, optimality.

**Steps:**
1. Completeness: does it find a solution when one exists.
2. Time and space complexity measure cost.
3. Optimality: is the found solution best — the standard quartet is option 1.

**Trap:** Preparedness and admissibility appear in distractors; admissibility is a heuristic property, not one of the four evaluation criteria.

</details>

#### 97. ______and ______complexity is measured in terms of:

b- max branching factor of the search tree\
d- depth of the least-cost solution\
m- maximum depth of the search tree

1. Time, Space Complexity
2. Constant, Logarithmic Complexity
3. Time, Quadratic Complexity
4. Space, Logarithmic Complexity

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Time, Space Complexity

**What this question is asking:** Which complexities are measured in terms of b (branching factor), d (least-cost solution depth), and m (max tree depth).

**The one fact/formula you need:** Time and space complexity are the ones expressed via b, d, and m.

**Steps:**
1. b, d, m are the standard parameters of search analysis.
2. Time complexity counts nodes expanded; space counts nodes stored.
3. Constant, logarithmic, and quadratic are specific growth rates, not the measured quantities — the answer is time and space complexity, option 1.

**Trap:** Logarithmic/quadratic options name growth classes; the question asks WHICH complexities use b, d, m.

</details>

#### 98. A ______is a searching technique that has no additional information about the distance from the current state to the goal.

1. Informed Search
2. Uninformed Search
3. Random Search
4. Binary Search

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Uninformed Search

**What this question is asking:** What searching technique has no additional information about distance from the current state to the goal.

**The one fact/formula you need:** Uninformed search (BFS, DFS) explores blindly — no goal-distance information.

**Steps:**
1. No distance information means blind exploration.
2. BFS and DFS are uninformed examples.
3. Informed search uses heuristics — the opposite — so the answer is option 2.

**Trap:** Random and binary search (options 3-4) are not the state-space category names the book uses.

</details>

#### 99. A ______is a searching technique that has additional information about the estimate distance from the current state to the goal.

1. Informed Search
2. Uninformed Search
3. Random Search
4. Binary Search

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Informed Search

**What this question is asking:** What searching technique has additional information about the estimated distance from the current state to the goal.

**The one fact/formula you need:** Informed search (e.g., A*) uses heuristics estimating goal distance.

**Steps:**
1. Heuristics guide the search toward the goal.
2. Estimated distances make exploration efficient.
3. The answer is informed search, option 1.

**Trap:** Same option list as Q98 flipped — double-check which direction (no information vs additional information) the stem asks.

</details>

#### 100. ______search uses knowledge to find out the steps to the solutions

1. Informed Search
2. Uninformed Search
3. Random Search
4. Binary Search

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Informed Search

**What this question is asking:** Which search uses knowledge to find out the steps to the solution.

**The one fact/formula you need:** Informed search uses knowledge (heuristics) to find solution steps efficiently.

**Steps:**
1. Knowledge here means heuristic estimates.
2. That knowledge yields the steps to the solution.
3. Uninformed search has no such knowledge — the answer is informed search, option 1.

**Trap:** This repeats Q99 in different words — the knowledge keyword is the giveaway both times.

</details>

1. 10 expanded nodes are: S, A, D, E, G, C, E, B, C, G
2. 10 expanded nodes are: S, S, B, E, D, C, A, B, C, G
3. 10 expanded nodes are: S, S, D, G, A, S, B, C, E, G
4. 10 expanded nodes are: S, S, A, B, C, S, A, D, E, G

> ⚠️ BROKEN QUESTION — do not memorize the answer. The stem and figure were lost from the source (NEC book figure-based iterative deepening search question); only the options and key remain, so the question cannot be verified or learned from. Concept tested: **iterative deepening search = DFS with increasing depth limits; node expansion order depends on the (missing) graph**. Exam tactic: flag in Pass 1; in Pass 2, skip within 60 seconds.

<details>

<summary>Show me the answer</summary>

**Answer:** 4. 10 expanded nodes are: S, S, A, B, C, S, A, D, E, G

**What this question is asking:** The question text for this block is missing (a figure-based iterative deepening search question lost its stem and figure in the source).

**The one fact/formula you need:** Iterative deepening search = DFS with increasing depth limits; expansion order depends on the missing graph.

**Steps:**
1. Only the four options and the key remain — the stem and figure were lost, so the question cannot be verified or learned from.
2. The key is option 4, listing an expansion order for iterative deepening, but nothing here can be independently checked.
3. Do not memorize this block.

**Trap:** With no stem or figure there is nothing to reason from — skip rather than guess.

</details>
