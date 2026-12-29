# EXAM-DAY PLAYBOOK — NEC Licence Exam (CBT)

Read this the night before AND again 30 minutes before the exam. Nothing else on exam day.

---

## 1. Pre-Exam Checklist

- [ ] **Admit card printed** (check: branch code **ACtE (Computer Engineering)**, center, reporting time, exam format — 100×1 or the old 60×1+20×2 layout?)
- [ ] **Photo ID** (original, as required by the notice)
- [ ] **Arrive 30 minutes early** — travel buffer for traffic/queue at the center
- [ ] **Check the notice: is a calculator allowed?** Most NEC CBTs assume **no calculator** — plan for mental arithmetic (see elimination tricks below)
- [ ] Phone off / stored per center rules; nothing in pockets
- [ ] Water bottle, watch (if the venue clock is unreliable — the CBT software usually shows a timer)
- [ ] 5-minute mental warm-up: recite 5 formulas from `notes/10-formula-sheet.md`

**What the CBT looks like:** one machine, one screen, 100 MCQs with 4 options each, on-screen timer counting down, question navigation panel. You click an option to answer; there is usually a "mark for review" flag. When time is up, answers auto-submit — **you cannot lose marks by running out of time on unanswered questions IF you bubble them in** (even by guessing).

---

## 2. Time Budget — 120 min / 100 Q

| Phase | Budget | What you do |
|---|---|---|
| **Pass 1** | **≤ 60 min** | Answer everything solvable in **< 60 seconds**. Anything needing long working (numericals, derivations, unit conversions) → flag & skip. Keep moving. |
| **Pass 2** | **≤ 50 min** | Return to flagged questions. Hard cap: **2 min per question** in Pass 2 — after that, guess and move on. |
| **Final 10 min** | 10 min | Review flagged/reviewed questions. **Verify ALL 100 bubbles are filled.** Fix any accidental double-clicks/overwrites. |

Rules of thumb:
- If Pass 1 question takes > 60 s → skip. Your Pass 2 self will thank you.
- Check the timer at the 60-min and 100-min marks.

---

## 3. Golden Rule — No Negative Marking

> **NEVER leave a bubble blank.**

- A random guess on an unknown 4-option MCQ = **+25% expected value** (0.25 marks expected, 0 downside).
- Blank = guaranteed 0. So always fill.
- Better: **eliminate 2 wrong options first** → guess between 2 = +50% expected value.
- If truly clueless: pick **option (B) or (C)** consistently as your default filler — statistically common correct positions; just be consistent.

---

## 4. MCQ Techniques

1. **Elimination** — kill 1–2 obviously wrong options before comparing the rest.
2. **Extreme-value elimination (numericals)** — if options are e.g. 1, 5, 50, 500 and you can bound the answer, extremes are usually wrong.
3. **Unit/dimension checking** — plug units into candidate answers; a formula that yields wrong units is wrong.
4. **"All of the above" pattern** — if 2 of the listed options are independently certainly true, "All of the above" is the answer. Don't hunt for a third.
5. **First-instinct rule** — do NOT change a correct answer on review. Change only if you find a concrete reason. Statistically, second-guessing flips right answers into wrong ones.
6. **Consistency check** — if two questions ask the same fact (NEC papers repeat concepts), the answers must agree.

### Common traps (memorize these)

| Fact | Value |
|---|---|
| Maximum power transfer efficiency | **50%** (not more — at max power transfer, half the power is dissipated) |
| Maximum power factor | **1.0** (unity; leading or lagging) |
| L1 cache | **Smallest and fastest** of the memory hierarchy (L1 < L2 < L3 < RAM < disk) |
| Resonant frequency | f = 1/(2π√LC) — series RLC: max current at resonance; impedance minimum |
| Ideal op-amp | Infinite input impedance, zero output impedance, infinite gain |
| Inverter gate output | 1 when input 0; NOT(A) flips everything |
| Ohm's law limit | Valid for linear/bilateral elements only |
| Star–delta | R_delta = 3 × R_star (balanced) |
| Nyquist sampling | f_s ≥ 2·f_max |
| Full adder | 2 outputs: Sum, Carry |

---

## 5. CBT Navigation Tips

- **Use the mark/review feature** if the software has it — flag everything you skip in Pass 1 so you never lose track.
- **Watch the on-screen timer**, not your anxiety. Checkpoints: 60 min (Pass 1 done), 100 min (Pass 2 mostly done), 110 min (fill-check mode).
- **Don't spend > 2 min on any question in Pass 2.** Guess and flag.
- If the software lets you navigate questions non-linearly, use it — you don't need to answer in order, just don't leave gaps.
- Before submitting: scroll the question list and confirm **zero blanks**. The software summary (answered/unanswered count) is your friend.

---

## 6. Panic Management & Glitches

**Panic (normal — everyone feels it):**
- Breathe: 4 counts in, 4 out, 3 rounds. Then start Pass 1 mechanically — action kills panic.
- Remember: you need **50/100**. You can afford to miss half. Easy marks first.
- A hard question is worth the same 1 mark as an easy one. Never sacrifice easy questions for hard ones.

**Software glitch (frozen screen, question won't load, timer weirdness):**
1. **Do NOT self-submit early** or restart anything yourself.
2. **Raise the invigilator immediately** — describe exactly what happened.
3. Stay calm and visible; invigilators handle this routinely and can extend time or reset the session.
4. If your session data is lost, ask for written confirmation of what happened — the council handles re-runs; that's their problem, not a reason to panic.

---

## Exam-day order of operations (card version)

1. Checklist ✅ → sit down → read software instructions (2 min).
2. **Pass 1 (60 min):** easy wins, flag the hard ones.
3. **Pass 2 (50 min):** flagged only, 2-min cap, eliminate-then-guess.
4. **Last 10 min:** verify all 100 answered, no blanks, fix only with concrete reasons.
5. Submit. Walk out. Done.

**You've got this. 55+ is very reachable in 14 days with this pack.**
