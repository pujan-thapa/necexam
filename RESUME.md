# RESUME.md — Nepal NEC Exam Prep (ACtE)

> Handoff file. Written Dec 29, 2026 when the AI session paused; **FINALIZED after
> the last conversion batch completed** (working tree clean, nothing pending). Read
> this top to bottom, then continue exactly where we left off.

## 1. WHAT THIS PROJECT IS

This is a self-study preparation pack for the Nepal NEC registration exam,
Computer Engineering branch (ACtE), exam Mon Jan 11, 2027 (confirmed), located at
`/Users/pujan/nepal-exam-prep/`. It is a git repo with remote origin =
https://github.com/pujan-thapa/necexam.git — **all commits are pushed to
origin; main is in sync with origin/main, verified clean**. The pack
contains beginner-friendly notes (notes/), MCQ practice sets with worked
explanations (practice/mcq-sets/), an audit report flagging unreliable
questions, mock papers, a 14-day study plan, and an exam-day playbook. The user
has zero prior study and targets ≥55/100.

## 2. CURRENT STATE (as of Dec 29, 2026)

- **ALL notes files (01–06, 10–15) rewritten beginner-friendly**: TOP-10 boxes,
  worked examples, trap warnings, 10-Q self-tests. DONE & COMMITTED (commit
  `587ca05`).
- **Practice answers rewritten in beginner format** (question → formula → steps →
  trap). DONE & COMMITTED for:
  - ch1 (420 Qs) — commit `8448ddb`
  - ch3 + ch4 + ch7-OS (298 Qs) — commit `c286231`
  - ch5 (153 Qs) — commit `29da872`
- **BROKEN-question audit complete**: 25+ items carry ⚠️ BROKEN QUESTION
  warnings; `practice/AUDIT-REPORT.md` is the reliability map.
- **AExE (Electronics faculty) material removed**; pack is ACtE-only (commits
  `70a9db4`, `e61768c`).
- **Background conversion batches DONE & COMMITTED** (both finished after this
  file was drafted):
  - ch7 DSA/DBMS batch — 5 files, 853 MCQ explanations rewritten — commit
    `1f96211`
  - ch8–10 batch — 6 files, 299 MCQ explanations rewritten — commit `6b4d835`
  - **Working tree is fully clean** (`git status` empty); nothing pending.
  - **Whole-pack practice total: 2,023 answers in beginner format** (420 ch1+ch2 +
    298 ch3/ch4/ch7-OS + 153 ch5 + 853 ch7 DSA/DBMS + 299 ch8–10).
- **NEW: interactive exam app `exam-app.html` exists at repo root** — open in any
  browser for on-demand real exams: 100-question 120-min CBT-style UI, auto-score
  /100 + per-chapter breakdown, score log via localStorage (no server).

## 3. VERIFY + COMMIT PROCEDURE (no longer needed for ch7/ch8–10 — already committed)

The ch7/ch8–10 files passed all gates on Dec 29, 2026 and are committed
(`1f96211`, `6b4d835`). Keep these checks as the general procedure for any
FUTURE edits:

Run these checks on each changed file. ALL must pass before committing:

1. **No LaTeX residuals** — must return 0 matches:
   ```bash
   grep -rn -e '\$\$' -e '\\frac' -e '\\_' practice/mcq-sets/ch7-dbms-set1.md \
     practice/mcq-sets/ch7-dsa-set1.md practice/mcq-sets/ch7-dsa-set2.md \
     practice/mcq-sets/ch7-mcqs-on-dbms.md practice/mcq-sets/ch8-software-engineering-set1.md \
     practice/mcq-sets/ch8-software-engineering-set2.md practice/mcq-sets/ch9-ai-set1.md \
     practice/mcq-sets/ch9-ai-set2.md practice/mcq-sets/ch10-engineering-economics.md \
     practice/mcq-sets/ch10-engineering-regulatory-body.md
   ```
2. **Every question has all 4 headers**: "What this question is asking",
   "The one fact/formula you need", "Steps", "Trap".
3. **`<details>` / `</details>` counts balanced** (equal counts per file).
4. **⚠️ BROKEN blocks intact** — flagged questions still carry their warning and
   explanation, not silently deleted or corrupted.

If ALL pass: `git add` the files and commit with message:
`practice ch7+ch8-10: rewrite MCQ explanations into beginner format`

If ANY fail: revert those files (`git checkout -- <file>`), re-convert, re-verify.

## 4. STUDY PLAN POINTER

- Follow **STUDY-PLAN-14DAY.md** day by day: Day 1 = notes/01 + ch1 sets ...
  Day 5 afternoon = Mock #1 (official ACtE paper + model-ACtE-ANSWER-KEY.md),
  Day 6 = Mock #2 (Chaitra 2080 set), Day 9 = Mock #3 (Aasadh 2081 set), Day 14 = exam day per EXAM-DAY-PLAYBOOK.md.
- **Mistake notebook**: `notes/MISTAKES.md` (user creates it and fills it).
- **Trust hierarchy** (when sources disagree): official ACtE paper + answer key
  > notes/ > ⚠️-free mcq-sets > ⚠️-flagged items.

## 5. HOW TO RESUME THE AI SESSION

- **(a) If OpenCode remembers sessions**: relaunch `opencode` from `/Users/pujan`
  and continue/resume the previous session.
- **(b) If starting fresh**: say *"read RESUME.md in /Users/pujan/nepal-exam-prep
  and continue as the exam-prep coach."*
- **Keep the working style**: explain pasted MCQs step-by-step in plain text;
  verify any scraped answers with a 30-second arithmetic check; delegate file
  edits to coder subagents; verify + commit after each batch; **push to origin
  (github.com/pujan-thapa/necexam) after verification gates pass**.

## 6. KEY EXAM FACTS (never lose these)

- Format: 100 MCQ × 1 mark, 120 minutes, pass mark 50%, **NO negative marking**.
  10 chapters × 10 Qs each. Tactic: Pass 1 ≤60 min, Pass 2 ≤50 min, fill all 100 bubbles.
- Max power transfer efficiency = **50%**; power factor max = **1.0**.
- **L1 cache** = smallest and fastest.
- **8085**: 8-bit, 16-bit address bus, ALE, 5 flags; interrupt priority
  TRAP > RST 7.5 > 6.5 > 5.5 > INTR.
- **8255 PPI** = 24 I/O lines (3 ports + control).
- **Nyquist**: fs > 2·fm. **BPSK**: 10 Mbps needs ≥5 MHz minimum bandwidth.
