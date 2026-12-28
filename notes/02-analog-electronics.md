# 02 — Analog Electronics: Semiconductors, Devices, Oscillators, Amplifiers  (Syllabus Ch 1, part 2)

> Covers: semiconductor devices (diode, BJT, MOSFET, EEPROM), signal generators/oscillators, amplifiers, feedback, op-amp.
> 🎯 = NEC-favourite fact (appeared in official model paper).

---

## 1. Semiconductor Basics

- **Materials:** Si (silicon) dominates — cheap, robust, wide bandgap (~1.1 eV); Ge (~0.7 eV) older.
- **Intrinsic:** pure semiconductor; n = p (carrier concentration); conductivity rises with temperature.
- **Doping (extrinsic):** add impurities to create carriers.
  - **n-type:** dope with **pentavalent** (P, As, Sb) → extra **electrons** = **majority carriers**; holes = minority.
  - **p-type:** dope with **trivalent** (B, Al) → extra **holes** = majority; electrons = minority.
- **Fermi level:** moves toward conduction band in n-type, toward valence band in p-type.
- **Drift** (field-driven) vs **diffusion** (concentration-driven) current.

## 2. P-N Junction Diode

- **Depletion region** forms at the junction; **barrier potential**: **0.7 V (Si)**, **0.3 V (Ge)**.
- **Forward bias:** p-side → +, n-side → −; current flows once V > knee voltage (~0.7 V Si). Low resistance.
- **Reverse bias:** blocks current; tiny **reverse saturation current** I₀; breakdown at high V (**Zener/avalanche**).
- V-I curve: exponential forward, ~flat reverse, sharp breakdown.

### Diode applications
| Application | Function |
|-------------|----------|
| **Rectifier** | AC → DC: **half-wave** (1 pulse/cycle), **full-wave** (centre-tap), **bridge** (2 diodes, no CT) |
| **Zener diode** | voltage **regulation/reference** (operates in reverse breakdown) |
| Clipper / Clamper | limits waveform level / shifts DC level |
| LED | light emission (forward bias) |
| Photodiode | light → current (reverse bias) |
| Varactor | voltage-variable capacitance (tuning) |
| Tunnel diode | negative resistance (high freq, oscillator) |

- **Ripple factor** (full-wave rectifier) ≈ 0.0482 (4.82%); half-wave ≈ 1.21.
- Rectifier efficiency: full-wave ≈ 40.6% (bridge/CT theoretical max ~81% w/ filters concepts aside).

## 3. EEPROM & Floating-Gate Memory  🎯

- **EEPROM** = Electrically Erasable Programmable ROM (non-volatile).
- Cell = **MOS transistor with a FLOATING GATE** (surrounded by oxide, no DC path to it) + a **control gate**.
- **FLOTOX** = Floating-gate Tunnel OXide cell: a **thin tunnel oxide** window exists between the **floating gate and the drain**.
- **Programming/erasing** uses **Fowler–Nordheim tunnelling** through that thin oxide (~high field).
- **Tunnel oxide thickness ≈ 8–10 nm (~100 Å)** — much thinner than the normal gate oxide.

> 🎯 **NEC Q4:** "EEPROM has drain and floating gate gap of…" → **10 nm** (option b). The tunnel oxide is "typically less than 10 nm (100 Å)" per device literature.

- **Flash memory** = a block-erasable EEPROM variant (NOR/NAND); same floating-gate principle.
- Non-volatile: charge stays on the floating gate for years (no power needed).

## 4. BJT (Bipolar Junction Transistor)

- Three layers: **Emitter (E) – Base (B) – Collector (C)**; two junctions. Types: **NPN** (most common), **PNP**.
- **NPN:** collector–emitter current flows when base is driven higher; conventional current E→C.
- Current relations (always):
  **I_E = I_B + I_C**,  **I_C = β·I_B** (β = h_FE, current gain ≈ 50–300),  **I_C = α·I_E** (α = β/(β+1) ≈ 0.95–0.99).
- **Operation regions:**
  | Region | Junctions | Use |
  |--------|-----------|-----|
  | **Cut-off** | both reverse | OFF (switch open) |
  | **Active** | E-B forward, C-B reverse | **amplification** |
  | **Saturation** | both forward | ON (switch closed) |
- **Input characteristic:** I_B vs V_BE (≈0.7 V turn-on for Si).
- **Output characteristic:** I_C vs V_CE at various I_B; load line intersects for Q-point.

