# Practice Question Audit Report

**Date:** 2026-12-28
**Scope:** `practice/mcq-sets/` and `practice/past-papers/` (scraped from the nec-license gitbook)
**Method:** 30-second consistency check per question — recompute the answer from the stem data, compare against the keyed answer and the options, then read the explanation for internal contradictions. Numerical items were prioritized. Only **internally contradictory or impossible** items were flagged; debatable textbook answers and unit typos were deliberately left alone.

---

## Annotation scheme (two levels)

1. **BROKEN QUESTION block** — `> ⚠️ **BROKEN QUESTION — do not memorize the answer.**` inserted after the last option, before `<details>`. Use when the *question itself* is broken: data contradicts the options, the explanation contradicts itself, the figure is a dead link, or the stem is mangled. A variant heading (`BROKEN/MANGLED QUESTION`, `figure missing`) is used where it fits better.
2. **Reliability note** — `(Note: this explanation is unreliable — see warning above.)` (or a custom explanation) inserted inside `<details>` before `</details>`. Use when the *keyed answer* is correct or defensible but the *explanation* is wrong or misleading — the answer can be memorized, but the method shown cannot.

**Totals:** 48 warning blocks (47 `BROKEN QUESTION` + 1 `BROKEN/MANGLED QUESTION`) and 60 reliability notes (48 standard + 12 custom). Annotation counts are identical before and after the LaTeX conversion pass.

---

## Findings — `mcq-sets/`

### ch1-basic-electronics-set1.md (71 questions) — 7 BROKEN + 7 notes
| Q | Failure mode |
|---|---|
| 111 | Self-contradictory data: with RB = 1 kΩ, VCC = 10 V the circuit forces IB = 9.3 mA, not 0.2 μA; β cannot be derived from the given values. |
| 112 | IC(sat) = VCC/(RC + RE) = 10/5.7 ≈ 1.75 mA — keyed answer does not match the stated circuit. |
| 113 | The stated condition "Vcc = VCC" is a tautology and cannot put the transistor in cut-off; explanation asserts the opposite. |
| 115 | **BROKEN/MANGLED**: stem asks for IC but no option contains β — none of the options can equal IC. |
| 117 | Emitter-feedback bias: IC independence claim is wrong; KVL gives IB = (VCC − VBE)/(RB + (β+1)RE). |
| 135 | Figure is a dead link (scrape stored a 404 "broken-reference" placeholder) — oscillator type cannot be identified. |
| 139 | Same dead-figure failure as Q135. |

### ch1-mcqs-on-basic-electrical.md (116 questions) — 9 BROKEN + 9 notes
| Failure mode (stem identified by option set) |
|---|
| Constant-current source: an ideal source supplies the same current regardless of load — keyed answer contradicts this. |
| Wire stretched to triple length: R′ = 9y (volume conserved) — 9y is not among the options. |
| Drift velocity with fixed *potential difference*: v_d = V/(ρlne) is independent of area — keyed answer wrong. |
| Single loop (12 V, 2 Ω, Vx = 2I): KVL ⇒ I = 3 A ⇒ Vx = 6 V (which IS an option) — key points elsewhere. |
| Multi-source loop (12 V, 5 V, 3 V / 2 Ω, 4 Ω): opposing vs aiding polarities give no consistent option. |
| Two-mesh V_ab: mesh analysis gives ≈ 6.45 V — not exactly any option; explanation forces the key. |
| Dependent-source mesh: description is vague ("a dependent source relates the two meshes"); keyed 1.25 A unreachable. |
| Node P KCL as stated: (4−V)/2 + 3 = (V+6)/3 ⇒ V = 3.6 V — not among the options (8/9/10/11). |
| Node 2: explanation contains **two contradictory KCL setups** for the same node. |

### ch2-digital-logic-set1.md (50 questions) — 2 BROKEN + 2 notes
| Q | Failure mode |
|---|---|
| 30 | 2⁹ = 512, keyed 1024 = 2¹⁰ — the explanation itself admits "There seems to be a discrepancy in the question." |
| 50 | 111010₂ grouped in threes = 72₈; the explanation computes 72₈ but 72 is not among the options. |

### ch3-programming-set1.md (50 questions) — 1 BROKEN + 1 note
| Q | Failure mode |
|---|---|
| 12 | Middle clause `x=5` is an **assignment**, not a comparison — it assigns 5 and evaluates true, so the loop behavior the explanation describes cannot occur. |

