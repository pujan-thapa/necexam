# 14 — Artificial Intelligence & Neural Networks  (Syllabus Ch 9) 🟡  *(Day 6 morning, part 1)*

> Covers: AI basics & history, Turing test, agents (PEAS), search (uninformed/informed), knowledge representation, expert systems, ML (terms + algorithms), neural nets (neuron, perceptron, MLP, backprop, CNN/RNN), NLP, AI limits & ethics.
> 🔴 = high-yield fact. 🎯 = NEC-favourite fact (appeared in official model paper). ⚡ = exam-trick one-liner.
> 🟡 **MEDIUM priority — concepts & memorisation. NO derivations: the exam tests recognition of definitions, tables, and one-liners, not maths.**

---

## 🟡 TOP 10 MOST-TESTED FACTS IN THIS CHAPTER (memorise first!)

If you learn nothing else, learn these 10 — they are the highest-frequency MCQ facts in AI/NN:

1. **Turing test (imitation game):** a machine is judged intelligent if a human interrogator (TEXT only) **cannot reliably distinguish** its answers from a human's. Tests **behaviour**, not internals.
2. **AI ⊃ ML ⊃ DL (nesting):** deep learning is a subset of machine learning, which is a subset of AI. History one-liners: **Turing 1950** (computing machinery + imitation game), **Dartmouth conference 1956** (the term "AI" was coined), **expert-systems era 1970s–80s**, **deep-learning revival 2010s** (GPUs + big data).
3. **BFS = complete & optimal for unit cost** 🎯 (NEC Q50); **DFS = incomplete** (can loop forever), low memory; **IDS = BFS optimality + DFS memory** (best of both).
4. **A\*: f(n) = g(n) + h(n)** — optimal & complete if **h is admissible** (never overestimates the true cost). ⚡ **A\* = Dijkstra + Greedy Best-First** 🎯 (Q97).
5. **Hill climbing** = greedy "always move to the best neighbour" → gets stuck at **local maxima / plateaus / ridges**; escape = **random restart / simulated annealing**. Memory O(1).
6. **Expert system = Knowledge Base + Inference Engine** (+ explanation facility, user interface). Rule-based **IF–THEN** knowledge; classic example: **MYCIN** (medical diagnosis).
7. **FOPL symbols:** **¬ = negation** 🎯 (Q98), **∀ = for all, ∃ = there exists**; **resolution proves satisfiability/unsatisfiability** by refutation → empty clause 🎯 (Q51).
8. **Learning types 🎯:** **supervised = labelled data** (classification/regression), **unsupervised = unlabelled** (clustering — hierarchical → **dendrogram** 🎯 Q34), **reinforcement = reward/penalty** (trial & error).
9. **Single-layer perceptron CANNOT learn XOR** (not linearly separable) → fix = **multi-layer perceptron (MLP)** with hidden layers + non-linear activation.
10. **Backpropagation: error flows BACKWARD; weights update by gradient descent** (w ← w − η·∂Error/∂w). **Learning rate too low → converges very slowly** 🎯 (Q100); too high → diverges. **RNN = sequential data** 🎯 (Q54); **CNN = images/computer vision** 🎯 (Q96).

---

## 1. Artificial Intelligence — Basics

**What is this, really?** AI is the art of making machines do things that *normally need a human brain*: recognise speech, see a photo and name the object, play chess, diagnose an illness. Two philosophies have always fought over HOW: write human rules by hand ("symbolic"), or let the machine learn rules from examples ("statistical"). Modern AI is almost entirely the second style.

- **AI:** making machines **intelligent** — performing tasks that normally require human intelligence (reasoning, learning, perception, problem-solving).
- **Definitions:** "the study/branch of science concerned with making **intelligent** agents"; "study of **intelligent behaviour** in machines."
- **Strong AI:** machines with **real consciousness/intelligence** (can truly think). **Weak AI:** machines **simulate** intelligence for specific tasks (no consciousness) — what exists today.
- **AI effects/goals:** automate reasoning, handle uncertainty, learn from data, perceive (vision/speech).

### The nesting picture 🔴 — AI ⊃ ML ⊃ DL

```
┌───────────────────────────────── AI ──────────────────────────────────┐
│  any technique that makes machines act intelligently                   │
│  ┌─────────────────────── ML (learning from data) ───────────────┐    │
│  │  machine improves by LEARNING patterns from examples           │    │
│  │  ┌──────────── DEEP LEARNING (many-layer neural nets) ────┐   │    │
│  │  │  ML built on neural networks with MANY hidden layers   │   │    │
│  │  └───────────────────────────────────────────────────────┘   │    │
│  └───────────────────────────────────────────────────────────────┘    │
└────────────────────────────────────────────────────────────────────────┘
```

⚡ One-liner: **"Every DL model is ML; every ML model is AI — but not vice versa."** If an MCQ asks "X is a subset of ___?" answer **AI** (the biggest box).

- **Turing Test (Imitation Game):**

> 🎯 **Turing test:** a machine is judged **intelligent** if a human interrogator **cannot reliably distinguish** its responses from a human's (via text only). Pass = machine's answers are indistinguishable from a human. (Tests **behaviour**, not internals.)

