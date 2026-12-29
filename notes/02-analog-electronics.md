# 02 — Analog Electronics: Semiconductors, Devices, Oscillators, Amplifiers  (Syllabus Ch 1, part 2)

> Covers: semiconductor devices (diode, BJT, MOSFET, EEPROM), signal generators/oscillators, amplifiers, feedback, op-amp.
> 🎯 = NEC-favourite fact (appeared in official model paper).

---

## 🔴 Top 10 most-tested facts in this chapter (memorise FIRST)

If you learn nothing else, learn these 10 — they are the highest-frequency MCQ facts in analog electronics:

1. **Diode = one-way valve for current.** Forward bias → conducts; reverse bias → blocks. Barrier (knee) voltage: **0.7 V for silicon, 0.3 V for germanium**.
2. **BJT is current-controlled:** a small base current controls a big collector current. **I_C = β·I_B** (β = 50–300), **I_E = I_B + I_C**, **I_C = α·I_E**.
3. **BJT regions = switch states:** **Cut-off** (both junctions reverse) = OFF; **Saturation** (both forward) = ON (V_CE ≈ 0.2 V); **Active** (E-B forward, C-B reverse) = amplification.
4. **Zener diode regulates voltage** — it works in *reverse breakdown*. (Trap: Zeners are used in reverse, not forward.)
5. **Rectifiers:** half-wave (1 diode, wasteful), full-wave centre-tap (2 diodes), **bridge (4 diodes, no centre-tap needed)**. Ripple: half-wave ≈ 1.21, full-wave ≈ 0.0482.
6. **Op-amp ideal rules:** infinite open-loop gain, infinite input impedance (zero input current), zero output impedance. With negative feedback: **virtual short** (V₊ ≈ V₋). Inverting gain = −R_f/R_in; non-inverting = 1 + R_f/R_in.
7. **Voltage-divider bias is the most stable BJT bias** (fixed bias is the least stable — temperature drifts the Q-point).
8. **Crystal oscillator = piezoelectric effect**; most frequency-stable. Stability ranking: **crystal ≫ LC ≫ RC**.
9. **Amplifier classes:** Class A conducts 360° (best linearity, worst efficiency ~25–50%); **Class B = 180°, push-pull efficiency ≈ 78.5%** (= π/4); **Class C < 180° → used for RF/UHF** (high efficiency, tuned LC load).
10. **Negative feedback:** gain ↓, bandwidth ↑, distortion ↓, stability ↑. Formula: **A_f = A/(1+Aβ)**.

---

## 1. Semiconductor Basics