### ch4-mcqs-index.md (587 questions) — 7 BROKEN + 11 notes
| Q | Failure mode |
|---|---|
| 104 | With a*b = a+b: m*a = 2a+b — equals none of the options for general a, b. |
| 113 | Standard ASCII frame: 7 data / 10 total = 70% — not among the options. |
| 299 | 3 bits ⇒ 2³ = 8 combinations, one reserved for "no index register" ⇒ 7 registers — keyed answer wrong. |
| 376 | Circumference π×10 ≈ 31.42 in ⇒ ~25,133 bits/track × 300 tracks — keyed total wrong. |
| 403 | 8K bytes × 8 = 65,536 bits — the explanation computes this, but it is not among the options. |
| 412 | 8-bit × 8-bit product needs 16 bits (255 × 255 = 65,025) — an 8-bit word cannot hold it. |
| 474 | 8085 PUSH decrements SP by 2 *before* storing: 4FEB − 2 = 4FE9 — keyed answer wrong. |
| 147 *(note)* | Key 256 is correct (standard expanding-opcode method); explanation uses a different, flawed derivation. |
| 272 *(note)* | Explanation computes 825 + 24 = 849 (option 1) while the key is 850 = 825 + 1 + 24. |
| 380 *(note)* | 8K × 4 bits is 4,096 bytes per chip, not 8,192 — explanation's array-size arithmetic is off. |
| 417 *(note)* | Same 4,096-vs-8,192 chip-size error as Q380. |

> **Note:** this file contains duplicate question numbers (two `### 272.`, two `### 299.`). Annotation targets were resolved by stem text, not by number — search by the question wording when locating these.

### ch7-mcqs-on-dsa.md (647 questions) — 4 BROKEN + 6 notes
| Q | Failure mode |
|---|---|
| 6 | LRU trace (initial memory {1, 2}): ref sequence 1,2,3,4,5,2,1 gives 5 evictions + initial misses — keyed fault count wrong. |
| 44 | Poisson: λ = 20 × (45/60) = 15 ⇒ P(0) = e⁻¹⁵ — the explanation computes e⁻¹⁵, which is not among the options. |
| 65 | One rotation at 2400 rpm = 25 ms ⇒ average latency 12.5 ms — options range 2.5 s–3.6 s, off by a factor of 1000. |
| 362 | 12-bit address = 4096 bytes, page 512 bytes ⇒ 8 pages — explanation computes 8, not among options. |
| 71, 80 *(notes)* | Keyed 7 faults is correct; the explanation counts only 5 "unique" references and skips compulsory/eviction detail. |

### ch7-operating-system-set1.md (50 questions) — 2 BROKEN + 2 notes
Q6 (LRU trace) and Q44 (Poisson e⁻¹⁵) — the same items as in ch7-mcqs-on-dsa.md (cross-set duplication).

### ch7-operating-system-set2.md (50 questions) — 1 BROKEN + 3 notes
Q65 (2400 rpm latency, off by 1000×) BROKEN; Q71/Q80 (correct key, incomplete explanation) notes.

---

## Findings — `past-papers/`

Past-paper "twins": within each set the base file is a 10-line index only; `long-20x2` and `short-60x1` contain **different** questions. The only cross-file duplicate is the project-duration item (NEC long Q20 ≡ chaitra long Q18, identical table) — both copies are annotated.

### computer-model-set-by-nec-long-20x2.md (20 questions) — 8 BROKEN + 9 notes
| Q | Failure mode |
|---|---|
| 1 | Resonance/quality factor: with the printed values Q = √(L/C)/… ≈ 0.80 — keyed 2.50 corresponds to different inputs. |
| 5 | `++x` then `%`: 8 % 11 = 8 — the explanation itself concludes 8 (option 3), yet keys a different option. |
| 11 | Five series capacitors giving 4 µF ⇒ each 20 µF ⇒ parallel bank 100 µF ⇒ E = ½CV² — keyed energy wrong. |
| 12 *(note)* | Keyed 50.2 W is correct: P = V²·ωC·tanδ = 400² × 2π×50 × 100 µF × 0.01 ≈ 50.2 W. Explanation's method is unreliable. |
| 14 | Every arrival coincides with the previous completion (P1: 0–3, P2 arrives at 3, …) — waiting-time key inconsistent with the stated table. |
| 16 | `*p = *q;` then `*q = 30;` ⇒ x = 20, y = 30 — the explanation's own conclusion matches an option, key does not. |
| 17 | 30 MHz / 50 kHz = 600 channels; reuse factor 4 ⇒ 150 per cell — keyed answer differs. |
| 18 | 10·log₁₀(10/2) ≈ 7 dB (option b) — explanation's own formula gives 7 dB, then claims "≈ 9 dB" and keys that. |
| 20 | Critical path: F=6, G=10, H=11, I=max(10,11)+3=14, J=max(10,14)+7=21 ⇒ **21 days** — keyed duration wrong. |

