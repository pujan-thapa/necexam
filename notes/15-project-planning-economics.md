# 15 — Project Planning, Engineering Economics & Professional Practice  (Syllabus Ch 10)

> Covers: project management (CPM/PERT), WBS/Gantt, engineering economics (PV/FV/NPV/IRR/depreciation), capital structure, resource leveling/smoothing, drawing/projection, ethics, patents, professional bodies.
> 🎯 = NEC-favourite fact (appeared in official model paper).

---

## 1. Project Management — Basics

- **Project:** temporary, unique endeavor with a defined **start, end, scope, resources** (build a bridge, develop software).
- **Project management:** planning, scheduling, monitoring, controlling a project to meet **scope, time, cost** (the **triple constraint / iron triangle**).
- **Project life cycle:** **initiation → planning → execution → monitoring/control → closure.**
- **Project manager:** plans, coordinates, controls; responsible for delivery.
- **Work Breakdown Structure (WBS):** **decompose** project into smaller sub-tasks/deliverables (tree of tasks). Levels: project → phases → tasks → work packages. Helps estimate time/cost & assign responsibility.
- **Gantt chart:** **bar chart** showing **tasks vs time** (start–end bars); shows schedule, progress, overlaps. Simple scheduling/monitoring tool.
- **Milestone:** key event/checkpoint (zero duration) marking completion of a phase.
- **Critical Success Factors / KPIs:** metrics to track progress.

## 2. CPM — Critical Path Method  🎯

> 🎯 **NEC-favourite: Critical Path = the LONGEST path through the network; tasks on it have ZERO slack/float.** Any delay on the critical path **delays the whole project**.

- **CPM:** network-based technique for scheduling projects with **deterministic** (known) activity durations; uses **activity network diagram** (nodes/edges = activities, dependencies).
- **Forward pass:** compute **ES (Early Start)** & **EF (Early Finish)**: EF = ES + duration; ES = max EF of predecessors.
- **Backward pass:** compute **LS (Late Start)** & **LF (Late Finish)**: LS = LF − duration; LF = min LS of successors.
- **Slack/Float** = **LS − ES = LF − EF**.
- **Critical path:** path where **slack = 0** (ES = LF for all its activities); it is the **longest path** → determines **minimum project duration**.
- **Project duration = length of critical path.**
- **Crashing:** shorten project by spending more on **critical-path** activities (reduce duration at extra cost; choose **cheapest cost per time saved** on critical activities).

> 🎯 **Key formulas:** EF = ES + t; LF = LS + t; Slack = LS − ES = LF − EF; **Critical path = longest path, zero slack, determines project duration.**

## 3. PERT — Program Evaluation & Review Technique  🎯

- **PERT:** network technique for projects with **uncertain** activity times; uses **three time estimates** per activity.
- **Three estimates:** **o** = optimistic, **m** = most likely, **p** = pessimistic.
- **Expected time:**

> 🎯 **te = (o + 4m + p) / 6**  (weighted average — m counts 4×). **Variance: σ² = ((p − o) / 6)².**

- Project variance = **sum of variances of critical-path activities**; project std dev σ = √(Σσ²).
- Probability of finishing by time T: use **Z = (T − te_project) / σ_project** → normal distribution table.
- **CPM vs PERT:** CPM = **deterministic** times (construction); PERT = **probabilistic** three-estimate times (R&D). Both are **network** techniques.

> 🎯 **Memorise:** te = (o+4m+p)/6;  var = ((p−o)/6)². (These appeared in earlier papers — they are guaranteed marks.)

## 4. Scheduling Concepts  🎯

> 🎯 **NEC Q57:** "**Resource smoothing** is used to…?" → **"optimize the use of limited resources without extending the project duration"** (option b).

| Concept | Meaning |
|---------|---------|
| **Resource leveling** | adjust schedule so resource demand ≤ limit — **may extend duration** (when over-allocated) |
| **Resource smoothing** 🎯 | optimize limited resources **without** extending duration (keeps critical path intact) |
| **Time–cost trade-off** | reduce time by crashing (extra cost) or reduce cost by extending time |
| **Schedule compression** | crashing + **fast-tracking** (run phases in parallel — raises risk) |

- **Resource-constrained scheduling:** assign limited resources (people, machines) to tasks respecting dependencies.
- **Dependencies:** finish-to-start, start-to-start, finish-to-finish; predecessors/successors.

## 5. Engineering Economics — Core Formulas  🎯

### Time Value of Money
| Symbol | Name | Formula (annual, rate i, n years) |
|--------|------|-----------------------------------|
| **PV** | Present Value | PV = FV / (1+i)ⁿ |
| **FV** | Future Value | FV = PV·(1+i)ⁿ |
| Compound amount factor | — | (F/P) = (1+i)ⁿ |
| Single present worth | — | (P/F) = 1/(1+i)ⁿ |
| **Annuity PV** | equal payments A for n yrs | PV = A·[(1 − (1+i)⁻ⁿ)/i] |
| **Annuity FV** | — | FV = A·[((1+i)ⁿ − 1)/i] |