**What is this, really?** A semiconductor (silicon) sits between a conductor (copper: electrons flow freely) and an insulator (rubber: they don't flow). Its magic trick: we can *tune* how easily it conducts — add a tiny amount of impurity ("doping") and it becomes a good conductor. All electronics in this chapter is built on that one trick.

- **Materials:** Si (silicon) dominates — cheap, robust, wide bandgap (~1.1 eV); Ge (~0.7 eV) older.
- **Intrinsic:** pure semiconductor; n = p (carrier concentration); conductivity rises with temperature. *(Pure silicon: electrons and holes come in equal pairs, so it barely conducts. Heat frees more pairs → conducts more.)*
- **Doping (extrinsic):** add impurities to create carriers.
  - **n-type:** dope with **pentavalent** (P, As, Sb) → extra **electrons** = **majority carriers**; holes = minority. *(Atom with 5 outer electrons: 4 bond, 1 is free = extra electron → "negative" carriers.)*
  - **p-type:** dope with **trivalent** (B, Al) → extra **holes** = majority; electrons = minority. *(Atom with 3 outer electrons: leaves one bond empty = a "hole" that acts like a positive charge.)*
- **Fermi level:** moves toward conduction band in n-type, toward valence band in p-type.
- **Drift** (field-driven) vs **diffusion** (concentration-driven) current. *(Drift = charges pushed by an electric field; diffusion = charges spreading from a crowded area to an empty one, like smoke diffusing.)*

**Memory hook:** pentavalent → n-type (5 > 4, extra electron). Trivalent → p-type (missing one, extra hole). Say it as "P-n: **P**entavalent → **n**; **T**rivalent → **p**".

## 2. P-N Junction Diode

**What is this, really?** A diode is a **one-way valve for electricity** — like a check valve that lets water flow only one direction. Join p-type and n-type silicon and current flows easily only one way: from p to n when the voltage pushes it that way ("forward bias"), and not at all the other way ("reverse bias").

- **Depletion region** forms at the junction; **barrier potential**: **0.7 V (Si)**, **0.3 V (Ge)**.
- **Forward bias:** p-side → +, n-side → −; current flows once V > knee voltage (~0.7 V Si). Low resistance.
- **Reverse bias:** blocks current; tiny **reverse saturation current** I₀; breakdown at high V (**Zener/avalanche**).
- V-I curve: exponential forward, ~flat reverse, sharp breakdown.

**Think of it as a door:** below 0.7 V the door is locked (almost no current); above 0.7 V the door swings open and current rises steeply. In reverse, the door is bolted shut — until voltage gets so high the door breaks (breakdown).

> 🎯 *Exam numbers:* **0.7 V silicon / 0.3 V germanium** appear almost every year. Trap: don't mix them — Si = 0.7, Ge = 0.3.

### Diode applications

**What is this, really?** Same one-way valve, used in different jobs: converting AC to DC (rectifiers), holding a voltage steady (Zener), shaping waveforms (clippers/clampers), turning electricity into light (LED) and light into electricity (photodiode).

| Application | Function |
|-------------|----------|
| **Rectifier** | AC → DC: **half-wave** (1 pulse/cycle), **full-wave** (centre-tap), **bridge** (2 diodes... see trap below) |
| **Zener diode** | voltage **regulation/reference** (operates in reverse breakdown) |
| Clipper / Clamper | limits waveform level / shifts DC level |
| LED | light emission (forward bias) |
| Photodiode | light → current (reverse bias) |
| Varactor | voltage-variable capacitance (tuning) |
| Tunnel diode | negative resistance (high freq, oscillator) |

> **Trap on bridge rectifiers:** the classical bridge uses **4 diodes** (the file's original "2 diodes" refers to the *centre-tap* full-wave rectifier which uses 2). Safe exam answer: **half-wave = 1 diode; centre-tap full-wave = 2 diodes; bridge = 4 diodes**. If an option says "bridge uses fewer diodes than centre-tap", it's wrong — bridge needs 4 but the advantage is *no centre-tap transformer needed*.

**Rectifier comparison (numbers to memorise):**

| Rectifier | Diodes | Pulses per cycle | Ripple factor | Max efficiency |
|-----------|--------|------------------|---------------|----------------|
| Half-wave | 1 | 1 | ≈ 1.21 | ≈ **40.6%** |
| Full-wave (CT) | 2 | 2 | ≈ 0.0482 | ≈ **81.2%** |
| Bridge | 4 | 2 | ≈ 0.0482 | ≈ **81.2%** |

*(Original note said "full-wave ≈ 40.6%... max ~81%" — corrected here: **half-wave = 40.6%, full-wave = 81.2%**. The half-wave wastes the whole negative half-cycle; full-wave flips it to use both halves.)*

- **Ripple factor** (full-wave rectifier) ≈ 0.0482 (4.82%); half-wave ≈ 1.21.
- Rectifier efficiency: half-wave ≈ 40.6%; full-wave ≈ 81.2% (theoretical max).

**Worked example (ripple):** A rectifier output has 2 V of ripple riding on 10 V DC. Ripple factor = 2/10 = **0.2** — much worse than full-wave's 0.0482, so this design is poor; a filter capacitor or full-wave topology would fix it.

## 3. EEPROM & Floating-Gate Memory  🎯

**What is this, really?** EEPROM is memory that keeps its data with the power OFF (like a USB stick). Its trick: a transistor whose control gate is *surrounded by insulation* on all sides except one thin window — charge gets trapped inside and stays trapped for years, "remembering" a 1. Reading = checking whether charge is trapped or not. Erasing = shooting the charge back out through the thin window.

- **EEPROM** = Electrically Erasable Programmable ROM (non-volatile).
- Cell = **MOS transistor with a FLOATING GATE** (surrounded by oxide, no DC path to it) + a **control gate**.
- **FLOTOX** = Floating-gate Tunnel OXide cell: a **thin tunnel oxide** window exists between the **floating gate and the drain**.
- **Programming/erasing** uses **Fowler–Nordheim tunnelling** through that thin oxide (~high field).
- **Tunnel oxide thickness ≈ 8–10 nm (~100 Å)** — much thinner than the normal gate oxide.

> 🎯 **NEC Q4:** "EEPROM has drain and floating gate gap of…" → **10 nm** (option b). The tunnel oxide is "typically less than 10 nm (100 Å)" per device literature.

- **Flash memory** = a block-erasable EEPROM variant (NOR/NAND); same floating-gate principle.
- Non-volatile: charge stays on the floating gate for years (no power needed).

> 🎯 *Exam trick:* the number **10 nm (100 Å)** and the words **floating gate + tunnel oxide** are the whole question. "Fowler–Nordheim tunnelling" is the mechanism name if they ask for it.

## 4. BJT (Bipolar Junction Transistor)

**What is this, really?** A BJT is a **current-controlled valve** — and the single most important device in electronics. A *tiny* current into the base unlocks a *big* current flowing from collector to emitter. Two jobs: (1) **switch** — tiny base current turns it fully ON or fully OFF; (2) **amplifier** — keep it in the "in-between" (active) region so small input wiggles become big output wiggles.

It's like a faucet: the small force on the handle (I_B) controls the huge water flow (I_C). A little handle effort = a lot of water.

- Three layers: **Emitter (E) – Base (B) – Collector (C)**; two junctions. Types: **NPN** (most common), **PNP**.
- **NPN:** collector–emitter current flows when base is driven higher; conventional current E→C.
- Current relations (always):
  **I_E = I_B + I_C**,  **I_C = β·I_B** (β = h_FE, current gain ≈ 50–300),  **I_C = α·I_E** (α = β/(β+1) ≈ 0.95–0.99).

**Worked example (all substitutions):** β = 100, base current I_B = 1 mA.
- I_C = β·I_B = 100 × 1 mA = **100 mA**. (That's the "valve" effect: 1 mA in, 100 mA out.)
- I_E = I_B + I_C = 1 mA + 100 mA = **101 mA**.
- Check with α: α = β/(β+1) = 100/101 = 0.990; I_C = α·I_E = 0.990 × 101 mA = **100 mA**. ✔

> 🎯 *Why the exam loves this:* I_E = I_B + I_C is a conservation law (water in = water out + spill). Any MCQ giving two of the three currents asks for the third — 30-second question if you know the equation.

- **Operation regions:**

| Region | Junctions | Switch meaning | Voltage signature | Use |
|--------|-----------|---------------|-------------------|-----|
| **Cut-off** | both reverse | **OFF** (open switch) | V_BE < 0.7 V, I_C ≈ 0 | switch open |
| **Active** | E-B forward, C-B reverse | amplifier zone | V_BE ≈ 0.7 V, V_CE between ~0.2 V and V_CC | **amplification** |
| **Saturation** | both forward | **ON** (closed switch) | V_BE ≈ 0.7 V, **V_CE ≈ 0.2 V** (tiny) | switch closed |

> 🎯 *Region signature trick:* **"Active = amplify; cut-off = OFF; saturation = ON."** If asked which region for amplification → **active**. For a switch → cut-off ↔ saturation (the two extremes). V_CE(sat) ≈ 0.2 V is the number that identifies saturation on a graph.

- **Input characteristic:** I_B vs V_BE (≈0.7 V turn-on for Si).
- **Output characteristic:** I_C vs V_CE at various I_B; load line intersects for Q-point.

**Worked example (switch check):** NPN with V_BE = 0.6 V applied. Is it ON?
- Turn-on needs ≈ 0.7 V. 0.6 V < 0.7 V → transistor is in **cut-off** → OFF, I_C ≈ 0. (Trap: 0.6 V looks "almost on" but below the knee it's effectively off.)

### BJT configurations  🎯

**What is this, really?** "Common ___" just names which terminal is shared between input and output. The three wirings give three personalities:

| Config | Input | Output | Current gain | Impedance | Phase | Notes |
|--------|-------|--------|--------------|-----------|-------|-------|
| **CB** (Common Base) | **Emitter** | **Collector** | α (<1) | **low Z_in, high Z_out** | 0° | no current gain, high voltage gain, high freq |
| **CE** (Common Emitter) | Base | Collector | β (high) | medium | **180°** | most common amp; power gain |
| **CC** (Common Collector / emitter follower) | Base | Emitter | ≈1 | **high Z_in, low Z_out** | 0° | buffer/impedance matching |

> 🎯 **NEC Q63:** "In Common Base configuration, the input and output terminals are…" → **Emitter and Collector.**

> 🎯 *Config one-liners:* **CB = Emitter in, Collector out** (α<1). **CE = most popular, inverts (180°)**. **CC = follower, gain 1, buffer.** If they say "which has the highest input impedance" → **CC**. "Which inverts the signal?" → **CE**.

- **Biasing:** fix a stable Q-point (voltage-divider bias is most stable).
- **h-parameters:** h_ie (Z_in), h_fe (β), h_re, h_oe for CE model.

### Bias stability comparison (exam favourite)

**What is this, really?** "Biasing" = setting the transistor's resting point (Q-point) so signals have room to swing. Temperature drift can slide this point; some circuits resist drift better than others.

| Bias method | Stability | Why |
|-------------|-----------|-----|
| **Fixed bias** (one base resistor) | **worst** | I_C depends directly on β, which varies with temperature and between transistors |
| **Emitter bias** | better | small self-correction |
| **Voltage-divider bias** | **most stable** | base voltage set by resistor divider (independent of β); emitter resistor gives negative feedback that self-corrects drift |
| **Current-mirror / active** | best (ICs) | used inside chips |

> 🎯 *Exam question form:* "Most stable bias circuit?" → **voltage divider**. "Least stable?" → **fixed bias**. Reason in one line: divider fixes V_B regardless of β.

## 5. MOSFET & FET

**What is this, really?** A FET is a transistor controlled by **voltage** instead of current (the BJT needs base *current*; the FET needs almost zero current at its gate because the gate is insulated). Result: huge input impedance, tiny power draw — which is why every modern chip (your phone, laptop) is built from MOSFETs, not BJTs.

- **FET** = voltage-controlled, high input impedance, unipolar (majority carrier only).
- Types: **JFET** (depletion-only), **MOSFET** (enhancement & depletion).
- **MOSFET channels:** n-channel / p-channel; modes: **enhancement (E)** (normally OFF) & **depletion (D)** (normally ON).
- **E-MOSFET turns ON when V_GS exceeds threshold V_th.** *(Think: the gate voltage is the "handle"; only when you push past the threshold voltage does the channel — the water pipe — open.)*

> 🎯 **NEC Q64 (AExE-shared):** "For an n-channel E-MOSFET, V_th = 5 V, condition to turn ON?" → **V_GS > 5 V** (option c). Gate–source voltage must exceed threshold to create the channel.

**Worked example:** n-channel E-MOSFET, V_th = 5 V, and V_GS is measured at 3 V, 5 V, 6 V.
- 3 V < 5 V → **OFF** (no channel).
- 5 V = V_th → boundary (at threshold; treat as the edge).
- 6 V > 5 V → **ON**, channel exists, current flows D→S.

> 🎯 *Rule:* condition is strictly **V_GS > V_th** (not ≥, not V_DS). Exam options love to swap which voltage pair they name.

- **MOSFET terminals:** Gate (G), Source (S), Drain (D), (Body/Bulk). Gate is insulated by oxide → near-zero gate current.
- Advantages over BJT: very high input Z, low power, scalable → basis of VLSI/CMOS.
- **CMOS** = complementary n-MOS + p-MOS pair → low static power; standard in ICs. *(CMOS = the reason chips don't get hot at rest: in every static state, one path is off, so almost no current flows.)*

## 6. Signal Generators / Oscillators

**What is this, really?** An oscillator makes a repeating waveform (sine, square, sawtooth) **out of nothing** — no input signal, just power. Trick: **positive feedback** — take a bit of the output, feed it back so it reinforces itself, and it keeps itself going. Like pushing a swing at just the right moment so it never stops.

An oscillator produces a periodic waveform with **no input** (uses positive feedback).

### Barkhausen criterion (for linear oscillators)
- **Loop gain |Aβ| ≥ 1** and **loop phase shift = 0° (or 360°·n)** → sustained oscillation. *(Plain version: the signal going around the loop comes back the same size-or-bigger AND in phase — so it keeps rebuilding itself.)*

| Oscillator | Frequency set by | Range/notes |
|------------|------------------|-------------|
| **Crystal** | **piezoelectric** quartz resonance | very stable, fixed f |
| **RC phase-shift** | 3 RC sections (each 60°) | low freq (audio) |
| **LC — Hartley** | tuned L·C (tapped inductor) | RF |
| **LC — Colpitts** | capacitive divider + L | RF |
| **Relaxation (UJT / 555)** | R·C charging (square/triangle) | non-sinusoidal |

> 🎯 **NEC (AExE Q61):** "A …… oscillator generates electrical oscillation of constant frequency based on the **piezoelectric** effect." → **Crystal oscillator** (quartz vibrates mechanically at an electrically-determined frequency; piezoelectric effect converts voltage↔strain).

> 🎯 *Stability ranking to memorise:* **crystal ≫ LC ≫ RC.** If asked "most stable oscillator" → crystal; "for RF" → LC (Hartley/Colpitts); "for audio/low freq" → RC phase-shift; "square wave cheaply" → 555.

- **555 timer:** astable (free-running square wave) & monostable (one-shot); f depends on external R, C.
- **UJT (unijunction transistor):** relaxation oscillator, generates sawtooth/pulses.
- Frequency stability: crystal ≫ LC ≫ RC.

### Heisenberg uncertainty & signal generation  🎯
- Time–bandwidth uncertainty: **Δf · Δt ≥ ~1** (a signal cannot be both arbitrarily short in time and arbitrarily precise in frequency).
- So you cannot instantaneously generate a *single exact frequency*; a real generated signal always occupies a **band**.

> 🎯 **NEC Q5:** "Heisenberg principle of uncertainty says…" (signal-generation options) → **"Signal of band 100 MHz – 105 MHz can be generated"** (option d). The point: an oscillator/generator produces a **band of frequencies**, not a mathematical point.

> 🎯 *Exam trick:* the correct option always describes a **range/band** (e.g., "100–105 MHz"), never a single exact frequency. If an option says "a signal at exactly 100.000 MHz", it's the wrong answer.

## 7. Amplifiers

**What is this, really?** An amplifier = a small signal + a transistor + a power supply → a *bigger* copy of the same signal. The transistor doesn't create the signal; it just *modulates* a big current from the supply using the small input as its "handle". Requirement: the transistor must sit in the **active region** with a proper resting point (Q-point) — otherwise the output gets chopped (clipped).

An amplifier increases signal power/amplitude using a transistor (needs a **load** and a **Q-point in active region**).

### Gain & parameters
- **Voltage gain** A_v = V_out/V_in; **current gain** A_i; **power gain** A_p = A_v·A_i.
- **Bandwidth (BW)** = f_high − f_low; **gain-bandwidth product** ≈ constant. *(Trade-off: make the amp more sensitive and you lose the frequency range it covers — like a see-saw.)*
- **Coupling methods:** **RC** (capacitor-coupled), **transformer**, **direct** (DC-coupled, for ICs).
- **Load line** (DC & AC) intersects output curves → sets Q-point; improper Q → clipping.

**Worked example (gain):** V_in = 20 mV, V_out = 2 V.
- A_v = V_out/V_in = 2 / 0.02 = **100**.
- If I_in = 10 µA and I_out = 10 mA → A_i = 10 mA/10 µA = 1000; power gain A_p = 100 × 1000 = **100 000**.

### Amplifier classes (by conduction angle — how much of the input cycle the device conducts)

**What is this, really?** "Class" = how much of the input cycle the transistor conducts current. Conduct the *whole* cycle → faithful but wasteful (Class A). Conduct *half* → efficient but distorted, so use two devices covering alternate halves (Class B push-pull). Conduct *less than half* → very efficient but the waveform must be rebuilt by a tuned LC circuit (Class C → RF only).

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

> 🎯 *Class one-liners:* A = 360° (best quality, worst efficiency). B = 180° (78.5% push-pull, crossover distortion). AB = fixes crossover. **C = <180° → RF/UHF.** D = switching, ~90%+. If they give conduction angle, name the class: 360→A, 180→B, <180→C.

- **Class A** efficiency max 50% (theoretical, with inductor/transformer coupling); practical ~25%.
- **Push-pull** (Class B): two devices handle alternate half-cycles; cancels even harmonics; needs centre-tap transformer or complementary pair. *(Two workers: one does the positive half, one the negative half — each rests half the time, so little heat wasted.)*
- **Crossover distortion** in Class B → reduced by Class **AB** (slightly >180° conduction). *(The glitch happens exactly where one device hands over to the next; AB makes each device conduct a bit past the handover so there's no dead gap.)*

## 8. Negative Feedback  🎯

**What is this, really?** Take a slice of the output, flip it, and subtract it at the input. The amplifier then "corrects its own mistakes" — like a thermostat that keeps checking the temperature and adjusting. You trade raw gain for accuracy, stability, and wider bandwidth. (Positive feedback does the opposite: adds output to input → can run away into oscillation — which oscillators exploit on purpose.)

- Feed a fraction **β** of output back **inverted** to input: **A_f = A / (1 + Aβ)**.
- **Loop gain** = Aβ; **1 + Aβ** = "amount of feedback"; >1 → negative feedback.

| Negative feedback does | Positive feedback does |
|------------------------|------------------------|
| **Reduces** gain | increases gain |
| **Increases** bandwidth | reduces bandwidth |
| Reduces distortion & noise | increases distortion |
| Increases linearity/stability | can oscillate |
| Changes (↑) input/output Z (depends on topology) | — |

> 🎯 *The four arrows to memorise:* **gain ↓, bandwidth ↑, distortion ↓, stability ↑.** If an MCQ asks "negative feedback increases…?" → bandwidth (not gain!).

- **Gain-bandwidth extension:** BW_with-feedback ≈ BW × (1 + Aβ).
- Four feedback topologies: voltage-series, voltage-shunt, current-series, current-shunt (each changes Z differently).

**Worked example (full substitutions):** Amplifier A = 1000, feedback fraction β = 0.01.
- Loop gain = Aβ = 1000 × 0.01 = **10**.
- A_f = A/(1+Aβ) = 1000/(1+10) = 1000/11 ≈ **90.9**.
- So gain dropped from 1000 to ~91 (÷11), but bandwidth *widens* by ×11. That's the trade.

## 9. Operational Amplifier (Op-Amp)

**What is this, really?** An op-amp is a "universal building block": a amplifier so strong (gain ~100 000+) that with two resistors around it you can make *any* small-gain amplifier you want. The exam trick: pretend it's perfect (infinite gain, zero input current) and two golden rules fall out — then the whole circuit is one fraction.

- High-gain differential amplifier; ideal model:
  - **Infinite open-loop gain**, **infinite input impedance**, **zero output impedance**, infinite bandwidth, zero offset.

**The two golden rules (what "ideal" buys you):**
1. **No current flows into the inputs** (infinite input impedance — the inputs draw nothing).
2. **With negative feedback, both inputs sit at the same voltage** — V₊ ≈ V₋. This is the **virtual short**.

- **Two inputs:** inverting (−) and non-inverting (+); output = A_OL(V₊ − V₋). *(It amplifies the DIFFERENCE: both inputs get the same noise → difference unchanged → noise rejected. That's CMRR.)*
- **Virtual short:** with negative feedback, V₊ ≈ V₋.
- Basic circuits:

| Circuit | Gain formula | Note |
|---------|-------------|------|
| **Inverting amp** | **−R_f/R_in** | minus sign = output flipped |
| **Non-inverting amp** | **1 + R_f/R_in** | never less than 1 |
| **Voltage follower** | **1** | buffer (R_f = 0 wire) |

- **Summer, comparator, integrator, differentiator.**
- **Slew rate** = max dV/dt; **CMRR** = common-mode rejection; **offset voltage**.
- Real op-amp: 741 (classic); rail-to-rail, gain-bandwidth product limited.

**Worked example (inverting amp, full substitutions):** R_in = 1 kΩ, R_f = 10 kΩ, V_in = 0.5 V.
- Gain = −R_f/R_in = −10k/1k = **−10**.
- V_out = gain × V_in = −10 × 0.5 = **−5 V** (negative = flipped).

**Worked example (non-inverting):** R_in = 1 kΩ, R_f = 10 kΩ, V_in = 0.5 V.
- Gain = 1 + R_f/R_in = 1 + 10 = **11**.
- V_out = 11 × 0.5 = **+5.5 V**.

> 🎯 *Exam shortcut:* if you see the input going into the **minus** terminal → gain = −R_f/R_in (can be any size, negative). Into the **plus** terminal → gain = 1 + R_f/R_in (always ≥ 1). Follower (output wired straight back to − input) → gain = **1**, used as a buffer.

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
10. **BJT: I_E = I_B + I_C, I_C = βI_B**; active region for amplification, cut-off/saturation for switching (V_CE(sat) ≈ 0.2 V).
11. **Negative feedback: gain ↓, bandwidth ↑, distortion ↓, stability ↑** (A_f = A/(1+Aβ)).
12. **Ideal op-amp: infinite gain & Z_in, zero Z_out**; virtual short under negative feedback; inverting gain = −R_f/R_in.
13. **Bias stability: voltage-divider bias = most stable; fixed bias = least stable.**
14. **Rectifiers: half-wave 1 diode (ripple 1.21, eff 40.6%); full-wave 2 (CT) or 4 (bridge), ripple 0.0482, eff 81.2%.**

---

*Read top-to-bottom: §1 semiconductors → §2 diode (one-way valve) → §3 EEPROM → §4 BJT (regions, configs, bias) → §5 FET/MOSFET → §6 oscillators → §7 amplifier classes → §8 feedback → §9 op-amp → §10 final memorise list. Every device, number, and formula you need for this chapter's MCQs is above — no external reference required.*