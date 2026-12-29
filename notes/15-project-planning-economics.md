# 15 — Project Planning, Engineering Economics & Professional Practice  (Syllabus Ch 10) 🟢  *(Day 6 morning, part 2)*

> Covers: project management (lifecycle, feasibility), CPM/PERT (worked networks), Gantt/WBS, scheduling, risk (→ notes/13), engineering economics (PV/FV, NPV/IRR, break-even, depreciation), capital structure, society/professional bodies, ethics & patents, engineering drawings.
> 🔴 = high-yield fact. 🎯 = NEC-favourite fact (appeared in official model paper). ⚡ = exam-trick one-liner.
> 🟢 **LOW priority per effort — memorisation-light.** Few formulas, all repeated across years. Every worked example below is exam-shaped; do them once with a pen and these are free marks.

---

## 🟢 TOP 10 MOST-TESTED FACTS IN THIS CHAPTER (memorise first!)

If you learn nothing else, learn these 10 — they are the highest-frequency MCQ facts in project/economics:

1. **Critical path = the LONGEST path through the network; tasks on it have ZERO slack/float; it determines the MINIMUM project duration.** EF = ES + t; slack = LS − ES = LF − EF.
2. **PERT expected time: te = (O + 4M + P)/6** (most-likely counts 4×); **variance = ((P − O)/6)²**. ⚡ Three estimates: optimistic, most likely, pessimistic.
3. **CPM = DETERMINISTIC (known) times → construction; PERT = three probabilistic estimates → R&D.** Both are network techniques.
4. **Resource smoothing 🎯 = optimise limited resources WITHOUT extending duration**; resource leveling may extend duration (NEC Q57).
5. **Break-even: BEP = Fixed Cost / (Price − Variable cost per unit)**; at BEP, Total Revenue = Total Cost, profit = 0. ⚡ Undefined if Price ≤ Variable cost.
6. **Evaluation rules: NPV > 0 → accept; IRR = the rate that makes NPV = 0 (accept if IRR > required rate); B/C > 1 → accept; payback = time to recover the investment.**
7. **Time value: PV = FV/(1+i)ⁿ; FV = PV·(1+i)ⁿ.** ⚡ Trap: compound (1+i)ⁿ ≠ simple (1 + n·i).
8. **Depreciation trends: straight-line = CONSTANT; declining balance = DECREASING with age; sinking fund 🎯 = INCREASES with age (NEC Q56).** Straight-line charge = (Cost − Salvage)/Life.
9. **Capital structure 🎯 = raising funds from equity, preferred stock, bonds, debentures (NEC Q58).** NEC = the body that **registers & licenses engineers in Nepal**; NEC Act 2055 (rev. 2079 BS) — institutions **"recognized"** in the Council 🎯.
10. **Drawings: Nepal/Europe/India use FIRST-ANGLE projection; US/Japan THIRD-ANGLE.** A3 sheet = **297 × 420 mm** 🎯; patent protects inventions (~20 years).

---

## 1. Project Management — Basics

**What is this, really?** A project is anything with a definite start, a definite end, and a goal (build a bridge, ship a software release). Project management is the art of keeping three things from exploding at once: **time, cost, scope** — the iron triangle. Change one and the other two MUST move: faster delivery costs more, cheaper costs longer, smaller scope changes what you get.

- **Project:** temporary, unique endeavor with a defined **start, end, scope, resources** (build a bridge, develop software).
- **Project management:** planning, scheduling, monitoring, controlling a project to meet **scope, time, cost** (the **triple constraint / iron triangle**).
- **Project life cycle 🔴 (5 phases, memorise the order):** **initiation → planning → execution → monitoring & control → closure.** ⚡ One-liner: *"Agree it, plan it, do it, watch it, close it."*
- **Project manager:** plans, coordinates, controls; responsible for delivery.
- **Work Breakdown Structure (WBS):** **decompose** project into smaller sub-tasks/deliverables (tree of tasks). Levels: project → phases → tasks → work packages. Helps estimate time/cost & assign responsibility. ⚡ Intuition: **you can't manage "build a hospital" — but you CAN manage "pour the foundation".** WBS chops the unmanageable into manageable.
- **Gantt chart:** **bar chart** showing **tasks vs time** (start–end bars); shows schedule, progress, overlaps. Simple scheduling/monitoring tool. ⚡ One-liner: **Gantt = who does what, WHEN, as bars on a calendar.**
- **Milestone:** key event/checkpoint (zero duration) marking completion of a phase. ⚡ Zero-duration = a diamond on the timeline, not a bar.
- **Critical Success Factors / KPIs:** metrics to track progress.

