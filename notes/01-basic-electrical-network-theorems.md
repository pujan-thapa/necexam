# 01 — Basic Electrical Engineering & Network Theorems  (Syllabus Ch 1, part 1)

> Covers: basic concepts, passive elements, AC fundamentals, network theorems.
> 🎯 = NEC-favourite fact (appeared in official model paper). Double-check every formula by re-deriving.

---

## 1. Basic Quantities & Ohm's Law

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
- Resistivity: R = ρ·L/A (ρ = resistivity, L = length, A = cross-section).
- Temperature: R rises with temperature for metals (positive temp. coefficient).

## 2. Passive vs Active Elements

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

## 3. Kirchhoff's Laws

- **KCL (Current Law):** algebraic sum of currents at any node = 0  (ΣI_in = ΣI_out). *Charge conservation.*
- **KVL (Voltage Law):** algebraic sum of voltages around any closed loop = 0  (ΣV = 0). *Energy conservation.*
- Use KCL for nodes (nodal analysis), KVL for meshes (mesh analysis).

## 4. Series & Parallel Combination

| | Series | Parallel |
|--|--------|----------|
| Resistors | R_eq = R₁+R₂+… | 1/R_eq = 1/R₁+1/R₂+… |
| Inductors | L_eq = L₁+L₂+… | 1/L_eq = 1/L₁+1/L₂+… |
| Capacitors | 1/C_eq = 1/C₁+1/C₂+… | C_eq = C₁+C₂+… |
| Current | same through all | divides |
| Voltage | divides | same across all |

- Two resistors in parallel: R_eq = R₁R₂/(R₁+R₂).
- N equal resistors in series: N·R; in parallel: R/N.

### Star (Y) ↔ Delta (Δ) transformation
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

## 5. AC Fundamentals

For a sinusoid v(t) = V_m·sin(ωt):

| Term | Formula | Value (for V_m) |
|------|---------|-----------------|
| Peak (amplitude) | V_m | V_m |
| **RMS** (heating value) | V_rms = V_m/√2 | ≈ **0.707 V_m** |
| Average (half-cycle) | V_avg = 2V_m/π | ≈ **0.637 V_m** |
| Frequency | f | Hz |
| Angular frequency | ω = 2πf | rad/s |
| Period | T = 1/f | s |

- **Form factor** = V_rms / V_avg = (V_m/√2)/(2V_m/π) = π/(2√2) ≈ **1.11**
- **Peak (crest) factor** = V_m / V_rms = √2 ≈ **1.414**
- A multimeter reads **RMS**; average of a pure sine over a full cycle = 0.

### Impedance & Reactance (phasor domain)
| Element | Impedance Z | Reactance | Behaviour |
|---------|-------------|-----------|-----------|
| Resistor | Z_R = R | 0 | V, I in phase |
| Inductor | Z_L = jωL = jX_L | X_L = **2πfL** (↑ with f) | current **lags** 90° |
| Capacitor | Z_C = 1/(jωC) = −j/(ωC) = −jX_C | X_C = **1/(2πfC)** (↓ with f) | current **leads** 90° |

- j = √1 (imaginary unit). Phasors: V = V∠θ.
- **Admittance** Y = 1/Z = G + jB (G = conductance, B = susceptance).
- Inductor: at DC (f=0) → short circuit (X_L=0); at high f → open.
- Capacitor: at DC → open (X_C=∞); blocks DC, passes AC.

## 6. Power in AC Circuits  🎯

For v = V_m sinωt, i = I_m sin(ωt − φ):

| Power | Symbol | Formula | Unit |
|-------|--------|---------|------|
| **Real / Active** (does work) | P | P = V_rms·I_rms·cosφ = I²R | Watt (W) |
| **Reactive** (stored, exchanged) | Q | Q = V_rms·I_rms·sinφ | VAR |
| **Apparent** | S | S = V_rms·I_rms = √(P²+Q²) | VA |

