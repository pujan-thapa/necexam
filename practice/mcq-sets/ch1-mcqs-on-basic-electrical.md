> Source: https://nec-license.gitbook.io/books/1.-concept-of-basic-electrical-and-electronics-engineering/mcqs/mcqs-on-basic-electrical.md
> What: Computer book ch.1 — MCQs on basic electrical (index page)
> Date: unknown

> For the complete documentation index, see [llms.txt](https://nec-license.gitbook.io/books/llms.txt). Markdown versions of documentation pages are available by appending `.md` to page URLs; this page is available as [Markdown](https://nec-license.gitbook.io/books/1.-concept-of-basic-electrical-and-electronics-engineering/mcqs/mcqs-on-basic-electrical.md). Agents can also search and read this documentation through its [MCP server](https://nec-license.gitbook.io/books/~gitbook/mcp).

# MCQs On Basic Electrical

## Circuit Elements & Kirchhoff’s Laws

### Basic Network Concepts

1. Energy per unit charge is ______
1. Power
2. Voltage
3. Current
4. Capacitance

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Voltage

**What this question is asking:** Which electrical quantity is defined as "energy per unit charge".

**The one fact/formula you need:** Voltage V = W/q — the energy (work done) per unit charge moved between two points.

**Steps:**
1. "Energy per unit charge" written as a formula is W/q.
2. That ratio is exactly the definition of voltage (potential difference).
3. The others involve time, not charge: power = energy/time, current = charge/time, capacitance = charge/voltage.

**Trap:** Power and current look similar because both are "rates" — their denominators are TIME, not charge.

</details>

2. A conductor is said to have resistance of one ohm if a potential difference of one volt across its terminals causes a current of X ampere to flow through it. What will be the value of X?

1. 4
2. 2
3. 3
4. 1

<details>

<summary>Show me the answer</summary>

**Answer:** 4. 1

**What this question is asking:** The current X that defines one ohm of resistance under 1 volt.

**The one fact/formula you need:** Ohm's law: I = V/R. One ohm is DEFINED as the resistance that passes exactly 1 A when 1 V is applied.

**Steps:**
1. I = V/R.
2. I = 1 V / 1 Ω = 1 A.
3. So X = 1.

**Trap:** The definition pins both numbers: 1 V with 1 Ω gives exactly 1 A — not 2 or 4.

</details>

3. Resistance depends on the temperature of the conductor.

1. True
2. False

<details>

<summary>Show me the answer</summary>

**Answer:** 1. True

**What this question is asking:** Whether a conductor's resistance changes with temperature.

**The one fact/formula you need:** R = ρ·l/A, and resistivity ρ itself changes with temperature: ρ = ρ0[1 + α(T − T0)], where α is the temperature coefficient.

**Steps:**
1. Heat the conductor → its resistivity ρ rises (for metals).
2. With l and A nearly fixed, R = ρl/A rises too.
3. So resistance does depend on temperature → True.

**Trap:** Semiconductors go the OTHER way (resistance drops when heated) — this question is about conductors.

</details>

4. A 25 Ω resistor has a voltage of 150 sin(377 t). Find the corresponding power.

1. 900 sin²(337 t)
2. 90 sin²(337 t)
3. 900 sin²(377 t)
4. 9 sin²(337 t)

<details>

<summary>Show me the answer</summary>

**Answer:** 3. 900 sin²(377 t)

**What this question is asking:** The instantaneous power in a 25 Ω resistor fed by v(t) = 150 sin(377t).

**The one fact/formula you need:** Instantaneous power p(t) = v(t) × i(t), with i(t) = v(t)/R from Ohm's law.

**Steps:**
1. i(t) = 150 sin(377t)/25 = 6 sin(377t) A.
2. p(t) = v × i = 150 sin(377t) × 6 sin(377t) = 900 sin²(377t) W.
3. Check the shortcut: p = v²/R = 150²/25 = 22500/25 = 900 → 900 sin²(377t). Same result.

**Trap:** Two options say "337t" — a typo trap; the angular frequency stays 377 throughout.

</details>

5. Unit of inductance is ______
1. Weber
2. Henry
3. Farad
4. Tesla

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Henry

**What this question is asking:** The SI unit of inductance.

**The one fact/formula you need:** Inductance L is measured in henry (H); from V = L·di/dt, 1 H = 1 volt-second per ampere.

**Steps:**
1. Inductance describes how much voltage a coil produces per changing current.
2. The named SI unit for it is the henry.
3. Weber = magnetic flux, Tesla = flux density, Farad = capacitance — all different quantities.

**Trap:** Farad is the twin trap (capacitance vs inductance) — L → Henry, C → Farad.

</details>

6. Inductance of an inductor is inversely proportional to its ______
1. Number of turns
2. Area of cross section
3. Absolute permeability
4. Length

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Length

**What this question is asking:** Which coil property inductance is inversely proportional to.

**The one fact/formula you need:** For a coil, L = μN²A/l — the coil LENGTH l sits in the DENOMINATOR.

**Steps:**
1. Write the formula: L = μN²A/l.
2. μ, N² and A are all on top → directly proportional.
3. Only l is below the line → inversely proportional to length.

**Trap:** More turns actually INCREASE inductance (N²) — don't guess "number of turns" just because it sounds like it should reduce.

</details>

7. Energy stored in an inductor is ______
1. L I
2. L I²
3. (L I)/2
4. (L I²)/2

<details>

<summary>Show me the answer</summary>

**Answer:** 4. (L I²)/2

**What this question is asking:** The formula for energy stored in an inductor carrying current I.

**The one fact/formula you need:** W = ½ L I² — inductor energy, mirroring the capacitor's ½ C V².

**Steps:**
1. Instantaneous power into the inductor: p = v·i = (L di/dt)·i.
2. Integrate from 0 to I: W = L ∫ i di = L·I²/2.
3. So the stored energy is (L I²)/2.

**Trap:** "L I" (no square, no half) is not energy — both the square and the ½ matter.

</details>

8. An inductor of 3 mH has a current i = 5(1 - e⁻⁵⁰⁰⁰ᵗ). Find the corresponding maximum energy stored.

1. 37.5 mJ
2. 375 J
3. 37.5 kJ
4. 3.75 mJ

<details>

<summary>Show me the answer</summary>

**Answer:** 1. 37.5 mJ

**What this question is asking:** The maximum energy stored in a 3 mH inductor whose current is i = 5(1 − e^(−5000t)).

**The one fact/formula you need:** W = ½ L I², and maximum energy occurs at maximum current — here the current settles at 5 A as t → ∞.

**Steps:**
1. As t → ∞, e^(−5000t) → 0, so Imax = 5(1 − 0) = 5 A.
2. W = ½ × 0.003 × 5² = ½ × 0.003 × 25 = 0.0375 J.
3. 0.0375 J = 37.5 mJ.

**Trap:** Unit ladder: 37.5 mJ is right; "375 J" and "37.5 kJ" are thousands of times off.

</details>

9. The capacitance of a capacitor does not depend on the absolute permittivity of the medium between the plates.

1. True
2. False

<details>

<summary>Show me the answer</summary>

**Answer:** 2. False

**What this question is asking:** Whether capacitance depends on the permittivity of the material between the plates.

**The one fact/formula you need:** C = εA/d — the absolute permittivity ε is directly in the NUMERATOR of the capacitance formula.

**Steps:**
1. The formula for a parallel-plate capacitor: C = εA/d.
2. ε (permittivity of the medium) multiplies the area on top.
3. Change the medium → ε changes → C changes. So capacitance DOES depend on it → the statement is False.

**Trap:** This is precisely why capacitors come with different dielectrics — swapping the material changes C.

</details>

10. Which of the following is not the energy stored in a capacitor?

1. (C V²)/2
2. (Q V)/2
3. Q²/(2 C)
4. (Q C)/2

<details>

<summary>Show me the answer</summary>

**Answer:** 4. (Q C)/2

**What this question is asking:** Which expression is NOT a valid formula for capacitor energy.

**The one fact/formula you need:** The three valid forms are all ½CV² rewritten using Q = CV: ½CV², ½QV, and Q²/(2C).

**Steps:**
1. Start from E = ½CV².
2. Substitute V = Q/C: E = ½C(Q/C)² = Q²/(2C) — valid (option 3).
3. Substitute C = Q/V: E = ½(Q/V)V² = ½QV — valid (option 2).
4. (Q C)/2 appears nowhere and its units are wrong (charge × capacitance ≠ joules) → it is the odd one out.

**Trap:** All three "scary" formulas are the same energy in disguise — only QC/2 is fake.

</details>

11. A voltage is defined by:

v(t) = 0 for  t < 0; 2t for  0 < t < 2  s; 4 e^-(t-2) for  t > 2  s and is applied to the 10 µF capacitor. Which of the following is incorrect?

1. i = 0 for t < 0
2. i = 20 μ A for 0 < t < 2  s
3. i = 40 eᵗ⁻² μ A for t > 2  s
4. i = -40 e^-(t-2) μ A for t > 2  s

<details>

<summary>Show me the answer</summary>

**Answer:** 3. i = 40 eᵗ⁻² μ A for t > 2  s

**What this question is asking:** Which current expression is NOT correct for the given voltage waveform applied to a 10 µF capacitor.

**The one fact/formula you need:** Capacitor current i = C × dv/dt — current equals capacitance times the SLOPE of the voltage.

**Steps:**
1. t < 0: v = 0 (flat) → slope 0 → i = 0 ✓ (option 1 is correct).
2. 0 < t < 2: v = 2t → slope = 2 V/s → i = 10 µF × 2 = 20 µA ✓ (option 2 is correct).
3. t > 2: v = 4e^−(t−2) → dv/dt = −4e^−(t−2) → i = 10 µF × (−4e^−(t−2)) = −40 e^−(t−2) µA ✓ (option 4 is correct).
4. Option 3 claims +40 eᵗ⁻² µA — a rising exponential AND the wrong sign → this is the incorrect statement.

**Trap:** Differentiating e^−(t−2) produces a MINUS sign and the exponent stays negative (decaying); option 3 flips both.

</details>

### Sources and some definations

1. Source is a basic network element which supplies power to the networks.

1. True
2. False

<details>

<summary>Show me the answer</summary>

**Answer:** 1. True

**What this question is asking:** Whether a source is defined as an element that supplies power to a network.

**The one fact/formula you need:** A source (battery, generator, or controlled source) is the ACTIVE element that delivers energy to the network.

**Steps:**
1. Sources provide the EMF or current that drives the circuit.
2. Passive elements (R, L, C) only absorb or store what the source delivers.
3. So the statement is exactly the textbook definition → True.

**Trap:** None — this is a definition check; the word "supplies power" is the giveaway.

</details>

2. The dependent sources are of ______kinds.

1. 5
2. 2
3. 3
4. 4

<details>

<summary>Show me the answer</summary>

**Answer:** 4. 4

**What this question is asking:** How many kinds of dependent (controlled) sources exist.

**The one fact/formula you need:** Four: VCVS, VCCS, CCVS and CCCS — two controlling quantities (voltage, current) × two output types (voltage source, current source).

**Steps:**
1. The control can be a voltage or a current → 2 choices.
2. The output can be a voltage source or a current source → 2 choices.
3. 2 × 2 = 4 kinds: VCVS (μ), VCCS (gm), CCVS (r), CCCS (β).

**Trap:** "2" counts only the controlling quantities — the full count multiplies control × output = 4.

</details>

3. The constant gm has dimension of ______
1. Ampere per volt
2. Ampere
3. Volt
4. Volt per ampere

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Ampere per volt

**What this question is asking:** The units of the constant gm (transconductance).

**The one fact/formula you need:** gm belongs to a voltage-controlled current source: Iout = gm × Vin, so gm = Iout/Vin → ampere per volt.

**Steps:**
1. gm's defining equation: Iout = gm·Vin.
2. Rearrange: gm = Iout/Vin = current/voltage.
3. Current in amperes over volts in volts → ampere per volt (a siemens).

**Trap:** "Volt per ampere" is the inverse (that is resistance, ohms) — gm is current-out over voltage-in.

</details>

4. In CCVS, voltage depends on the control current and the constant called ______
1. Transconductance
2. Transresistance
3. Current Gain
4. Voltage Gain

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Transresistance

**What this question is asking:** The name of the constant in a current-controlled voltage source.

**The one fact/formula you need:** CCVS obeys Vout = r·Iin; the constant r (volts per ampere = ohms) is called transresistance.

**Steps:**
1. CCVS output is a VOLTAGE controlled by a CURRENT.
2. The constant links volts to amps → volts/ampere = resistance-like → "transresistance".
3. Compare: gm = transconductance (VCCS), β = current gain (CCCS), μ = voltage gain (VCVS).

**Trap:** "Transconductance" is gm's name — CCVS uses the resistance-flavored constant instead.

</details>

5. Every circuit is a network, but all networks are not circuits.

1. True
2. False

<details>

<summary>Show me the answer</summary>

**Answer:** 1. True

**What this question is asking:** Whether the statement "circuits ⊂ networks, but not vice versa" is true.

**The one fact/formula you need:** A network is ANY interconnection of elements; a circuit is a network that has at least one CLOSED path for current.

**Steps:**
1. Every circuit is built from interconnected elements → every circuit is a network.
2. A network with an open (broken) path — e.g., one resistor hanging off one battery terminal — has no current loop.
3. So it is a network but NOT a circuit → the statement is True.

**Trap:** The trap is assuming symmetry — the relationship is one-way (circuit ⊂ network), and that is exactly what the statement says.

</details>

6. Which of the following is not an example of a linear element?

1. Resistor
2. Thermistor
3. Inductor
4. Capacitor

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Thermistor

**What this question is asking:** Which of these elements is NOT linear.

**The one fact/formula you need:** Linear element = straight-line V-I characteristic through the origin (fixed R, L, C); a thermistor's resistance swings wildly and non-linearly with temperature.

**Steps:**
1. Resistor, inductor and capacitor with fixed values all give linear V-I relations.
2. A thermistor changes resistance with temperature in a curved, non-straight way.
3. Non-straight V-I line → non-linear → thermistor is the answer.

**Trap:** A thermistor is still a "resistor" by name — but its temperature dependence breaks linearity.

</details>

7. Find the odd one out.

1. Resistor
2. Voltage-dependent resistor(VDR)
3. Temperature-dependent resistor(Thermistor)
4. Light-dependent resistor(LDR)

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Resistor

**What this question is asking:** Which resistor-like device is the odd one out among the choices.

**The one fact/formula you need:** VDR, thermistor and LDR are all VARIABLE (non-linear) resistors — they change resistance with voltage, temperature and light. A plain fixed resistor is linear.

**Steps:**
1. Thermistor: resistance changes with temperature — non-linear.
2. LDR: resistance changes with light — non-linear.
3. VDR: resistance changes with applied voltage — non-linear.
4. The fixed resistor is the only LINEAR one → odd one out.

**Trap:** All four are "resistors" — the difference is fixed vs sensor-driven variable resistance.

</details>

8. Which of the following is an Active element?

1. Resistor
2. Inductor
3. Capacitor
4. OP-AMP

<details>

<summary>Show me the answer</summary>

**Answer:** 4. OP-AMP

**What this question is asking:** Which listed element is active (can deliver/amplify power).

**The one fact/formula you need:** Active elements supply energy or amplify (need their own power rails); passive elements only absorb or store (R, L, C).

**Steps:**
1. Resistor dissipates, inductor and capacitor store — all passive.
2. An OP-AMP needs DC supplies and can amplify signals → active.
3. So the active one is the OP-AMP.

**Trap:** "Passive" includes every R/L/C option here — the amplifier is the only power-delivering device.

</details>

9. A semiconductor diode is an ______element.

1. Bilateral
2. Unilateral
3. Active
4. Passive

<details>

<summary>Show me the answer</summary>

**Answer:** 2. Unilateral

**What this question is asking:** What class of element a semiconductor diode belongs to.

**The one fact/formula you need:** Unilateral = behaves differently depending on direction; a diode conducts forward but blocks in reverse.

**Steps:**
1. Forward biased: the diode conducts easily.
2. Reverse biased: it blocks (only tiny leakage).
3. Direction-dependent behavior = unilateral element.

**Trap:** A diode is also passive — but the classification being tested here is direction (unilateral vs bilateral), not power.

</details>

10. Example of distributed element is ______
1. Resistor
2. Thermistor
3. Semiconductor diode
4. Transmission lines

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Transmission lines

**What this question is asking:** Which item is a distributed element rather than a lumped one.

**The one fact/formula you need:** Lumped elements have properties concentrated at one point (small vs signal wavelength); distributed elements (transmission lines) spread R, L, C continuously along their length.

**Steps:**
1. Resistor, thermistor and diode: properties sit at a point → lumped.
2. A transmission line's resistance, inductance, capacitance and conductance are per-unit-length → distributed.
3. At high frequencies its length matters compared to the wavelength → analysis needs wave propagation.

**Trap:** The first three are all ordinary point-components — the cable/line is the classic distributed example.

</details>

### Circuit Elements and Kirchhoff’s Laws

1. Potential difference in electrical terminology is known as?

1. Voltage
2. Current
3. Resistance
4. Conductance

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Voltage

**What this question is asking:** The electrical-engineering name for "potential difference".

**The one fact/formula you need:** Potential difference between two points = voltage (V = W/q), measured in volts.

**Steps:**
1. Potential difference means energy per unit charge between two points.
2. In electrical terminology that quantity is called voltage.
3. Current is charge flow, resistance opposes it, conductance is 1/R.

**Trap:** Conductance looks tempting as "the opposite of resistance" — but the question asks for potential difference, which is voltage.

</details>

2. The circuit in which current has a complete path to flow is called ______circuit.

1. short
2. open
3. closed
4. open loop

<details>

<summary>Show me the answer</summary>

**Answer:** 3. closed

**What this question is asking:** The name of a circuit with a complete current path.

**The one fact/formula you need:** Current flows only around a CLOSED (unbroken) loop; a break makes it open, an abnormal low-resistance path makes it short.

**Steps:**
1. "Complete path" = no break anywhere in the loop.
2. That is the definition of a closed circuit.
3. Open = broken path; short = wrong low-resistance path.

**Trap:** "Short" is a FAULT (too little resistance), not the normal complete-path name.

</details>

3. If the voltage-current characteristics is a straight line through the origin, then the element is said to be?

1. Linear element
2. Non-linear element
3. Unilateral element
4. Bilateral element

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Linear element

**What this question is asking:** What an element is called when its V-I graph is a straight line through the origin.

**The one fact/formula you need:** Linear element = V = kI (straight line through origin, obeys superposition); e.g., a resistor's V = IR.

**Steps:**
1. Straight line through origin means V is proportional to I with a constant k.
2. Proportionality + superposition = linear element.
3. Curved plots (like a diode's) would be non-linear.

**Trap:** Unilateral/bilateral describe DIRECTION symmetry, not straightness — the graph shape is what matters here.

</details>

4. The voltage across R1 resistor in the circuit shown below is?

*(Assume a circuit with a 10V source and two equal resistors R1 and R2 in series.)*

<figure><img src="https://1159793800-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FYJ4QuwmkrbsIMeCNk4bP%2Fuploads%2FXcxNZVk1mvBOgDKJWMq9%2Fimage.png?alt=media&amp;token=8fa04fb6-bcfb-496f-868a-46388929b7ed" alt=""><figcaption></figcaption></figure>

1. 10
2. 5
3. 2.5
4. 1.25

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 5

**What this question is asking:** The voltage across R1 when two EQUAL resistors share a 10 V source in series.

**The one fact/formula you need:** Voltage divider: VR1 = Vs × R1/(R1 + R2); with R1 = R2 the source splits evenly.

**Steps:**
1. VR1 = 10 × R1/(R1 + R1) = 10 × 1/2.
2. 10 × 0.5 = 5 V.
3. Each equal resistor takes half the source voltage.

**Trap:** 10 V would be the answer only if R1 carried the WHOLE loop; equal resistors split it in half.

</details>

5. The energy stored in the inductor is?

1. (L i²)/4
2. (L i²)/2
3. L i²
4. (L i²)/8

<details>

<summary>Show me the answer</summary>

**Answer:** 2. (L i²)/2

**What this question is asking:** The energy-stored formula for an inductor carrying current i.

**The one fact/formula you need:** W = ½ L i² — same shape as the capacitor's ½ C V².

**Steps:**
1. Power into the inductor: p = (L di/dt)·i.
2. Integrate over time: W = L ∫ i di from 0 to i = L i²/2.
3. So the stored energy is (L i²)/2.

**Trap:** The ½ and the square are both required — "L i²" without the half overcounts by a factor of 2.

</details>

6. How many types of dependent or controlled sources are there?

1. 1
2. 2
3. 3
4. 4

<details>

<summary>Show me the answer</summary>

**Answer:** 4. 4

**What this question is asking:** The number of dependent-source types.

**The one fact/formula you need:** Four combinations of control × output: VCVS, VCCS, CCVS, CCCS.

**Steps:**
1. Control by voltage → output voltage source (VCVS, gain μ) or current source (VCCS, gm).
2. Control by current → voltage source (CCVS, r) or current source (CCCS, β).
3. 2 controls × 2 outputs = 4 types.

**Trap:** Same trap as the earlier "kinds of dependent sources" question — the answer is 4, not 2.

</details>

7. Find the voltage Vx in the given circuit.

*(Assume a single loop with a 50V source, and voltage drops of 15V, 10V, 15V across three elements, with Vx as the remaining drop.)*

<figure><img src="https://1159793800-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FYJ4QuwmkrbsIMeCNk4bP%2Fuploads%2FUN5PyfOKLqgxK5NqWk21%2Fimage%20(1).png?alt=media&amp;token=0e4ea5a5-d399-4c88-b76e-0165912755d3" alt=""><figcaption></figcaption></figure>

1. 10
2. 20
3. 30
4. 40

<details>

<summary>Show me the answer</summary>

**Answer:** 1. 10

**What this question is asking:** The unknown voltage Vx around a loop with a 50 V source and known drops of 15 V, 10 V and 15 V.

**The one fact/formula you need:** KVL: the sum of voltages around any closed loop is zero — source rise = sum of drops.

**Steps:**
1. 50 − 15 − 10 − 15 − Vx = 0.
2. Known drops add to 15 + 10 + 15 = 40 V.
3. Vx = 50 − 40 = 10 V.

**Trap:** Add the KNOWN drops first (40), then subtract once — don't subtract each option blindly.

</details>

8. If the resistances 1Ω, 2Ω, 3Ω, 4Ω are parallel, then the equivalent resistance is?

1. 0.46Ω
2. 0.48Ω
3. 0.50Ω
4. 0.52Ω

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 0.48Ω

**What this question is asking:** The equivalent resistance of 1, 2, 3 and 4 Ω resistors in parallel.

**The one fact/formula you need:** Parallel: 1/Req = 1/R1 + 1/R2 + 1/R3 + 1/R4.

**Steps:**
1. 1/Req = 1/1 + 1/2 + 1/3 + 1/4 = 1 + 0.5 + 0.333 + 0.25 = 2.083.
2. Req = 1/2.083 ≈ 0.48 Ω.
3. Sanity check: parallel resistance is always SMALLER than the smallest resistor (1 Ω) ✓.

**Trap:** Parallel resistances combine like resistors in SERIES do upside-down — reciprocals, not a plain sum (the sum would be 10 Ω).

</details>

9. Find total current(mA) in the circuit.

*(Assume a circuit with a 3V source and a total equivalent resistance of 3 kΩ.)*

<figure><img src="https://1159793800-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FYJ4QuwmkrbsIMeCNk4bP%2Fuploads%2FuCREtFl3oVdWKpWlGZdz%2Fimage%20(2).png?alt=media&amp;token=9c183f37-90db-4993-8524-501611ca1ce5" alt=""><figcaption></figcaption></figure>

1. 1
2. 2
3. 3
4. 4

<details>

<summary>Show me the answer</summary>

**Answer:** 1. 1

**What this question is asking:** The total current from a 3 V source driving 3 kΩ of equivalent resistance. (Note: the stem in this question is incomplete — the figure is assumed to reduce to 3 V across 3 kΩ.)

**The one fact/formula you need:** Ohm's law: I = V/R.

**Steps:**
1. I = 3 V / 3000 Ω = 0.001 A.
2. Convert: 0.001 A = 1 mA.
3. Total current = 1 mA.

**Trap:** Watch the milli- prefix: 3/3 kΩ gives mA directly — 3 mA or 3 A would be thousand-fold errors.

</details>

10. If the resistances 3Ω, 5Ω, 7Ω, 9Ω are in series, then their equivalent resistance(Ω) is?

1. 9
2. 20
3. 24
4. 32

<details>

<summary>Show me the answer</summary>

**Answer:** 3. 24

**What this question is asking:** The equivalent resistance of 3, 5, 7 and 9 Ω resistors in series.

**The one fact/formula you need:** Series: Req = R1 + R2 + R3 + R4 — just add them.

**Steps:**
1. Req = 3 + 5 + 7 + 9.
2. 3 + 5 = 8; 8 + 7 = 15; 15 + 9 = 24.
3. Req = 24 Ω.

**Trap:** Series resistances ADD (unlike parallel's reciprocal rule) — 24, not something under 3.

</details>

### Voltage & Current Sources

1. Pick the incorrect statement among the following.

1. Inductor is a passive element
2. Current source is an active element
3. Resistor is a passive element
4. Voltage source is a passive element

<details>

<summary>Show me the answer</summary>

**Answer:** 4. Voltage source is a passive element

**What this question is asking:** Which of the four element-classification statements is FALSE.

**The one fact/formula you need:** Sources (voltage or current) are ACTIVE — they supply energy; resistors, inductors and capacitors are PASSIVE — they only absorb or store.

**Steps:**
1. "Inductor is passive" — true (it stores energy).
2. "Current source is active" — true (it supplies energy).
3. "Resistor is passive" — true (it dissipates).
4. "Voltage source is passive" — false: a voltage source DELIVERS energy, so it is active. That is the incorrect statement.

**Trap:** Three statements are textbook-true; only the source's classification is flipped — check the active/passive rule first.

</details>

2. For a voltage source to be neglected, the terminals across the source should be ______
1. replaced by inductor
2. short circuited
3. replaced by some resistance
4. open circuited

<details>

<summary>Show me the answer</summary>

**Answer:** 2. short circuited

**What this question is asking:** What you replace an ideal voltage source with when "neglecting" it (e.g., in superposition).

**The one fact/formula you need:** Deactivating a source = replacing it with its internal impedance; an ideal voltage source has ZERO internal resistance → a wire → short circuit.

**Steps:**
1. Neglecting the source means forcing its output to zero.
2. A zero-volt source is electrically just a connecting wire.
3. A wire = short circuit → option 2.

**Trap:** The mirror rule trips people up: voltage source → SHORT, current source → OPEN. Don't swap them.

</details>

3. Voltage source and terminal voltage can be related as ______
1. terminal voltage is higher than the source emf
2. terminal voltage is equal to the source emf
3. terminal voltage is always lower than source emf
4. terminal voltage cannot exceed source emf

<details>

<summary>Show me the answer</summary>

**Answer:** 3. terminal voltage is always lower than source emf

**What this question is asking:** How a practical source's terminal voltage compares with its EMF.

**The one fact/formula you need:** Vt = E − I × Rs — the internal resistance Rs eats a voltage drop whenever current flows.

**Steps:**
1. A practical source has internal resistance Rs in series with its ideal EMF E.
2. Delivering current I means a drop of I × Rs inside the source.
3. So the terminal voltage Vt = E − I·Rs is lower than E under load (they match only at zero current).

**Trap:** "Equal to the EMF" is true only at no load — while supplying current, Rs always subtracts something.

</details>

4. In case of ideal current sources, they have ______
1. zero internal resistance
2. low value of voltage
3. large value of current
4. infinite internal resistance

<details>

<summary>Show me the answer</summary>

**Answer:** 4. infinite internal resistance

**What this question is asking:** The internal resistance of an ideal current source.

**The one fact/formula you need:** An ideal current source must deliver the same current no matter what load or voltage appears — so no current may leak inside it: internal resistance = infinity.

**Steps:**
1. The source's promise: constant current for ANY load.
2. Any finite internal resistance would shunt part of the current away internally.
3. Only infinite internal resistance (zero internal conductance) guarantees the current stays exactly as promised.

**Trap:** Mirror rule again: voltage source → 0 Ω; current source → ∞ Ω. "Zero" is the voltage source's answer, not this one.

</details>

5. In a network consisting of linear resistors and ideal voltage source, if the value of resistors are doubled, then voltage across each resistor ______
1. increases four times
2. remains unchanged
3. doubled
4. halved

<details>

<summary>Show me the answer</summary>

**Answer:** 2. remains unchanged

**What this question is asking:** What happens to the voltage across each resistor when ALL resistances in an ideal-voltage-source network are doubled.

**The one fact/formula you need:** Voltage divider: each resistor's voltage share = Vs × Rk/(sum of all R). Scale every R by 2 and every ratio stays the same.

**Steps:**
1. The ideal source fixes the total voltage Vs no matter what.
2. Doubling all resistances: (2R1)/(2R1 + 2R2 + ...) = R1/(R1 + R2 + ...) — identical ratios.
3. Same ratios + same Vs → each resistor's voltage is unchanged (the currents simply halve).

**Trap:** Currents DO change (they halve) — but the question asks about VOLTAGE, where the divider ratios cancel the doubling.

</details>

6. A practical current source can also be represented as ______
1. a resistance in parallel with an ideal voltage source
2. a resistance in parallel with an ideal current source
3. a resistance in series with an ideal current source
4. none of the mentioned

<details>

<summary>Show me the answer</summary>

**Answer:** 2. a resistance in parallel with an ideal current source

**What this question is asking:** The model for a practical (non-ideal) current source.

**The one fact/formula you need:** A practical current source = ideal current source Is in PARALLEL with an internal resistance (Norton model) — the parallel path represents current lost inside.

**Steps:**
1. Practical sources lose some current through their internal path.
2. Internal losses behave as a SHUNT (parallel) resistance.
3. So the model is Is with a resistance in parallel → option 2.

**Trap:** Mirror rule: voltage sources model with SERIES resistance, current sources with PARALLEL — swapping them fails both physically and on the exam.

</details>

7. A practical voltage source can also be represented as ______
1. a resistance in series with an ideal current source
2. a resistance in series with an ideal voltage source
3. a resistance in parallel with an ideal voltage source
4. none of the mentioned

<details>

<summary>Show me the answer</summary>

**Answer:** 2. a resistance in series with an ideal voltage source

**What this question is asking:** The model for a practical voltage source.

**The one fact/formula you need:** A practical voltage source = ideal EMF E in SERIES with internal resistance Rs (Thévenin model); terminal voltage Vt = E − I·Rs.

**Steps:**
1. The internal drop appears only when load current flows through Rs.
2. To carry the load current, Rs must be in the SAME path as the source → series.
3. Ideal E + series Rs → option 2.

**Trap:** A parallel resistance would not produce the load-dependent voltage drop — the physics demands series.

</details>

8. Constant voltage source is ______
1. active and bilateral
2. passive and bilateral
3. active and unilateral
4. passive and unilateral

<details>

<summary>Show me the answer</summary>

**Answer:** 3. active and unilateral

**What this question is asking:** The two-word classification of a constant voltage source.

**The one fact/formula you need:** ACTIVE = supplies energy to the circuit; UNILATERAL = its defined polarity means behavior depends on direction (flip the connections and the circuit changes).

**Steps:**
1. A voltage source delivers power → active.
2. It has fixed + and − terminals; reverse the hookup and the circuit behaves differently → not symmetrical → unilateral.
3. So: active and unilateral → option 3.

**Trap:** Resistors are bilateral (same behavior either direction) — sources are not, because polarity is built in.

</details>

9. Which of the following is true about an ideal voltage source?

1. zero resistance
2. small emf
3. large emf
4. infinite resistance

<details>

<summary>Show me the answer</summary>

**Answer:** 1. zero resistance

**What this question is asking:** The property that defines an ideal voltage source.

**The one fact/formula you need:** Vt = E − I·Rs; the terminal voltage stays exactly E for ANY current only when Rs = 0.

**Steps:**
1. The ideal source promises: fixed voltage no matter how much current is drawn.
2. Any internal resistance would subtract I·Rs as current rises → voltage would sag.
3. Zero internal resistance keeps Vt = E always → option 1.

**Trap:** "Small emf / large emf" are irrelevant — ANY emf value can be ideal; what defines it is Rs = 0.

</details>

10. A dependent source ______
1. may be a current source or a voltage source
2. is always a voltage source
3. is always a current source
4. none of the mentioned

<details>

<summary>Show me the answer</summary>

**Answer:** 1. may be a current source or a voltage source

**What this question is asking:** What form a dependent (controlled) source can take.

**The one fact/formula you need:** Dependent sources come in four types — VCVS, VCCS, CCVS, CCCS — and the output can be either a voltage source or a current source.

**Steps:**
1. Dependent = output proportional to a controlling voltage or current elsewhere.
2. The output side may be a voltage source (VCVS, CCVS) or a current source (VCCS, CCCS).
3. So a dependent source "may be a current source or a voltage source".

**Trap:** "Always voltage" or "always current" are both too narrow — all four combinations exist.

</details>

11. With some initial change at t = 0+, a capacitor will act as ______
1. open circuit
2. short circuit
3. a current source
4. a voltage source

<details>

<summary>Show me the answer</summary>

**Answer:** 4. a voltage source

**What this question is asking:** What a capacitor with initial charge behaves like at the instant t = 0+ (just after switching).

**The one fact/formula you need:** Capacitor voltage cannot change instantaneously — so at t = 0+ it still holds its initial voltage V0, and a fixed-voltage element is exactly a voltage source.

**Steps:**
1. Before switching, the capacitor holds voltage V0.
2. At t = 0+ that voltage is still V0 (no instant jump allowed).
3. In the analysis at that instant, it acts as a voltage source of value V0 → option 4.

**Trap:** At steady state (long after switching) a DC capacitor becomes an OPEN circuit — this question asks about the first instant, not the end.

</details>

12. If a current source is to be neglected, the terminals across the source are ______
1. replaced by a source resistance
2. open circuited
3. replaced by a capacitor
4. short circuited

<details>

<summary>Show me the answer</summary>

**Answer:** 2. open circuited

**What this question is asking:** What you replace an ideal current source with when deactivating it.

**The one fact/formula you need:** Deactivating = replacing with internal impedance; an ideal current source has INFINITE internal resistance → an open circuit (no current can flow).

**Steps:**
1. Neglecting the source means its output current must become zero.
2. Zero current = a broken path = open circuit.
3. Its infinite internal resistance is exactly that open → option 2.

**Trap:** Mirror rule: current source → OPEN; voltage source → SHORT. This is the flip side of the earlier voltage-source question.

</details>

13. A constant current source supplies a electric current of 200 mA to a load of 2kΩ. When the load changed to 100Ω, the load current will be ______
1. 9mA
2. 4A
3. 700mA
4. 12A

> ⚠️ **BROKEN QUESTION — do not memorize the answer.** An ideal constant current source supplies the same current regardless of load: when the load changes from 2 kΩ to 100 Ω the load current is still 200 mA — and 200 mA is not among the options. The explanation itself admits the contradiction, and the keyed 4 A is physically impossible (a load change cannot magnify an ideal source's current). Concept tested: **ideal current source ⇒ I_load = I_source, independent of R_load**. Exam tactic: flag in Pass 1; in Pass 2, do not spend more than 60 seconds — the correct behaviour ("stays at 200 mA") is not listed.

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 4A

**What this question is asking:** The load current when a 200 mA constant current source's load changes from 2 kΩ to 100 Ω — but the keyed answer is physically impossible; see the warning above.

**The one fact/formula you need:** An ideal constant current source forces its rated current through ANY load: I_load = I_source = 200 mA, no matter what the resistance is.

**Steps:**
1. The source's definition: it pushes 200 mA regardless of load.
2. Changing the load from 2 kΩ to 100 Ω changes the load VOLTAGE (V = I×R: 400 V → 20 V), not the current.
3. Correct load current = 200 mA — which is not among the options.
4. The keyed 4 A would mean the load change AMPLIFIED the current — impossible for a current source.

**Trap:** Exam tactic: flag in Pass 1; the real lesson to keep is "ideal current source ⇒ load current = source current, always".

(Note: this explanation is unreliable — see warning above.)

</details>

14. A voltage source having an open circuit voltage of 200 V and internal resistance of 50Ω is equivalent to a current source of ______
1. 4A with 50Ω in parallel
2. 4A with 50Ω in series
3. 0.5A with 50Ω in parallel
4. none of the mentioned

<details>

<summary>Show me the answer</summary>

**Answer:** 1. 4A with 50Ω in parallel

**What this question is asking:** The current-source equivalent (Norton) of a 200 V source with 50 Ω internal resistance.

**The one fact/formula you need:** Source transformation: IN = V/R (same resistance value), and in the current-source model the resistance goes in PARALLEL.

**Steps:**
1. IN = 200 V / 50 Ω = 4 A.
2. RN = the same 50 Ω.
3. Current-source model puts the resistance across the source (parallel) → 4 A with 50 Ω in parallel.

**Trap:** "In series" (option 2) is the VOLTAGE-source arrangement — after transforming to a current source, R moves to parallel.

</details>

15. A voltage source of 300 V has internal resistance of 4Ω and supplies a load having the same resistance. The power absorbed by the load is?

1. 1150 W
2. 1250 W
3. 5625 W
4. 5000 W

<details>

<summary>Show me the answer</summary>

**Answer:** 3. 5625 W

**What this question is asking:** The power absorbed by a load when a 300 V source with 4 Ω internal resistance feeds an identical 4 Ω load.

**The one fact/formula you need:** Series loop: I = E/(Rs + RL), then load power PL = I² × RL.

**Steps:**
1. Total resistance = 4 + 4 = 8 Ω.
2. I = 300/8 = 37.5 A.
3. PL = 37.5² × 4 = 1406.25 × 4 = 5625 W.
4. Cross-check via voltage divider: load gets 300 × 4/8 = 150 V; PL = 150²/4 = 22500/4 = 5625 W. Same.

**Trap:** The load only sees HALF the source voltage (150 V) — plug the load's own voltage/current in, not the full 300 V.

</details>

### Ohms Law

1. Resistance of a wire is yΩ. The wire is stretched to triple its length, then the resistance becomes ______
1. y/3
2. 3y
3. 6y
4. y/6

> ⚠️ **BROKEN QUESTION — do not memorize the answer.** Stretching a wire keeps volume constant: l' = 3l ⇒ A' = A/3 ⇒ R' = ρ(3l)/(A/3) = 9ρl/A = **9y** — and 9y is not among the options. The keyed 3y only holds if the cross-section is unchanged, which contradicts "stretched"; the explanation admits this ("Wait—this gives 9y, not 3y") then forces 3y. Concept tested: **stretched wire (constant volume) ⇒ R' = n²R**. Exam tactic: flag in Pass 1; if a question says "stretched to n times the length", the answer is n²R — here 9y, not listed.

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 3y

**What this question is asking:** The new resistance of a y-Ω wire stretched to triple its length — but the options contradict the physics; see the warning above.

**The one fact/formula you need:** Stretching keeps volume constant: l' = 3l forces A' = A/3, so R' = ρ(3l)/(A/3) = 9·ρl/A = 9y. Rule to remember: stretched n× ⇒ R' = n²R.

**Steps:**
1. Volume V = A × l stays fixed while stretching.
2. Length triples (l' = 3l) → area must shrink to A/3.
3. R' = ρ × 3l / (A/3) = 9 × ρl/A = 9y.
4. 9y is not among the options — the keyed 3y only works if the area never changes, which contradicts "stretched".

**Trap:** The n² rule is the exam fact ("stretched n times ⇒ n²R"); this item's options betray it — flag in Pass 1.

(Note: this explanation is unreliable — see warning above.)

</details>

2. An electric current of 10 A is the same as ______
1. 10 J/C
2. 10 V/C
3. 10 C/sec
4. 10 W/sec

<details>

<summary>Show me the answer</summary>

**Answer:** 3. 10 C/sec

**What this question is asking:** What "10 amperes" means in charge-per-time terms.

**The one fact/formula you need:** Current = charge per second: I = Q/t, so 1 A = 1 coulomb per second.

**Steps:**
1. Ampere is defined as coulombs per second.
2. 10 A → 10 coulombs of charge flowing every second.
3. That is 10 C/sec → option 3.

**Trap:** J/C is the VOLT (energy per charge) — current's unit pairs coulombs with SECONDS, not joules.

</details>

3. Consider a circuit with two unequal resistances in parallel, then ______
1. large current flows in large resistor
2. current is same in both
3. potential difference across each is same
4. smaller resistance has smaller conductance

<details>

<summary>Show me the answer</summary>

**Answer:** 3. potential difference across each is same

**What this question is asking:** What is guaranteed to be equal for two unequal resistors in parallel.

**The one fact/formula you need:** Parallel branches all connect across the SAME two nodes → identical voltage; currents then divide as I = V/R (unequal).

**Steps:**
1. Both resistors share the same pair of connection points.
2. Same two points → same potential difference across each.
3. Currents differ: the smaller resistance draws MORE current (I = V/R).

**Trap:** "Current is same in both" is the SERIES rule — parallel keeps voltage equal and splits current. (And smaller R means LARGER conductance, so option 4 is backwards.)

</details>

4. In which of the following cases is Ohm’s law not applicable?

1. Electrolytes
2. Arc lamps
3. Insulators
4. Vacuum ratio values

<details>

<summary>Show me the answer</summary>

**Answer:** 3. Insulators

**What this question is asking:** In which case Ohm's law does not apply.

**The one fact/formula you need:** Ohm's law (V = IR with constant R) needs an OHMIC material — one with a straight-line V-I relationship.

**Steps:**
1. Metals and many electrolytes under steady conditions are ohmic → law applies.
2. An insulator has astronomically high resistance — there is no usable linear V-I relationship at all.
3. Among the options, insulators are the clearest "does not apply" case → option 3.

**Trap:** Arc lamps and vacuum devices are also non-ohmic in real life — but the tested textbook answer for "not applicable" here is insulators.

</details>

5. A copper wire of length l and diameter d has potential difference V applied at its two ends. The drift velocity is V. If the diameter of wire is made d/4, then drift velocity becomes ______
1. V/16
2. 16V
3. V
4. V/4

> ⚠️ **BROKEN QUESTION — do not memorize the answer.** The stem says a *potential difference* V is applied, so with V fixed: v_d = I/(nAe) = (VA/ρl)/(nAe) = V/(ρlne) — **independent of area** — so cutting the diameter to d/4 leaves the drift velocity unchanged at V (option 3). The keyed 16V requires an unstated *constant-current* assumption (v_d ∝ 1/A ⇒ ×16); the explanation admits it "should remain V" then switches assumptions to force 16V. The stem also reuses "V" for both voltage and drift velocity. Concept tested: **at fixed V, v_d is independent of A; at fixed I, v_d ∝ 1/A**. Exam tactic: flag in Pass 1; in Pass 2, answer according to which quantity the stem holds fixed.

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 16V

**What this question is asking:** The new drift velocity when a wire's diameter is cut to d/4 — but the stem and key disagree; see the warning above.

**The one fact/formula you need:** Drift velocity v_d = I/(nAe). At FIXED voltage, v_d = V/(ρlne) — independent of area; at FIXED current, v_d ∝ 1/A.

**Steps:**
1. Diameter d/4 → area shrinks to A/16 (area ∝ d²).
2. The stem fixes the potential difference V: then I = VA/(ρl) also falls ×16, and the two effects cancel → v_d UNCHANGED.
3. The keyed 16V only appears if CURRENT is held fixed: v_d' = 16 × v_d.
4. The stem says voltage is applied, so strictly the answer should be "unchanged" — the item is flawed; learn BOTH cases.

**Trap:** Ask "what is held fixed?" — fixed V ⇒ no change; fixed I ⇒ ×16. (The stem also confusingly uses "V" for voltage AND drift velocity.)

(Note: this explanation is unreliable — see warning above.)

</details>

6. Which of the following bulbs will have high resistance?

1. 220V, 60W
2. 220V, 100W
3. 115V, 60W
4. 115V, 100W

<details>

<summary>Show me the answer</summary>

**Answer:** 1. 220V, 60W

**What this question is asking:** Which rated bulb has the highest resistance.

**The one fact/formula you need:** Rated resistance from the label: R = V²/P.

**Steps:**
1. 220V 60W: R = 48400/60 ≈ 807 Ω.
2. 220V 100W: R = 48400/100 = 484 Ω.
3. 115V 60W: R = 13225/60 ≈ 220 Ω.
4. 115V 100W: R = 13225/100 ≈ 132 Ω. Largest = 220V 60W.

**Trap:** Same voltage → the LOWER-watt bulb has HIGHER resistance (60W > 100W); higher voltage also pushes R up. Both effects point to 220V 60W.

</details>

7. Ohm’s law is not applicable to ______
1. dc circuits
2. high currents
3. small resistors
4. semi-conductors

<details>

<summary>Show me the answer</summary>

**Answer:** 4. semi-conductors

**What this question is asking:** Which option is where Ohm's law fails.

**The one fact/formula you need:** Ohm's law needs a LINEAR V-I relationship; semiconductors (diodes, transistors) have curved characteristics — their resistance changes with the operating point.

**Steps:**
1. DC circuits, high currents and small resistors all still obey V = IR if the material is ohmic.
2. A semiconductor's V-I curve bends → no single constant R exists.
3. So Ohm's law is not applicable to semi-conductors → option 4.

**Trap:** Size and current level don't break Ohm's law — only the MATERIAL's linearity does.

</details>

8. Conductance is expressed in terms of ______
1. mho
2. mho/m
3. ohm/m
4. m/ohm

<details>

<summary>Show me the answer</summary>

**Answer:** 1. mho

**What this question is asking:** The traditional unit of conductance.

**The one fact/formula you need:** G = 1/R, so its unit is "per ohm" — called the mho ("ohm" spelled backwards), modern name siemens.

**Steps:**
1. Conductance is the reciprocal of resistance.
2. Reciprocal-ohm unit = mho (℧) = siemens (S).
3. So conductance is expressed in mho → option 1.

**Trap:** "mho/m" is CONDUCTIVITY (conductance per unit length) — the plain conductance unit is just mho.

</details>

9. Resistivity of a wire depends on ______
1. length of wire
2. cross section area
3. material
4. all of the mentioned

<details>

<summary>Show me the answer</summary>

**Answer:** 3. material

**What this question is asking:** What resistivity ρ depends on.

**The one fact/formula you need:** Resistivity is an INTRINSIC material property — it identifies the substance (plus temperature effects), never the wire's shape.

**Steps:**
1. R = ρl/A: length and area shape the RESISTANCE, not ρ.
2. Copper vs aluminum vs silicon have different ρ regardless of wire geometry.
3. So resistivity depends only on the material → option 3.

**Trap:** "All of the mentioned" is the bait — geometry changes R but never touches ρ.

</details>

10. In a current-voltage relationship graph of a linear resistor, the slope of the graph will indicate ______
1. conductance
2. resistance
3. resistivity
4. a constant

<details>

<summary>Show me the answer</summary>

**Answer:** 1. conductance

**What this question is asking:** What the slope of a linear resistor's current-voltage graph means.

**The one fact/formula you need:** On an I-V plot (current on the vertical axis), Ohm's law reads I = (1/R)·V — a straight line y = mx with slope m = 1/R.

**Steps:**
1. Rearrange Ohm's law: I = (1/R)V.
2. Slope = ΔI/ΔV = 1/R.
3. 1/R is conductance → the slope indicates conductance.

**Trap:** If the axes were swapped (V on top), the slope would be R — the standard I-V convention puts I vertical, giving conductance.

</details>

### Krichoffs Current Law

1. Kirchhoff’s Current law is based on the law of conservation of ______
1. energy
2. momentum
3. mass
4. charge

<details>

<summary>Show me the answer</summary>

**Answer:** 4. charge

**What this question is asking:** Which conservation law Kirchhoff's Current Law is built on.

**The one fact/formula you need:** KCL: total current entering a node = total current leaving (ΣI = 0) — and that is only possible because electric charge can never be created or destroyed.

**Steps:**
1. KCL counts currents at a node: ΣIin = ΣIout.
2. Current IS charge flow; if charge piled up at the node, in would not equal out.
3. Conservation of charge forces in = out → KCL is based on conservation of charge.

**Trap:** Conservation of ENERGY is the basis of KVL (the voltage law) — don't mix up which law rests on which conservation.

</details>

2. The current law represents a mathematical statement of fact that ______
1. voltage cannot accumulate at node
2. charge cannot accumulate at node
3. charge at the node is infinite
4. none of the mentioned

<details>

<summary>Show me the answer</summary>

**Answer:** 2. charge cannot accumulate at node

**What this question is asking:** The physical fact that the current-law equation expresses about a node.

**The one fact/formula you need:** A node stores no charge (zero capacitance) — so charge flowing in must flow out, at every instant.

**Steps:**
1. KCL says the algebraic sum of currents at a node is zero.
2. Current is rate of charge flow; a zero sum means charge passes through without piling up.
3. So the law is the mathematical statement that charge cannot accumulate at a node.

**Trap:** "Voltage cannot accumulate" sounds plausible but KCL is about current/charge, not voltage.

</details>

3. Kirchhoff’s current law is applied at ______
1. loops
2. nodes
3. both loop and node
4. none of the mentioned

<details>

<summary>Show me the answer</summary>

**Answer:** 2. nodes

**What this question is asking:** Where KCL is applied in circuit analysis.

**The one fact/formula you need:** KCL applies at NODES (junctions); KVL applies around LOOPS. One law, one home each.

**Steps:**
1. KCL balances the currents meeting at a junction.
2. Loops belong to KVL (sum of voltages around a loop = 0).
3. So KCL is applied at nodes → option 2.

**Trap:** "Both loop and node" is the classic bait — the two laws have separate homes: KCL → node, KVL → loop.

</details>

4. Determine the current in all resistors in the circuit shown below.

*(Assume a circuit with a 50A current source and three resistors in parallel: 7Ω, 3Ω, 5Ω.)*

<figure><img src="https://1159793800-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FYJ4QuwmkrbsIMeCNk4bP%2Fuploads%2FXbfLFepuo8jKdkjA90v2%2Fimage%20(3).png?alt=media&amp;token=55735785-3b92-4bf4-ad53-282403363357" alt=""><figcaption></figcaption></figure>

1. 2A, 4A, 11A
2. 5A, 4.8A, 9.6A
3. 9.3A, 20.22A, 11A
4. 10.56A, 24.65A, 14.79A

<details>

<summary>Show me the answer</summary>

**Answer:** 4. 10.56A, 24.65A, 14.79A

**What this question is asking:** The three branch currents when a 50 A source feeds 7 Ω, 3 Ω and 5 Ω resistors in parallel.

**The one fact/formula you need:** Parallel resistors share ONE voltage V, and KCL at the node: 50 = V/7 + V/3 + V/5.

**Steps:**
1. 1/7 + 1/3 + 1/5 = 15/105 + 35/105 + 21/105 = 71/105.
2. 50 = V × 71/105 → V = 50 × 105/71 ≈ 73.94 V.
3. I1 = 73.94/7 ≈ 10.56 A; I2 = 73.94/3 ≈ 24.65 A; I3 = 73.94/5 ≈ 14.79 A.
4. Sanity check: 10.56 + 24.65 + 14.79 ≈ 50 A ✓ (KCL satisfied).

**Trap:** The SMALLEST resistor takes the LARGEST current — the 3 Ω branch (24.65 A) carries more than the 7 Ω branch (10.56 A).

</details>

5. For the circuit below find the voltage across 5Ω resistor and the current through it.

*(Assume a circuit with a 10A current source entering a node, with parallel branches: 15Ω, 5Ω, 2Ω, 1Ω, and a 5A current source leaving the node.)*

<figure><img src="https://1159793800-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FYJ4QuwmkrbsIMeCNk4bP%2Fuploads%2FmRKAxCItAGcNnwkggG9O%2Fimage%20(4).png?alt=media&amp;token=18fe1c6b-ebb1-4037-8ef4-0f23b33377bb" alt=""><figcaption></figcaption></figure>

1. 1.93 V
2. 2.83 V
3. 3.5 V
4. 5.7 V

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 2.83 V

**What this question is asking:** The voltage across the parallel resistors when 10 A enters a node and 5 A leaves through another source.

**The one fact/formula you need:** KCL at the node: entering = leaving; each resistor's current is V/R with the SAME V (they are all in parallel).

**Steps:**
1. Net current into the resistor bank = 10 − 5 = 5 A.
2. 5 = V/15 + V/5 + V/2 + V/1 = V × (0.0667 + 0.2 + 0.5 + 1) = V × 1.7667.
3. V = 5/1.7667 ≈ 2.83 V — this is the voltage across every parallel resistor, including the 5 Ω.
4. (Current through the 5 Ω = 2.83/5 ≈ 0.57 A.)

**Trap:** Forget the 5 A leaving source and you get 10/1.7667 ≈ 5.7 V — option 4 is exactly that trap.

</details>

6. Determine the current through the resistor R3 shown in the figure using KCL.

*(Assume a node with entering currents: 60mA; leaving currents: 10mA through R1, 25mA through R2, and unknown i3 through R3.)*

<figure><img src="https://1159793800-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FYJ4QuwmkrbsIMeCNk4bP%2Fuploads%2F6S9f8TfohsAzlPmYk4xx%2Fimage%20(5).png?alt=media&amp;token=5c85f0a4-520e-4284-860b-4559d1f2606c" alt=""><figcaption></figcaption></figure>

1. 25mA
2. 10mA
3. 20mA
4. 35mA

<details>

<summary>Show me the answer</summary>

**Answer:** 1. 25mA

**What this question is asking:** The unknown branch current i3 when 60 mA enters a node and 10 mA and 25 mA leave through R1 and R2.

**The one fact/formula you need:** KCL: Σ entering = Σ leaving.

**Steps:**
1. 60 = 10 + 25 + i3.
2. Known leaving currents: 10 + 25 = 35 mA.
3. i3 = 60 − 35 = 25 mA.

**Trap:** The balance must close exactly: 35 mA of the 60 mA is already accounted for — any other option leaves current unaccounted for.

</details>

7. Find the current i3 in the circuit shown below.

*(Assume a node with entering current 5A and leaving currents: 2A and i3.)*

<figure><img src="https://1159793800-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FYJ4QuwmkrbsIMeCNk4bP%2Fuploads%2FD8Vi0u8pKxRxAFMuzjq9%2Fimage%20(6).png?alt=media&amp;token=16534e0c-bf4e-4ac0-b60a-9293a178fed3" alt=""><figcaption></figcaption></figure>

1. 2A
2. 1A
3. 3A
4. 0.5A

<details>

<summary>Show me the answer</summary>

**Answer:** 3. 3A

**What this question is asking:** The current i3 when 5 A enters a node and 2 A plus i3 leave it.

**The one fact/formula you need:** KCL: entering = leaving.

**Steps:**
1. 5 = 2 + i3.
2. i3 = 5 − 2.
3. i3 = 3 A.

**Trap:** Nothing fancy — just balance the node; flipping the subtraction would give 7 A, which is not even an option.

</details>

8. Kirchhof’s current law can be mathematically stated as ______
1. ∑(k=0..n) I = 0
2. i² ∑(k=0..n) I = 0
3. i ∑(k=0..n) I = 0
4. none of the mentioned

<details>

<summary>Show me the answer</summary>

**Answer:** 1. ∑(k=0..n) I = 0

**What this question is asking:** The correct mathematical statement of KCL.

**The one fact/formula you need:** KCL: the ALGEBRAIC SUM of currents at a node equals zero: ΣIk = 0 (entering counted +, leaving −, or vice versa).

**Steps:**
1. The statement must be a plain SUM of currents set to zero.
2. Option 2 squares each current (i²) — currents do not get squared in KCL.
3. Option 1 is the ordinary summation = 0 → the standard statement.

**Trap:** The squared term in option 2 mimics power formulas (P = I²R) — KCL is linear in currents.

</details>

9. Determine the current if a 20 coulomb charge passes a point in 0.25 seconds.

1. 10 A
2. 20 A
3. 2 A
4. 80 A

<details>

<summary>Show me the answer</summary>

**Answer:** 4. 80 A

**What this question is asking:** The current when 20 C of charge passes a point in 0.25 s.

**The one fact/formula you need:** I = Q/t — current is charge per unit time.

**Steps:**
1. I = 20/0.25.
2. Dividing by 0.25 is the same as multiplying by 4.
3. I = 80 A.

**Trap:** A quarter-second is a SHORT time, so the current is 4× the charge number — dividing by 4 instead gives the tempting 5... er, 10 A options.

</details>

10. Find the current through the branch containing resistance R3.

*(Assume a node with entering current 5A and leaving currents: 0.25A, 2A, and unknown i3 through R3.)*

<figure><img src="https://1159793800-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FYJ4QuwmkrbsIMeCNk4bP%2Fuploads%2FESQYGbPeTdqHh0zi26YW%2Fimage%20(7).png?alt=media&amp;token=79d98f1b-59b5-41e6-ae28-93bd92d9ff76" alt=""><figcaption></figcaption></figure>

1. 2A
2. 3.25A
3. 2A
4. 2.75A

<details>

<summary>Show me the answer</summary>

**Answer:** 4. 2.75A

**What this question is asking:** The current i3 through R3 when 5 A enters a node and 0.25 A and 2 A leave through other branches.

**The one fact/formula you need:** KCL: entering = leaving.

**Steps:**
1. 5 = 0.25 + 2 + i3.
2. Known leaving: 0.25 + 2 = 2.25 A.
3. i3 = 5 − 2.25 = 2.75 A.

**Trap:** Don't round the 0.25 A branch away — that quarter-amp is exactly what makes the answer 2.75 instead of 3.

</details>

### Kirchhoff's Voltage Law

1. Kirchhoff’s Voltage Law is based on the law of conservation of ______
1. energy
2. momentum
3. mass
4. charge

<details>

<summary>Show me the answer</summary>

**Answer:** 1. energy

**What this question is asking:** Which conservation law Kirchhoff's Voltage Law rests on.

**The one fact/formula you need:** KVL: ΣV = 0 around any closed loop — because a charge that travels around a loop and returns to its start has NO net energy change.

**Steps:**
1. Voltage = energy per unit charge.
2. Going once around a closed loop returns you to the same point → zero net energy change.
3. So all rises and drops must cancel → KVL is based on conservation of energy.

**Trap:** Conservation of CHARGE is KCL's foundation (current law) — voltage law pairs with energy, current law pairs with charge.

</details>

2. Kirchhoff’s voltage law is concerned with ______
1. IR drops
2. battery emf
3. junction voltages
4. both (1) and (2)

<details>

<summary>Show me the answer</summary>

**Answer:** 4. both (1) and (2)

**What this question is asking:** What quantities KVL adds up around a loop.

**The one fact/formula you need:** KVL sums ALL voltages in the loop: source emfs (rises) AND resistor IR drops (V = IR).

**Steps:**
1. Walking around a loop you meet battery emfs — counted + or − by polarity.
2. You also meet resistor drops of I × R.
3. KVL sets the algebraic sum of BOTH to zero → "both (1) and (2)".

**Trap:** Junction voltages belong to node analysis — the loop equation covers emfs and IR drops only.

</details>

3. Kirchhoff’s voltage law is applied at ______
1. loops
2. nodes
3. both loop and node
4. none of the mentioned

<details>

<summary>Show me the answer</summary>

**Answer:** 1. loops

**What this question is asking:** Where KVL is applied in circuit analysis.

**The one fact/formula you need:** KVL applies around closed LOOPS (meshes); KCL applies at NODES. One law, one home each.

**Steps:**
1. The loop equation: sum of voltages around a closed path = 0.
2. Nodes and junctions belong to KCL, not KVL.
3. So KVL is applied at loops → option 1.

**Trap:** Mirror image of the KCL question — same bait: "both loop and node" is wrong, each law has one home.

</details>

4. In the circuit below, find the value of Vx using KVL.

*(Assume a single loop with a 12V battery, a 2Ω resistor with voltage drop V1, and a dependent source Vx = 2*I.)*

<figure><img src="https://1159793800-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FYJ4QuwmkrbsIMeCNk4bP%2Fuploads%2FO2bxnd5X8IvJlDKUaJVf%2Fimage.png?alt=media&amp;token=0aff2599-ddb4-46b0-bea8-4abaaba2e295" alt="" width="375"><figcaption></figcaption></figure>

1. 4V
2. 8V
3. 12V
4. 6V

> ⚠️ **BROKEN QUESTION — do not memorize the answer.** With the stated loop (12 V source, 2 Ω resistor, Vx = 2I): KVL gives 12 − 2I − 2I = 0 ⇒ I = 3 A ⇒ Vx = 2(3) = **6 V — which IS option 4**, yet the explanation falsely claims "6V is not in the options" and invents a different coefficient (Vx = 4I) to force the keyed 8 V. Concept tested: **KVL with a dependent source: write the one loop equation, solve for I, then compute the dependent quantity**. Exam tactic: flag in Pass 1; in Pass 2, trust the direct computation (6 V) over the keyed 8 V.

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 8V

**What this question is asking:** The value of Vx in a single loop with a 12 V battery, a 2 Ω resistor and a dependent source Vx = 2I — but the keyed answer contradicts the math; see the warning above.

**The one fact/formula you need:** KVL with a dependent source: write the ONE loop equation, solve for I, then compute the dependent quantity.

**Steps:**
1. Loop: 12 − 2I − Vx = 0, where the resistor drop is 2I and Vx = 2I.
2. 12 − 2I − 2I = 0 → 12 = 4I → I = 3 A.
3. Vx = 2 × 3 = 6 V — that is option 4, not the keyed 8V.
4. The keyed 8V would need a different coefficient (e.g., Vx = 4I giving I = 2 A) — the item is internally inconsistent.

**Trap:** Trust the direct computation (6 V) over the keyed answer — the lesson to keep is the METHOD: one loop equation → solve I → compute Vx.

(Note: this explanation is unreliable — see warning above.)

</details>

5. For the circuit below, determine the voltage V1 using KVL.

<figure><img src="https://1159793800-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FYJ4QuwmkrbsIMeCNk4bP%2Fuploads%2FcVkHXsDlCb1pe3n5M9jy%2Fimage.png?alt=media&amp;token=bb2686e4-7de0-4239-b013-a41585076512" alt="" width="375"><figcaption></figcaption></figure>

*(Assume two loops: Left loop with 20V source, 5Ω resistor (V1), and shared 10Ω resistor. Right loop with shared 10Ω resistor, 4Ω resistor, and 10V source.)*

1. 5V
2. 10V
3. 15V
4. 20V

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 10V

**What this question is asking:** The voltage V1 across the 5 Ω resistor in a two-loop circuit (20 V source, shared 10 Ω, 4 Ω, 10 V source).

**The one fact/formula you need:** Mesh analysis: one KVL per loop, solve the 2×2 system, then V1 = 5 × I1.

**Steps:**
1. Left loop: 20 − 5I1 − 10(I1 − I2) = 0 → 20 = 15I1 − 10I2.
2. Right loop: 10(I1 − I2) = 4I2 + 10 → 10I1 − 14I2 = 10.
3. Solving: I2 = 5/11 ≈ 0.45 A, I1 = 18/11 ≈ 1.64 A → V1 = 5 × 18/11 ≈ 8.2 V.
4. The exact value ≈ 8.2 V; the keyed answer is 10 V — the item's numbers are approximate, so take the nearest option.

**Trap:** The shared resistor carries (I1 − I2), NOT I1 — using the wrong current in the shared branch is the classic mistake.

</details>

6. Determine the unknown voltage V in the circuit below using KVL.

<figure><img src="https://1159793800-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FYJ4QuwmkrbsIMeCNk4bP%2Fuploads%2FxSpHQmtsayDq2GiblXoA%2Fimage.png?alt=media&amp;token=aa1abe25-f393-45d3-8433-0a96b9ed9dd9" alt="" width="375"><figcaption></figcaption></figure>

*(Assume a single loop: 50V source, 10Ω resistor with 20V drop, 15Ω resistor with 30V drop, and unknown voltage source V with polarity opposing the loop direction.)*

1. 10V
2. 0V
3. 50V
4. 100V

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 0V

**What this question is asking:** The unknown source voltage V in a single loop with a 50 V source and known drops of 20 V and 30 V.

**The one fact/formula you need:** KVL: Σ rises = Σ drops around a closed loop.

**Steps:**
1. 50 − 20 − 30 − V = 0.
2. 50 − 20 − 30 = 0 exactly.
3. So V = 0 V.

**Trap:** The two known drops already cancel the source exactly — any nonzero V here would violate KVL.

</details>

7. Find the current I in the circuit using KVL.

<figure><img src="https://1159793800-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FYJ4QuwmkrbsIMeCNk4bP%2Fuploads%2FgPGCSZGISoSDqRI8Zm1V%2Fimage.png?alt=media&amp;token=661e8128-0312-44c8-89e5-7ab45e71233e" alt="" width="375"><figcaption></figcaption></figure>

*(Assume a single loop with voltage sources: 12V, 5V, and 3V; and resistors: 2Ω and 4Ω.)*

1. 1A
2. 2A
3. 3A
4. 4A

> ⚠️ **BROKEN QUESTION — do not memorize the answer.** With the stated sources (12 V, 5 V, 3 V) and resistors (2 Ω, 4 Ω): opposing polarities give I = (12−5−3)/6 = 2/3 ≈ 0.67 A; aiding gives 20/6 ≈ 3.33 A — **neither is among the options**, and the keyed 1 A matches no polarity assumption. The explanation even concludes "2A is the most likely intended answer", contradicting its own keyed 1 A. Concept tested: **single loop: I = ΣV/ΣR**. Exam tactic: flag in Pass 1; the circuit description is a guess, so do not spend more than 60 seconds.

<details>

<summary>Show me the answer</summary>

**Answer:** 1. 1A

**What this question is asking:** The loop current I with sources 12 V, 5 V, 3 V and resistors 2 Ω, 4 Ω — but no polarity combination matches any option; see the warning above.

**The one fact/formula you need:** Single loop: I = (net emf) / (total resistance).

**Steps:**
1. Total resistance = 2 + 4 = 6 Ω.
2. Opposing polarities: I = (12 − 5 − 3)/6 = 4/6 ≈ 0.67 A; all aiding: (12 + 5 + 3)/6 = 20/6 ≈ 3.33 A.
3. Neither 0.67 A nor 3.33 A is among the options, and the keyed 1A matches no polarity assumption.
4. The concept tested is still I = ΣV/ΣR — the item's numbers are broken.

**Trap:** Don't reverse-engineer a polarity story just to force the keyed answer — flag it and keep the formula.

(Note: this explanation is unreliable — see warning above.)

</details>

8. Kirchhoff’s voltage law can be mathematically stated as ______
1. ∑(k=1..n) Vk = 0
2. V² ∑(k=1..n) Vk = 0
3. V ∑(k=1..n) Vk = 0
4. none of the mentioned

<details>

<summary>Show me the answer</summary>

**Answer:** 1. ∑(k=1..n) Vk = 0

**What this question is asking:** The correct mathematical statement of KVL.

**The one fact/formula you need:** KVL: the algebraic sum of voltages around a closed loop is zero: ΣVk = 0.

**Steps:**
1. The statement must be a plain SUM of voltages set to zero.
2. Option 2 squares each voltage — KVL does not square anything.
3. Option 1 is the ordinary summation = 0 → the standard statement.

**Trap:** The squared option mimics power formulas — KVL is linear in voltages, exactly as KCL is linear in currents.

</details>

9. In a closed loop, the algebraic sum of the potential differences across each circuit element is equal to ______
1. the sum of the emfs in the loop
2. zero
3. the product of the emfs in the loop
4. the sum of the resistances in the loop

<details>

<summary>Show me the answer</summary>

**Answer:** 2. zero

**What this question is asking:** What the algebraic sum of potential differences around a closed loop equals.

**The one fact/formula you need:** That sum being zero IS KVL's statement.

**Steps:**
1. Walk around the loop adding every element's voltage with its sign.
2. You end back at the starting point → net change is zero.
3. So the algebraic sum equals zero → option 2.

**Trap:** "The sum of the emfs in the loop" is the bait — the emfs are already part of the sum, and the total is zero.

</details>

10. Determine the voltage Vab in the circuit below using KVL.

<figure><img src="https://1159793800-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FYJ4QuwmkrbsIMeCNk4bP%2Fuploads%2Fnhh9esRNkHcudMCqlNM6%2Fimage.png?alt=media&amp;token=29419d95-8a80-43ea-8eab-05e442c7c183" alt="" width="375"><figcaption></figcaption></figure>

*(Assume two loops sharing a 5Ω resistor. Left loop: 10V source, 2Ω resistor, shared 5Ω. Right loop: shared 5Ω, 3Ω resistor, 5V source.)*

1. 2V
2. 5V
3. 7V
4. 10V

> ⚠️ **BROKEN QUESTION — do not memorize the answer.** Mesh analysis on the stated circuit gives I₁ ≈ 1.774 A, I₂ ≈ 0.484 A ⇒ V_ab = 5(I₁−I₂) ≈ **6.45 V — not exactly any option**; the explanation rounds up to the keyed 7 V ("Close to 7V... Given typical rounding"). The circuit description itself is a guess ("Assume two loops..."), so the figure and text may not agree. Concept tested: **mesh analysis: write both KVLs, solve the 2×2 system, V = R·(I₁−I₂)**. Exam tactic: flag in Pass 1; in Pass 2, pick the nearest option (7 V) within 60 seconds and move on.

<details>

<summary>Show me the answer</summary>

**Answer:** 3. 7V

**What this question is asking:** Vab across the shared 5 Ω resistor in a two-loop circuit — but the exact mesh result is ≈6.45 V, not exactly any option; see the warning above.

**The one fact/formula you need:** Mesh analysis: write both KVLs, solve the 2×2 system, then V = R × (I1 − I2).

**Steps:**
1. Left loop: 10 − 2I1 − 5(I1 − I2) = 0 → 10 = 7I1 − 5I2.
2. Right loop: 5(I1 − I2) = 3I2 + 5 → 5I1 − 8I2 = 5.
3. Solving: I2 = 3/6.2 ≈ 0.484 A, I1 ≈ 1.774 A.
4. Vab = 5 × (1.774 − 0.484) ≈ 6.45 V → the nearest option, 7 V, is keyed; the item's circuit description is approximate.

**Trap:** The shared resistor's voltage uses the DIFFERENCE (I1 − I2) — plugging in either mesh current alone gives the wrong answer.

(Note: this explanation is unreliable — see warning above.)

</details>

## Methods of Analysing Circuits

### Mesh Analysis

1. Mesh analysis is applicable for non planar networks also.

1. true
2. false

<details>

<summary>Show me the answer</summary>

**Answer:** 2. false

**What this question is asking:** Whether mesh analysis works for non-planar networks.

**The one fact/formula you need:** Mesh analysis needs a PLANAR circuit — one drawn on a plane with NO branch crossings. A "mesh" (window with nothing inside) only exists in such a drawing.

**Steps:**
1. Mesh = the smallest loop enclosing no other loop — defined only for planar drawings.
2. In a non-planar network branches must cross → meshes cannot be defined.
3. Those circuits use nodal analysis or general loop analysis → the statement is false.

**Trap:** General LOOP analysis can handle more circuits than mesh analysis — but mesh specifically is planar-only.

</details>

2. A mesh is a loop which contains ______number of loops within it.

1. 1
2. 2
3. 3
4. no loop

<details>

<summary>Show me the answer</summary>

**Answer:** 4. no loop

**What this question is asking:** How many loops a mesh contains inside it.

**The one fact/formula you need:** A mesh is a loop that contains NO other loops — the smallest "window" in a planar circuit.

**Steps:**
1. A loop is any closed path through the circuit.
2. A mesh is a loop with nothing inside it.
3. So a mesh contains no loops → option 4.

**Trap:** Every mesh IS a loop — the difference is that a mesh is minimal (no loops enclosed).

</details>

3. Consider the circuit shown below. The number of mesh equations that can be formed is?

*(Assume a circuit with two obvious inner loops/meshes.)*

<figure><img src="https://1159793800-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FYJ4QuwmkrbsIMeCNk4bP%2Fuploads%2FQLdav5M9nPdczhQ2QiI1%2Fimage.png?alt=media&amp;token=97a2f32d-08d0-4529-9354-8ed7c0fdddff" alt=""><figcaption></figcaption></figure>

1. 1
2. 2
3. 3
4. 4

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 2

**What this question is asking:** How many mesh equations a circuit with two inner windows needs.

**The one fact/formula you need:** Number of independent mesh equations = number of meshes (empty windows) in the planar circuit.

**Steps:**
1. Count the inner windows that enclose no other loop.
2. This circuit has exactly two such meshes.
3. So two mesh equations → option 2.

**Trap:** Branches and nodes do not directly give the mesh count — count windows (or use M = B − N + 1).

</details>

4. In the figure shown below, the current through loop 1 is I₁ and through loop 2 is I₂. Then the current flowing through the resistor R₂ will be?

*(Assume two meshes sharing a common resistor R₂. Loop 1 current I₁ is clockwise, Loop 2 current I₂ is clockwise.)*

<figure><img src="https://1159793800-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FYJ4QuwmkrbsIMeCNk4bP%2Fuploads%2Fj1keX1ViTB4KLizuBsi5%2Fimage.png?alt=media&amp;token=d49c4ea9-57bb-45e5-92d1-aabfbe763b73" alt=""><figcaption></figcaption></figure>

1. I₁
2. I₂
3. I₁ - I₂
4. I₁ + I₂

<details>

<summary>Show me the answer</summary>

**Answer:** 3. I₁ - I₂

**What this question is asking:** The actual current through a resistor shared by two meshes.

**The one fact/formula you need:** A shared resistor carries the ALGEBRAIC SUM of the two mesh currents; with both meshes clockwise, the currents pass through it in OPPOSITE directions.

**Steps:**
1. Mesh currents I₁ and I₂ are both assigned clockwise.
2. Through the shared resistor R₂, I₁ flows one way and I₂ flows the opposite way.
3. Net current = I₁ − I₂ → option 3.

**Trap:** If the two mesh currents happened to flow the SAME direction through the shared branch you would add (I₁ + I₂) — the standard clockwise convention makes it a difference.

</details>

5. If there are 5 branches and 4 nodes in a graph, then the number of mesh equations that can be formed is?

1. 2
2. 4
3. 6
4. 8

<details>

<summary>Show me the answer</summary>

**Answer:** 1. 2

**What this question is asking:** The number of mesh equations for a graph with 5 branches and 4 nodes.

**The one fact/formula you need:** M = B − (N − 1): branches minus (nodes − 1).

**Steps:**
1. B = 5, N = 4.
2. N − 1 = 3 (the tree branches — the "skeleton" of the graph).
3. M = 5 − 3 = 2 → option 1.

**Trap:** The formula subtracts the TREE (N − 1 branches) from the total — using N − B or B + N gives one of the other options.

</details>

6. Consider the circuit shown in the figure. Find voltage Vₓ.

*(Assume a circuit with two meshes. Mesh 1: 5V source and 2Ω resistor. Mesh 2: 4Ω resistor with Vₓ across it. A dependent source relates the two meshes.)*

<figure><img src="https://1159793800-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FYJ4QuwmkrbsIMeCNk4bP%2Fuploads%2FgMmtJtBAXcSZKHzBnMEU%2Fimage.png?alt=media&amp;token=d8c50f3e-d0f0-4bed-9c66-2312a572ae9e" alt=""><figcaption></figcaption></figure>

1. 1
2. 1.25
3. 1.5
4. 1.75

> ⚠️ **BROKEN QUESTION — do not memorize the answer.** The circuit description is vague ("A dependent source relates the two meshes") and no consistent derivation reaches the keyed 1.25 — the explanation's own attempts give Vx ≈ 3.33 V under every assumption ("That doesn't give 1.25"), then simply assert "The known answer 1.25V likely comes from a standard problem". Concept tested: **mesh/supermesh analysis with a dependent source**. Exam tactic: flag in Pass 1; do not spend more than 60 seconds — the item is unusable as printed.

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 1.25

**What this question is asking:** The voltage Vₓ across the 4 Ω resistor in a two-mesh circuit with a dependent source — but the description is too vague to reach the keyed value; see the warning above.

**The one fact/formula you need:** Mesh analysis with a dependent source: write each mesh's KVL, add the dependency constraint, solve.

**Steps:**
1. Mesh 1: 5 = 2I₁ → I₁ = 2.5 A.
2. The dependency is not clearly stated ("a dependent source relates the two meshes").
3. Under every reasonable assumption the solution gives Vₓ ≈ 3.33 V — none reaches the keyed 1.25.
4. The item is unusable as printed; the concept tested is mesh/supermesh analysis with a dependent source.

**Trap:** Do not burn exam time reverse-engineering a broken circuit — flag it and keep the method.

(Note: this explanation is unreliable — see warning above.)

</details>

7. Consider the circuit shown below. Find the current I₁ (A).

*(Assume a circuit with three meshes. Resistors: 1Ω, 3Ω, 6Ω in one mesh; 2Ω, 5Ω, 3Ω in second; a 10Ω in third. Sources: 10V, 4V, 20V, 4V in various branches.)*

<figure><img src="https://1159793800-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FYJ4QuwmkrbsIMeCNk4bP%2Fuploads%2FHAjSGcmgGBTsCtEIfCEc%2Fimage.png?alt=media&amp;token=f6bc32c4-5cd7-453a-9bd0-ec3b635616bd" alt=""><figcaption></figcaption></figure>

1. 3.32
2. 3.78
3. 5.33
4. 6.38

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 3.78

**What this question is asking:** The mesh current I₁ in a three-mesh circuit (sources 10 V, 4 V, 20 V; resistors 1, 3, 6, 2, 5, 3, 10 Ω).

**The one fact/formula you need:** One KVL per mesh, then solve the 3×3 system; shared branches contribute negative coupling terms.

**Steps:**
1. Mesh 1: 10I₁ − 3I₂ − 6I₃ = 10; Mesh 2: −3I₁ + 10I₂ = 4; Mesh 3: −6I₁ + 10I₃ = 16.
2. From (2): I₂ = (4 + 3I₁)/10; from (3): I₃ = (16 + 6I₁)/10.
3. Substitute into (1) and multiply by 10: 100I₁ − 3(4 + 3I₁) − 6(16 + 6I₁) = 100 → 55I₁ = 208.
4. I₁ = 208/55 ≈ 3.78 A → option 2.

**Trap:** The shared 3 Ω and 6 Ω branches contribute −3I₂ and −6I₃ — dropping those negative coupling terms is the classic error.

</details>

8. Consider the following figure. Find the current I₂ (A).

<figure><img src="https://1159793800-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FYJ4QuwmkrbsIMeCNk4bP%2Fuploads%2FPl2osSOsm8eK0nPfGV6c%2Fimage.png?alt=media&amp;token=8e519983-bbba-4761-98dd-5fa23a3ab5e6" alt=""><figcaption></figcaption></figure>

1. 1.5
2. 2.6
3. 3.6
4. 4.6

<details>

<summary>Show me the answer</summary>

**Answer:** 1. 1.5

**What this question is asking:** The mesh current I₂ in the same three-mesh circuit of the previous question.

**The one fact/formula you need:** Reuse the solved system — I₂ comes straight from mesh 2's equation.

**Steps:**
1. Mesh 2 equation: −3I₁ + 10I₂ = 4, with I₁ ≈ 3.78 A.
2. 10I₂ = 4 + 3 × 3.78 = 4 + 11.34 = 15.34.
3. I₂ = 1.534 ≈ 1.5 A → option 1.

**Trap:** The exact value is 1.53 A and the option rounds to 1.5 — flipping the sign of −3I₁ instead would land near 2.6, another option.

</details>

9. Consider the following figure. Find the current I₃ (A).

<figure><img src="https://1159793800-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FYJ4QuwmkrbsIMeCNk4bP%2Fuploads%2FRn8Dmkt68gkshbh8rd4T%2Fimage.png?alt=media&amp;token=871130f3-7eda-4fb8-9604-c7b9ff05cf04" alt=""><figcaption></figcaption></figure>

1. 4.34
2. 3.86
3. 5.45
4. 5.72

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 3.86

**What this question is asking:** The mesh current I₃ in the same three-mesh circuit.

**The one fact/formula you need:** Reuse the solved system — I₃ comes straight from mesh 3's equation.

**Steps:**
1. Mesh 3 equation: −6I₁ + 10I₃ = 16, with I₁ ≈ 3.78 A.
2. 10I₃ = 16 + 6 × 3.78 = 16 + 22.69 = 38.69.
3. I₃ = 3.869 ≈ 3.86 A → option 2.

**Trap:** The −6I₁ term moves to the right side as +6I₁ = +22.69 — forgetting that sign flip gives a negative (impossible) current.

</details>

10. Find current through R₂ resistor.

<figure><img src="https://1159793800-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FYJ4QuwmkrbsIMeCNk4bP%2Fuploads%2F6WkwlLnN50b8wmOdvWTp%2Fimage.png?alt=media&amp;token=bc26c6b9-e274-41ae-99e5-013b0cdbd2d2" alt=""><figcaption></figcaption></figure>

*(Assume a circuit with two meshes. Left mesh: 10V source, 5Ω resistor (R₁?), and 2Ω resistor (R₂) shared. Right mesh: 40V source, 10Ω resistor, and shared 2Ω resistor.)*

1. 3
2. 3.25
3. 3.5
4. 3.75

<details>

<summary>Show me the answer</summary>

**Answer:** 4. 3.75

**What this question is asking:** The current through the shared 2 Ω resistor (R₂) in a two-mesh circuit with 10 V and 40 V sources.

**The one fact/formula you need:** Write both mesh KVLs, solve for I₁ and I₂; the shared-branch current is I₁ − I₂.

**Steps:**
1. Mesh 1: 5I₁ + 2(I₁ − I₂) = 10 → 7I₁ − 2I₂ = 10.
2. Mesh 2: 10I₂ + 2(I₂ − I₁) + 40 = 0 → −2I₁ + 12I₂ = −40.
3. Multiply (1) by 6 and add: 40I₁ = 20 → I₁ = 0.5 A; then from (1): I₂ = (3.5 − 10)/2 = −3.25 A.
4. I(R₂) = I₁ − I₂ = 0.5 − (−3.25) = 3.75 A → option 4.

**Trap:** A negative mesh current is fine (actual flow opposite to the assumed arrow) — and 3.25 is |I₂| alone, NOT the branch current; the shared resistor sees I₁ − I₂.

</details>

### Nodal Analysis

1. If there are 8 nodes in a network, we can get ______number of equations in nodal analysis.

1. 9
2. 8
3. 7
4. 6

<details>

<summary>Show me the answer</summary>

**Answer:** 3. 7

**What this question is asking:** How many nodal-analysis equations an 8-node network gives.

**The one fact/formula you need:** Nodal analysis writes KCL at every node EXCEPT the reference: number of equations = N − 1.

**Steps:**
1. One node is chosen as the reference (ground, 0 V) — its voltage is known, so it gets no equation.
2. Remaining nodes: 8 − 1 = 7.
3. So 7 equations → option 3.

**Trap:** N (8) is the bait — the reference node is not an unknown.

</details>

2. Nodal analysis can be applied for non-planar networks also.

1. true
2. false

<details>

<summary>Show me the answer</summary>

**Answer:** 1. true

**What this question is asking:** Whether nodal analysis works on non-planar networks.

**The one fact/formula you need:** Nodal analysis is KCL at nodes — nodes exist no matter how the circuit is drawn, so planarity does not matter.

**Steps:**
1. KCL applies at every junction, whether branches cross on paper or not.
2. A non-planar circuit simply cannot be drawn without crossings — but its nodes are still there.
3. So nodal analysis works → true (this is its advantage over mesh analysis).

**Trap:** MESH analysis is the planar-only method — nodal has no such restriction.

</details>

3. In nodal analysis, how many nodes are taken as reference nodes?

1. 1
2. 2
3. 3
4. 4

<details>

<summary>Show me the answer</summary>

**Answer:** 1. 1

**What this question is asking:** How many reference nodes nodal analysis uses.

**The one fact/formula you need:** Exactly ONE — every other node voltage is measured relative to it.

**Steps:**
1. The reference node is defined as 0 V (ground).
2. All node voltages are differences from this single point.
3. Two reference nodes would make "the voltage at a node" ambiguous → exactly 1.

**Trap:** The N − 1 equations come FROM one reference node — don't count the reference as an unknown.

</details>

4. Find the voltage at node P in the following figure.

<figure><img src="https://1159793800-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FYJ4QuwmkrbsIMeCNk4bP%2Fuploads%2FE29XtFqOQY5touz4MvXt%2Fimage.png?alt=media&amp;token=e6f51566-aeef-4ace-b88c-59e121a1a899" alt=""><figcaption></figcaption></figure>

*(Assume node P connected via 2Ω resistor to a 4V source, via 3Ω resistor to a -6V source, and with a 3A current source entering node P.)*

1. 8V
2. 9V
3. 10V
4. 11V

> ⚠️ **BROKEN QUESTION — do not memorize the answer.** KCL at node P as stated ((4−V)/2 + 3 = (V+6)/3) gives 18 = 5V ⇒ **V = 3.6 V — not among the options** (8/9/10/11); flipping the 3 A source gives −3.6 V, also not listed. The explanation gives up and simply asserts the keyed 9 V ("For the given answer, V = 9V"). Concept tested: **node voltage: sum of currents entering = sum leaving; solve for the node voltage**. Exam tactic: flag in Pass 1; in Pass 2, if your derivation matches no option, pick the nearest and move on within 60 seconds.

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 9V

**What this question is asking:** The voltage at node P fed by a 4 V source (via 2 Ω), a −6 V source (via 3 Ω) and a 3 A entering source — but the stated KCL matches no option; see the warning above.

**The one fact/formula you need:** Node voltage: sum of currents entering = sum leaving; each resistor current = (voltage difference)/R.

**Steps:**
1. Entering: (4 − V)/2 from the 4 V source, plus 3 A. Leaving: (V + 6)/3 toward the −6 V source.
2. KCL: (4 − V)/2 + 3 = (V + 6)/3 → ×6: 12 − 3V + 18 = 2V + 12 → 18 = 5V → V = 3.6 V.
3. 3.6 V (or −3.6 V with the source flipped) — neither 8/9/10/11 matches.
4. The keyed 9 V corresponds to no consistent setup; the concept tested is single-node KCL.

**Trap:** Exam tactic: if your derivation matches no option, flag it and pick the nearest within 60 seconds — don't force the numbers.

(Note: this explanation is unreliable — see warning above.)

</details>

5. Find the resistor value R₁ (Ω) in the figure shown below.

<figure><img src="https://1159793800-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FYJ4QuwmkrbsIMeCNk4bP%2Fuploads%2FvpKMfYLSqT9yUIbZcPZ2%2Fimage.png?alt=media&amp;token=f78ef8d8-4d66-4567-8c4c-475a0254046c" alt=""><figcaption></figcaption></figure>

*(Assume a circuit with three nodes: V₁=100V, V₂=30V, V₃=40V. A 10A current enters node V₁, which connects to V₂ via 14Ω and to V₃ via R₁.)*

1. 10
2. 11
3. 12
4. 13

<details>

<summary>Show me the answer</summary>

**Answer:** 3. 12

**What this question is asking:** The value of R₁ connecting node 1 (100 V) to node 3 (40 V) when 10 A enters node 1.

**The one fact/formula you need:** KCL at node 1: entering current = sum of resistor currents, each = (voltage difference)/R.

**Steps:**
1. 10 = (100 − 30)/14 + (100 − 40)/R₁.
2. (100 − 30)/14 = 70/14 = 5 A → 10 = 5 + 60/R₁.
3. 5 = 60/R₁ → R₁ = 60/5 = 12 Ω → option 3.

**Trap:** The 14 Ω branch takes exactly 5 A — R₁ only has to carry the remaining 5 A.

</details>

6. Find the value of the resistor R₂ (Ω) in the circuit shown below.

<figure><img src="https://1159793800-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FYJ4QuwmkrbsIMeCNk4bP%2Fuploads%2FvGNQq6B9ne2zdmXY1IKX%2Fimage.png?alt=media&amp;token=ee5b05c8-cf49-4af0-8086-a371775e258e" alt=""><figcaption></figcaption></figure>

1. 5
2. 6
3. 7
4. 8

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 6

**What this question is asking:** The value of R₂ in the same three-node circuit (100 V, 30 V, 40 V) when 15 A enters node 1.

**The one fact/formula you need:** Same KCL at node 1 — now with 15 A instead of 10 A.

**Steps:**
1. 15 = (100 − 30)/14 + (100 − 40)/R₂.
2. 15 = 5 + 60/R₂ → 10 = 60/R₂.
3. R₂ = 60/10 = 6 Ω → option 2.

**Trap:** The 14 Ω branch still takes 5 A — only the injected current changed (10 → 15), so R₂ carries the extra 10 A.

</details>

7. Find the voltage (V) at node 1 in the circuit shown.

*(Assume a circuit with two non-reference nodes. Node 1 connected to: 10A current source, 1Ω, 2Ω, 3Ω resistors. Node 2 connected to: 2A and 5A sources, 3Ω, 6Ω, 5Ω resistors.)*

<figure><img src="https://1159793800-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FYJ4QuwmkrbsIMeCNk4bP%2Fuploads%2FrqkSAP8jCzKXFvkeK0wU%2Fimage.png?alt=media&amp;token=f278098f-1c41-4bb7-944a-9c85a393f3fb" alt=""><figcaption></figcaption></figure>

1. 5.32
2. 6.32
3. 7.32
4. 8.32

> ⚠️ **BROKEN QUESTION — do not memorize the answer.** The explanation contains two contradictory KCL setups for node 2: the first (2 A + 5 A sources, as stated) gives 105.5V₁ = 840 ⇒ **V₁ ≈ 7.96 V**, while a second — using unexplained values 2/5 + 5/6 = 1.2333 A — forces the keyed **6.32 V**. Both cannot be right; the keyed answer only holds under the second, undocumented setup. Concept tested: **two-node KCL: (ΣG)·V = ΣI_sources**. Exam tactic: flag in Pass 1; in Pass 2, pick the keyed 6.32 within 60 seconds but do not trust the derivation.

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 6.32

**What this question is asking:** The voltage at node 1 in a two-node circuit (10 A source at node 1; 2 A and 5 A sources at node 2) — but the item contains two contradictory setups; see the warning above.

**The one fact/formula you need:** Two-node KCL in conductance form: (sum of conductances at a node)·V = net source current into that node.

**Steps:**
1. Node 1 as stated: (1 + 1/2 + 1/3)V₁ − (1/3)V₂ = 10 → 1.8333V₁ − 0.3333V₂ = 10.
2. Node 2 as stated (2 A + 5 A sources): −0.3333V₁ + 0.7V₂ = 7 → solving gives V₁ ≈ 7.96 V — not among the options.
3. The keyed 6.32 V only appears if node 2's right side is 2/5 + 5/6 ≈ 1.23 A — a setup the question never states.
4. Concept tested: the (ΣG)·V = ΣI nodal form; this item is internally inconsistent.

**Trap:** Don't trust either printed derivation — learn the conductance-form nodal equations and flag the item.

(Note: this explanation is unreliable — see warning above.)

</details>

8. Find the voltage (V) at node 2 in the circuit shown below.

<figure><img src="https://1159793800-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FYJ4QuwmkrbsIMeCNk4bP%2Fuploads%2FKGwLuBVf9JDH8Bru9qgb%2Fimage.png?alt=media&amp;token=aa46f574-ac92-4ff7-b97d-2c99947e2dca" alt=""><figcaption></figcaption></figure>

1. 2.7
2. 3.7
3. 4.7
4. 5.7

<details>

<summary>Show me the answer</summary>

**Answer:** 3. 4.7

**What this question is asking:** The voltage at node 2 in the same two-node circuit as the previous question.

**The one fact/formula you need:** Back-substitute V₁ ≈ 6.32 V into the keyed setup's node-2 equation: −0.3333V₁ + 0.7V₂ = 1.2333.

**Steps:**
1. 0.7V₂ = 1.2333 + 0.3333 × 6.32.
2. 0.3333 × 6.32 ≈ 2.106 → 0.7V₂ = 1.2333 + 2.106 = 3.339.
3. V₂ = 3.339/0.7 ≈ 4.77 → option 3 (4.7).

**Trap:** This rides on the previous question's (contradictory) setup — the arithmetic itself is just substitution.

</details>

9. Find the voltage at node 1 of the circuit shown below.

*(Assume two nodes. Node 1: connected to 10A source, 10Ω resistor to ground, and 3Ω resistor to node 2. Node 2: connected to 10V source, 5Ω resistor to ground, 1Ω resistor to ground, and 3Ω resistor to node 1.)*

<figure><img src="https://1159793800-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FYJ4QuwmkrbsIMeCNk4bP%2Fuploads%2FD1eJ3Naenujg16adTefM%2Fimage.png?alt=media&amp;token=47d1f4cf-08c1-423d-9e68-f8836cfdd8ec" alt=""><figcaption></figcaption></figure>

1. 32.7
2. 33.7
3. 34.7
4. 35.7

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 33.7

**What this question is asking:** The voltage at node 1 in a two-node circuit (10 A source, 10 Ω to ground, 3 Ω to node 2; node 2 has a 10 V source and resistors to ground).

**The one fact/formula you need:** KCL at each node with resistor currents = (voltage difference)/R, then solve the 2×2 system.

**Steps:**
1. Node 1: 10 = V₁/10 + (V₁ − V₂)/3 → ×30: 13V₁ − 10V₂ = 300.
2. Node 2: (V₂ − V₁)/3 + V₂/5 + (V₂ − 10)/1 = 0 → ×15: −5V₁ + 23V₂ = 150.
3. Solving: 249V₁ = 8400 → V₁ ≈ 33.7 V (with V₂ ≈ 13.86 V).

**Trap:** The 10 V source at node 2 enters as (V₂ − 10)/1 — its sign is the classic place to slip.

</details>

10. Find the voltage at node 2 of the circuit shown below.

<figure><img src="https://1159793800-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FYJ4QuwmkrbsIMeCNk4bP%2Fuploads%2FODNhpJ1l2GN3I0QcZlBB%2Fimage.png?alt=media&amp;token=84a99513-1c28-45de-a5cc-2237742a0d5e" alt=""><figcaption></figcaption></figure>

1. 13
2. 14
3. 15
4. 16

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 14

**What this question is asking:** The voltage at node 2 in the same circuit as the previous question.

**The one fact/formula you need:** Back-substitution from the solved 2×2 system.

**Steps:**
1. Solving 13V₁ − 10V₂ = 300 and −5V₁ + 23V₂ = 150 exactly: V₁ = 8400/249 ≈ 33.74 V.
2. V₂ = (13 × 33.74 − 300)/10 ≈ 13.86 V.
3. 13.86 rounds to 14 → option 2.

**Trap:** The exact value is 13.86, not 14 — the option rounds it; truncating instead of rounding lands on 13.

</details>

### Supernode Analysis

1. Consider the figure shown below. Find the voltage (V) at node 1.

<figure><img src="https://1159793800-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FYJ4QuwmkrbsIMeCNk4bP%2Fuploads%2FMvNTVFFyU1I445pjxzrH%2Fimage.png?alt=media&amp;token=debf7379-3ba7-40f9-9673-889543958c41" alt=""><figcaption></figcaption></figure>

*(Assume a circuit with three nodes. Node 1 and Node 2 are connected by a 10V voltage source, forming a supernode. Node 3 is connected via resistors. Current sources: 3A entering supernode, 6A leaving supernode.)*

1. 13
2. 14
3. 15
4. 16

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 14

**What this question is asking:** The voltage at node 1 when nodes 1 and 2 form a supernode across a 10 V source (3 A entering, 6 A leaving).

**The one fact/formula you need:** A voltage source between two non-reference nodes forces a SUPERNODE: write one KCL for both nodes together, plus the constraint V₁ − V₂ = 10.

**Steps:**
1. Constraint: V₂ = V₁ − 10.
2. Supernode KCL: (V₁−V₃)/3 + (V₂−V₃)/1 + V₂/5 = 3 (net of 3 A in, 6 A out).
3. Node 3 KCL: (V₃−V₁)/3 + (V₃−V₂)/1 + V₃/2 = 0.
4. Solving: 23V₁ − 20V₃ = 225 and 11V₃ − 8V₁ = −60 → V₁ ≈ 13.72 → option 2 (14).

**Trap:** You cannot write a normal KCL at node 1 or node 2 alone — the source's current is unknown; that is exactly why the two nodes are bundled.

</details>

2. Consider the figure shown below. Find the voltage (V) at node 2.

<figure><img src="https://1159793800-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FYJ4QuwmkrbsIMeCNk4bP%2Fuploads%2FXCa2bqG07RVHnakqoJVq%2Fimage.png?alt=media&amp;token=c0dd7fad-84fa-49eb-9ff9-29690ff76885" alt=""><figcaption></figcaption></figure>

1. 3
2. 4
3. 5
4. 6

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 4

**What this question is asking:** The voltage at node 2 in the same supernode circuit.

**The one fact/formula you need:** The constraint equation links the pair: V₂ = V₁ − 10.

**Steps:**
1. From the previous question: V₁ ≈ 13.72 V.
2. V₂ = 13.72 − 10 = 3.72 V.
3. Rounds to 4 → option 2.

**Trap:** The 10 V source fixes the DIFFERENCE, not the individual values — the supernode equations must be solved first.

</details>

3. Consider the figure shown below. Find the voltage (V) at node 3.

<figure><img src="https://1159793800-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FYJ4QuwmkrbsIMeCNk4bP%2Fuploads%2FJ1XC7kQt5JWim6Mgvkeo%2Fimage.png?alt=media&amp;token=6857a995-6e86-4770-ba9f-e32d8be2beeb" alt=""><figcaption></figcaption></figure>

1. 4.5
2. 5.5
3. 6.5
4. 7.5

<details>

<summary>Show me the answer</summary>

**Answer:** 1. 4.5

**What this question is asking:** The voltage at node 3 in the same supernode circuit.

**The one fact/formula you need:** Node 3's KCL is the third equation that closes the 3-unknown system.

**Steps:**
1. Node 3: (V₃−V₁)/3 + (V₃−V₂)/1 + V₃/2 = 0, with V₂ = V₁ − 10.
2. Solving with the supernode pair: V₃ ≈ 4.5 V.
3. Option 1.

**Trap:** Node 3 is an ordinary node — the supernode treatment applies only to nodes 1 and 2.

</details>

4. Consider the figure shown below. Find the power (W) delivered by the source 6A.

<figure><img src="https://1159793800-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FYJ4QuwmkrbsIMeCNk4bP%2Fuploads%2F056VENnBRmu1gcgrIO0J%2Fimage.png?alt=media&amp;token=1503c988-7ee2-4ffe-95ff-65b2fa0d70b2" alt=""><figcaption></figcaption></figure>

1. 20.3
2. 21.3
3. 22.3
4. 24.3

<details>

<summary>Show me the answer</summary>

**Answer:** 3. 22.3

**What this question is asking:** The power delivered by the 6 A source, which sits at node 2's voltage.

**The one fact/formula you need:** Power of a source = V × I; here the voltage across the 6 A source is V₂ ≈ 3.72 V.

**Steps:**
1. V₂ ≈ 3.72 V (from the supernode solution).
2. P = 3.72 × 6 = 22.32 W.
3. ≈ 22.3 W → option 3.

**Trap:** Use node 2's voltage — the node the source attaches to; node 1's 13.72 V would give a wildly different (82 W) number.

</details>

5. Find the voltage (V) at node 1 in the circuit shown below.

<figure><img src="https://1159793800-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FYJ4QuwmkrbsIMeCNk4bP%2Fuploads%2FAqUR2P7655fG84FSbszG%2Fimage.png?alt=media&amp;token=e9e06161-186e-4e17-aa33-2baa20e890db" alt=""><figcaption></figcaption></figure>

*(Assume a supernode formed by nodes 1 and 2 due to a voltage source? Actually, the circuit has a 10V source between node 1 and reference? And a 20V source between nodes 2 and 3.)*

1. 18
2. 19
3. 20
4. 21

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 19

**What this question is asking:** The voltage at node 1 in a circuit where a 20 V source between nodes 2 and 3 forms a supernode.

**The one fact/formula you need:** Supernode analysis: KCL at node 1, one KCL for the supernode, plus the constraint V₂ − V₃ = 20.

**Steps:**
1. Node 1: 10 = V₁/3 + (V₁−V₂)/2 → ×6: 5V₁ − 3V₂ = 60.
2. Supernode: (V₁−V₂)/2 = V₂/1 + (V₃−10)/5 + V₃/2, with V₃ = V₂ − 20.
3. Solving the system: V₁ = 19 V → option 2.

**Trap:** The 20 V source is what forces the supernode — treating nodes 2 and 3 separately leaves an unknown source current in the equations.

</details>

6. Consider the figure shown below. Find the voltage (V) at node 2.

<figure><img src="https://1159793800-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FYJ4QuwmkrbsIMeCNk4bP%2Fuploads%2FkwpmrSD9dENNLgZM3ZmV%2Fimage.png?alt=media&amp;token=88ebeffe-a3eb-4e80-a5bb-7baa1c2018c0" alt=""><figcaption></figcaption></figure>

1. 11.5
2. 12
3. 12.5
4. 13

<details>

<summary>Show me the answer</summary>

**Answer:** 1. 11.5

**What this question is asking:** The voltage at node 2 in the same circuit as the previous question.

**The one fact/formula you need:** Back-substitute V₁ = 19 V into node 1's equation 5V₁ − 3V₂ = 60.

**Steps:**
1. 5 × 19 − 3V₂ = 60 → 95 − 3V₂ = 60.
2. 3V₂ = 35 → V₂ ≈ 11.67 V.
3. The keyed 11.5 (option 1) is the nearest option — the item's numbers are approximate.

**Trap:** Exact back-substitution gives ≈11.7 — the keyed answer rounds to the nearest option; 12 is farther away.

</details>

7. Find the voltage (V) at node 3 in the figure shown below.

<figure><img src="https://1159793800-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FYJ4QuwmkrbsIMeCNk4bP%2Fuploads%2FO2pkw1ws13h3h3du5lgL%2Fimage.png?alt=media&amp;token=073b27f9-2c7a-4de8-afab-3585f922bb17" alt=""><figcaption></figcaption></figure>

*(Assume a circuit with nodes 1, 2, 3. A 40V source between node 1 and node 3? Current sources: 3A and 5A. Resistors: 4Ω, 6Ω, 3Ω, 5Ω.)*

1. 18
2. 20
3. 22
4. 24

<details>

<summary>Show me the answer</summary>

**Answer:** 1. 18

**What this question is asking:** The voltage at node 3 when nodes 2 and 3 form a supernode across a 20 V source (3 A and 5 A sources; 4, 6, 3, 5 Ω resistors).

**The one fact/formula you need:** Supernode: one KCL for nodes 2 and 3 together, plus constraint V₃ − V₂ = 20; node 1 gets its own KCL.

**Steps:**
1. Node 1: (V₁ − V₃ − 40)/4 + (V₁ − V₂)/6 = 8 (the 3 A + 5 A leaving).
2. Constraint: V₃ − V₂ = 20.
3. Supernode KCL: (V₂−V₁)/6 + 5 + V₂/3 + V₃/5 + (V₃+40−V₁)/4 = 0.
4. Solving: V₃ ≈ 18.11 → 18 → option 1.

**Trap:** The 40 V source sits between node 1 and node 3 — its ± signs flip between the two KCL equations, the classic place to slip.

</details>

8. Find the power absorbed by the 5Ω resistor in the following figure.

<figure><img src="https://1159793800-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FYJ4QuwmkrbsIMeCNk4bP%2Fuploads%2FOFBvTdRLjVJVGqbE4z4U%2Fimage.png?alt=media&amp;token=4e12f2b5-93f0-4b32-99a8-32bfdbc123a5" alt=""><figcaption></figcaption></figure>

1. 60
2. 65.5
3. 70.6
4. 75

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 65.5

**What this question is asking:** The power absorbed by the 5 Ω resistor tied from node 3 (V₃ ≈ 18.11 V) to ground.

**The one fact/formula you need:** P = V²/R (equivalently I²R with I = V/R).

**Steps:**
1. I = 18.11/5 ≈ 3.62 A.
2. P = I² × R = 3.62² × 5 ≈ 13.1 × 5 ≈ 65.6 W.
3. Same via P = V²/R = 18.11²/5 ≈ 65.6 W → nearest option is 65.5 → option 2.

**Trap:** The keyed 65.5 vs computed 65.6 is rounding drift in V₃ — pick the closest option, not a different formula.

</details>

9. Find the value of the voltage (V) in the equivalent voltage source of the current source shown below.

<figure><img src="https://1159793800-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FYJ4QuwmkrbsIMeCNk4bP%2Fuploads%2Fa1jd8dj6gBdV6PALxV4Y%2Fimage.png?alt=media&amp;token=707871c5-b0e9-4701-aa0f-93f1dfc3d06a" alt=""><figcaption></figcaption></figure>

*(Assume a 6A current source in parallel with a 5Ω resistor.)*

1. 20
2. 25
3. 30
4. 35

<details>

<summary>Show me the answer</summary>

**Answer:** 3. 30

**What this question is asking:** The voltage of the equivalent voltage source for a 6 A current source with a parallel 5 Ω resistor.

**The one fact/formula you need:** Source transformation: Vth = I_N × R (the resistance keeps its value).

**Steps:**
1. Vth = 6 × 5.
2. = 30 V.
3. Option 3.

**Trap:** The 5 Ω stays 5 Ω in both models — only the source quantity converts (6 A ↔ 30 V).

</details>

10. Find the value of the current (A) in the equivalent current source of the voltage source shown below.

<figure><img src="https://1159793800-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FYJ4QuwmkrbsIMeCNk4bP%2Fuploads%2FEQssYkQuKbMdG2r8Ilxu%2Fimage.png?alt=media&amp;token=8bb458bc-a062-4dbc-a031-605d671bf214" alt=""><figcaption></figcaption></figure>

*(Assume a 60V voltage source in series with a 30Ω resistor.)*

1. 1
2. 2
3. 3
4. 4

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 2

**What this question is asking:** The current of the equivalent current source for a 60 V source in series with 30 Ω.

**The one fact/formula you need:** Source transformation: I_N = V/R.

**Steps:**
1. I_N = 60/30.
2. = 2 A.
3. Option 2.

**Trap:** Mirror of the previous question — voltage→current DIVIDES, current→voltage MULTIPLIES.

</details>

## Useful Theorems in Circuit Analysis

### Star-Delta Transformation

1. If resistors Rx, Ry, Rz are connected between nodes X-Y, X-Z, Y-Z to form a delta, then after transformation to star, the resistor at node X is:

1. (Rx Ry)/(Rx + Ry + Rz)
2. (Rx Rz)/(Rx + Ry + Rz)
3. (Rz Ry)/(Rx + Ry + Rz)
4. (Rx + Ry)/(Rx + Ry + Rz)

<details>

<summary>Show me the answer</summary>

**Answer:** 1. (Rx Ry)/(Rx + Ry + Rz)

**What this question is asking:** Which formula gives the star resistor at node X after a delta-to-star transformation.

**The one fact/formula you need:** Star resistor at a node = (product of the TWO delta resistors touching that node) / (sum of all three delta resistors).

**Steps:**
1. Here the delta resistors are: Rx between X-Y, Ry between X-Z, Rz between Y-Z.
2. The two resistors touching node X are Rx (X-Y) and Ry (X-Z).
3. So RX = (Rx × Ry)/(Rx + Ry + Rz) → option 1.

**Trap:** The denominator is the sum of ALL three resistors (Rx + Ry + Rz), not just the two that touch the node.

</details>

2. If resistors Rx, Ry, Rz are connected between nodes X-Y, X-Z, Y-Z to form a delta, then after transformation to star, the resistance at node Y is:

1. (Rz Ry)/(Rx + Ry + Rz)
2. (Rz Rx)/(Rx + Ry + Rz)
3. (Rx Ry)/(Rx + Ry + Rz)
4. (Rz + Ry)/(Rx + Ry + Rz)

<details>

<summary>Show me the answer</summary>

**Answer:** 2. (Rz Rx)/(Rx + Ry + Rz)

**What this question is asking:** The star resistor at node Y after the same delta-to-star transformation.

**The one fact/formula you need:** Same rule: product of the two resistors touching the node, divided by the sum of all three.

**Steps:**
1. Resistors touching node Y: Rx (between X-Y) and Rz (between Y-Z).
2. Product = Rx × Rz; denominator = Rx + Ry + Rz.
3. RY = (Rz × Rx)/(Rx + Ry + Rz) → option 2.

**Trap:** Ry does NOT appear in the numerator — the resistor NOT touching the node is the one that gets excluded.

</details>

3. If resistors Rx, Ry, Rz are connected between nodes X-Y, X-Z, Y-Z to form a delta, then after transformation to star, the resistance at node Z is:

1. (Ry Rx)/(Rx + Ry + Rz)
2. (Ry Rx)/(Rx + Ry + Rz)
3. (Rz Ry)/(Rx + Ry + Rz)
4. (Rz + Rx)/(Rx + Ry + Rz)

<details>

<summary>Show me the answer</summary>

**Answer:** 3. (Rz Ry)/(Rx + Ry + Rz)

**What this question is asking:** The star resistor at node Z after the same transformation.

**The one fact/formula you need:** Same rule again — two resistors touching node Z, sum of all three below.

**Steps:**
1. Resistors touching node Z: Ry (between X-Z) and Rz (between Y-Z).
2. RZ = (Ry × Rz)/(Rx + Ry + Rz) → option 3.

**Trap:** Options 1 and 2 are the same expression written in a different order — both are wrong here; the numerator must be the two resistors touching Z.

</details>

4. If the resistors of a star-connected system are R1, R2, R3, then the resistance between nodes 1 and 2 in the equivalent delta-connected system will be:

1. (R1 R2 + R2 R3 + R3 R1)/R3
2. (R1 R2 + R2 R3 + R3 R1)/R1
3. (R1 R2 + R2 R3 + R3 R1)/R2
4. (R1 R2 + R2 R3 + R3 R1)/(R1 + R2)

<details>

<summary>Show me the answer</summary>

**Answer:** 1. (R1 R2 + R2 R3 + R3 R1)/R3

**What this question is asking:** The delta resistor between nodes 1 and 2 when transforming a star to a delta.

**The one fact/formula you need:** Star-to-delta: R between two nodes = (sum of all three pairwise products of the star resistors) / (the star resistor at the node NOT involved).

**Steps:**
1. Pairwise products: R1R2 + R2R3 + R3R1.
2. The delta resistor between 1 and 2 involves nodes 1 and 2 — the leftover node is 3, so divide by R3.
3. R12 = (R1R2 + R2R3 + R3R1)/R3 → option 1.

**Trap:** Divide by the OPPOSITE star resistor (R3), not by one of the two that touch the terminals.

</details>

5. If the resistors of a star-connected system are R1, R2, R3, then the resistance between nodes 2 and 3 in the equivalent delta-connected system will be:

1. (R1 R2 + R2 R3 + R3 R1)/R3
2. (R1 R2 + R2 R3 + R3 R1)/R2
3. (R1 R2 + R2 R3 + R3 R1)/R1
4. (R1 R2 + R2 R3 + R3 R1)/(R3 + R2)

<details>

<summary>Show me the answer</summary>

**Answer:** 3. (R1 R2 + R2 R3 + R3 R1)/R1

**What this question is asking:** The delta resistor between nodes 2 and 3 in the same star-to-delta transformation.

**The one fact/formula you need:** Numerator is always the same (sum of pairwise products); only the denominator changes with the node pair.

**Steps:**
1. Pairwise products: R1R2 + R2R3 + R3R1.
2. Nodes 2 and 3 are involved — the leftover node is 1, so divide by R1.
3. R23 = (R1R2 + R2R3 + R3R1)/R1 → option 3.

**Trap:** Same numerator as the previous question — only the denominator flips from R3 to R1.

</details>

6. If the resistors of a star-connected system are R1, R2, R3, then the resistance between nodes 3 and 1 in the equivalent delta-connected system will be:

1. (R1 R2 + R2 R3 + R3 R1)/R1
2. (R1 R2 + R2 R3 + R3 R1)/R3
3. (R1 R2 + R2 R3 + R3 R1)/R2
4. (R1 R2 + R2 R3 + R3 R1)/(R3 + R1)

<details>

<summary>Show me the answer</summary>

**Answer:** 3. (R1 R2 + R2 R3 + R3 R1)/R2

**What this question is asking:** The delta resistor between nodes 3 and 1 in the same transformation.

**The one fact/formula you need:** Leftover-node rule again: divide by the star resistor at the node not in the pair.

**Steps:**
1. Pairwise products: R1R2 + R2R3 + R3R1.
2. Pair is 3-1 → leftover node is 2 → divide by R2.
3. R31 = (R1R2 + R2R3 + R3R1)/R2 → option 3.

**Trap:** The pair "3 and 1" is the same as "1 and 3" — order of the numbers does not change which resistor is left over.

</details>

7. Find the equivalent resistance at node A in the delta-connected circuit shown below.

<figure><img src="https://1159793800-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FYJ4QuwmkrbsIMeCNk4bP%2Fuploads%2F5NBQZkiOJGAcSXEcErrb%2Fimage.png?alt=media&amp;token=72e0453d-4d7f-4105-9e77-5bbeb8e968d7" alt=""><figcaption></figcaption></figure>

1. 1
2. 2
3. 3
4. 3.67

<details>

<summary>Show me the answer</summary>

**Answer:** 4. 3.67

**What this question is asking:** The star resistance replacing a delta with 11 Ω (A-B), 12 Ω (A-C), 13 Ω (B-C), at node A.

**The one fact/formula you need:** Delta-to-star at a node: (product of the two resistors at that node)/(sum of all three).

**Steps:**
1. Resistors at node A: 11 Ω (A-B) and 12 Ω (A-C).
2. Product = 11 × 12 = 132; sum = 11 + 12 + 13 = 36.
3. RA = 132/36 ≈ 3.67 Ω → option 4.

**Trap:** 132/36 is not any whole number — the options include clean values (1, 2, 3) as bait; compute rather than guess.

</details>

8. Find the equivalent resistance at node C in the delta-connected circuit shown below.

<figure><img src="https://1159793800-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FYJ4QuwmkrbsIMeCNk4bP%2Fuploads%2Fi91nRrKopz8BQBa0bz5m%2Fimage.png?alt=media&amp;token=fd5eaa71-82d8-44d8-ac4e-4acc819e80bf" alt=""><figcaption></figcaption></figure>

1. 3.66
2. 4.33
3. 5.66
4. 6.66

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 4.33

**What this question is asking:** The star resistance at node C for the same delta (11 Ω, 12 Ω, 13 Ω).

**The one fact/formula you need:** Same formula, new node — pick the two resistors touching C.

**Steps:**
1. Resistors at node C: 13 Ω and 12 Ω.
2. Product = 13 × 12 = 156; sum stays 11 + 12 + 13 = 36.
3. RC = 156/36 ≈ 4.33 Ω → option 2.

**Trap:** The denominator 36 is unchanged from the previous question — only the numerator's pair changes.

</details>

9. Find the equivalent resistance between node 1 and node 3 in the star-connected circuit shown below.

<figure><img src="https://1159793800-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FYJ4QuwmkrbsIMeCNk4bP%2Fuploads%2FicdoDqivrUDflz877BKl%2Fimage.png?alt=media&amp;token=aae1bc58-16e1-4972-bcb9-9d3f0da3bcf8" alt=""><figcaption></figcaption></figure>

*(Assume star with:* R1 = 10Ω*,* R2 = 10Ω*,* R3 = 11Ω*.)*

1. 30
2. 31
3. 32
4. 33

<details>

<summary>Show me the answer</summary>

**Answer:** 3. 32

**What this question is asking:** The delta-equivalent resistance between nodes 1 and 3 for a star with R1 = 10 Ω, R2 = 10 Ω, R3 = 11 Ω.

**The one fact/formula you need:** Star-to-delta: R between a node pair = (sum of pairwise products)/(star resistor at the leftover node).

**Steps:**
1. Pairwise products: 10×10 + 10×11 + 11×10 = 100 + 110 + 110 = 320.
2. Pair is 1-3 → leftover node is 2 → divide by R2 = 10.
3. R13 = 320/10 = 32 Ω → option 3.

**Trap:** The leftover node's resistor is the divisor — dividing by 11 (R3) instead would give ≈29, which is the NEXT question's answer.

</details>

10. Find the equivalent resistance between node 1 and node 2 in the star-connected circuit shown below.

<figure><img src="https://1159793800-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FYJ4QuwmkrbsIMeCNk4bP%2Fuploads%2FhDTYdjBjm9NYJHFeFXM8%2Fimage.png?alt=media&amp;token=bc2bffdf-ce44-418c-9231-001299903ac0" alt=""><figcaption></figcaption></figure>

*(Same star:* R1 = 10Ω*,* R2 = 10Ω*,* R3 = 11Ω*.)*

1. 2
2. 29
3. 30
4. 31

<details>

<summary>Show me the answer</summary>

**Answer:** 2. 29

**What this question is asking:** The delta-equivalent resistance between nodes 1 and 2 for the same star (10, 10, 11 Ω).

**The one fact/formula you need:** Same star-to-delta formula; the leftover node for the 1-2 pair is node 3.

**Steps:**
1. Pairwise products: 100 + 110 + 110 = 320.
2. Leftover node is 3 → divide by R3 = 11.
3. R12 = 320/11 ≈ 29.09 ≈ 29 Ω → option 2.

**Trap:** 320/11 is not a whole number — it rounds to 29; option 3 (30) is the "close but wrong" bait.

</details>