### Feasibility types — one line each 🔴

**What is this, really?** Before committing, you ask five questions: can we build it, is it worth it, is it legal, will it actually be used, can it be done in time? Each question = one feasibility type.

| Type | The question it answers | Example "no" |
|------|------------------------|--------------|
| **Technical** | Can we BUILD it with existing technology & expertise? | needs tech nobody has |
| **Economic** | Is it worth it — benefits > costs? (ROI) | costs more than it saves |
| **Legal** | Does it violate any law / regulation / contract? | illegal data handling |
| **Behavioral (operational)** | Will it actually WORK in the organisation — will people use/support it? | staff refuse the new system |
| **Schedule** | Can it be finished within the required TIME? | deadline physically unreachable |

⚡ Mnemonic: **"TELS-B" → Technical, Economic, Legal, Schedule, Behavioural.** ⚡ Classic MCQ: "Should we build this software at all? Costs 10 million, saves 1 million a year" → **economic** feasibility.

### Risk one-liner 🔴 (cross-ref notes/13, Spiral model)

- **Risk management loop (4 steps):** **identify risks → analyse them (probability × impact) → plan mitigation → monitor** as the project runs. Risk types: **project** (schedule, budget), **technical** (unproven technology), **business** (market, client changes).
- ⚡ **The Spiral model IS risk management made into an SDLC** — every loop starts with risk analysis (see notes/13). If an MCQ says "risk-driven model" → **spiral**.

## 2. CPM — Critical Path Method  🎯

**What is this, really?** A project is a web of tasks where some can't start until others finish. Some chains of tasks are longer than others — and the LONGEST chain decides when the whole project ends (everything shorter just waits). That longest chain is the **critical path**: zero slack, zero forgiveness. CPM is the bookkeeping: slide every task as early as possible (forward pass), then as late as it can go without delaying the project (backward pass); the difference = slack.

> 🎯 **NEC-favourite: Critical Path = the LONGEST path through the network; tasks on it have ZERO slack/float.** Any delay on the critical path **delays the whole project**.

> **Trap:** the critical path is the **LONGEST** path but it sets the **SHORTEST possible** project time. Counter-intuitive — the exam loves testing exactly this wording. Longer chain = later finish for its last task; you cannot finish "sooner" than the longest chain allows.

- **CPM:** network-based technique for scheduling projects with **deterministic** (known) activity durations; uses **activity network diagram** (nodes/edges = activities, dependencies).
- **Forward pass:** compute **ES (Early Start)** & **EF (Early Finish)**: EF = ES + duration; ES = max EF of predecessors. ⚡ *Walk left→right, ADD.*
- **Backward pass:** compute **LS (Late Start)** & **LF (Late Finish)**: LS = LF − duration; LF = min LS of successors. ⚡ *Walk right→left, SUBTRACT.*
- **Slack/Float** = **LS − ES = LF − EF**. ⚡ Slack = "how many days this task can be LATE without making the project late."
- **Critical path:** path where **slack = 0** (ES = LF for all its activities); it is the **longest path** → determines **minimum project duration**.
- **Project duration = length of critical path.**
- **Crashing:** shorten project by spending more on **critical-path** activities (reduce duration at extra cost; choose **cheapest cost per time saved** on critical activities). ⚡ Only crashing CRITICAL tasks helps — crashing a task with slack just makes it lazier.

> 🎯 **Key formulas:** EF = ES + t; LF = LS + t; Slack = LS − ES = LF − EF; **Critical path = longest path, zero slack, determines project duration.**

