# 14 — Artificial Intelligence & Neural Networks  (Syllabus Ch 9)

> Covers: AI basics, Turing test, agents (PEAS), search (uninformed/informed), knowledge representation, expert systems, ML, neural nets (perceptron, MLP, backprop, CNN/RNN), NLP.
> 🎯 = NEC-favourite fact (appeared in official model paper).

---

## 1. Artificial Intelligence — Basics

- **AI:** making machines **intelligent** — performing tasks that normally require human intelligence (reasoning, learning, perception, problem-solving).
- **Definitions:** "the study/branch of science concerned with making **intelligent** agents"; "study of **intelligent behaviour** in machines."
- **Strong AI:** machines with **real consciousness/intelligence** (can truly think). **Weak AI:** machines **simulate** intelligence for specific tasks (no consciousness) — what exists today.
- **AI effects/goals:** automate reasoning, handle uncertainty, learn from data, perceive (vision/speech).
- **Turing Test (Imitation Game):**

> 🎯 **Turing test:** a machine is judged **intelligent** if a human interrogator **cannot reliably distinguish** its responses from a human's (via text only). Pass = machine's answers are indistinguishable from a human. (Tests **behaviour**, not internals.)

- **AI subfields:** expert systems, ML, deep learning, NLP, computer vision, robotics, search/planning, knowledge representation, fuzzy logic.
- **Approaches:** symbolic (rule-based, logic) vs **sub-symbolic/statistical** (ML/NN, data-driven).
- **AI history:** Turing (1950), Dartmouth conference (1956, term "AI"), expert systems (1970s-80s), deep learning revival (2010s, GPUs + big data).
- **Turing-complete / computability** links to Theory of Computation (Ch 6).

## 2. Intelligent Agents  🎯

- **Agent:** anything that **perceives** its **environment** through **sensors** and acts through **actuators** to achieve **goals**.
- **Agent function:** maps percept sequence → action. **Agent program:** implements the function.

> 🎯 **PEAS** (define an agent): **P**erformance measure, **E**nvironment, **A**ctuators, **S**ensors.
> - **Performance measure:** how success is judged (goal criteria).
> - **Environment:** where the agent operates (task environment).
> - **Actuators:** how it acts (outputs).
> - **Sensors:** how it perceives (inputs).
> *Example (self-driving car):* P = safety/efficiency; E = roads/traffic; A = steering/brakes; S = cameras/LIDAR.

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

- **b** = branching factor, **d** = solution depth, **m** = max depth.
- **BFS:** uses a **queue**; explores breadth-first → shallowest goal first → optimal for **unit costs**; memory-heavy.
- **DFS:** uses a **stack**; deep path first; **not complete** (infinite depth/cycles) & **not optimal**; memory-light.
- **UCS:** priority queue on **g(n)** (path cost) → optimal for **non-uniform** costs (generalises Dijkstra).
- **IDS:** best of both — **iterative deepening** (limit 1, 2, 3, …): finds shallow goal, **optimal (unit cost)**, **linear memory** (O(b^d)); slight re-expansion overhead.

### Informed (heuristic) search — uses h(n)
> 🎯 **A\*:** **f(n) = g(n) + h(n)**, where **g(n)** = cost from start to n, **h(n)** = heuristic estimate of n → goal. **Optimal & complete if h is ADMISSIBLE** (never overestimates: h(n) ≤ true cost to goal) and consistent.

> 🎯 **NEC Q97:** "**A\* search combines the features of…**" → **"Dijkstra's Algorithm and Greedy Best-First Search"** (option b). A* = Dijkstra (uses g, guarantees optimal) + Greedy Best-First (uses h, directs toward goal). f = g + h blends both.

| Algorithm | f(n) | Optimal? | Complete? | Notes |
|-----------|------|----------|-----------|-------|
| **Greedy Best-First** | **f = h(n)** | ❌ not optimal | ❌ can be incomplete | fastest; follows heuristic only |
| **A\*** | **f = g + h** 🎯 | ✅ **if h admissible** | ✅ | optimal & complete; expands fewest nodes (good h) |
| **Hill climbing** | (current value) | ❌ | ❌ | local-optima / plateau / ridge traps; memory O(1) |
| **Beam search** | (h) | ❌ | ❌ | keep only **best k** nodes (beam width) — bounded memory, incomplete |
| **A* variants** | | | | IDA* (iterative deepening A*), SMA* |