### BJT configurations  🎯
| Config | Input | Output | Current gain | Impedance | Phase | Notes |
|--------|-------|--------|--------------|-----------|-------|-------|
| **CB** (Common Base) | **Emitter** | **Collector** | α (<1) | **low Z_in, high Z_out** | 0° | no current gain, high voltage gain, high freq |
| **CE** (Common Emitter) | Base | Collector | β (high) | medium | **180°** | most common amp; power gain |
| **CC** (Common Collector / emitter follower) | Base | Emitter | ≈1 | **high Z_in, low Z_out** | 0° | buffer/impedance matching |

> 🎯 **NEC Q63:** "In Common Base configuration, the input and output terminals are…" → **Emitter and Collector**.

- **Biasing:** fix a stable Q-point (voltage-divider bias is most stable).
- **h-parameters:** h_ie (Z_in), h_fe (β), h_re, h_oe for CE model.

## 5. MOSFET & FET

- **FET** = voltage-controlled, high input impedance, unipolar (majority carrier only).
- Types: **JFET** (depletion-only), **MOSFET** (enhancement & depletion).
- **MOSFET channels:** n-channel / p-channel; modes: **enhancement (E)** (normally OFF) & **depletion (D)** (normally ON).
- **E-MOSFET turns ON when V_GS exceeds threshold V_th.**

> 🎯 **NEC Q64 (AExE-shared):** "For an n-channel E-MOSFET, V_th = 5 V, condition to turn ON?" → **V_GS > 5 V** (option c). Gate–source voltage must exceed threshold to create the channel.

- **MOSFET terminals:** Gate (G), Source (S), Drain (D), (Body/Bulk). Gate is insulated by oxide → near-zero gate current.
- Advantages over BJT: very high input Z, low power, scalable → basis of VLSI/CMOS.
- **CMOS** = complementary n-MOS + p-MOS pair → low static power; standard in ICs.

## 6. Signal Generators / Oscillators

An oscillator produces a periodic waveform with **no input** (uses positive feedback).

### Barkhausen criterion (for linear oscillators)
- **Loop gain |Aβ| ≥ 1** and **loop phase shift = 0° (or 360°·n)** → sustained oscillation.

| Oscillator | Frequency set by | Range/notes |
|------------|------------------|-------------|
| **Crystal** | **piezoelectric** quartz resonance | very stable, fixed f |
| **RC phase-shift** | 3 RC sections (each 60°) | low freq (audio) |
| **LC — Hartley** | tuned L·C (tapped inductor) | RF |
| **LC — Colpitts** | capacitive divider + L | RF |
| **Relaxation (UJT / 555)** | R·C charging (square/triangle) | non-sinusoidal |

> 🎯 **NEC (AExE Q61):** "A …… oscillator generates electrical oscillation of constant frequency based on the **piezoelectric** effect." → **Crystal oscillator** (quartz vibrates mechanically at an electrically-determined frequency; piezoelectric effect converts voltage↔strain).

- **555 timer:** astable (free-running square wave) & monostable (one-shot); f depends on external R, C.
- **UJT (unijunction transistor):** relaxation oscillator, generates sawtooth/pulses.
- Frequency stability: crystal ≫ LC ≫ RC.

### Heisenberg uncertainty & signal generation  🎯
- Time–bandwidth uncertainty: **Δf · Δt ≥ ~1** (a signal cannot be both arbitrarily short in time and arbitrarily precise in frequency).
- So you cannot instantaneously generate a *single exact frequency*; a real generated signal always occupies a **band**.

> 🎯 **NEC Q5:** "Heisenberg principle of uncertainty says…" (signal-generation options) → **"Signal of band 100 MHz – 105 MHz can be generated"** (option d). The point: an oscillator/generator produces a **band of frequencies**, not a mathematical point.

## 7. Amplifiers

An amplifier increases signal power/amplitude using a transistor (needs a **load** and a **Q-point in active region**).

### Gain & parameters
- **Voltage gain** A_v = V_out/V_in; **current gain** A_i; **power gain** A_p = A_v·A_i.
- **Bandwidth (BW)** = f_high − f_low; **gain-bandwidth product** ≈ constant.
- **Coupling methods:** **RC** (capacitor-coupled), **transformer**, **direct** (DC-coupled, for ICs).
- **Load line** (DC & AC) intersects output curves → sets Q-point; improper Q → clipping.