- **AI subfields:** expert systems, ML, deep learning, NLP, computer vision, robotics, search/planning, knowledge representation, fuzzy logic.
- **Approaches:** symbolic (rule-based, logic) vs **sub-symbolic/statistical** (ML/NN, data-driven).
- **AI history one-liners 🔴:** **1950 Turing** — "Computing Machinery and Intelligence" + imitation game → *can machines think?*. **1956 Dartmouth conference** — John McCarthy coins the term **"Artificial Intelligence"** → birth year. **1970s–80s expert systems era** — rule-based systems (MYCIN etc.) → the first commercial boom. **2010s deep-learning revival** — GPUs + big data + multi-layer nets → today's AI.
- **Turing-complete / computability** links to Theory of Computation (Ch 6, notes/11).

## 2. Intelligent Agents  🎯

**What is this, really?** An agent is anything that *senses the world and acts on it* to reach a goal — a robot, a thermostat, a chatbot, a self-driving car. To define any agent you fill four boxes: how it's judged, where it lives, how it acts, how it senses.

- **Agent:** anything that **perceives** its **environment** through **sensors** and acts through **actuators** to achieve **goals**.
- **Agent function:** maps percept sequence → action. **Agent program:** implements the function.

> 🎯 **PEAS** (define an agent): **P**erformance measure, **E**nvironment, **A**ctuators, **S**ensors.
> - **Performance measure:** how success is judged (goal criteria).
> - **Environment:** where the agent operates (task environment).
> - **Actuators:** how it acts (outputs).
> - **Sensors:** how it perceives (inputs).
> *Example (self-driving car):* P = safety/efficiency; E = roads/traffic; A = steering/brakes; S = cameras/LIDAR.

⚡ **PEAS = "How well, Where, How it acts, How it sees."** NEC gives a scenario and asks which PEAS slot something belongs to.

### Agent types (increasing complexity)
> 🎯 **Agent hierarchy:** **simple-reflex → model-based → goal-based → utility-based** (each adds capability).

| Agent type | Uses | Notes |
|------------|------|-------|
| **Simple-reflex** | current percept → action (condition/action rules) | no memory; can be bad (ignores history) |
| **Model-based** | keeps an **internal model** of the world (partially observable) | tracks unobserved aspects |
| **Goal-based** | chooses actions to **reach goals** (search/planning) | considers future |
| **Utility-based** | maximizes a **utility/expectation** (best outcome, not just goal) | handles trade-offs/uncertainty |

- **Rational agent:** one that **maximizes expected performance** (does the "right" thing given percept & knowledge).
- **Autonomy:** act without external intervention; **reactivity:** respond quickly; **pro-activeness:** initiative (goal-directed); **social ability:** interact with others.

### Environment properties  🎯
> 🎯 **NEC Q49:** "In which type of environment is the **next state completely determined by the current state and the action taken**?" → **Deterministic environment** (option b).

| Property | Meaning |
|----------|---------|
| **Fully vs partially observable** | can the agent see the whole state? ( chess = full; poker = partial) |
| **Deterministic vs stochastic** 🎯 | **deterministic** = next state = f(current state, action) (no randomness); stochastic = probabilistic |
| **Episodic vs sequential** | episodes (independent) vs long sequences (current action matters long-term) |
| **Static vs dynamic** | does the world change while the agent deliberates? (static = no; dynamic = yes) |
| **Discrete vs continuous** | finite states vs continuous |
| **Multi-agent vs single** | one agent vs several interacting |

- **Task environments:** vacuum-cleaner, maze, game (chess), Wumpus World, navigation, robot.

## 3. Search Algorithms  🎯

**What is this, really?** Solving a problem = walking through a **state space**: every possible situation ("state") is a dot, every allowed move is an arrow. Start dot, goal dot, find a path. The whole chapter of search is just: *which walking strategy finds the goal fastest, and is it guaranteed (complete) to give the best path (optimal)?*

Solving = searching a **state space** (states, initial state, goals, actions, path cost).

### Uninformed (blind) search — no heuristic
| Algorithm | Complete? | Optimal? | Time | Space | Notes |
|-----------|-----------|----------|------|-------|-------|
| **BFS** | ✅ **complete** | ✅ **optimal (unit cost)** 🎯 | O(b^d) | O(b^d) | queue; level-by-level |
| **DFS** | ❌ **incomplete** (can loop/∞ depth) | ❌ not optimal | O(b^m) | **O(b·m)** (low) | stack/recursion; goes deep |
| **Uniform-Cost (UCS)** | ✅ | ✅ **optimal** (any cost) | high | high | expands **lowest path cost** (priority queue); like Dijkstra |
| **Depth-Limited** | ❌ (if depth<optimal) | ❌ | O(b^l) | O(b·l) | DFS + depth cap |
| **Iterative Deepening (IDS)** | ✅ | ✅ **optimal (unit cost)** | O(b^d) | **O(b·d)** (low!) | repeated DFS with increasing limits → **BFS optimality + DFS memory** |
| **Bidirectional** | ✅ | ✅ | ~O(b^{d/2}) | | search from both ends |

> 🎯 **NEC Q50:** "Which search **guaranteed to find the optimal solution assuming no path costs**?" → **BFS** (option b). With **unit (equal) edge costs**, BFS finds the **shortest path** → optimal & complete. (DFS is incomplete & non-optimal; hill climbing/A* need heuristics.)

⚡ **Queue = BFS, Stack = DFS** — the data structure IS the algorithm's personality. BFS explores ring by ring (never misses a shallower goal); DFS dives to the bottom first (fast on deep goals, can fall in an infinite hole).