- **Heuristic (h):** estimated cost to goal (e.g., Manhattan distance in 8-puzzle, straight-line in maps). **Admissible** = never overestimates → A* optimal. **Consistent/monotone** = h satisfies triangle inequality → A* optimal without reopening.
- **Hill climbing:** greedy, move to best neighbour; stuck at **local maxima**, flat **plateaus**, **ridges**. **Random-restart / simulated annealing** escape.
- **Beam search:** like BFS but keeps only **top-k** (beam width) candidates → memory-bounded, not optimal/complete.
- **Game trees:** **minimax** (adversarial, 2-player) + **alpha-beta pruning** (cut branches that can't affect the decision) → search game trees efficiently.
- **Local search / metaheuristics:** simulated annealing, genetic algorithms, hill climbing (for large/optimation spaces).

## 4. Knowledge Representation & Reasoning  🎯

- **Knowledge Representation (KR):** encode facts/knowledge so machines can **reason** with it.
- **Propositional logic:** statements that are **true/false**; connectives **¬ (negation), ∧ (AND), ∨ (OR), → (implies), ↔ (iff)**. No variables/quantifiers.
- **First-Order Predicate Logic (FOL/FOPL):** adds **variables, quantifiers, predicates, functions** → richer.
  - **Quantifiers:** **∀ (for all / universal)**, **∃ (there exists / existential)**.
  - **Predicates:** e.g., `Human(Socrates)`, `∀x Human(x)→Mortal(x)`.

> 🎯 **NEC Q98:** "Which symbol is used for **negation** in FOPL?" → **¬** (option c). (∧ = AND, ∨ = OR, → = implication, ↔ = biconditional, ∀/∃ = quantifiers.)

- **Knowledge structures:**
  | Structure | Idea |
  |-----------|------|
  | **Semantic nets** | **graph**: nodes = concepts, edges = relationships (is-a, has-a); inheritance |
  | **Frames** | **slots + values** (structured objects with default/inherited values); hierarchical |
  | **Scripts** | sequenced frames for stereotyped situations (e.g., "restaurant" script) |
  | **Ontology** | shared vocabulary of concepts & relations in a domain |
  | **Production rules** | IF–THEN rules (expert systems) |
- **Inference / reasoning:**
  - **Forward chaining:** data → apply rules → derive conclusions (data-driven).
  - **Backward chaining:** goal → work backwards to find supporting facts (goal-driven).
  - **Resolution:** refutation-based inference (prove by contradiction: negate goal, derive empty clause).
  - **Unification:** match variables to terms (for resolution).

> 🎯 **NEC Q51:** "The main goal of the **resolution algorithm** in inference is…" → **"to prove the satisfiability or unsatisfiability of a given set of logical statements"** (option c). Resolution is **refutation-complete**: to prove G, add **¬G** to the KB and resolve until a **contradiction (empty clause)** → G is proven.

- **Monotonic vs non-monotonic reasoning:** monotonic (facts only added); **non-monotonic** (conclusions can be **retracted** with new info — default/circumscription logic; handles exceptions).
- **Uncertainty:** **probability/Bayes' theorem**, **fuzzy logic** (degrees of truth), **belief networks**, **Dempster-Shafer**.

## 5. Expert Systems  🎯

- **Expert system:** AI program emulating a **human expert's** decision-making in a narrow domain (e.g., medical diagnosis MYCIN, fault diagnosis).
- **Components:**
  > 🎯 **Expert system = Knowledge Base (KB) + Inference Engine** (+ user interface, explanation facility, knowledge-acquisition module).
  - **Knowledge Base:** domain facts & rules (IF–THEN, heuristics).
  - **Inference Engine:** applies rules to KB to derive conclusions (forward/backward chaining).
  - **Explanation facility:** explains *why* (answers "how/why").
  - **User interface:** interaction.
- **Rule-based:** knowledge as **IF condition THEN action** rules. **Forward** (data→conclusion) vs **backward** (goal→facts) chaining.
- **Advantages:** availability, consistency, cheap, explainable, fast. **Limitations:** narrow domain, no common sense, brittle, hard to acquire/maintain KB.
- **Knowledge acquisition:** extracting rules from experts (bottleneck).

## 6. Machine Learning  🎯

- **ML:** machines **learn from data** (improve performance on a task without being explicitly programmed).
- **Learning paradigms:**

> 🎯 **ML types: Supervised, Unsupervised, Reinforcement** (+ semi-supervised, self-supervised).

| Type | Data | Task | Examples |
|------|------|------|----------|
| **Supervised** | **labelled** (input+output) | learn mapping | **classification** (discrete labels), **regression** (continuous) |
| **Unsupervised** | **unlabelled** | find structure | **clustering**, association, dimensionality reduction |
| **Reinforcement** | reward/penalty signals | learn via **trial & error** | game playing, robotics (RL, Q-learning) |

- **Classification:** predict **discrete** class (spam/not-spam, digit 0–9). **Regression:** predict **continuous** value (price, temperature).
- **Overfitting vs underfitting:**
  - **Overfitting:** model learns **noise** → excellent on train, **poor on test** (too complex). Fix: **regularization, more data, cross-validation, simpler model, dropout, early stopping.**
  - **Underfitting:** model **too simple** → poor on both train & test. Fix: more features/complexity.
- **Bias–variance trade-off:** high bias (underfit, oversimplified) vs high variance (overfit, too flexible).
- **Train/validation/test split:** train (learn), validate (tune), test (evaluate honestly). **Cross-validation** (k-fold) → robust estimate.
- **Feature engineering/selection**, **normalization**, **data leakage** (avoid).

### Common ML algorithms  🎯
| Algorithm | Type | Idea |
|-----------|------|------|
| **KNN (k-Nearest Neighbours)** | supervised, instance-based | classify by **majority vote of k closest** training points (distance) |
| **Decision tree** | supervised | tree of if-then rules; split by **information gain / entropy / Gini** (ID3, C4.5, CART) |
| **SVM (Support Vector Machine)** | supervised | find **hyperplane** maximising **margin** between classes; **kernel trick** for non-linear |
| **Naive Bayes** | supervised | **Bayes' theorem** + feature-independence assumption |
| **Logistic regression** | supervised | probability via sigmoid (classification) |
| **Linear regression** | supervised | fit line to continuous data |
| **K-means** | unsupervised | partition into k clusters (centroid-based) |
| **Hierarchical clustering** | unsupervised | build a **dendrogram** (tree of clusters) 🎯 |
| **Apriori/FP-growth** | unsupervised | association rules (market basket) |
| **PCA** | unsupervised | dimensionality reduction (variance) |

> 🎯 **NEC Q34:** "Which clustering technique permits a **convenient graphical display**?" → **Hierarchical clustering** (option b). It produces a **dendrogram** (tree diagram) showing nested clusters — easy to visualise & cut at any level.

- **Entropy** (information): measure of impurity/disorder; **information gain** = reduction in entropy from a split (used in decision trees). **Gini impurity** (CART).
- **Ensembles:** **bagging** (Random Forest — reduce variance), **boosting** (AdaBoost, XGBoost — reduce bias, combine weak learners).
- **Learning:** **batch** (all data) vs **online/incremental** (piece by piece); **transfer learning** (reuse a pretrained model); **deep learning** (many-layer NNs).
- **Evaluation metrics:** accuracy, precision, recall, F1-score, confusion matrix, ROC/AUC, MSE/RMSE (regression).
- **Fuzzy logic/learning:** handles **imprecise/uncertain** data with **degrees of membership** (0–1) rather than crisp true/false.

> 🎯 **NEC Q53:** "What is **fuzzy learning** in ML?" → **"a type of learning algorithm that uses fuzzy logic to handle uncertain or imprecise data"** (option a). Fuzzy logic = partial truth / membership degrees → robust to ambiguity.

## 7. Neural Networks  🎯

- **Neural network (NN):** computing model inspired by **biological neurons** — layers of **neurons** with weighted connections; learns weights from data.
- **Artificial neuron (perceptron unit):** inputs xᵢ, weights wᵢ, **weighted sum Σwᵢxᵢ + bias b**, passed through an **activation function** → output.
- **Architecture:** **input layer → hidden layer(s) → output layer**; "deep learning" = many hidden layers.

### Perceptron & its limit  🎯
> 🎯 **Single-layer perceptron cannot learn XOR** (it's **not linearly separable**). A perceptron draws a **single straight line/hyperplane** to separate classes; XOR needs a **non-linear** boundary → impossible for one layer. (Minsky & Papert, 1969.) Fix: **multi-layer perceptron (MLP)** with hidden layers + non-linear activation.

- **Linear separability:** classes separable by a single line/plane → perceptron works (AND, OR are linearly separable; **XOR is not**).

### Activation functions  🎯
| Function | Formula/shape | Use |
|----------|---------------|-----|
| **Step / threshold** | 0 or 1 | old perceptron (non-differentiable) |
| **Sigmoid** | σ(x) = 1/(1+e⁻ˣ) → (0,1) | output prob; hidden (vanishing gradient) |
| **Tanh** | (−1,1), zero-centred | hidden |
| **ReLU** | f(x) = max(0,x) | **default for hidden** (fast, avoids vanishing) |
| **Leaky ReLU** | allows small negative slope | fixes dead-ReLU |
| **Softmax** | multi-class probabilities | **output** (classification) |

- **ReLU** = rectified linear unit → most common in deep nets (avoids vanishing gradient, fast).
- **Sigmoid/softmax** for probabilities/outputs.

### Multi-Layer Perceptron (MLP) & Backpropagation  🎯
- **MLP:** fully-connected multi-layer NN (input + ≥1 hidden + output) with **non-linear activations** → can learn **non-linear** mappings (solves XOR).
- **Backpropagation:** training algorithm — computes the **gradient of the error w.r.t. each weight** (via chain rule, backward pass) and updates weights via **gradient descent**:
  **w ← w − η·(∂Error/∂w)**, where **η = learning rate**.
- **Forward pass:** compute outputs; **error** = difference from target (loss function: MSE, cross-entropy); **backward pass:** propagate error, compute gradients; **update** weights.
- **Loss/cost function:** measures error (MSE for regression, cross-entropy for classification).
- **Gradient descent:** iteratively move weights **downhill** on the loss surface.

> 🎯 **NEC Q100:** "If the **learning rate is too low**, what happens?" → **the model converges very slowly** (option c). (η too high → **diverges/oscillates**; η too low → **slow convergence**; η just right → fast, stable.)

- **Epoch:** one **full pass** through the entire training dataset. **Iteration/batch:** one update on a mini-batch. **Batch/mini-batch/stochastic GD:** full-batch vs one-example vs mini-batch.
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

- **CNN:** **convolution** (local receptive field, weight sharing) → **feature maps**; **pooling** (downsample); great for **images**.

> 🎯 **NEC Q96:** "Which AI application helps in **self-driving cars**?" → **Computer Vision** (option c). Self-driving cars rely on **computer vision** (camera/LIDAR → detect lanes, objects, pedestrians) plus sensor fusion & ML.

- **RNN:** processes sequences step-by-step, hidden state carries context → **time series, NLP, speech**. **LSTM** solves long-range dependency (vanishing gradient in plain RNN).
- **Deep learning:** many-layer NNs; needs **big data + GPU**; powers vision, NLP, speech.

## 8. NLP & Applications  🎯

> 🎯 **NEC Q52:** "The main goal of **Natural Language Understanding (NLU)** is…" → **"analyzing and interpreting the meaning of natural language text"** (option c). (NLU = extract meaning/intent; NLG = generate language; MT = translate.)

> 🎯 **NEC Q99:** "**Sentiment analysis** determines…" → **"the emotion or opinion expressed in text"** (option d). (Not grammar, not named entities, not just topic — it classifies **sentiment**: positive/negative/neutral.)

- **NLP (Natural Language Processing):** interaction between computers & human language.
  - **NLU (Understanding):** interpret **meaning**, intent, entities. **NLG (Generation):** produce human-like text.
  - Tasks: **tokenization, POS tagging, parsing, NER (named entities), sentiment, QA, chatbots, machine translation, summarization.**
- **Applications of AI:** **computer vision** (self-driving 🎯, facial recognition, medical imaging), **speech recognition**, **NLP/virtual assistants**, **recommendation systems**, **game playing** (AlphaGo), **fraud detection**, **robotics**, **expert systems**, **forecasting**.
- **Deep learning applications:** image classification, object detection, speech, machine translation, autonomous driving.

## 9. 🎯 NEC-Favourite Facts (Ch 9) — memorise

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