### Amplifier classes (by conduction angle — how much of the input cycle the device conducts)
| Class | Conduction angle | Efficiency (max) | Linearity | Typical use |
|-------|------------------|------------------|-----------|-------------|
| **A** | 360° | ~**25–50%** | best | low-power, high-fidelity |
| **AB** | 180–360° | ~30–70% | good | audio (compromise) |
| **B** | 180° | ~**78.5%** (push-pull) | crossover distortion | push-pull output |
| **C** | **< 180°** | high (>60–80%) | poor (needs tuned LC) | **RF / UHF amplification** |
| **D** | switching | very high (~90%+) | digital | switching/PWM audio |
| **E** | switching (resonant) | high | — | RF, high efficiency |

> 🎯 **NEC Q6:** "UHF frequency signal can be amplified using…" → **Class C amplifier** (option c). Class C conducts <180°, is very efficient, and (with a tuned/resonant LC load) reconstructs the sine at RF/UHF.

> 🎯 **NEC Q64 (shared):** "Efficiency of a Class B push-pull amplifier is approximately…" → **78.5%** (option c) = π/4 ≈ 0.7854.

- **Class A** efficiency max 50% (theoretical, with inductor/transformer coupling); practical ~25%.
- **Push-pull** (Class B): two devices handle alternate half-cycles; cancels even harmonics; needs centre-tap transformer or complementary pair.
- **Crossover distortion** in Class B → reduced by Class **AB** (slightly >180° conduction).

## 8. Negative Feedback  🎯

- Feed a fraction **β** of output back **inverted** to input: **A_f = A / (1 + Aβ)**.
- **Loop gain** = Aβ; **1 + Aβ** = "amount of feedback"; >1 → negative feedback.

| Negative feedback does | Positive feedback does |
|------------------------|------------------------|
| **Reduces** gain | increases gain |
| **Increases** bandwidth | reduces bandwidth |
| Reduces distortion & noise | increases distortion |
| Increases linearity/stability | can oscillate |
| Changes (↑) input/output Z (depends on topology) | — |

- **Gain-bandwidth extension:** BW_with-feedback ≈ BW × (1 + Aβ).
- Four feedback topologies: voltage-series, voltage-shunt, current-series, current-shunt (each changes Z differently).

## 9. Operational Amplifier (Op-Amp)

- High-gain differential amplifier; ideal model:
  - **Infinite open-loop gain**, **infinite input impedance**, **zero output impedance**, infinite bandwidth, zero offset.
- **Two inputs:** inverting (−) and non-inverting (+); output = A_OL(V₊ − V₋).
- **Virtual short:** with negative feedback, V₊ ≈ V₋.
- Basic circuits:
  - **Inverting amp:** gain = −R_f/R_in.
  - **Non-inverting amp:** gain = 1 + R_f/R_in.
  - **Voltage follower:** gain = 1 (buffer).
  - **Summer, comparator, integrator, differentiator.**
- **Slew rate** = max dV/dt; **CMRR** = common-mode rejection; **offset voltage**.
- Real op-amp: 741 (classic); rail-to-rail, gain-bandwidth product limited.

## 10. 🎯 NEC-Favourite Facts (Ch 1 electronics) — memorise

1. **EEPROM drain–floating-gate (tunnel oxide) gap ≈ 10 nm** (FLOTOX, Fowler–Nordheim tunnelling).
2. **Heisenberg uncertainty → generator produces a band** (e.g., 100–105 MHz), not a single frequency.
3. **UHF amplification → Class C** amplifier (conduction <180°, efficient, tuned load).
4. **Class B push-pull efficiency ≈ 78.5%** (= π/4).
5. **Crystal oscillator = piezoelectric effect** (constant frequency, very stable).
6. **Common Base: input = Emitter, output = Collector** (α<1, high voltage gain, low Z_in).
7. **n-channel E-MOSFET, V_th=5 V → ON when V_GS > 5 V.**
8. **Passive element = Resistor** (see note 01).
9. **Barrier/knee voltage: Si 0.7 V, Ge 0.3 V**; Zener regulates in reverse breakdown.
10. **BJT: I_E = I_B + I_C, I_C = βI_B**; active region for amplification, cut-off/saturation for switching.
11. **Negative feedback: gain ↓, bandwidth ↑, distortion ↓, stability ↑** (A_f = A/(1+Aβ)).
12. **Ideal op-amp: infinite gain & Z_in, zero Z_out**; virtual short under negative feedback.