- **b** = branching factor, **d** = solution depth, **m** = max depth.
- **BFS:** uses a **queue**; explores breadth-first → shallowest goal first → optimal for **unit costs**; memory-heavy.
- **DFS:** uses a **stack**; deep path first; **not complete** (infinite depth/cycles) & **not optimal**; memory-light.
- **UCS:** priority queue on **g(n)** (path cost) → optimal for **non-uniform** costs (generalises Dijkstra).
- **IDS:** best of both — **iterative deepening** (limit 1, 2, 3, …): finds shallow goal, **optimal (unit cost)**, **linear memory** (O(b^d)); slight re-expansion overhead.

### Informed (heuristic) search — uses h(n)

**What is this, really?** Blind search wastes time. A **heuristic** h(n) is a *smart guess*: "how far is state n from the goal?" (e.g., straight-line distance on a map, misplaced tiles in a puzzle). Use ONLY the guess (Greedy) and you're fast but can be wrong; use guess + actual cost walked so far (A*) and you keep the guarantee.

> 🎯 **A\*:** **f(n) = g(n) + h(n)**, where **g(n)** = cost from start to n, **h(n)** = heuristic estimate of n → goal. **Optimal & complete if h is ADMISSIBLE** (never overestimates: h(n) ≤ true cost to goal) and consistent.

⚡ **g = "how far I've walked", h = "how far I still have to go (my guess)". f = the total estimate. A* always expands the node with the smallest f.**

**Worked mini-example (A* intuition):** maze, start → goal. Node n is 5 steps from start (g = 5) and the heuristic says 3 more steps (h = 3, and truth is 4 — so h UNDERestimates = admissible ✔). f(n) = 5 + 3 = **8**. A neighbour m has g = 4, h = 5 (truth 6, again under) → f(m) = 9. A* explores **n first** (f = 8 < 9). If h had lied upward (h = 9 > truth), A* could be fooled into skipping the true best path → that's why admissibility matters.

> 🎯 **NEC Q97:** "**A\* search combines the features of…**" → **"Dijkstra's Algorithm and Greedy Best-First Search"** (option b). A* = Dijkstra (uses g, guarantees optimal) + Greedy Best-First (uses h, directs toward goal). f = g + h blends both.

| Algorithm | f(n) | Optimal? | Complete? | Notes |
|-----------|------|----------|-----------|-------|
| **Greedy Best-First** | **f = h(n)** | ❌ not optimal | ❌ can be incomplete | fastest; follows heuristic only |
| **A\*** | **f = g + h** 🎯 | ✅ **if h admissible** | ✅ | optimal & complete; expands fewest nodes (good h) |
| **Hill climbing** | (current value) | ❌ | ❌ | local-optima / plateau / ridge traps; memory O(1) |
| **Beam search** | (h) | ❌ | ❌ | keep only **best k** nodes (beam width) — bounded memory, incomplete |
| **A* variants** | | | | IDA* (iterative deepening A*), SMA* |

> **Trap:** **hill climbing's famous failure = LOCAL MAXIMA.** It climbs until every neighbour is worse — but that peak may be a small hill, not the summit. It also stalls on **plateaus** (all neighbours equal) and **ridges**. Fixes: **random restart** (try again from elsewhere), **simulated annealing** (allow occasional worse moves). ⚡ MCQ phrasing: "hill climbing is stuck because the search space has ___" → **local maxima**.