### Worked mini-network (every addition shown) 🔴

Activities and durations: **A = 3, B = 4, C = 2, D = 5, E = 6.**
Network: A starts; then B and C run in parallel (both after A); D needs BOTH B and C; E after D.

```
        ┌── B(4) ──┐
Start ─ A(3) ──────┼── D(5) ── E(6) ── End
        └── C(2) ──┘
```

**Step 1 — list every path and add durations:**
- Path 1: A → B → D → E = 3 + 4 + 5 + 6 = **18**
- Path 2: A → C → D → E = 3 + 2 + 5 + 6 = **16**
- **Longest = Path 1 (18) → critical path = A–B–D–E; project duration = 18 days.**

**Step 2 — FORWARD pass (ES/EF, walk left→right, add; ES = max of predecessors' EF):**
- A: ES = 0, EF = 0 + 3 = **3**
- B: ES = 3 (after A), EF = 3 + 4 = **7**
- C: ES = 3 (after A), EF = 3 + 2 = **5**
- D: needs B AND C → ES = max(7, 5) = **7**, EF = 7 + 5 = **12**
- E: ES = 12, EF = 12 + 6 = **18** ✔ matches the longest path.

**Step 3 — BACKWARD pass (LS/LF, walk right→left, subtract; LF = min of successors' LS; project LF = 18):**
- E: LF = 18, LS = 18 − 6 = **12**
- D: LF = 12, LS = 12 − 5 = **7**
- B: LF = LS of D = 7, LS = 7 − 4 = **3**
- C: LF = LS of D = 7, LS = 7 − 2 = **5**
- A: successors B (LS 3) and C (LS 5) → LF = min(3, 5) = **3**, LS = 3 − 3 = **0**

**Step 4 — slack = LS − ES:**

| Activity | ES | EF | LS | LF | Slack | Critical? |
|----------|----|----|----|----|-------|-----------|
| A | 0 | 3 | 0 | 3 | 0 | ✔ |
| B | 3 | 7 | 3 | 7 | 0 | ✔ |
| C | 3 | 5 | 5 | 7 | **2** | ✘ |
| D | 7 | 12 | 7 | 12 | 0 | ✔ |
| E | 12 | 18 | 12 | 18 | 0 | ✔ |

**Answer:** critical path **A–B–D–E**, project duration **18 days**; task **C has 2 days of slack** (it can start anywhere from day 3 to day 5 without delaying anything). Delay B by 1 day → project takes 19. ✔ That's what "zero slack" means.

## 3. PERT — Program Evaluation & Review Technique  🎯

**What is this, really?** In construction you KNOW task times; in R&D you don't. PERT handles uncertainty by asking the planner THREE guesses per task — best case (O), usual case (M), worst case (P) — and blending them into one expected time. The blend weights the "usual" guess 4× because it's the most reliable.

- **PERT:** network technique for projects with **uncertain** activity times; uses **three time estimates** per activity.
- **Three estimates:** **o** = optimistic, **m** = most likely, **p** = pessimistic.
- **Expected time:**

> 🎯 **te = (o + 4m + p) / 6**  (weighted average — m counts 4×). **Variance: σ² = ((p − o) / 6)².**

⚡ **Why /6?** One part o + one part p + FOUR parts m = 6 parts total. ⚡ **Why variance uses (p−o)/6?** pessimistic-minus-optimistic spread ÷ 6, then SQUARED. Trap: it's not (p−o)/5 or unsquared.

**Worked example 1 (every substitution shown):** o = 4 days, m = 6 days, p = 8 days.
- te = (o + 4m + p)/6 = (4 + 4×6 + 8)/6 = (4 + 24 + 8)/6 = 36/6 = **6 days**.
- σ² = ((p − o)/6)² = ((8 − 4)/6)² = (4/6)² = (0.667)² ≈ **0.44**.

**Worked example 2:** o = 2, m = 5, p = 8.
- te = (2 + 4×5 + 8)/6 = (2 + 20 + 8)/6 = 30/6 = **5 days**.
- σ² = ((8 − 2)/6)² = (1)² = **1**.

- Project variance = **sum of variances of critical-path activities**; project std dev σ = √(Σσ²). ⚡ Only CRITICAL-path variances count — they're the ones that delay the project.
- Probability of finishing by time T: use **Z = (T − te_project) / σ_project** → normal distribution table.
- **CPM vs PERT 🔴:** CPM = **deterministic** times (construction); PERT = **probabilistic** three-estimate times (R&D). Both are **network** techniques.

⚡ **One-breath comparison:** "CPM: I KNOW the times. PERT: I GUESS three and average." Construction managers use CPM; research planners use PERT.

> 🎯 **Memorise:** te = (o+4m+p)/6;  var = ((p−o)/6)². (These appeared in earlier papers — they are guaranteed marks.)

## 4. Scheduling Concepts  🎯

**What is this, really?** Once you have a network, reality bites: people and machines are scarce, and deadlines clash with budgets. These four concepts are the standard answers to "what do you do when…".

> 🎯 **NEC Q57:** "**Resource smoothing** is used to…?" → **"optimize the use of limited resources without extending the project duration"** (option b).

| Concept | Meaning |
|---------|---------|
| **Resource leveling** | adjust schedule so resource demand ≤ limit — **may extend duration** (when over-allocated) |
| **Resource smoothing** 🎯 | optimize limited resources **without** extending duration (keeps critical path intact) |
| **Time–cost trade-off** | reduce time by crashing (extra cost) or reduce cost by extending time |
| **Schedule compression** | crashing + **fast-tracking** (run phases in parallel — raises risk) |

⚡ **Leveling vs smoothing one-liner:** "**Leveling may MOVE the finish date; smoothing MUST NOT.**" Smoothing = shave peaks only inside the existing schedule.

- **Float intuition 🔴:** slack/float = **days of forgiveness** a task has. Critical tasks: zero forgiveness. High-slack tasks: flexible — useful when resources are scarce (you can borrow their slack).
- **Resource-constrained scheduling:** assign limited resources (people, machines) to tasks respecting dependencies.
- **Dependencies:** finish-to-start, start-to-start, finish-to-finish; predecessors/successors.

## 5. Engineering Economics — Core Formulas  🎯

**What is this, really?** Money today ≠ money tomorrow (it could earn interest, or inflation eats it). Engineering economics is the maths of comparing money at DIFFERENT times: discount the future to today (PV), compound today to the future (FV), then apply decision rules (NPV, IRR, break-even) to pick projects.

### Time Value of Money
| Symbol | Name | Formula (annual, rate i, n years) | When to use |
|--------|------|-----------------------------------|-------------|
| **PV** | Present Value | PV = FV / (1+i)ⁿ | "what is money DUE LATER worth TODAY?" |
| **FV** | Future Value | FV = PV·(1+i)ⁿ | "what does money invested TODAY grow to?" |
| Compound amount factor | — | (F/P) = (1+i)ⁿ | factor form of FV |
| Single present worth | — | (P/F) = 1/(1+i)ⁿ | factor form of PV |
| **Annuity PV** | equal payments A for n yrs | PV = A·[(1 − (1+i)⁻ⁿ)/i] | a salary/pension stream → today's value |
| **Annuity FV** | — | FV = A·[((1+i)ⁿ − 1)/i] | savings deposited yearly → future total |

- **PV/FV:** money today ≠ money later (interest/inflation). **Discount rate i** converts between them.
- **Continuous compounding:** FV = PV·e^(rt).
- **Effective interest rate** with m compounding periods: i_eff = (1 + r/m)^m − 1. ⚡ More frequent compounding → MORE effective interest.

**Worked example (FV, every substitution):** Invest ₹10,000 for 3 years at i = 10% (0.10).
- (1+i)ⁿ = (1.10)³ = 1.10 × 1.10 × 1.10 = 1.21 × 1.10 = **1.331**
- FV = 10,000 × 1.331 = **₹13,310**.

**Worked example (PV, reverse):** You need ₹13,310 in 3 years; i = 10%. How much to invest today?
- PV = FV/(1+i)ⁿ = 13,310/1.331 = **₹10,000**. ✔ (Same money, two clocks.)

> **Trap:** **compound ≠ simple.** Simple interest over n years multiplies by (1 + n·i) = 1 + 0.30 = 1.30 → 13,000. Compound = (1+i)ⁿ = 1.331 → 13,310. The exam's "future value" questions always mean **compound**.

### Project Investment Evaluation  🎯
> 🎯 **NEC-favourite evaluation metrics:**

| Metric | Formula | Decision rule | When to use |
|--------|---------|---------------|-------------|
| **NPV (Net Present Value)** | NPV = Σ [Cash flowₜ / (1+i)ᵗ] − Initial investment | **accept if NPV > 0** | "does this project ADD value in today's money?" |
| **IRR (Internal Rate of Return)** | discount rate that makes **NPV = 0** | **accept if IRR > required rate** | "what return rate does this project ITSELF give?" |
| **Payback period** | time to recover initial investment | shorter = better | "how long until I get my money back?" |
| **Benefit–Cost ratio (B/C)** | PV(benefits)/PV(costs) | **accept if B/C > 1** | quick worth-it check |

⚡ **Rule drill:** NPV **>** 0 accept; IRR **>** hurdle accept; B/C **>** 1 accept; payback — **smaller** is better. All four are "cross a threshold" questions.

- **NPV:** money-weighted profit; **higher NPV = better project.**
- **IRR:** project's own rate of return; compare with **hurdle/required rate**. ⚡ IRR is DEFINED by "NPV = 0" — that sentence is the MCQ.
- **Payback:** simple time to breakeven (ignores time value unless discounted payback).

### Break-even analysis  🎯 — worked example

**What is this, really?** Every product has a fixed price tag and costs that grow per unit sold. Fixed costs (rent, salaries) you pay NO MATTER how much you sell; variable costs (materials, per-unit power) grow with every unit. **Break-even = the sales count where income exactly covers costs — profit = 0.** Below it you lose money; above it you profit.

- **Breakeven point:** where **Total Revenue = Total Cost** (Profit = 0); **BEP (units) = Fixed Cost / (Price − Variable Cost per unit)**.
- (Price − Variable cost) = **contribution per unit** — each unit sold "contributes" this much to eating the fixed cost.

**Worked example (every substitution):** Fixed cost FC = ₹100,000; variable cost per unit VC = ₹50; selling price P = ₹100.
- BEP = FC/(P − VC) = 100,000/(100 − 50) = 100,000/50 = **2,000 units**.
- Check: TR = 2,000 × 100 = ₹200,000; TC = 100,000 + 2,000 × 50 = 100,000 + 100,000 = ₹200,000. ✔ TR = TC, profit = 0.
- Sell the 2,001st unit → profit = 100 − 50 = **₹50** (one contribution).

> **Trap:** if **P ≤ VC** the denominator is 0 or negative → break-even **never happens** (every unit loses money). MCQ trick: give P = 50, VC = 50 → answer "impossible / never breaks even".

**Cost–benefit mini-example:** PV of benefits = ₹150,000; PV of costs = ₹100,000. B/C = 150,000/100,000 = **1.5 > 1 → accept.**

### Economics MCQ patterns 🔴 — fixed vs variable, opportunity cost

- **Fixed cost** = does NOT change with output: **rent, salaries, insurance, depreciation**. ⚡ "Which is a FIXED cost?" → rent/salary.
- **Variable cost** = scales with output: **raw materials, per-unit energy, packaging**. ⚡ "Which is VARIABLE?" → materials.
- **Opportunity cost** = the value of the **BEST alternative you gave up**. ⚡ Classic: "You invest ₹1 lakh in Project A; Project B (the next best) would have earned ₹15,000. Opportunity cost of choosing A = **₹15,000**" — NOT the 1 lakh itself.
- **Marginal cost** = cost of ONE more unit (= variable cost per unit in simple problems).
- ⚡ Pattern to expect: a table of costs, one question "fixed?", one "variable?", one "opportunity cost of the chosen option?" — all definition-recognition, zero calculation.

### Depreciation  🎯

**What is this, really?** A machine costs money once but serves you for years. Depreciation = spreading that cost across the years of service (an accounting allocation, not cash leaving). Different methods spread it differently — and the exam tests the SHAPE of each spread.

> 🎯 **NEC Q56:** "Under **sinking fund** method, depreciation…" → **increases with the age of the asset** (option b).

| Method | Behaviour | Shape one-liner |
|--------|-----------|-----------------|
| **Straight-line** | **equal** amount every year (constant) | flat horizontal line |
| **Declining balance** | **depreciation decreases** with age (high early) | falling curve |
| **Sinking fund (annuity)** 🎯 | **depreciation increases with age** (fixed fund accumulation, growing charge) | rising line |
| **Double declining** | accelerated (2× straight-line rate) | steeper falling curve |
| Units-of-production | based on usage | follows usage, not time |

⚡ **Trend drill (guaranteed marks):** straight-line = **constant**, declining balance = **decreases**, sinking fund = **INCREASES** 🎯. Three words, three methods, one MCQ.

- **Straight-line worked example:** Cost = ₹100,000, salvage value = ₹20,000, life = 5 years.
  - Charge/year = (Cost − Salvage)/Life = (100,000 − 20,000)/5 = 80,000/5 = **₹16,000 per year** (same every year).
  - Book value after 3 years = 100,000 − 3×16,000 = 100,000 − 48,000 = **₹52,000**.
- **Declining-balance intuition:** apply a FIXED RATE to the shrinking **book value** → the charge shrinks every year. Example at 20%: year 1 = 20%×100,000 = 20,000; year 2 = 20%×80,000 = 16,000; year 3 = 20%×64,000 = 12,800 → **decreasing** ✔.
- **Depreciation:** allocation of asset cost over its useful life.
- **Sinking fund:** set aside fixed amount annually to replace asset; the **book depreciation charge under it rises each year** (interest component grows) 🎯.
- **Book value** = cost − accumulated depreciation; **salvage/scrap value** = value at end of life.

### Capital Structure & Funding  🎯
> 🎯 **NEC Q58:** "**Capital structure planning** involves…?" → **"raising funds from equity, preferred stock, bonds, debentures"** (option d).

**What is this, really?** To run (and grow) a business you need money from somewhere. Capital structure = the RECIPE of where the money comes from. Debt costs interest but keeps ownership; equity gives up ownership but costs no fixed interest.

- **Capital structure:** **mix of financing sources** — equity (shares), preferred stock, debt (bonds, debentures, loans), retained earnings.
- **Debt vs equity:** debt = fixed cost, tax-shield, no ownership; equity = ownership, dividends, risk capital.
- **Cost of capital:** weighted average cost of all sources (**WACC**).
- **Sources:** equity (common shares), **preferred stock** (fixed dividend, priority), **bonds/debentures** (debt, interest), bank loans, retained earnings, venture capital.
- **Financial planning:** forecasting funds needed & arranging sources; capital budgeting (NPV/IRR) decides which projects to fund.
- **Working capital:** day-to-day operating funds; **fixed capital** (long-term assets) vs working capital.

## 6. Societal/Professional Context  🎯

**What is this, really?** Engineering doesn't float in a vacuum: societies evolve through stages, Nepal has a statutory body (NEC) that licenses engineers, and engineers carry a duty to public safety. These are pure definition-recognition marks — cheap and guaranteed.

> 🎯 **NEC Q59:** "Pastoral society is based on…?" → **cattle and plants** (option d). Pastoral = relying on **livestock/herding** (cattle) and cultivation. (Hunter-gathering = hunting/foraging; agricultural = crop farming.)

⚡ **Society ladder:** hunter-gatherer (forage) → **pastoral (herd animals + plants)** → agricultural (farm crops) → industrial (factories) → information/post-industrial. The exam names ONE stage and asks its basis.

- Types of society: **hunter-gatherer → pastoral (cattle/herding) → agricultural (farming) → industrial → information/post-industrial.**
- **NEC (Nepal Engineering Council):** the statutory body that **registers and licenses engineers** in Nepal 🎯.
- **NEC Act 2055 (revised 2079 BS):** under it, engineering institutions **recognized in the Council** operate 🎯.
- **Professional engineering practice:** licensed engineers take responsibility for public **safety, health, welfare**; sign/submit drawings & reports.

### Professional Bodies / Regulators  🎯
| Body | Role |
|------|------|
| **NEC** | registers/licenses engineers in Nepal 🎯 |
| **NTA (Nepal Telecom Authority)** | telecom licensing/spectrum in Nepal |
| **ITU (ITU-R)** | international **radio/telecom standards** (spectrums, 5G, radio regs) |
| **ISO** | international **standards** (ISO 9001 quality, ISO/IEC standards) |
| **IEEE** | standards (e.g., IEEE 802 LAN/Wi-Fi), publications |
| **ANSI** | US standards (ANSI C, x86 etc.) |

⚡ **Who-governs-what drill:** engineers → **NEC**; telecom in Nepal → **NTA**; world radio spectrum → **ITU**; quality/standards → **ISO**; networking standards → **IEEE**; US standards → **ANSI**.

### Engineering Ethics, IP & Patents  🎯
- **Engineering ethics:** duty to **public safety, health, welfare**; honesty, integrity, conflicts of interest, responsibility, sustainability. ⚡ If an MCQ asks the FIRST duty of an engineer → **public safety**.
- **Intellectual Property (IP):** creations of the mind —
  | Type | Protects | Term (typical) |
  |------|----------|----------------|
  | **Patent** | **inventions** (novel, useful, non-obvious) | ~20 years |
  | **Copyright** | artistic/literary/software expression | life + 50–70 yrs |
  | **Trademark** | brands/logos | renewable indefinitely |
  | **Trade secret** | confidential info (e.g., recipes) | as long as secret |
- **Patent:** granted by patent office; gives **exclusive right** to make/use/sell the invention; prevents copying.
- **Open source vs proprietary software.** ⚡ IP one-liner: **patent = invention, copyright = expression, trademark = brand, trade secret = kept quiet.**

## 7. Engineering Drawing & Projection  🎯

**What is this, really?** A drawing is how engineers TALK about shapes without building them. The one rule that differs by country: WHERE you put the views relative to the object. Nepal follows the European/Indian convention — **first-angle**.

> 🎯 **NEC-favourite: Nepal uses FIRST-ANGLE projection** (Europe/India/Nepal practice). US = THIRD-ANGLE.

⚡ **One-breath rule:** first-angle = **object BETWEEN observer and plane** (views land on the far side — "left view appears on the right"). Third-angle = **plane between observer and object** (views land as if seen through glass).

| System | Views placed | Used in |
|--------|--------------|---------|
| **First-angle projection** 🎯 | object **between** observer & plane; **left view on right**, right view on left | Europe, India, **Nepal** |
| **Third-angle projection** | plane between observer & object; views as "seen through" | USA, Japan |

- **Orthographic projection:** project object onto planes (front/top/side views) — true shapes, no perspective.
- **Views:** Front (elevation), Top (plan), Side. **Multi-view drawing** describes the object completely.
- **Isometric projection:** 3D drawing on 2D (axes at 120°); pictorial.
- **Section view:** cut through object to show internal features; **hatching** on cut surface.
- **Line types:** visible (thick), hidden (dashed), centre (thin), dimension.
- **Title block, scale, dimensions** on drawings.
- **Paper sizes 🔴:** A0 = 841×1189 mm; **A3 = 297 × 420 mm** 🎯 (Q55); A4 = 210×297. Each step halves the previous.

## 8. 🎯 NEC-Favourite Facts (Ch 10) — memorise

1. **Critical path (CPM) = longest path; zero slack; determines project duration.** EF = ES + t; Slack = LS − ES.
2. **PERT: te = (o + 4m + p)/6;  variance = ((p − o)/6)²;** three estimates (optimistic, most likely, pessimistic).
3. **Resource smoothing = optimize limited resources WITHOUT extending duration** 🎯 (leveling may extend).
4. **Capital structure planning = raising funds from equity/preferred/bonds/debentures** 🎯.
5. **Sinking fund depreciation INCREASES with asset age** 🎯 (straight-line = constant; declining balance = decreases).
6. **NPV > 0 → accept; IRR = rate making NPV = 0 (accept if > hurdle); payback = time to recover investment; B/C > 1 → accept; breakeven = TR = TC.**
7. **PV = FV/(1+i)ⁿ; FV = PV(1+i)ⁿ;** annuity formulas (in formula sheet 10).
8. **Pastoral society = cattle/herding (and plants)** 🎯.
9. **NEC registers & licenses engineers in Nepal; NEC Act 2055 (rev 2079) — institutions recognized in the Council** 🎯.
10. **Regulators: NEC (engineers), NTA (telecom), ITU-R (radio standards), ISO/IEEE/ANSI (standards).**
11. **Engineering ethics: public safety, health, welfare; honesty.**
12. **Patents protect inventions (~20 yrs); copyright protects expression; trademark protects brands.**
13. **Nepal uses FIRST-ANGLE projection; US third-angle** 🎯.
14. **WBS = decompose into tasks; Gantt = schedule bar chart; milestone = zero-duration checkpoint.**
15. **Crashing = shorten critical-path activities at extra cost; fast-tracking = parallel phases.**
16. **Feasibility 5 types: technical, economic, legal, behavioral/operational, schedule. Opportunity cost = value of the best alternative forgone. Fixed cost (rent/salary) vs variable cost (materials).**
17. **Project lifecycle: initiation → planning → execution → monitoring/control → closure. Spiral model = risk-driven (risk loop: identify → analyse → mitigate → monitor; see notes/13).**

---

> ✅ **Exam tip (Ch 10):** Project/economics questions are formula-driven and definition-driven. Memorise **te, variance, NPV/IRR rules, sinking-fund trend, capital structure, NEC's role** — each is worth 1 mark and all have appeared or are classic NEC repeats. 🟢 This whole chapter is LOW-effort marks: the worked examples above ARE the exam questions' shape.

---

## 🧪 10-Q SELF-TEST (Day 6 morning, part 2) — answer from memory, then check above

1. Name the 5 project lifecycle phases in order, and name the three sides of the iron triangle.
2. One line each: which feasibility type answers — "can we build it?", "is it worth it?", "is it legal?", "will staff actually use it?", "can it finish in time?"
3. Mini-network: A(3) → [B(4) and C(2) in parallel] → D(5) → E(6). Write both path totals, the critical path, the project duration, and C's slack. (Do the forward and backward passes.)
4. PERT: o = 4, m = 6, p = 8. Compute te and the variance, showing substitutions. Why does m count 4×, and why is the denominator 6?
5. CPM vs PERT in one line each (which times are known, which are guessed; construction vs R&D).
6. Resource leveling vs resource smoothing — which one may extend the project duration, and which must not?
7. Break-even: FC = ₹50,000, VC = ₹25/unit, price = ₹75/unit. Find BEP and verify TR = TC. What happens if price = ₹25?
8. Money clocks: (a) FV of ₹10,000 invested 3 years at 10%? (b) PV of ₹13,310 due in 3 years at 10%? Why is (1+i)ⁿ not (1+n·i)?
9. Depreciation trends: constant / decreasing / increasing — which method is which? Straight-line charge for cost ₹100,000, salvage ₹20,000, life 5 years? Book value after 3 years?
10. Decision rules: NPV ___ → accept; IRR ___ → accept; B/C ___ → accept. Opportunity cost one-liner + example. Rent vs raw material — fixed or variable? Which projection angle does Nepal use, and what are A3's dimensions?

> Scoring: 9–10 correct = 🟢 exam-ready on Ch 10. Below 7 → re-read the TOP-10 box and the CPM worked network once more tonight — they are the two heaviest marks in the chapter.
