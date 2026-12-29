# 01 — Basic Electrical Engineering & Network Theorems  (Syllabus Ch 1, part 1)

> Covers: basic concepts, passive elements, AC fundamentals, network theorems.
> 🎯 = NEC-favourite fact (appeared in official model paper). Double-check every formula by re-deriving.

---

## 🔴 Top 10 most-tested facts in this chapter (memorise FIRST)

If you learn nothing else, learn these 10 — they are the highest-frequency MCQ facts:

1. **Ohm's law: V = I·R.** (Voltage = current × resistance. The single most-used equation in electrical engineering.)
2. **Power: P = V·I = I²R = V²/R.** Example: 12 V × 2 A = 24 W.
3. **KCL = currents at a node sum to zero (charge conservation).** KVL = voltages around a loop sum to zero (energy conservation). One-liner: KCL is about *nodes*, KVL is about *loops*.
4. **Maximum Power Transfer: R_L = R_th**, and **efficiency at max power = 50%, NOT 100%.** (Trap: people guess 100%.)
5. **Power factor = P/S = R/|Z|, maximum possible value = 1.0** (purely resistive circuit). It can never exceed 1.
6. **Resonant frequency: f_r = 1 / (2π√(LC)).** At resonance in a *series* RLC: impedance is *minimum* (= R) and current is *maximum*.
7. **Δ→Y conversion:** each star R = (product of the two adjacent Δ resistors) ÷ (sum of all three). For three equal Δ resistors of R_Δ, each star R = R_Δ/3. (Example: 9 Ω delta → 3 Ω star.)
8. **Series vs Parallel for R-L-C:** resistors/inductors ADD in series; capacitors ADD in parallel. Capacitor formulas are the *inverse* of resistor formulas — classic trap.
9. **V_rms = 0.707·V_peak; V_avg = 0.637·V_peak; form factor = 1.11; peak factor = 1.414.** Multimeters read RMS.
10. **dB:** power ratio uses 10·log₁₀(P₂/P₁); voltage ratio uses 20·log₁₀(V₂/V₁). +3 dB ≈ ×2 power, +10 dB = ×10 power.

---

## 1. Basic Quantities & Ohm's Law

**What is this, really?** Think of electricity as water in pipes:
- **Voltage (V)** = electrical *pressure* pushing the water.
- **Current (I)** = *flow rate* of charge (how much water passes per second).
- **Resistance (R)** = how much the pipe *resists* flow (a narrow pipe).
- **Power (P)** = how much *work* the water does (pressure × flow rate).

Ohm's law just says: pressure = flow × narrowness. **V = I·R.** More resistance → less current for the same pressure. That's it.

