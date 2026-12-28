# NEC Registration Exam — Computer Engineering (ACtE) Practice Pack

> **Exam format:** 100 MCQ × 1 mark · 2 hours · pass mark 50% · **no negative marking**
> **Scoring rule used throughout this pack:** aim for **≥ 55/100** on the official model paper before calling yourself exam-ready.

Everything here is practice material extracted/mirrored from public NEC sources. Official PDFs stay read-only in `../official-papers/`; nothing outside `practice/` is modified.

---

## 📁 WHAT'S INSIDE

| File / folder | What it is |
|---|---|
| `official-model-ACtE.md` | **Primary paper.** Official NEC model question for Computer (ACtE), 100 Qs, extracted from the nec.gov.np PDF. |
| `model-ACtE-ANSWER-KEY.md` | **Primary answer key.** All 100 answers with compact options, one-line reasons, score tracker, contested-question notes. |
| `official-model-AExE.md` | Official model question for Electronics (AExE) — **secondary**, kept for reference only. |
| `past-papers/` | 12 computer sets (3 NEC model sets + Chaitra 2080, Aasadh 2081, Asojh 2080 past sets, each with long 20×2 / short 60×1 splits) + 6 electronics sets (**secondary**). Each file has a 3-line header (source URL, what it is, date). |
| `mcq-sets/` | Chapter-wise MCQ banks for **ch 1, 2, 3, 4, 5, 7, 8, 9, 10**: an index page per chapter (`chN-mcqs-index.md`) + set-1/set-2 files. Electronics-flavored sets are marked "(secondary)". |
| `computer-tips-and-tricks.md` | Exam tips for the computer branch (plus `mcq-sets/electronics-tips-and-tricks.md` for AExE). |
| `DOWNLOAD-LOG.md` | Every URL attempted, success/failure, retries, 404s and HTML-instead-of-markdown notes. |
| `extract_pdf.py`, `download_gitbook.py` | Scripts used to produce the extractions (pypdf-based; re-runnable). |

**Chapter → topic map (ACtE syllabus):** ch1 Basic electronics/electricals · ch2 Digital logic & microprocessor · ch3 Programming (C/C++) · ch4 Computer organization · ch5 Networking · ch7 Operating systems, DSA, DBMS · ch8 Software engineering · ch9 AI · ch10 Engineering economics & regulatory body (NEC Act).

---

## 🗓️ 7-DAY PLAN

| Day | Focus | Do this |
|---|---|---|
| **1** | Ch 1 — basic electronics/electricals | `mcq-sets/ch1-mcqs-index.md` → work through ch1 set-1 (+ set-2 if time). Check answers as you go. |
| **2** | Ch 2 — digital logic & microprocessor | `ch2-mcqs-index.md` → digital-logic set-1/2 + microprocessor set-1/2. |
| **3** | Ch 3 — programming · Ch 4 — computer organization | `ch3-programming-set1.md` (+set2) then `ch4-computer-org-set1.md` (+set2). |
| **4** | Ch 5 — networking · Ch 7 — OS/DSA/DBMS | `ch5-basic-networking-set1.md` (+set2, advanced if time) then `ch7-operating-system-set1.md`, `ch7-dsa-set1.md`, `ch7-dbms-set1.md`. |
| **5** | 🎯 **Official mock exam** | Sit `official-model-ACtE.md` under real conditions: **120 minutes**, no notes, no internet. Then grade with `model-ACtE-ANSWER-KEY.md` and read every miss's one-line reason. **Score ≥ 55/100 → on track.** |
| **6** | Ch 8 — SE · Ch 9 — AI · Ch 10 — economics & NEC Act · past paper | `ch8-software-engineering-set1.md`, `ch9-ai-set1.md`, `ch10-engineering-economics.md`, `ch10-engineering-regulatory-body.md`, then sit `past-papers/computer-set1-chaitra-2080.md` **timed** and check its answers. |
| **7** | Weak-area repair + retake | Re-drill the chapters where Day 5/6 scores were weakest; retake the official model paper. Target ≥ 55/100 again, ideally with time to spare. |

**Rules of thumb**
- No negative marking → **never leave a bubble blank**; attempt all 100.
- Budget ≈ 1.2 min/question; flag and return rather than burning 5 minutes on one Q.
- Past-paper dates are Bikram Sambat: Chaitra 2080 ≈ Mar/Apr 2023, Aasadh 2081 ≈ Jun/Jul 2024, Asojh 2080 ≈ Oct/Nov 2023 AD.
- AExE (electronics) files are **secondary** — only use them if you're also sitting the Electronics branch.
- 8 questions in the answer key are contested (third-party keys disagree); they're marked and adjudicated in the key's *Notes* section — worth reading once before Day 5.

---

## 🔗 SOURCES

- Official model questions: `https://nec.gov.np/uploads/Model%20Question%20Registration/model-question-ACtE-Computer.pdf` (no official answer key exists — 404; all keys here are third-party, cross-verified).
- Past papers & chapter banks: GitBook `nec-license.gitbook.io` computer book (65 URLs fetched, 0 failures — see `DOWNLOAD-LOG.md`).
- Cross-checks: creotech NEC question bank (5,655 Qs), Microsoft UAC docs, and chapter-set answer explanations.