### computer-model-set-by-nec-short-60x1.md (60 questions) — 2 BROKEN + 2 notes
| Q | Failure mode |
|---|---|
| 1 | P = V²/Z ⇒ N_dB = 10·log₁₀(V₂²/V₁²) + 10·log₁₀(Z₁/Z₂) — the explanation's own simplification lands on option 2, key is different. |
| 7 | Two's complement of 00011011: invert → 11100100, +1 → **11100101** (option 2) — explanation computes it, keys something else. |

### computer-set1-chaitra-2080-long-20x2.md (20 questions) — 1 BROKEN + 1 note
| Q | Failure mode |
|---|---|
| 18 | Project duration = 21 days (critical path) — identical item to NEC long Q20; both annotated. |

### computer-set2-aasadh-2081-long-20x2.md (20 questions) — 3 BROKEN + 3 notes
| Q | Failure mode |
|---|---|
| 7 | EAT with page table in registers: 0.99×20 + 0.01×1020 = 30.0 ms — keyed value unreachable under any consistent convention. |
| 11 | `*p = *p * 2;` then `a = a + 3;` ⇒ both prints read the same variable ⇒ 13 13 — key wrong. |
| 20 | FV = 1000 × 1.0125¹² ≈ $1,161 — not among the options ($1130 / $1227.5 / $1500 / $2000). |

### computer-set2-aasadh-2081-short-60x1.md (60 questions) — 0 BROKEN + 1 note
| Q | Failure mode |
|---|---|
| 9 *(note)* | Keyed 1.33 Ω is correct (= 2R/3 via delta→star), but the explanation's formula "R_eq = R/2" is wrong and its own substitution contradicts it (2/2 = 1, not 4/3). |

### computer-set3-asojh-2080-long-20x2.md (20 questions) — 1 BROKEN + 3 notes
| Q | Failure mode |
|---|---|
| 3 *(note)* | Figure link is a dead broken-reference, but the explanation reconstructs a consistent circuit (10 Ω across the 20 V node carries 2 A; 2 Ω between 20 V and 12 V nodes carries 4 A; KCL ⇒ I = 6 A, matching the key). Verify the topology against your course's figure before memorizing. |
| 7 *(note)* | Keyed 19.9 ms is reachable only under the "page table in registers" convention EAT = (1−p)·ma + p·S = 9.9 + 10 = 19.9 ms; the explanation double-counts the memory access (0.01 × (1000+10) = 10.1) then misadds 9.9 + 10.1 as 19.9 (it is 20.0). Do not use this explanation to learn the method. |
| 11 | **BROKEN**: over-constrained stem — 4M bits with 8 data lines ⇒ 512K × 8 ⇒ 19 address lines (option c), but 19 address + 8 data pins exceed the 19 stated connectors. The explanation contradicts itself three ways ("22 address lines needed → 11 connectors left → 8 data lines require 3 bits" — data lines do not "require 3 bits"). |

---

## Systematic patterns observed

1. **"Explanation restates the option with no derivation" (fluff pattern).** The most common failure: the explanation asserts or re-states the keyed option without actually computing anything, or computes the correct value in one sentence and then contradicts itself in the next. NEC long Q5/Q16/Q18, nec-short Q1/Q7, ch4-index Q403, ch7-dsa Q44/Q362 are all instances — the explanation's own arithmetic reaches an option, then the key disagrees. **Treat every explanation in these sets as unverified until you re-derive it yourself.**
2. **Key-vs-options mismatch.** Several items have a keyed answer that is not among the four options at all (ch2-dl Q30/Q50, ch4-index Q104/Q113/Q403, ch7-dsa Q44/Q362, ch1-mcqs wire-stretch/drift-velocity items). These are unanswerable as printed — flag and move on.
3. **Dead figures.** The scrape replaced some gitbook images with 404 "broken-reference" placeholders (ch1-basic-electronics Q135/Q139, asojh-long Q3). Where the explanation reconstructs a consistent circuit (asojh Q3), a caution note is used instead of a full BROKEN block.
4. **Off-by-1000 unit errors.** ch7-dsa/OS Q65: millisecond answer keyed among second-scale options.
5. **Cross-set duplication.** ch7-mcqs-on-dsa.md and ch7-operating-system-set1/2.md share items (Q6, Q44, Q65, Q71, Q80); NEC long Q20 ≡ chaitra long Q18. Annotated in every copy.

## Items verified correct — NOT re-flagged

