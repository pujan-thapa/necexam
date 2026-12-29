> Source: https://nec-license.gitbook.io/books/1.-concept-of-basic-electrical-and-electronics-engineering/mcqs/mcqs-on-basic-electronics/set-2.md
> What: Computer book ch.1 — Basic electronics MCQ set 2
> Date: unknown

> For the complete documentation index, see [llms.txt](https://nec-license.gitbook.io/books/llms.txt). Markdown versions of documentation pages are available by appending `.md` to page URLs; this page is available as [Markdown](https://nec-license.gitbook.io/books/1.-concept-of-basic-electrical-and-electronics-engineering/mcqs/mcqs-on-basic-electronics/set-2.md). Agents can also search and read this documentation through its [MCP server](https://nec-license.gitbook.io/books/~gitbook/mcp).

# set-2

### 151. A Wien bridge oscillator uses ______feedback.

1. Only positive
2. Only negative
3. Both positive and negative
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Both positive and negative

**What this question is asking:** Which feedback(s) a Wien bridge oscillator uses to work.

**The one fact/formula you need:** A Wien bridge oscillator runs on BOTH: positive feedback through the RC bridge sustains the oscillation, while negative feedback in the gain path (a lamp or diodes in real circuits) automatically trims the amplitude so it neither grows nor dies.

**Steps:**
1. To start and keep oscillating, the loop needs positive feedback (Barkhausen condition).
2. Pure positive feedback alone would let the amplitude grow until it distorts — so a negative-feedback element gently controls the gain.
3. Both feedbacks work together → "Both positive and negative".

**Trap:** "Only positive" misses the amplitude-stabilizing half — the tested fact is that both coexist in a Wien oscillator.

</details>

### 152. The piezoelectric effect in a crystal is ______.

1. A voltage developed because of mechanical stress
2. A change in resistance because of temperature
3. A change in frequency because of temperature
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. A voltage developed because of mechanical stress

**What this question is asking:** What the piezoelectric effect in a crystal actually is.

**The one fact/formula you need:** Piezoelectric effect: squeeze or bend a crystal (quartz) and a voltage develops across it — and the reverse also works (voltage makes it vibrate).

**Steps:**
1. Apply mechanical stress (pressure/vibration) to the crystal.
2. Internal charges shift → a voltage appears across its faces.
3. Voltage-from-stress is exactly the piezoelectric effect → option 1.

**Trap:** The temperature-related options describe temperature coefficient behavior, not the piezoelectric effect.

</details>

### 153. If the crystal frequency changes with temperature, we say that crystal has ______temperature coefficient.

1. Positive
2. Zero
3. Negative
4. None of the above

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Positive

**What this question is asking:** What the crystal property is called when its frequency drifts with temperature.

**The one fact/formula you need:** A "temperature coefficient" describes how a quantity changes as temperature changes; the syllabus fact for crystals is a POSITIVE temperature coefficient (frequency tends to drift upward as temperature rises).

**Steps:**
1. Heat the crystal → its resonant frequency shifts.
2. The name for "value change versus temperature change" is temperature coefficient.
3. Crystals are characterized with a positive coefficient → option 1 (real circuits add temperature-compensation to cancel the drift).

**Trap:** This is a recall item — answer the textbook fact (positive), and note that compensation circuits exist precisely because of this drift.

</details>

### 154. The crystal oscillator frequency is very stable due to ______of the crystal.

1. Rigidity
2. Vibrations
3. Low Q
4. High Q

<details>

<summary>Show me the answer</summary>

**Answer:** 4. High Q

**What this question is asking:** Which crystal property makes its oscillator frequency so stable.

**The one fact/formula you need:** Q factor = quality factor = sharpness of resonance. A crystal's Q is enormous (thousands to tens of thousands), far beyond any LC circuit's.

**Steps:**
1. High Q means an extremely sharp, well-defined resonant frequency.
2. Circuit drift and component changes barely move such a sharp resonance.
3. That is why crystal oscillators are so stable → High Q.

**Trap:** "Low Q" means a broad, wobbly resonance — the opposite of what stability needs.

</details>

### 155. An oscillator differs from an amplifier because it ______.

1. Has more gain
2. Requires no input signal
3. Requires no D.C. supply
4. Always has the same input

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Requires no input signal

**What this question is asking:** The one key difference between an oscillator and an amplifier.

**The one fact/formula you need:** An amplifier needs an external input signal to amplify; an oscillator creates its own waveform from DC supply alone — no input signal at all.

**Steps:**
1. Amplifier: small input signal in → bigger copy out.
2. Oscillator: nothing is fed in; feedback + amplifier build the waveform from scratch.
3. The difference is the missing input → "Requires no input signal".

**Trap:** Both need a DC supply (option 3 is wrong) — the differentiator is the input, not the gain.

</details>

### 156. For an oscillator to properly start, the gain around the feedback loop must initially be ______.

1. 1
2. Greater than 1
3. Less than 1
4. Equal to attenuation of feedback circuit

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Greater than 1

**What this question is asking:** The loop-gain value needed for oscillations to START.

**The one fact/formula you need:** Barkhausen: the loop gain βA must be greater than 1 at start-up, so tiny electrical noise grows into a full oscillation; it then settles to exactly 1 for steady amplitude.

**Steps:**
1. At switch-on the loop contains only minute noise.
2. If βA > 1, each trip around the loop returns a slightly bigger signal → oscillation grows.
3. Growth continues until amplitude control brings the effective gain to 1.

**Trap:** Exactly 1 at switch-on would keep the oscillation dead — start-up needs > 1 (the "sustained" condition is = 1, a different question).

</details>

### 157. A class A power amplifier uses ______.

1. Two transistors
2. One transistor
3. Three transistors
4. Four transistors

<details>

<summary>Show me the answer</summary>

**Answer:** 2. One transistor

**What this question is asking:** How many transistors a class A power amplifier uses.

**The one fact/formula you need:** Class A means the transistor conducts for the FULL 360° of the input cycle — one device handles the entire waveform.

**Steps:**
1. Class A = continuous conduction over the complete cycle.
2. A single transistor biased at the middle of its load line does exactly that.
3. Two-transistor (push-pull) designs belong to class B → class A uses one.

**Trap:** "Two transistors" is the push-pull (class B) arrangement — not class A.

</details>

### 158. The maximum efficiency of resistance loaded class A power amplifier is ______.

1. 5%
2. 35%
3. 25%
4. 50%

<details>

<summary>Show me the answer</summary>

**Answer:** 3. 25%

**What this question is asking:** The maximum efficiency of a class A power amplifier with a resistance (RC) load.

**The one fact/formula you need:** Textbook number: 25% — with a resistive load, the collector resistor burns a big share of the DC power as heat, capping the useful AC output.

**Steps:**
1. Efficiency = AC power out / DC power in × 100.
2. Resistance-loaded class A: the collector resistor wastes power even at full swing.
3. Theoretical maximum lands at 25% → option 3.

**Trap:** 50% is the TRANSFORMER-coupled class A figure (next question) — don't swap the two.

</details>

### 159. The maximum efficiency of transformer coupled class A power amplifier is ______.

1. 50%
2. 25%
3. 30%
4. 5%

<details>

<summary>Show me the answer</summary>

**Answer:** 1. 50%

**What this question is asking:** The maximum efficiency of a transformer-coupled class A power amplifier.

**The one fact/formula you need:** The transformer passes AC to the load WITHOUT burning DC power in a collector resistor — so maximum efficiency doubles to 50%.

**Steps:**
1. In resistance coupling, DC power is wasted in the collector resistor.
2. Transformer coupling removes that DC loss; the AC output can use the full swing.
3. Maximum efficiency = 50% → option 1.

**Trap:** Same swap risk as before: resistance-loaded = 25%, transformer-coupled = 50%.

</details>

### 160. Power amplifiers handle ______signals compare to voltage amplifiers.

1. Small
2. Large
3. Very small
4. Equal

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Large

**What this question is asking:** The size of signals power amplifiers handle versus voltage amplifiers.

**The one fact/formula you need:** Voltage amplifiers amplify SMALL signals (voltage gain only); power amplifiers are the output stage that drives real loads (speakers, antennas) with LARGE voltage and current swings.

**Steps:**
1. Small signals get boosted first by voltage amplifier stages.
2. The final stage must deliver real power to the load → big signals.
3. So power amplifiers handle Large signals.

**Trap:** "Small/very small/Equal" reverses the two stages' jobs — power amps are the big-signal end.

</details>

### 161. In class A operation, the operating point is generally located ______of the D.C. load line.

1. At cut off point
2. At the middle
3. At saturation point
4. In active region

<details>

<summary>Show me the answer</summary>

**Answer:** 2. At the middle

**What this question is asking:** Where class A places its operating point (Q-point) on the DC load line.

**The one fact/formula you need:** At the MIDDLE — that gives maximum symmetrical swing, so the output can move equally up and down without clipping.

**Steps:**
1. Class A conducts the full cycle; the waveform must swing both directions from the Q-point.
2. A Q-point near cutoff or saturation would clip one direction first.
3. Middle of the load line = maximum symmetrical swing → option 2.

**Trap:** "In active region" is true but vague — the tested fact is the exact location: the middle.

</details>

### 162. A power amplifier has comparatively ______β.

1. Small
2. Large
3. Very large
4. Same

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Small

**What this question is asking:** Whether power-transistor beta (β) is comparatively small or large.

**The one fact/formula you need:** Power transistors are built to carry large currents and dissipate power — not to provide high gain — so their β is comparatively small.

**Steps:**
1. General small-signal transistors offer β of 100–300.
2. Power devices trade gain for current/power handling.
3. Hence a power amplifier has comparatively Small β.

**Trap:** "Bigger β = better" feels right but this item is about POWER devices, where β is deliberately small.

</details>

### 163. A class A power amplifier is sometimes called ______amplifier.

1. Reciprocating
2. Single - ended
3. Symmetrical
4. Differential

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Single - ended

**What this question is asking:** The alternative name for a class A power amplifier.

**The one fact/formula you need:** Single-ended — one transistor handles the ENTIRE waveform by itself (its "single end" does all the work).

**Steps:**
1. Class A = one transistor conducts the full 360°.
2. A single device handling the whole signal is called single-ended.
3. Option 2 (push-pull designs get the opposite name).

**Trap:** "Reciprocating / Symmetrical / Differential" are not the textbook name — it is single-ended.

</details>

### 164. When no signal is applied, the approximate collector efficiency of class A power amplifier is ______.

1. 25%
2. 10%
3. 0%
4. 50%

<details>

<summary>Show me the answer</summary>

**Answer:** 3. 0%

**What this question is asking:** The collector efficiency of a class A amplifier when NO input signal is applied.

**The one fact/formula you need:** Efficiency = AC power delivered to load / DC power drawn. No signal → zero AC output, yet the transistor still burns its quiescent DC current.

**Steps:**
1. No signal applied → AC output power = 0 W.
2. DC supply current still flows (the Q-point is active) → DC input power > 0.
3. η = 0 / (DC power) = 0% → option 3.

**Trap:** The circuit is NOT idle in power terms — it still consumes DC, which is exactly why efficiency is 0% rather than something larger.

</details>

### 165. The maximum A.C. power output from a class A power amplifier is 10 W. What should be the minimum power rating of the transistor used?

1. 20W
2. 5 W
3. 25W
4. 50W

<details>

<summary>Show me the answer</summary>

**Answer:** 1. 20W

**What this question is asking:** The minimum power rating needed on a transistor delivering up to 10 W of AC output.

**The one fact/formula you need:** Textbook rule: minimum rating ≈ 2 × the maximum AC power output, to cover peak swings and internal losses.

**Steps:**
1. Maximum AC output = 10 W.
2. Minimum rating = 2 × 10 W = 20 W.
3. Option 1 (20W).

**Trap:** 5 W would cook the transistor; the tested rule is simply double the output power.

</details>

### 166. The most costly coupling is ______coupling.

1. Transformer
2. Impedance
3. RC
4. Direct

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Transformer

**What this question is asking:** Which coupling method costs the most.

**The one fact/formula you need:** Transformer coupling needs a real transformer (iron core + copper windings) — heavy, bulky and expensive; RC and direct coupling use cheap resistors, capacitors and wires.

**Steps:**
1. Direct coupling: just wires — cheapest.
2. RC coupling: resistors + capacitors — cheap small parts.
3. Transformer: a dedicated magnetic component per stage → most costly → option 1.

**Trap:** Transformers also add size and weight — that is exactly why they are the pricey choice.

</details>

### 167. Where does the Q point lie for class B amplifier?

1. Active
2. Cut off
3. Saturation
4. Between saturation and active

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Cut off

**What this question is asking:** Where a class B amplifier's Q-point sits.

**The one fact/formula you need:** At cut off — class B biases the transistor exactly at the edge of conduction, so it only conducts when the input signal drives it (for one half-cycle).

**Steps:**
1. Class B design: each transistor handles only half the waveform.
2. Bias placed at cut off → zero standing (quiescent) current.
3. Q-point at cut off → option 2.

**Trap:** Class A's Q-point is at the middle; class B's is at cut off — do not mix the two classes.

</details>

### 168. What happens when class B amplifier is in a quiescent state?

1. No current flows through the transistor
2. Maximum current flows through the transistor
3. Half of the maximum current flows through the transistor
4. Quarter of the maximum current flows

<details>

<summary>Show me the answer</summary>

**Answer:** 1. No current flows through the transistor

**What this question is asking:** What happens in a class B amplifier at rest (quiescent = no signal applied).

**The one fact/formula you need:** Q-point at cut off means zero standing current — with no input signal, the transistor passes nothing.

**Steps:**
1. Quiescent = no signal applied.
2. Class B Q-point is at cut off → IB = 0 → IC = 0.
3. No current flows → option 1 (this is why class B wastes no power at idle).

**Trap:** "Half/quarter of maximum current" describes conduction DURING a signal — not the at-rest state.

</details>

### 169. What is the value of the maximum efficiency of the class B amplifier?

1. 25%
2. 35%
3. 35% to 50%
4. 50% to 70%

<details>

<summary>Show me the answer</summary>

**Answer:** 4. 50% to 70%

**What this question is asking:** The maximum-efficiency figure for a class B amplifier.

**The one fact/formula you need:** Textbook range: 50% to 70% — ideal push-pull analysis tops out near 78.5%, and practical designs land in the 50–70% band.

**Steps:**
1. Class B has no quiescent power burn (Q at cut off) → efficiency can be far higher than class A's.
2. Ideal theoretical peak ≈ 78.5%; real circuits achieve 50–70%.
3. That range matches option 4.

**Trap:** 25% and 35% are class A numbers — class B is the high-efficiency family.

</details>

### 170. What kind of design is used to avoid transformer usage?

1. High resistance
2. Matched load
3. Complementary symmetry
4. Capacitive Model

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Complementary symmetry

**What this question is asking:** Which class B design removes the need for transformers.

**The one fact/formula you need:** Complementary symmetry: an NPN and a PNP transistor paired together, each handling one half-cycle, directly coupled — no input/output transformers required.

**Steps:**
1. Classic push-pull needed transformers to split and recombine the signal.
2. The complementary-symmetry pair (NPN + PNP) does the same job with direct coupling.
3. No transformer → option 3.

**Trap:** "Matched load / High resistance / Capacitive Model" are not the named design — it is complementary symmetry.

</details>

### 171. What is cross over distortion?

1. Effect occurred during switching of transistor after every half cycle
2. Distortion occurred due to resistors
3. Distortion occurred due to Capacitors
4. Distortion occurred due to Inductors

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Effect occurred during switching of transistor after every half cycle

**What this question is asking:** What crossover distortion is.

**The one fact/formula you need:** It happens at the HAND-OVER between transistors: near the zero-crossing, neither transistor is fully on (each needs about 0.7 V at its base-emitter junction), so a small slice of the waveform gets flattened.

**Steps:**
1. In class B push-pull, one transistor does the positive half-cycle, the other the negative half.
2. At the crossing, both are briefly off because of the ~0.7 V turn-on requirement.
3. The output flattens there → distortion at every half-cycle switch → option 1.

**Trap:** It is a switching hand-over artifact — not something caused by resistors, capacitors or inductors.

</details>

### 172. How to avoid cross over distortion?

1. By using more resistance
2. By using more capacitance
3. By using more Inductance
4. By shifting the Q point above cut off

<details>

<summary>Show me the answer</summary>

**Answer:** 4. By shifting the Q point above cut off

**What this question is asking:** How to eliminate crossover distortion.

**The one fact/formula you need:** Move the Q-point slightly ABOVE cut off so each transistor is very slightly conducting near zero (this is the class AB trick) — the hand-over then has no dead gap.

**Steps:**
1. The distortion comes from the dead band at cut off.
2. Shift Q slightly above cut off → each device stays just barely on through the crossing.
3. The overlap covers the gap → distortion avoided → option 4.

**Trap:** Adding more R, L or C does not touch the cause (the dead band at zero-crossing) — only the Q-point shift does.

</details>

### 173. For a Class B amplifier, the utilized load power is 300W and the Dc power is 500W, find efficiency.

1. 30%
2. 60%
3. 90%
4. 100%

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 60%

**What this question is asking:** The efficiency when load (AC output) power is 300 W and DC input power is 500 W.

**The one fact/formula you need:** η = (power out / power in) × 100.

**Steps:**
1. η = 300/500 × 100.
2. 300/500 = 0.6.
3. 0.6 × 100 = 60% → option 2.

**Trap:** Output goes on top, input on the bottom — inverting gives 167%, which is not even an option.

</details>

### 174. What is the conduction angle for Class B push-pull amplifier?

1. 0°
2. 90°
3. 180°
4. 270°

<details>

<summary>Show me the answer</summary>

**Answer:** 3. 180°

**What this question is asking:** The conduction angle of each transistor in a class B push-pull amplifier.

**The one fact/formula you need:** Conduction angle = how much of the input cycle the transistor conducts; class B = exactly half of the cycle = 180°.

**Steps:**
1. One full cycle = 360°.
2. Class B: each transistor handles one half-cycle only.
3. 360°/2 = 180° → option 3.

**Trap:** Class A conducts 360° and class AB a bit more than 180° — class B is exactly 180°.

</details>

### 175. A power transistor is a ______.

1. Three layer, three junction device
2. Three layer, two junction device
3. Two layer, one junction device
4. Four layer, three junction device

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Three layer, two junction device

**What this question is asking:** The structural description of a power transistor.

**The one fact/formula you need:** A power transistor is an ordinary BJT: three layers (emitter, base, collector) with two pn junctions (base-emitter and base-collector).

**Steps:**
1. All BJTs are three-layer devices.
2. Two junctions: emitter-base and base-collector.
3. Three layer, two junction → option 2.

**Trap:** "Four layer, three junction" describes a thyristor (SCR), not a transistor.

</details>

### 176. For a power transistor, if base current IB is increased keeping Vcc constant; then ______.

1. Ic increases
2. Ic decreases
3. Ic remains constant
4. Ic changes sinusoidal

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Ic increases

**What this question is asking:** What happens to IC when IB is raised with VCC held constant.

**The one fact/formula you need:** IC = β × IB — the collector current follows the base current proportionally.

**Steps:**
1. IB increases.
2. IC = β × IB grows by the same factor (β stays fixed for the device).
3. So Ic increases → option 1.

**Trap:** A constant VCC does not freeze IC — the base current is the control handle.

</details>

### 177. Insulated-gate bipolar transistor (IGBT) has combinational advantages of ______.

1. BJTs and SITs
2. BJTs and MOSFETs
3. SITs and MOSFETs
4. FETs and BJTs

<details>

<summary>Show me the answer</summary>

**Answer:** 2. BJTs and MOSFETs

**What this question is asking:** Which two device families' advantages the IGBT combines.

**The one fact/formula you need:** IGBT = MOSFET's insulated gate (very high input impedance, easy voltage drive) + BJT's output stage (low conduction loss, high current and voltage handling).

**Steps:**
1. From the MOSFET side: voltage-driven gate → almost no drive power needed.
2. From the BJT side: bipolar conduction → robust power handling.
3. The IGBT merges both → BJTs and MOSFETs → option 2.

**Trap:** The "SIT" options are distractors — the tested pairing is BJT + MOSFET.

</details>

### 178. A Gate Turn Off (GTO) can be turned on by applying ______.

1. Positive gate signal
2. Positive drain signal
3. Positive source signal
4. Negative source signal

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Positive gate signal

**What this question is asking:** How a GTO (gate turn-off thyristor) is switched ON.

**The one fact/formula you need:** A GTO turns ON with a POSITIVE gate pulse — and (true to its name) turns OFF with a negative gate pulse, no need to wait for the anode current to drop.

**Steps:**
1. The GTO is a gated, latching switch like an SCR.
2. A positive signal applied to its gate turns it on.
3. Turn-OFF uses a negative gate pulse → turning ON = positive gate signal.

**Trap:** Drain/source options are distractors — control happens at the GATE.

</details>

### 179. The turn on time of an SCR with inductive load is 20 μs. The pulse train frequency is 2.5 KHz with a mark/space ratio of 1/10, and then SCR will ______.

1. Turn On
2. Not turn on
3. Turn on if inductance is removed.
4. Turn on if pulse frequency is increased to two times

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Turn On

**What this question is asking:** Whether an SCR that needs 20 μs to turn on will be triggered by the given pulse train.

**The one fact/formula you need:** The SCR turns on if the pulse's ON (mark) duration exceeds its turn-on time; period T = 1/f and mark = T × 1/11 when mark:space = 1:10.

**Steps:**
1. f = 2.5 kHz → T = 1/2500 = 400 μs.
2. Mark:space = 1:10 → mark = 400 × 1/11 ≈ 36 μs.
3. 36 μs > 20 μs needed → the pulse lasts long enough → SCR turns on.

**Trap:** Compare the MARK time against the turn-on time — even reading the mark loosely as 40 μs (T/10), it still turns on.

</details>

### 180. What are the three terminals of a power MOSFET called?

1. Collector, emitter, Gate
2. Drain, source, gate
3. Collector, emitter, base
4. Drain, emitter, base

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Drain, source, gate

**What this question is asking:** The names of a power MOSFET's three terminals.

**The one fact/formula you need:** MOSFET terminals = Drain, Source, Gate — BJT names (collector, emitter, base) never apply to a MOSFET.

**Steps:**
1. A MOSFET is a field-effect device, not a BJT.
2. Its terminals: Source (input), Drain (output), Gate (control).
3. Option 2.

**Trap:** Any option mixing "collector/emitter/base" with MOSFET names is wrong — those are BJT terminals.

</details>

### 181. A thyristor can be termed as ______.

1. AC switch
2. DC switch
3. Wave switch
4. Square wave switch

<details>

<summary>Show me the answer</summary>

**Answer:** 2. DC switch

**What this question is asking:** What kind of switch a thyristor is called.

**The one fact/formula you need:** Textbook fact: a thyristor (SCR) is termed a DC switch — once triggered it latches ON and is used to control DC power flow.

**Steps:**
1. The SCR latches: a gate pulse turns it on and it stays on.
2. That latching behavior suits switching and controlling DC power.
3. Hence the tested name: DC switch → option 2.

**Trap:** This is a syllabus recall item — the expected term is "DC switch".

</details>

### 182. In a series R-L-C circuit at resonance ______.

1. ω LC = 1
2. ω L² C² = 1
3. ω² LC = 1
4. ω² L² C = 1

<details>

<summary>Show me the answer</summary>

**Answer:** 3. ω² LC = 1

**What this question is asking:** The resonance condition of a series R-L-C circuit.

**The one fact/formula you need:** At resonance the inductive and capacitive reactances are equal: ωL = 1/(ωC).

**Steps:**
1. Resonance means XL = XC → ωL = 1/(ωC).
2. Multiply both sides by ωC: ωL × ωC = 1.
3. That gives ω²LC = 1 → option 3.

**Trap:** Option 1 (ωLC = 1) is missing one ω — derive it (ωL = 1/ωC) instead of eyeballing the options.

</details>

### 183. The power factor of a series R-L-C circuit at its half-power points is ______.

1. Unity
2. Lagging
3. Leading
4. Lagging or leading

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Lagging or leading

**What this question is asking:** The power factor at the half-power points of a series R-L-C circuit.

**The one fact/formula you need:** Below resonance the circuit is capacitive (power factor LEADING); above resonance it is inductive (LAGGING). The two half-power points sit on opposite sides of resonance.

**Steps:**
1. Half-power points = the two frequencies where power falls to half — one below f₀, one above f₀.
2. Below resonance: XC > XL → current leads → leading power factor.
3. Above resonance: XL > XC → current lags → lagging power factor.
4. So the answer covers both: lagging or leading → option 4.

**Trap:** Unity power factor belongs to resonance itself — the half-power points are NOT the resonance point.

</details>