- **PV/FV:** money today ≠ money later (interest/inflation). **Discount rate i** converts between them.
- **Continuous compounding:** FV = PV·e^(rt).
- **Effective interest rate** with m compounding periods: i_eff = (1 + r/m)^m − 1.

### Project Investment Evaluation  🎯
> 🎯 **NEC-favourite evaluation metrics:**

| Metric | Formula | Decision rule |
|--------|---------|---------------|
| **NPV (Net Present Value)** | NPV = Σ [Cash flowₜ / (1+i)ᵗ] − Initial investment | **accept if NPV > 0** |
| **IRR (Internal Rate of Return)** | discount rate that makes **NPV = 0** | **accept if IRR > required rate** |
| **Payback period** | time to recover initial investment | shorter = better |
| **Benefit–Cost ratio (B/C)** | PV(benefits)/PV(costs) | **accept if B/C > 1** |

- **NPV:** money-weighted profit; **higher NPV = better project.**
- **IRR:** project's own rate of return; compare with **hurdle/required rate**.
- **Payback:** simple time to breakeven (ignores time value unless discounted payback).
- **Breakeven point:** where **Total Revenue = Total Cost** (Profit = 0); BE (units) = Fixed Cost / (Price − Variable Cost per unit).

### Depreciation  🎯
> 🎯 **NEC Q56:** "Under **sinking fund** method, depreciation…" → **increases with the age of the asset** (option b).

| Method | Behaviour |
|--------|-----------|
| **Straight-line** | **equal** amount every year (constant) |
| **Declining balance** | **depreciation decreases** with age (high early) |
| **Sinking fund (annuity)** 🎯 | **depreciation increases with age** (fixed fund accumulation, growing charge) |
| **Double declining** | accelerated (2× straight-line rate) |
| Units-of-production | based on usage |

- **Depreciation:** allocation of asset cost over its useful life.
- **Sinking fund:** set aside fixed amount annually to replace asset; the **book depreciation charge under it rises each year** (interest component grows) 🎯.
- **Book value** = cost − accumulated depreciation; **salvage/scrap value** = value at end of life.

### Capital Structure & Funding  🎯
> 🎯 **NEC Q58:** "**Capital structure planning** involves…?" → **"raising funds from equity, preferred stock, bonds, debentures"** (option d).

- **Capital structure:** **mix of financing sources** — equity (shares), preferred stock, debt (bonds, debentures, loans), retained earnings.
- **Debt vs equity:** debt = fixed cost, tax-shield, no ownership; equity = ownership, dividends, risk capital.
- **Cost of capital:** weighted average cost of all sources (**WACC**).
- **Sources:** equity (common shares), **preferred stock** (fixed dividend, priority), **bonds/debentures** (debt, interest), bank loans, retained earnings, venture capital.
- **Financial planning:** forecasting funds needed & arranging sources; capital budgeting (NPV/IRR) decides which projects to fund.
- **Working capital:** day-to-day operating funds; **fixed capital** (long-term assets) vs working capital.

## 6. Societal/Professional Context  🎯

> 🎯 **NEC Q59:** "Pastoral society is based on…?" → **cattle and plants** (option d). Pastoral = relying on **livestock/herding** (cattle) and cultivation. (Hunter-gathering = hunting/foraging; agricultural = crop farming.)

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

### Engineering Ethics, IP & Patents  🎯
- **Engineering ethics:** duty to **public safety, health, welfare**; honesty, integrity, conflicts of interest, responsibility, sustainability.
- **Intellectual Property (IP):** creations of the mind —
  | Type | Protects | Term (typical) |
  |------|----------|----------------|
  | **Patent** | **inventions** (novel, useful, non-obvious) | ~20 years |
  | **Copyright** | artistic/literary/software expression | life + 50–70 yrs |
  | **Trademark** | brands/logos | renewable indefinitely |
  | **Trade secret** | confidential info (e.g., recipes) | as long as secret |
- **Patent:** granted by patent office; gives **exclusive right** to make/use/sell the invention; prevents copying.
- **Open source vs proprietary software.**

## 7. Engineering Drawing & Projection  🎯

> 🎯 **NEC-favourite: Nepal uses FIRST-ANGLE projection** (Europe/India/Nepal practice). US = THIRD-ANGLE.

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

---

> ✅ **Exam tip (Ch 10):** Project/economics questions are formula-driven and definition-driven. Memorise **te, variance, NPV/IRR rules, sinking-fund trend, capital structure, NEC's role** — each is worth 1 mark and all have appeared or are classic NEC repeats.