The following were checked and found internally consistent (answer, options, and explanation agree); they were deliberately left unannotated:

- ch1-mcqs-on-basic-electrical.md: mesh Q7–Q10, supernode Q1–Q10, nodal Q1–Q3/Q5–Q6/Q8–Q10, capacitor Q11, Sources Q14/Q15, Ohm's Law Q6
- ch7-operating-system-set2.md: Q55/Q56/Q63/Q64/Q71*/Q72/Q74/Q81/Q83 (*Q71/Q80 carry reliability notes only — correct key, incomplete explanation)
- ch4-computer-org-set2.md: Q75
- ch2-digital-logic-set1.md: Q77 ("400MA" unit typo — content-level typo, not an internal contradiction; skipped by policy)
- Past papers: NEC long Q2/Q3/Q4/Q19; chaitra long Q3/Q7/Q12/Q14/Q17/Q19 (and Q4 wound-wait); aasadh short Q5/Q14/Q17; asojh short Q9; NEC short Q3/Q6/Q39/Q52 (and Q57 resource smoothing); asojh long Q12 (64 mod 23 = 18, correct); chaitra short Q1 (−βR_C/r_e consistent)
- asojh long Q14: postorder traversal's last node = root = 30 — valid from the text alone despite the dead figure; no annotation needed (report note only).
- Conceptual-but-debatable items intentionally skipped: NEC short Q5 (Heisenberg stem/options mismatch), Q10 (bandwidth question debatable), Q17 (pure-virtual definition debatable). These are not internally impossible — just imperfect.

## Reliability guidance

- **High risk (do not use explanations to learn method):** ch1-basic-electronics-set1.md, ch1-mcqs-on-basic-electrical.md, ch2-digital-logic-set1.md, all six annotated past-paper long/short sets (NEC/chaitra/aasadh/asojh), ch7-operating-system-set1.md.
- **Medium (keys mostly right, explanations unreliable):** ch4-mcqs-index.md, ch7-mcqs-on-dsa.md, ch7-operating-system-set2.md.
- **No flagged items:** all remaining files (42 in-syllabus files) passed the consistency screen with no internally contradictory items found.

**Recommendation:** treat these practice sets as **practice-for-method only**. For authoritative content, rely on:
1. `notes/` in this repo (00-READ-ME-FIRST.md … 10-formula-sheet.md), and
2. the official ACtE answer keys (`official-papers/`).

When a ⚠️ block is present, re-derive the answer from the stem yourself; when only a reliability note is present, the keyed answer is safe but re-derive the method.

---

## Deletions — out-of-syllabus AExE Electronics

The following 7 files belong to the **AExE Electronics branch**, which is out of syllabus for this exam. They were **deleted, not audited** (skipped in both the annotation and conversion passes; they contain no annotations):

- `past-papers/electronics-model-set-computer-eng-by-nec.md`
- `past-papers/electronics-model-set-computer-eng-long-20x2.md`
- `past-papers/electronics-model-set-computer-eng-short-60x1.md`
- `past-papers/electronics-set1-chaitra-2080.md`
- `past-papers/electronics-set1-chaitra-2080-long-20x2.md`
- `past-papers/electronics-set1-chaitra-2080-short-60x1.md`
- `mcq-sets/electronics-tips-and-tricks.md`

## LaTeX conversion pass

Raw LaTeX from the scrape was converted to plain text in **35 files** (dry-run verified: 0 problems; all annotations preserved byte-identical). Rules applied: math delimiters stripped; `\frac{a}{b}` → `(a)/(b)`; subscripts/superscripts → plain/Unicode; Greek and operator symbols → Unicode (Ω, μ, β, ≈, ×, →, …); integrals/sums rendered one-line (`∫(0..I)`, `∑(k=0..n)`); C code strings and currency `$` amounts left untouched; URL underscores untouched.

## Final verification

- Required grep `\frac|$$|\_|\beta|\Omega|\mu|\approx|\times` in `mcq-sets/` and `past-papers/`: **0 matches** (after electronics deletion).
- ⚠️ annotation counts unchanged by conversion: 48 before = 48 after; 60 reliability notes intact.
- Deletion verified: `ls past-papers/ | grep electronics` is **empty**; all 7 AExE target files are gone. `ls mcq-sets/ | grep electronics` now matches only the in-syllabus ACtE Basic-Electronics files (`ch1-basic-electronics-set1.md`, `ch1-basic-electronics-set2.md`, `ch1-mcqs-on-basic-electronics.md`), which are retained with their annotations intact. File counts: mcq-sets 45→44, past-papers 18→12.
- No git commit performed (changes left uncommitted for central commit).