| Quantity | Symbol | Unit | Key relation |
|----------|--------|------|--------------|
| Voltage / EMF | V | Volt (V) | potential difference |
| Current | I | Ampere (A) | rate of charge flow, I = dQ/dt |
| Resistance | R | Ohm (Ω) | **V = I·R** (Ohm's law) |
| Power | P | Watt (W) | P = V·I = I²R = V²/R |
| Energy | E | Joule (J) / Wh | E = P·t |
| Conductance | G | Siemens (S) | G = 1/R |

- **Ohm's law:** V = I·R (valid for linear/resistive elements).
- **Power:** P = VI. In AC, only the *real* part is average power (see §6).
- Resistivity: R = ρ·L/A (ρ = resistivity, L = length, A = cross-section) — a longer/thinner wire = more resistance.
- Temperature: R rises with temperature for metals (positive temp. coefficient).

**Worked example 1 (Ohm's law):** A 10 Ω resistor carries 0.5 A. Find V.
- V = I·R = 0.5 A × 10 Ω = **5 V**.

**Worked example 2 (power):** A 12 V source supplies 2 A to a load. Find P, both ways.
- P = V·I = 12 × 2 = **24 W**
- Check: if the load is R = V/I = 12/2 = 6 Ω, then P = I²R = (2)²×6 = 4×6 = 24 W. ✔ Same answer.

> 🎯 *Why the exam loves this:* Almost every numerical hides one of V=IR, P=VI. If you can rearrange them instantly (V = IR, I = V/R, R = V/I, P = I²R, P = V²/R), you finish MCQs fast.

## 2. Passive vs Active Elements

**What is this, really?** A **passive** element can never *create* energy — it can only use it up (resistor), or borrow it temporarily and give it back (inductor, capacitor). An **active** element (transistor, op-amp, battery) can *supply or amplify* power. Simple test: "Can this thing output more power than it puts in?" No → passive. Yes → active.

| Element | Type | Stores/dissipates energy? |
|---------|------|---------------------------|
| **Resistor (R)** | **Passive** | dissipates (heat only) |
| Inductor (L) | Passive | stores in magnetic field |
| Capacitor (C) | Passive | stores in electric field |
| Transformer | Passive | couples (no generation) |
| Transistor / Op-amp / Source | **Active** | can amplify/generate power |

> 🎯 **NEC Q61:** "Which is a **passive** circuit element?" → **Resistor**. (Transistor, diode, op-amp are not the "basic passive element" answer here; R, L, C are passive — but the exam's single best answer is **Resistor**.)

- A passive element **cannot** generate energy or amplify; it only absorbs/store/dissipate.
- R, L, C are passive; L and C are *storage* (lossless), R is *lossy*.

> **Trap:** If the question says "basic passive element" and offers Resistor and Transformer, pick **Resistor** — the exam's standard answer.

## 3. Kirchhoff's Laws

**What is this, really?** Two accounting rules for circuits:
- **KCL:** whatever charge flows *into* a junction must flow *out*. Charge can't appear or vanish at a point. So ΣI_in = ΣI_out. (Current law → think **node/point**.)
- **KVL:** if you walk all the way around any closed loop, the voltages you gain must equal the voltages you lose — you end where you started. So ΣV = 0. (Voltage law → think **loop/mesh**.)

- **KCL (Current Law):** algebraic sum of currents at any node = 0  (ΣI_in = ΣI_out). *Charge conservation.*
- **KVL (Voltage Law):** algebraic sum of voltages around any closed loop = 0  (ΣV = 0). *Energy conservation.*
- Use KCL for nodes (nodal analysis), KVL for meshes (mesh analysis).

**Worked example:** At a node, 3 A flows in on two wires (1 A + 2 A... let's say 2 A and 3 A in). Two wires carry current out, one of them is 2 A. Find the unknown out-current I_x.
- KCL: ΣI_in = ΣI_out → 2 + 3 = 2 + I_x → 5 = 2 + I_x → I_x = 5 − 2 = **3 A**.

**Worked example (KVL):** A 10 V source drives a loop containing a 4 Ω and a 6 Ω resistor. Find the current.
- KVL around the loop: 10 − I·4 − I·6 = 0 → 10 = I·(4+6) = 10·I → I = 10/10 = **1 A**.

> 🎯 *Exam trick:* MCQs ask "KCL is based on conservation of ___?" → **charge**. "KVL is based on ___?" → **energy**. Memorise the pair: KCL–charge–node, KVL–energy–loop.

## 4. Series & Parallel Combination

**What is this, really?**
- **Series** = components stacked one after another on a single path. Same current flows through all of them (one pipe, no branching). Total resistance = sum (each one adds to the bottleneck).
- **Parallel** = components on separate paths between the same two points. Same voltage across all of them; current *splits* between the paths. More paths = less total resistance (like extra open doors).

| | Series | Parallel |
|--|--------|----------|
| Resistors | R_eq = R₁+R₂+… | 1/R_eq = 1/R₁+1/R₂+… |
| Inductors | L_eq = L₁+L₂+… | 1/L_eq = 1/L₁+1/L₂+… |
| Capacitors | 1/C_eq = 1/C₁+1/C₂+… | C_eq = C₁+C₂+… |
| Current | same through all | divides |
| Voltage | divides | same across all |

- Two resistors in parallel: R_eq = R₁R₂/(R₁+R₂). *(Only for TWO resistors — the product-over-sum shortcut.)*
- N equal resistors in series: N·R; in parallel: R/N.

> **Trap:** Capacitors do it BACKWARDS. Capacitors add in **parallel** and combine like resistors in **series** (inverse formula). If a question swaps R and C behaviour, that's the trap.

**Worked example (series):** 10 Ω + 5 Ω + 3 Ω in series.
- R_eq = 10 + 5 + 3 = **18 Ω**.

**Worked example (parallel, two resistors):** 10 Ω and 5 Ω in parallel.
- Long way: 1/R_eq = 1/10 + 1/5 = 0.1 + 0.2 = 0.3 → R_eq = 1/0.3 = **3.33 Ω**.
- Shortcut: R_eq = (10×5)/(10+5) = 50/15 = **3.33 Ω**. ✔

**Worked example (capacitors):** 2 µF and 4 µF in parallel, then note the series case.
- Parallel: C_eq = 2 + 4 = **6 µF** (capacitors ADD in parallel).
- Series: 1/C_eq = 1/2 + 1/4 = 0.75 → C_eq = 1/0.75 = **1.33 µF**.

### Star (Y) ↔ Delta (Δ) transformation

**What is this, really?** Some circuits (like bridge networks) can't be reduced by "just add series/parallel". The Y↔Δ trick re-shapes 3 resistors wired in a triangle (Δ) into 3 resistors wired in a star (Y) — same electrical behaviour at the 3 terminals — so the circuit *then* becomes simple series/parallel.

Let star resistances be R₁, R₂, R₃ (each from a terminal to the star point).

**Y → Δ:**  (each Δ resistance = sum of pairwise star products ÷ opposite star R)
```
R₁₂ = R₁ + R₂ + (R₁R₂)/R₃
R₂₃ = R₂ + R₃ + (R₂R₃)/R₁
R₃₁ = R₃ + R₁ + (R₃R₁)/R₂
```
**Δ → Y:**  (each star R = product of two adjacent Δ resistances ÷ sum of all three)
```
R₁ = (R₁₂·R₃₁) / (R₁₂+R₂₃+R₃₁)
R₂ = (R₁₂·R₂₃) / (R₁₂+R₂₃+R₃₁)
R₃ = (R₂₃·R₃₁) / (R₁₂+R₂₃+R₃₁)
```
Use when a circuit is neither pure series nor pure parallel (e.g., bridge networks).

> 🎯 *Ratios to memorise:* For three **equal** resistors, Δ→Y gives each star R = R_Δ/3, and Y→Δ gives each Δ R = 3·R_Y. (9 Ω Δ ↔ 3 Ω Y, see §10 example.) This 3:1 ratio shows up as MCQ options.

**Worked example (Δ→Y, equal values):** delta R₁₂ = R₂₃ = R₃₁ = 9 Ω.
- Each star R = (9 × 9) / (9+9+9) = 81/27 = **3 Ω**. ✔ (Matches the 3:1 ratio: 9/3 = 3.)

## 5. AC Fundamentals

**What is this, really?** AC = voltage that swings up and down like a wave (sine wave), instead of sitting steady like DC. Household power is AC: it goes positive, back to zero, negative, back to zero, 50 times a second (50 Hz in Nepal). Key question the exam asks: "When we say 230 V, is that the peak or the effective value?" — it's **RMS**, the effective heating value.

For a sinusoid v(t) = V_m·sin(ωt):

| Term | Formula | Value (for V_m) |
|------|---------|-----------------|
| Peak (amplitude) | V_m | V_m |
| **RMS** (heating value) | V_rms = V_m/√2 | ≈ **0.707 V_m** |
| Average (half-cycle) | V_avg = 2V_m/π | ≈ **0.637 V_m** |
| Frequency | f | Hz |
| Angular frequency | ω = 2πf | rad/s |
| Period | T = 1/f | s |

**How to read this table:** V_m is the highest point the wave reaches. But the wave spends time below the peak, so it "heats/works" like a smaller steady value — that's RMS. For a sine: RMS = peak/√2 = 0.707·peak. Average over a *full* cycle = 0 (positive and negative halves cancel); average over a *half* cycle = 0.637·peak.

**Worked example:** A sine wave has peak 311 V. Find RMS and average (half-cycle).
- V_rms = 311/√2 = 311/1.414 = **220 V** (≈ household 230 V line).
- V_avg = 2×311/π = 622/3.14 = **198 V**.

- **Form factor** = V_rms / V_avg = (V_m/√2)/(2V_m/π) = π/(2√2) ≈ **1.11**
- **Peak (crest) factor** = V_m / V_rms = √2 ≈ **1.414**
- A multimeter reads **RMS**; average of a pure sine over a full cycle = 0.

> 🎯 *Exam trick:* 0.707, 0.637, 1.11, 1.414 are a memorised quartet. If they give you the peak, multiply by 0.707 for RMS. If they give RMS, divide by 0.707 (×1.414) to get peak.

### Impedance & Reactance (phasor domain)

**What is this, really?** "Impedance" (Z) = AC's version of resistance — opposition to current, but it can depend on frequency. Inductors and capacitors are "frequency-aware" resistors: their opposition *changes* with frequency.

| Element | Impedance Z | Reactance | Behaviour |
|---------|-------------|-----------|-----------|
| Resistor | Z_R = R | 0 | V, I in phase |
| Inductor | Z_L = jωL = jX_L | X_L = **2πfL** (↑ with f) | current **lags** 90° |
| Capacitor | Z_C = 1/(jωC) = −j/(ωC) = −jX_C | X_C = **1/(2πfC)** (↓ with f) | current **leads** 90° |

**Phase mnemonic:** "ELI the ICE man" — in an **L** (inductor), E (voltage) leads I (current), i.e. current **lags**. In a **C** (capacitor), I leads E. Say it 3 times and you'll never flip these.

- j = √1 (imaginary unit). Phasors: V = V∠θ.
- **Admittance** Y = 1/Z = G + jB (G = conductance, B = susceptance).
- Inductor: at DC (f=0) → short circuit (X_L=0); at high f → open.
- Capacitor: at DC → open (X_C=∞); blocks DC, passes AC.

**Worked example:** f = 50 Hz, L = 0.1 H, C = 100 µF. Find X_L and X_C.
- X_L = 2πfL = 2 × 3.14 × 50 × 0.1 = 31.4 Ω → inductor offers **31.4 Ω** at 50 Hz; double the frequency → double X_L (62.8 Ω).
- X_C = 1/(2πfC) = 1/(2 × 3.14 × 50 × 100×10⁻⁶) = 1/(0.0314) = **31.8 Ω** → capacitor *blocks low frequencies* (big X_C) and passes high ones (small X_C).

## 6. Power in AC Circuits  🎯

**What is this, really?** In AC, voltage and current may not peak at the same moment (a coil or capacitor shifts timing). So AC power splits into three books:
- **Real power P (watts):** the power that actually *does work* (heats, spins motors).
- **Reactive power Q (VAR):** power that just sloshes back and forth between source and the coil/capacitor — no net work.
- **Apparent power S (VA):** the raw total (V×I) the source has to supply, = √(P²+Q²).

The **power factor** (pf = P/S) says what fraction of the apparent power is useful. pf = 1 → everything is useful. pf = 0.5 → half is wasted sloshing.

For v = V_m sinωt, i = I_m sin(ωt − φ):

| Power | Symbol | Formula | Unit |
|-------|--------|---------|------|
| **Real / Active** (does work) | P | P = V_rms·I_rms·cosφ = I²R | Watt (W) |
| **Reactive** (stored, exchanged) | Q | Q = V_rms·I_rms·sinφ | VAR |
| **Apparent** | S | S = V_rms·I_rms = √(P²+Q²) | VA |

- **Power factor (pf)** = cosφ = **P/S** = **R/|Z|**.
- pf **leading** for capacitive load; **lagging** for inductive load. (Mnemonic: inductive loads "lag" — motors lag.)
- **Power triangle:** S² = P² + Q²,  pf = P/S = cosφ. It's a right triangle: S is the hypotenuse, P and Q are the two sides.

> 🎯 **NEC Q3:** "Power factor R/Z has maximum value of…" → **1.0**.
> pf = R/|Z| is maximum (=1.0) when the circuit is **purely resistive** (φ=0, X=0). It can never exceed 1.

> **Trap:** pf cannot be > 1, and "maximum pf" is always **1.0** — pure resistance, no reactance. Also: leading = capacitive, lagging = inductive. Don't flip them.

**Worked example:** Load draws V_rms = 230 V, I_rms = 2 A, pf = 0.8 (lagging). Find P, S, Q.
- S = V·I = 230 × 2 = **460 VA**.
- P = S × pf = 460 × 0.8 = **368 W**.
- φ = cos⁻¹(0.8) → sinφ = 0.6 → Q = S × sinφ = 460 × 0.6 = **276 VAR**.
- Check: √(368² + 276²) = √(135424 + 76176) = √211600 = 460. ✔

- Improve pf by adding a capacitor (for lagging/inductive loads) → pf-correction.

## 7. RLC Circuits & Resonance

**What is this, really?** Put an L and a C together and they fight each other: the inductor wants current to lag, the capacitor wants it to lead. At one special frequency their fight exactly cancels — that's **resonance**. At resonance the circuit "rings" best: series RLC draws *maximum* current, parallel RLC blocks *most*. Radio tuners use exactly this: adjust C until f_r matches the station you want.

- **Series RLC:** Z = R + j(X_L − X_C).
- **Resonance** occurs when **X_L = X_C** → imaginary part cancels.
- **Resonant frequency:**  **f_r = 1 / (2π√(LC))**  (ω_r = 1/√(LC)).
- At resonance (series): Z is **minimum (= R)**, current is **maximum**, pf = 1.
- At resonance (parallel): Z is **maximum**, current minimum (rejector/tank circuit).
- **Quality factor** Q = f_r / Bandwidth = ω_r L / R (series). Higher Q → sharper selectivity.
- **Bandwidth** BW = f_r / Q  (half-power frequencies where |Z| = √2·R).

> **Trap:** At *series* resonance Z is **minimum**, not maximum. (Parallel resonance is the maximum one.) The exam loves this swap.

**Worked example (resonant frequency):** L = 1 µH, C = 1 nF.
- LC = (1×10⁻⁶) × (1×10⁻⁹) = 10⁻¹⁵ s².
- √(LC) = √(10⁻¹⁵) = 10⁻⁷·√10 = 3.16×10⁻⁸ s.
- f_r = 1/(2π × 3.16×10⁻⁸) = 1/(1.987×10⁻⁷) ≈ **5.03 MHz**.

> 🎯 *Exam trick:* f_r ∝ 1/√(LC). If L is ×4 and C is ×4, f_r is ÷4 (since √16 = 4). Ratio questions are fast with this proportionality.

**RL one-liner (also tested):** In an R-L circuit with R = X_L, phase angle = 45° and current lags. tanφ = X_L/R = 1 → φ = 45°.

## 8. Network Theorems  🎯

**What is this, really?** These are shortcuts that replace a complicated circuit with a tiny one that behaves *identically* at its terminals. Think "Thevenin = boil a messy circuit down to one battery + one resistor." The exam loves Thevenin/Norton/MPT because they reduce to one-line formulas.

| Theorem | Statement / use |
|---------|-----------------|
| **Superposition** | In a **linear** circuit with multiple sources, response = sum of responses from **one source at a time** (others: voltage source→short, current source→open). |
| **Thevenin** | Any linear 2-terminal network → one voltage source **V_th** in series with **R_th**. |
| **Norton** | → one current source **I_N** in parallel with **R_N**. (I_N = V_th/R_th, R_N = R_th.) |
| **Maximum Power Transfer (MPT)** | Load gets **maximum power** when **R_L = R_th** (resistive) or **Z_L = Z_th\*** (conjugate, AC). |
| **Millman's** | Finds voltage at a node with several parallel branches in one shot. |
| **Compensation** | Branches can be replaced by dependent sources. |

### Thevenin — the two key values
- **V_th = open-circuit voltage** across the load terminals (remove load, find V across its pads).
- **R_th = input resistance** with the load removed and all **independent sources zeroed** (V-source→short, I-source→open). (Or R_th = V_oc / I_sc.)

> 🎯 **NEC Q62:** "Thevenin's equivalent voltage is…" → **the voltage across the open-circuited load terminals.**

> 🎯 **Norton:** I_N = short-circuit current at the load terminals.

> **Trap:** V_th is *open-circuit* voltage; I_N is *short-circuit* current. Swap these two words and every option looks wrong. Also, "zeroing a source" = voltage source becomes a **short** (wire), current source becomes an **open** (broken wire).

**Worked example (Thevenin, full substitutions):** A 12 V source with a 4 Ω series resistor feeds terminals A-B. Find the Thevenin equivalent and the current into a 8 Ω load.
- Step 1 — V_th: with the load removed, no current flows, so no drop across 4 Ω. V_th = open-circuit voltage = **12 V**.
- Step 2 — R_th: zero the 12 V source (→ short circuit); looking into A-B you only see the resistor. R_th = **4 Ω**.
- Step 3 — Load current: I = V_th / (R_th + R_L) = 12 / (4 + 8) = 12/12 = **1 A**.
- Step 4 — Load voltage: V_L = I × R_L = 1 × 8 = **8 V**.

### Maximum Power Transfer Theorem  🎯
- Condition (DC/resistive): **R_L = R_th**.
- Condition (AC, complex): **Z_L = Z_th\*** (the **complex conjugate** — same resistance, opposite reactance). So inductive source → capacitive load.
- Maximum power delivered: **P_max = V_th² / (4·R_th)**.
- **Efficiency at MPT = 50%** (half the power is dissipated in the source's internal resistance).

> 🎯 **NEC Q2:** "Maximum power that can be transferred from source to load is…" → **50%**.
> 🎯 **NEC Q63:** "If Z_eq's reactance is **inductive**, what is nature of Z_L?" → **Capacitive** (conjugate: +jX source ↔ −jX load).

> **Trap (the big one):** efficiency at max power transfer is **50%, NOT 100%**. Why: at R_L = R_th, the load and the internal resistor each burn the same power, so half the power is wasted inside the source. MPT is about *power*, not *efficiency* — efficiency peaks when R_L ≫ R_th (≈100%, but at tiny power).

**Worked example (MPT, full substitutions):** V_th = 12 V, R_th = 4 Ω.
- Match condition: R_L = R_th = **4 Ω**.
- Total resistance: R_th + R_L = 4 + 4 = 8 Ω. Current: I = 12/8 = 1.5 A.
- P_max = V_th²/(4·R_th) = 12²/(4×4) = 144/16 = **9 W**. (Check: load gets I²R_L = 1.5²×4 = 2.25×4 = 9 W. ✔)
- Efficiency = 50% (the other 9 W burns in R_th).

- MPT is about **maximum power**, NOT maximum efficiency. Efficiency is maximised when R_L ≫ R_th (≈100%, but at low power).

## 9. Decibel (dB) & Power Gain  🎯

**What is this, really?** dB is a *ratio* language: instead of saying "100 times bigger", you say "+20 dB". It's logarithmic, so huge gains become small numbers. Power uses 10·log; voltage uses 20·log (because power ∝ voltage², and log of a square = 2× the log).

- **Power ratio in dB:**  N_dB = 10·log₁₀(P₂/P₁).
- **Voltage ratio in dB** (same impedance):  N_dB = 20·log₁₀(V₂/V₁).  *(because P ∝ V²)*
- **Power gain with DIFFERENT input/output impedances** (Z₁ = source-side, Z₂ = load-side):

  N = P₂/P₁ = (V₂²/Z₂)/(V₁²/Z₁) = (V₂/V₁)²·(Z₁/Z₂)
  **N_dB = 20·log₁₀(V₂/V₁) + 10·log₁₀(Z₁/Z₂)**

> 🎯 **NEC Q1:** "Decibel relation for power gain is…" → the option with **20log(V₂/V₁) + 10log(Z₁/Z₂)** (option **c** in the model paper).
> **Derive it** (as above) so you can pick the right option regardless of how they shuffle choices.

- Quick dB anchors: +3 dB ≈ ×2 power; +10 dB = ×10 power; +20 dB = ×10 power = ×10 voltage.
- 0 dB = equal power (not "off").

**Worked example:** V₂/V₁ = 10, Z₁/Z₂ = 1 (same impedance).
- N_dB = 20·log₁₀(10) + 10·log₁₀(1) = 20×1 + 10×0 = **20 dB**.
- Sanity check: ×10 in voltage = ×100 in power = 10·log(100) = 20 dB. ✔

> 🎯 *Exam trick:* 10·log(2) ≈ 3 dB, 20·log(2) ≈ 6 dB (voltage). These anchors let you eyeball options without a calculator.

## 10. Worked mini-examples (exam-style)

1. **MPT:** V_th = 12 V, R_th = 4 Ω → R_L = 4 Ω, P_max = 12²/(4·4) = 144/16 = **9 W**, efficiency **50%**.
2. **Resonance:** L = 1 µH, C = 1 nF → LC = 10⁻¹⁵; √(LC) = 3.16×10⁻⁸; f_r = 1/(2π×3.16×10⁻⁸) ≈ **5.03 MHz**.
3. **pf:** P = 60 W, S = 100 VA → pf = 60/100 = **0.6** (lagging if inductive). Q = √(100²−60²) = √(10000−3600) = √6400 = **80 VAR**.
4. **Δ→Y:** delta R₁₂=R₂₃=R₃₁=9 Ω → each star R = (9·9)/(9+9+9) = 81/27 = **3 Ω**.
5. **Ohm/Power combo:** 230 V across a 460 Ω heater → I = 230/460 = 0.5 A; P = 230 × 0.5 = **115 W**.
6. **KVL loop:** 5 V source, 2 Ω then 3 Ω in series → I = 5/(2+3) = 1 A; drops: 1×2 = 2 V and 1×3 = 3 V; check 2+3 = 5 ✔.

## 11. 🎯 NEC-Favourite Facts (Ch 1 electrical) — memorise

1. **Passive element = Resistor** (R, L, C passive; transistor/op-amp/source active).
2. **Thevenin voltage = open-circuit load voltage**; R_th = sources-zeroed input R.
3. **Maximum Power Transfer:** R_L = R_th; **P_max = V_th²/4R_th**; **efficiency = 50%**; AC → conjugate match (inductive Z_eq ↔ **capacitive** Z_L).
4. **Power factor = R/|Z| = P/S; maximum = 1.0** (purely resistive).
5. **RL circuit with R = X_L → phase angle 45°** (current **lagging** for inductive).
6. **dB power gain (different Z): 20log(V₂/V₁) + 10log(Z₁/Z₂).**
7. **Resonant frequency f_r = 1/(2π√LC)**; at resonance series Z is minimum (=R).
8. **V_rms = 0.707 V_peak; V_avg = 0.637 V_peak; form factor 1.11; peak factor 1.414.**
9. **KCL = charge (node), KVL = energy (loop).**
10. **Superposition** valid only for **linear** circuits; one source at a time.
11. **Ohm's law V = IR; P = VI = I²R = V²/R** — rearrange instantly.
12. **Δ↔Y equal-resistor ratio 3:1** (9 Ω Δ ↔ 3 Ω Y).

---

*Read top-to-bottom: §1 quantities → §2 passive/active → §3 KCL/KVL → §4 series/parallel + Y-Δ → §5 AC basics + reactance → §6 AC power → §7 resonance → §8 theorems + MPT → §9 dB → §10 worked numbers → §11 final memorise list. Everything you need for this chapter's MCQs is above — no external reference required.*