- **Power factor (pf)** = cosφ = **P/S** = **R/|Z|**.
- pf **leading** for capacitive load; **lagging** for inductive load.
- **Power triangle:** S² = P² + Q²,  pf = P/S = cosφ.

> 🎯 **NEC Q3:** "Power factor R/Z has maximum value of…" → **1.0**.
> pf = R/|Z| is maximum (=1.0) when the circuit is **purely resistive** (φ=0, X=0). It can never exceed 1.

- Improve pf by adding a capacitor (for lagging/inductive loads) → pf-correction.

## 7. RLC Circuits & Resonance

- **Series RLC:** Z = R + j(X_L − X_C).
- **Resonance** occurs when **X_L = X_C** → imaginary part cancels.
- **Resonant frequency:**  **f_r = 1 / (2π√(LC))**  (ω_r = 1/√(LC)).
- At resonance (series): Z is **minimum (= R)**, current is **maximum**, pf = 1.
- At resonance (parallel): Z is **maximum**, current minimum (rejector/tank circuit).
- **Quality factor** Q = f_r / Bandwidth = ω_r L / R (series). Higher Q → sharper selectivity.
- **Bandwidth** BW = f_r / Q  (half-power frequencies where |Z| = √2·R).

## 8. Network Theorems  🎯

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

### Maximum Power Transfer Theorem  🎯
- Condition (DC/resistive): **R_L = R_th**.
- Condition (AC, complex): **Z_L = Z_th\*** (the **complex conjugate** — same resistance, opposite reactance).
- Maximum power delivered: **P_max = V_th² / (4·R_th)**.
- **Efficiency at MPT = 50%** (half the power is dissipated in the source's internal resistance).

> 🎯 **NEC Q2:** "Maximum power that can be transferred from source to load is…" → **50%**.
> 🎯 **NEC Q63:** "If Z_eq's reactance is **inductive**, what is nature of Z_L?" → **Capacitive** (conjugate: +jX source ↔ −jX load).

- MPT is about **maximum power**, NOT maximum efficiency. Efficiency is maximised when R_L ≫ R_th (≈100%, but at low power).

## 9. Decibel (dB) & Power Gain  🎯

- **Power ratio in dB:**  N_dB = 10·log₁₀(P₂/P₁).
- **Voltage ratio in dB** (same impedance):  N_dB = 20·log₁₀(V₂/V₁).  *(because P ∝ V²)*
- **Power gain with DIFFERENT input/output impedances** (Z₁ = source-side, Z₂ = load-side):

  N = P₂/P₁ = (V₂²/Z₂)/(V₁²/Z₁) = (V₂/V₁)²·(Z₁/Z₂)
  **N_dB = 20·log₁₀(V₂/V₁) + 10·log₁₀(Z₁/Z₂)**

> 🎯 **NEC Q1:** "Decibel relation for power gain is…" → the option with **20log(V₂/V₁) + 10log(Z₁/Z₂)** (option **c** in the model paper).
> **Derive it** (as above) so you can pick the right option regardless of how they shuffle choices.

- Quick dB anchors: +3 dB ≈ ×2 power; +10 dB = ×10 power; +20 dB = ×10 power = ×10 voltage.
- 0 dB = equal power (not "off").

## 10. Worked mini-examples (exam-style)

1. **MPT:** V_th = 12 V, R_th = 4 Ω → R_L = 4 Ω, P_max = 12²/(4·4) = 144/16 = **9 W**, efficiency 50%.
2. **Resonance:** L = 1 µH, C = 1 nF → f_r = 1/(2π√(10⁻⁶·10⁻⁹)) = 1/(2π·10⁻⁷·… ) → compute √(LC)=√(10⁻¹⁵)≈3.16×10⁻⁸ → f_r ≈ **5.03 MHz**.
3. **pf:** P = 60 W, S = 100 VA → pf = 0.6 (lagging if inductive). Q = √(100²−60²) = 80 VAR.
4. **Δ→Y:** delta R₁₂=R₂₃=R₃₁=9 Ω → each star R = (9·9)/(27) = **3 Ω**.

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