- **Heuristic (h):** estimated cost to goal (e.g., Manhattan distance in 8-puzzle, straight-line in maps). **Admissible** = never overestimates → A* optimal. **Consistent/monotone** = h satisfies triangle inequality → A* optimal without reopening.
- **Hill climbing:** greedy, move to best neighbour; stuck at **local maxima**, flat **plateaus**, **ridges**. **Random-restart / simulated annealing** escape.
- **Beam search:** like BFS but keeps only **top-k** (beam width) candidates → memory-bounded, not optimal/complete.
- **Game trees:** **minimax** (adversarial, 2-player) + **alpha-beta pruning** (cut branches that can't affect the decision) → search game trees efficiently.
- **Local search / metaheuristics:** simulated annealing, genetic algorithms, hill climbing (for large/optimisation spaces).

## 4. Knowledge Representation & Reasoning  🎯

**What is this, really?** To make a machine *reason*, you must first *write down what it knows*. Knowledge representation = the language you store facts in (rules, graphs, frames) + the engine that derives NEW facts from OLD ones (inference). Two classic languages: whole-sentence true/false statements (propositional), or statements about objects with variables and quantifiers (predicate).

- **Knowledge Representation (KR):** encode facts/knowledge so machines can **reason** with it.
- **Propositional logic:** statements that are **true/false**; connectives **¬ (negation), ∧ (AND), ∨ (OR), → (implies), ↔ (iff)**. No variables/quantifiers. ⚡ One-liner: **propositional = whole sentences, black-and-white true/false** ("it rains" is T or F).
- **First-Order Predicate Logic (FOL/FOPL):** adds **variables, quantifiers, predicates, functions** → richer. ⚡ One-liner: **predicate logic talks ABOUT objects** — "∀x Human(x) → Mortal(x)" = "every x that is human is mortal". Quantifiers let you say *all* and *some*.
  - **Quantifiers:** **∀ (for all / universal)**, **∃ (there exists / existential)**.
  - **Predicates:** e.g., `Human(Socrates)`, `∀x Human(x)→Mortal(x)`.

> 🎯 **NEC Q98:** "Which symbol is used for **negation** in FOPL?" → **¬** (option c). (∧ = AND, ∨ = OR, → = implication, ↔ = biconditional, ∀/∃ = quantifiers.)

⚡ **Symbol drill: ¬ NOT, ∧ AND, ∨ OR, → if-then, ↔ exactly-when, ∀ ALL, ∃ SOME.** "Break the bar, change the sign" is De Morgan (Ch 2); here just memorise the 7.

- **Knowledge structures:**
  | Structure | Idea |
  |-----------|------|
  | **Semantic nets** | **graph**: nodes = concepts, edges = relationships (is-a, has-a); inheritance |
  | **Frames** | **slots + values** (structured objects with default/inherited values); hierarchical |
  | **Scripts** | sequenced frames for stereotyped situations (e.g., "restaurant" script) |
  | **Ontology** | shared vocabulary of concepts & relations in a domain |
  | **Production rules** | IF–THEN rules (expert systems) |
- **Inference / reasoning:** deriving new conclusions from stored knowledge.
  - **Forward chaining:** data → apply rules → derive conclusions (data-driven). ⚡ *Start with facts, push forward.*
  - **Backward chaining:** goal → work backwards to find supporting facts (goal-driven). ⚡ *Start with the question, pull evidence backward.*
  - **Resolution:** refutation-based inference (prove by contradiction: negate goal, derive empty clause).
  - **Unification:** match variables to terms (for resolution).

> 🎯 **NEC Q51:** "The main goal of the **resolution algorithm** in inference is…" → **"to prove the satisfiability or unsatisfiability of a given set of logical statements"** (option c). Resolution is **refutation-complete**: to prove G, add **¬G** to the KB and resolve until a **contradiction (empty clause)** → G is proven.

⚡ **Resolution one-liner:** "To prove G, assume ¬G; if that leads to CONTRADICTION (empty clause), G must be true." Proof by contradiction, mechanically.

- **Monotonic vs non-monotonic reasoning:** monotonic (facts only added); **non-monotonic** (conclusions can be **retracted** with new info — default/circumscription logic; handles exceptions). ⚡ Example: default "birds fly" — then a penguin arrives and the conclusion is RETRACTED (non-monotonic).
- **Uncertainty:** **probability/Bayes' theorem**, **fuzzy logic** (degrees of truth), **belief networks**, **Dempster-Shafer**.
- **Fuzziness one-liner 🔴:** crisp logic = strictly TRUE (1) or FALSE (0); **fuzzy logic = a degree of membership between 0 and 1**. "Tall" is 0.7-true for a 1.75 m person, 0.2-true for 1.5 m. Use when data is **imprecise/ambiguous** ("hot day", "near the edge").

## 5. Expert Systems  🎯

**What is this, really?** An expert system is a program that packages one human expert's rules into a machine so anyone can get expert-level answers in a narrow domain. It has exactly two brains: the **knowledge base** (the rules a human expert wrote down) and the **inference engine** (the machine logic that fires those rules at your facts).

- **Expert system:** AI program emulating a **human expert's** decision-making in a narrow domain (e.g., medical diagnosis **MYCIN**-style, fault diagnosis).
- **Components:**
  > 🎯 **Expert system = Knowledge Base (KB) + Inference Engine** (+ user interface, explanation facility, knowledge-acquisition module).
  - **Knowledge Base:** domain facts & rules (IF–THEN, heuristics).
  - **Inference Engine:** applies rules to KB to derive conclusions (forward/backward chaining).
  - **Explanation facility:** explains *why* (answers "how/why").
  - **User interface:** interaction.
- ⚡ **The exam's two-word answer: "Knowledge Base + Inference Engine."** Everything else (explanation facility, UI, acquisition) is extra credit in the options.
- **Rule-based:** knowledge as **IF condition THEN action** rules. **Forward** (data→conclusion) vs **backward** (goal→facts) chaining.
- **Advantages:** availability, consistency, cheap, explainable, fast. **Limitations:** narrow domain, no common sense, brittle, hard to acquire/maintain KB.
- **Knowledge acquisition:** extracting rules from experts (bottleneck). ⚡ The hard part is not the engine — it's *getting the rules out of the expert's head*.
- **MYCIN one-liner:** MYCIN = the classic medical-diagnosis expert system (blood-infection diagnosis, 1970s) — the textbook example behind "expert system" MCQs.

## 6. Machine Learning  🎯

**What is this, really?** Classical programming: *you* write the rules, computer follows them. ML flips it: computer sees examples, *it* writes the rules (parameters). "Learning" = slowly adjusting internal numbers until the machine's answers match good answers. Everything below is about WHO gives the feedback: labels (supervised), none (unsupervised), or rewards (reinforcement).

- **ML:** machines **learn from data** (improve performance on a task without being explicitly programmed).

### 🎯 Learning types — the exam-favourite table (memorise verbatim)

> 🎯 **ML types: Supervised, Unsupervised, Reinforcement** (+ semi-supervised, self-supervised).

| Type | Data | Task | Examples | Feedback |
|------|------|------|----------|----------|
| **Supervised** | **labelled** (input+output) | learn mapping | **classification** (discrete labels), **regression** (continuous) | "the answer is X" |
| **Unsupervised** | **unlabelled** | find structure | **clustering**, association, dimensionality reduction | none — find groups yourself |
| **Reinforcement** | reward/penalty signals | learn via **trial & error** | game playing, robotics (RL, Q-learning) | "that move was good/bad" |

⚡ **One-line discrimination:** **labels given = supervised; no labels = unsupervised; reward signal = reinforcement.** NEC gives a scenario ("sorting customer emails into spam/ham using 10,000 pre-marked emails") → supervised; ("grouping customers by behaviour with no labels") → unsupervised; ("teaching a robot to walk by rewarding successes") → reinforcement.

### ML vocabulary 🔴 — the terms MCQs use

- **Feature** = an INPUT clue the model reads (size, colour, hour-of-day). **Label** = the TARGET answer you want predicted (cat/dog, price). ⚡ "Feed features, predict labels."
- **Epoch** = **ONE FULL PASS** through the entire training dataset 🎯. **Iteration/batch** = one update on a subset. **Batch** = how many examples are processed before one weight update (full-batch vs mini-batch vs one-at-a-time/stochastic).
- **Train/validation/test split:** train (learn), validate (tune), test (evaluate honestly). **Cross-validation** (k-fold) → robust estimate. ⚡ The test set is the *exam the model never saw* — scoring on it is the only honest result.
- **Overfitting intuition 🔴 (memorise the analogy):** a student who **memorises** the answers to last year's papers scores 100% on those papers but FAILS the new exam. That's overfitting: the model **memorised noise** in training data instead of learning the pattern → **excellent on train, POOR on test**. Fix: **regularization, more data, cross-validation, simpler model, dropout, early stopping.** Underfitting = the student who never studied: **poor on BOTH** train and test (too simple). Fix: more features/complexity.
- **Feature engineering/selection**, **normalization**, **data leakage** (avoid).

- **Classification:** predict **discrete** class (spam/not-spam, digit 0–9). **Regression:** predict **continuous** value (price, temperature). ⚡ Discrete answer = classification; continuous answer = regression.

- **Overfitting vs underfitting:**
  - **Overfitting:** model learns **noise** → excellent on train, **poor on test** (too complex). Fix: **regularization, more data, cross-validation, simpler model, dropout, early stopping.**
  - **Underfitting:** model **too simple** → poor on both train & test. Fix: more features/complexity.
- **Bias–variance trade-off:** high bias (underfit, oversimplified) vs high variance (overfit, too flexible).
- **Feature engineering/selection**, **normalization**, **data leakage** (avoid).

### Common ML algorithms  🎯
| Algorithm | Type | Idea |
|-----------|------|------|
| **KNN (k-Nearest Neighbours)** | supervised, instance-based | classify by **majority vote of k closest** training points (distance) |
| **Decision tree** | supervised | tree of if-then rules; split by **information gain / entropy / Gini** (ID3, C4.5, CART) |
| **SVM (Support Vector Machine)** | supervised | find **hyperplane maximising margin** between classes; **kernel trick** for non-linear |
| **Naive Bayes** | supervised | **Bayes' theorem** + feature-independence assumption |
| **Logistic regression** | supervised | probability via sigmoid (classification) |
| **Linear regression** | supervised | fit line to continuous data |
| **K-means** | unsupervised | partition into k clusters (centroid-based) |
| **Hierarchical clustering** | unsupervised | build a **dendrogram** (tree of clusters) 🎯 |
| **Apriori/FP-growth** | unsupervised | association rules (market basket) |
| **PCA** | unsupervised | dimensionality reduction (variance) |

> 🎯 **NEC Q34:** "Which clustering technique permits a **convenient graphical display**?" → **Hierarchical clustering** (option b). It produces a **dendrogram** (tree diagram) showing nested clusters — easy to visualise & cut at any level.

⚡ **Algorithm-recognition one-liners:** k nearest neighbours vote = **KNN**; biggest-gap dividing line = **SVM (max margin)**; yes/no tree of questions = **decision tree**; "customers who bought X also bought Y" = **association (Apriori)**; compress to fewer dimensions = **PCA**; split data into k groups = **K-means**.

- **Entropy** (information): measure of impurity/disorder; **information gain** = reduction in entropy from a split (used in decision trees). **Gini impurity** (CART).
- **Ensembles:** **bagging** (Random Forest — reduce variance), **boosting** (AdaBoost, XGBoost — reduce bias, combine weak learners).
- **Learning:** **batch** (all data) vs **online/incremental** (piece by piece); **transfer learning** (reuse a pretrained model); **deep learning** (many-layer NNs).
- **Evaluation metrics:** accuracy, precision, recall, F1-score, confusion matrix, ROC/AUC, MSE/RMSE (regression).
- **Fuzzy logic/learning:** handles **imprecise/uncertain** data with **degrees of membership** (0–1) rather than crisp true/false.

> 🎯 **NEC Q53:** "What is **fuzzy learning** in ML?" → **"a type of learning algorithm that uses fuzzy logic to handle uncertain or imprecise data"** (option a). Fuzzy logic = partial truth / membership degrees → robust to ambiguity.

## 7. Neural Networks  🎯

**What is this, really?** A neural network is a crowd of tiny "decision cells" (neurons) wired together. Each cell multiplies its inputs by importance scores, adds them up, and squashes the total through a curve to decide: "fire or not". Nothing magic — it's arithmetic. The "intelligence" lives entirely in the numbers (weights), which are *tuned* by training until the crowd votes correctly.

- **Neural network (NN):** computing model inspired by **biological neurons** — layers of **neurons** with weighted connections; learns weights from data.
- **Artificial neuron (perceptron unit):** inputs xᵢ, weights wᵢ, **weighted sum Σwᵢxᵢ + bias b**, passed through an **activation function** → output.

**The neuron recipe, plain words:** (1) each input arrives with a **weight** = how important this input is (positive = supports, negative = opposes); (2) add up weight × input for all inputs; (3) add the **bias** (a personal "always-on" nudge that shifts the threshold even with zero inputs); (4) push the total through the **activation function**, which decides the output. ⚡ **Weights = importance of each input; bias = the neuron's own threshold offset; activation = the decision rule.**

### Worked example (one neuron, every substitution shown)

Predict "pass" (1) vs "fail" (0) from two inputs: x₁ = hours studied = 0.8, x₂ = attendance = 0.6.
Weights: w₁ = 0.5 (studying helps), w₂ = −0.2 (hmm, attendance weighted negatively here), bias b = −0.3.

- Weighted sum: z = w₁x₁ + w₂x₂ + b = (0.5 × 0.8) + (−0.2 × 0.6) + (−0.3)
  - 0.5 × 0.8 = 0.40
  - −0.2 × 0.6 = −0.12
  - z = 0.40 − 0.12 − 0.30 = **−0.02**
- Activation (sigmoid): output = 1 / (1 + e^(−z)) = 1 / (1 + e^(0.02)) = 1 / (1 + 1.02) = 1/2.02 ≈ **0.495**
- Decision: 0.495 < 0.5 → output class **0 ("fail")**. If z had been just a hair positive, sigmoid would give > 0.5 → "pass".

⚡ Training then just nudges w₁, w₂, b a tiny bit so this neuron votes correctly on more examples — repeat millions of times.

- **Architecture:** **input layer → hidden layer(s) → output layer**; "deep learning" = many hidden layers. ⚡ Input layer = where data enters; hidden layers = where the feature-mixing happens (hence "hidden" — you never see them directly); output layer = the answer. **A net with ZERO hidden layers can only draw straight lines** (→ XOR problem below).

### Perceptron & its limit  🎯
> 🎯 **Single-layer perceptron cannot learn XOR** (it's **not linearly separable**). A perceptron draws a **single straight line/hyperplane** to separate classes; XOR needs a **non-linear** boundary → impossible for one layer. (Minsky & Papert, 1969.) Fix: **multi-layer perceptron (MLP)** with hidden layers + non-linear activation.

> **Trap:** AND and OR **are** linearly separable (one line suffices) — **XOR is the famous exception**. If an MCQ asks "which problem can a single-layer perceptron NOT solve?" the answer is always **XOR**.

- **Linear separability:** classes separable by a single line/plane → perceptron works (AND, OR are linearly separable; **XOR is not**).

### Activation functions  🎯 — one-liner shapes

| Function | Formula/shape | Use |
|----------|---------------|-----|
| **Step / threshold** | 0 or 1 | old perceptron (non-differentiable) |
| **Sigmoid** | σ(x) = 1/(1+e⁻ˣ) → **(0, 1)** S-curve | output prob; hidden (vanishing gradient) |
| **Tanh** | **(−1, 1)**, zero-centred S-curve | hidden |
| **ReLU** | f(x) = **max(0, x)** — flat 0, then straight up | **default for hidden** (fast, avoids vanishing) |
| **Leaky ReLU** | allows small negative slope | fixes dead-ReLU |
| **Softmax** | turns scores into **multi-class probabilities** | **output** (classification) |

⚡ **Shape drill:** **sigmoid squeezes to 0–1, tanh to −1 to 1, ReLU is an L-bend (negative → 0, positive → itself), softmax turns a list of scores into probabilities summing to 1.** Step is the old on/off neuron; ReLU is the modern default in hidden layers; sigmoid/softmax for probability outputs.

- **ReLU** = rectified linear unit → most common in deep nets (avoids vanishing gradient, fast).
- **Sigmoid/softmax** for probabilities/outputs.

### Multi-Layer Perceptron (MLP) & Backpropagation  🎯
- **MLP:** fully-connected multi-layer NN (input + ≥1 hidden + output) with **non-linear activations** → can learn **non-linear** mappings (solves XOR).
- **Backpropagation:** training algorithm — computes the **gradient of the error w.r.t. each weight** (via chain rule, backward pass) and updates weights via **gradient descent**:
  **w ← w − η·(∂Error/∂w)**, where **η = learning rate**.
- **Forward pass:** compute outputs; **error** = difference from target (loss function: MSE, cross-entropy); **backward pass:** propagate error, compute gradients; **update** weights.
- **Loss/cost function:** measures error (MSE for regression, cross-entropy for classification).
- **Gradient descent:** iteratively move weights **downhill** on the loss surface.

⚡ **Forward vs backward, one breath:** **DATA flows FORWARD (inputs → output, make a guess); ERROR flows BACKWARD (output → hidden → input, spread the blame); then weights are nudged downhill.** Forward = predict, backward = apportion blame, update = learn.

> **Trap:** backprop moves the **weights**, not the data. And the error travels in the **opposite direction** to the data. MCQs swap these — "in backpropagation, error propagates ___" → **backward**.

> 🎯 **NEC Q100:** "If the **learning rate is too low**, what happens?" → **the model converges very slowly** (option c). (η too high → **diverges/oscillates**; η too low → **slow convergence**; η just right → fast, stable.)

⚡ **Learning-rate mnemonic:** "**Small steps = slow but safe; big steps = fast but may overshoot (diverge).**" Too low → crawls (Q100 answer). Too high → bounces around/diverges.

- **Epoch:** one **full pass** through the entire training dataset 🎯. **Iteration/batch:** one update on a mini-batch. **Batch/mini-batch/stochastic GD:** full-batch vs one-example vs mini-batch.
- **Learning rate (η):** step size; tune it (too low = slow, too high = unstable/diverge). **Learning-rate schedules/decay.**
- **Vanishing/exploding gradients:** gradients shrink/explode in deep nets → use **ReLU, residual (ResNet), normalization, proper init**.
- **Weight initialization, regularization (L1/L2, dropout), early stopping** → combat overfitting.

### CNN, RNN & beyond  🎯
> 🎯 **NEC Q54:** "Which NN architecture is used for **sequential data** (time series, language)?" → **Recurrent Neural Network (RNN)** (option d). RNN has **feedback/recurrent connections** → retains memory of previous inputs → suited to sequences.

| Network | Structure | Use |
|---------|-----------|-----|
| **Feed-forward (FNN/MLP)** | one-way, no cycles | static inputs (tabular, basic vision) |
| **CNN (Convolutional)** | **convolution + pooling** layers, shared weights, **spatial** features | **images/vision** 🎯, (also sequences) |
| **RNN (Recurrent)** | **recurrent** connections (memory) | **sequences** 🎯 (time series, text) |
| **LSTM / GRU** | special RNNs (gated) → remember **long-term** dependencies | long sequences (text, speech) |
| **Autoencoder** | encoder→bottleneck→decoder | dimensionality reduction, denoising |
| **GAN** | generator vs discriminator | generate realistic data |
| **Transformer** | **attention** mechanism | modern NLP (BERT, GPT) |

⚡ **Architecture match one-liner:** **images → CNN** (scans patches, shares weights), **sequences/time-series/text → RNN/LSTM** (keeps memory), **modern language → Transformer (attention)**, **fake-data factory → GAN**, **squeeze-and-rebuild → autoencoder**.

- **CNN:** **convolution** (local receptive field, weight sharing) → **feature maps**; **pooling** (downsample); great for **images**.

> 🎯 **NEC Q96:** "Which AI application helps in **self-driving cars**?" → **Computer Vision** (option c). Self-driving cars rely on **computer vision** (camera/LIDAR → detect lanes, objects, pedestrians) plus sensor fusion & ML.

- **RNN:** processes sequences step-by-step, hidden state carries context → **time series, NLP, speech**. **LSTM** solves long-range dependency (vanishing gradient in plain RNN).
- **Deep learning:** many-layer NNs; needs **big data + GPU**; powers vision, NLP, speech.

## 8. NLP & Applications  🎯

**What is this, really?** NLP = teaching machines to handle human language (the messiest data there is). Applications = where AI actually earns money: seeing, listening, reading, recommending. NEC asks these as "which AI field does task X?" recognition questions.

> 🎯 **NEC Q52:** "The main goal of **Natural Language Understanding (NLU)** is…" → **"analyzing and interpreting the meaning of natural language text"** (option c). (NLU = extract meaning/intent; NLG = generate language; MT = translate.)

> 🎯 **NEC Q99:** "**Sentiment analysis** determines…" → **"the emotion or opinion expressed in text"** (option d). (Not grammar, not named entities, not just topic — it classifies **sentiment**: positive/negative/neutral.)

⚡ **NLP direction one-liner: NLU reads meaning IN, NLG writes text OUT.** "Understand" = in; "generate" = out.

- **NLP (Natural Language Processing):** interaction between computers & human language.
  - **NLU (Understanding):** interpret **meaning**, intent, entities. **NLG (Generation):** produce human-like text.
  - Tasks: **tokenization, POS tagging, parsing, NER (named entities), sentiment, QA, chatbots, machine translation, summarization.**

### Applications — one-liner map 🔴

| Application field | What it does | Classic example |
|-------------------|--------------|-----------------|
| **Computer vision** | see & interpret images/video | self-driving cars 🎯, face recognition, medical imaging |
| **NLP** | understand & generate language | chatbots, translation, sentiment analysis |
| **Speech** | voice → text / text → voice | voice assistants, dictation |
| **Recommendation** | predict what user will like | Netflix/YouTube suggestions, e-commerce |
| **Expert systems** | expert rules in a narrow domain | medical diagnosis (MYCIN-style), fault diagnosis |
| **Game playing** | search + learning in adversarial games | AlphaGo |
| **Other** | fraud detection, robotics, forecasting | banking fraud, warehouse robots |

- **Applications of AI:** **computer vision** (self-driving 🎯, facial recognition, medical imaging), **speech recognition**, **NLP/virtual assistants**, **recommendation systems**, **game playing** (AlphaGo), **fraud detection**, **robotics**, **expert systems**, **forecasting**.
- **Deep learning applications:** image classification, object detection, speech, machine translation, autonomous driving.

⚡ **Scenario → field drill:** "camera detects pedestrians" → **vision**; "reads a review and says positive/negative" → **NLP/sentiment**; "voice command to a speaker" → **speech**; "suggests the next video" → **recommendation**; "diagnoses a disease from rules" → **expert system**.

## 9. AI Limits & Ethics — one-liners 🔴

**What is this, really?** AI is powerful but narrow: it's bad at common sense, it can be biased, and it can't be trusted with responsibility. The exam likes one-line "limitation/ethics" recognition questions.

- **Narrow AI only:** today's AI is **weak AI** — excellent at ONE task, zero general intelligence. Ask a vision model to "use common sense" and it fails (**brittleness**).
- **Bias:** a model trained on biased data reproduces the bias (garbage in, garbage out).
- **Black-box problem:** deep nets give answers but struggle to explain WHY (expert systems at least have an explanation facility).
- **Data hunger:** deep learning needs **big data + GPU** — not every problem has it.
- **Ethics one-liner:** engineers must consider **safety, fairness/bias, privacy, transparency, accountability** when deploying AI — same duty as the professional-ethics duty of public safety (notes/15).
- ⚡ Classic MCQ: "A major limitation of expert systems is…" → **narrow domain / no common sense / brittleness / knowledge-acquisition bottleneck**.

## 10. 🎯 NEC-Favourite Facts (Ch 9) — memorise

1. **Turing test** = human can't distinguish machine from human (imitation game) → intelligence judged by behaviour.
2. **PEAS** = Performance, Environment, Actuators, Sensors (define an agent).
3. **Agent types: simple-reflex → model-based → goal-based → utility-based.**
4. **Deterministic environment** = next state fully determined by current state + action.
5. **BFS = complete & optimal for unit cost (no path costs)** 🎯; DFS = **incomplete**; IDS = optimal + low memory; UCS = optimal (any cost).
6. **A\*: f = g + h**, optimal if **h admissible**; **A\* = Dijkstra + Greedy Best-First** 🎯.
7. **Hill climbing** → local maxima; **beam search** = keep top-k (bounded memory).
8. **¬ = negation in FOPL**; ∀ = all, ∃ = exists; **resolution proves satisfiability/unsatisfiability** (refutation → empty clause).
9. **Expert system = Knowledge Base + Inference Engine** (+ explanation facility); rule-based IF–THEN.
10. **ML: supervised (labelled: classification/regression), unsupervised (unlabelled: clustering), reinforcement (reward).**
11. **Hierarchical clustering → dendrogram (graphical display)** 🎯.
12. **Overfitting** = good train / poor test; fix with regularization/more data/cross-validation.
13. **Single-layer perceptron CANNOT learn XOR** (not linearly separable) → need MLP + non-linear activation.
14. **Activations: sigmoid (0,1), tanh, ReLU (max(0,x), default hidden), softmax (output probs).**
15. **Backpropagation** = gradient descent on error; **learning rate too low → converges very slowly** 🎯; too high → diverges.
16. **Epoch = one full pass** through training data.
17. **RNN = sequential data** 🎯; **CNN = images/computer vision** 🎯 (self-driving cars).
18. **NLU = interpret meaning** 🎯; **sentiment analysis = emotion/opinion** 🎯.
19. **Fuzzy learning/logic = handle uncertain/imprecise data** (degrees of membership).
20. **KNN = vote of k nearest; decision tree = entropy/information gain; SVM = max-margin hyperplane.**

---

## 🧪 10-Q SELF-TEST (Day 6 morning) — answer from memory, then check above

1. In ONE line: what does the Turing test check, and what does it deliberately NOT check? Name the year Turing proposed it and the conference that coined the term "AI".
2. Draw the AI ⊃ ML ⊃ DL nesting. Place these three: "GPT-style language model", "spam filter trained on marked emails", "any technique making machines intelligent".
3. Which search is guaranteed complete + optimal when there are no path costs, and which data structure does it use? Which search uses a stack and can loop forever? What two properties does IDS combine?
4. Write A*'s f(n). Define g(n) and h(n) in plain words. What makes h admissible, and what happens to optimality if h overestimates? A* = which two algorithms combined?
5. Why does hill climbing get stuck (name all three traps), and name the two standard escapes? How much memory does it use?
6. Name the TWO core components of an expert system and say what each does. Which classic medical expert system is the textbook example, and what is the "bottleneck" of building one?
7. Match: ¬, ∧, ∨, →, ∀, ∃ — which symbol means what? What does the resolution algorithm prove, and what do you add to the knowledge base to do it?
8. Fill the learning-types table from memory: supervised / unsupervised / reinforcement — data type, one task example each. Which clustering method gives a dendrogram? Classification vs regression — which predicts a NUMBER?
9. Why can a single-layer perceptron NOT learn XOR (one-line reason)? Name AND/OR-vs-XOR separability, and state the fix.
10. Compute one neuron: x₁ = 0.8, x₂ = 0.6, w₁ = 0.5, w₂ = −0.2, bias = −0.3, sigmoid activation. Show the weighted sum z and the decision. Then: in backprop, which way does ERROR travel vs DATA, and what happens to training if the learning rate is tiny?

> Scoring: 9–10 correct = 🔴 exam-ready on Ch 9 AI/NN. Below 7 → re-read the TOP-10 box and the worked neuron example once more tonight.
