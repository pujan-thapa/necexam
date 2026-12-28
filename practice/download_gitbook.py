#!/usr/bin/env python3
"""Download NEC gitbook markdown pages into practice/past-papers and practice/mcq-sets.

Gitbook serves raw markdown at <page-url>.md. Each saved file gets a 3-line
header (source URL, what it is, date if known). Failures are logged to
practice/DOWNLOAD-LOG.md; max 2 retries per URL.

Exam branch: ACtE (Computer Engineering) — computer-book sets are primary;
electronics-book sets are kept as secondary resources.
"""
import datetime
import sys
import urllib.request
from pathlib import Path

BASE = Path(__file__).resolve().parent
LOG = BASE / "DOWNLOAD-LOG.md"

# (url, dest relative to practice/, description, date-if-known)
JOBS = [
    # --- Tips (computer book, per task: into practice/ root) ---
    ("https://nec-license.gitbook.io/books/notes/tips-and-tricks.md",
     "computer-tips-and-tricks.md",
     "Computer branch — exam tips & tricks notes",
     "unknown"),
    ("https://nec-license.gitbook.io/books/electronics/notes/tips-and-tricks.md",
     "mcq-sets/electronics-tips-and-tricks.md",
     "Electronics branch — exam tips & tricks notes (secondary resource)",
     "unknown"),
    # --- Computer book: overview ---
    ("https://nec-license.gitbook.io/books/readme.md",
     "mcq-sets/computer-book-readme.md",
     "NEC-License Computer book — README / introduction (registration exam guide)",
     "unknown"),
    ("https://nec-license.gitbook.io/books/summary.md",
     "mcq-sets/computer-book-summary.md",
     "NEC-License Computer book — table of contents / summary",
     "unknown"),
    # --- Set list index (record of all available sets) ---
    ("https://nec-license.gitbook.io/books/questions-sets/llms.txt",
     "mcq-sets/_gitbook-questions-sets-index.txt",
     "Gitbook llms.txt index of all question sets (set list)",
     "unknown"),
    # --- PAST SETS (computer book, PRIMARY) ---
    ("https://nec-license.gitbook.io/books/questions-sets/model-set-computer-engineering-by-nec.md",
     "past-papers/computer-model-set-by-nec.md",
     "NEC — Model Set: Computer Engineering (official-style model set)",
     "NEC official model set (date not stated)"),
    ("https://nec-license.gitbook.io/books/questions-sets/model-set-computer-engineering-by-nec/short-questions-60-1-60-marks.md",
     "past-papers/computer-model-set-by-nec-short-60x1.md",
     "Model Set (Computer Engineering, NEC) — Short questions 60×1 = 60 marks",
     "NEC official model set (date not stated)"),
    ("https://nec-license.gitbook.io/books/questions-sets/model-set-computer-engineering-by-nec/long-questions-20-2-40-marks.md",
     "past-papers/computer-model-set-by-nec-long-20x2.md",
     "Model Set (Computer Engineering, NEC) — Long questions 20×2 = 40 marks",
     "NEC official model set (date not stated)"),
    ("https://nec-license.gitbook.io/books/questions-sets/set-1-chaitra-2080.md",
     "past-papers/computer-set1-chaitra-2080.md",
     "NEC past question set — Set 1 (Chaitra 2080 BS) overview",
     "Chaitra 2080 BS (~March/April 2023 AD)"),
    ("https://nec-license.gitbook.io/books/questions-sets/set-1-chaitra-2080/short-questions-60-1-60-marks.md",
     "past-papers/computer-set1-chaitra-2080-short-60x1.md",
     "Set 1 (Chaitra 2080) — Short questions 60×1 = 60 marks",
     "Chaitra 2080 BS (~March/April 2023 AD)"),
    ("https://nec-license.gitbook.io/books/questions-sets/set-1-chaitra-2080/long-questions-20-2-40-marks.md",
     "past-papers/computer-set1-chaitra-2080-long-20x2.md",
     "Set 1 (Chaitra 2080) — Long questions 20×2 = 40 marks",
     "Chaitra 2080 BS (~March/April 2023 AD)"),
    ("https://nec-license.gitbook.io/books/questions-sets/set-2-aasadh-2081.md",
     "past-papers/computer-set2-aasadh-2081.md",
     "NEC past question set — Set 2 (Aasadh 2081 BS) overview",
     "Aasadh 2081 BS (~June/July 2024 AD)"),
    ("https://nec-license.gitbook.io/books/questions-sets/set-2-aasadh-2081/short-questions-60-1-60-marks.md",
     "past-papers/computer-set2-aasadh-2081-short-60x1.md",
     "Set 2 (Aasadh 2081) — Short questions 60×1 = 60 marks",
     "Aasadh 2081 BS (~June/July 2024 AD)"),
    ("https://nec-license.gitbook.io/books/questions-sets/set-2-aasadh-2081/long-questions-20-2-40-marks.md",
     "past-papers/computer-set2-aasadh-2081-long-20x2.md",
     "Set 2 (Aasadh 2081) — Long questions 20×2 = 40 marks",
     "Aasadh 2081 BS (~June/July 2024 AD)"),
    ("https://nec-license.gitbook.io/books/questions-sets/set-3-asojh-2080.md",
     "past-papers/computer-set3-asojh-2080.md",
     "NEC past question set — Set 3 (Asojh 2080 BS) overview",
     "Asojh 2080 BS (~October/November 2023 AD)"),
    ("https://nec-license.gitbook.io/books/questions-sets/set-3-asojh-2080/short-questions-60-1-60-marks.md",
     "past-papers/computer-set3-asojh-2080-short-60x1.md",
     "Set 3 (Asojh 2080) — Short questions 60×1 = 60 marks",
     "Asojh 2080 BS (~October/November 2023 AD)"),
    ("https://nec-license.gitbook.io/books/questions-sets/set-3-asojh-2080/long-questions-20-2-40-marks.md",
     "past-papers/computer-set3-asojh-2080-long-20x2.md",
     "Set 3 (Asojh 2080) — Long questions 20×2 = 40 marks",
     "Asojh 2080 BS (~October/November 2023 AD)"),
    # --- PAST SETS (electronics book, SECONDARY) ---
    ("https://nec-license.gitbook.io/books/electronics/questions-sets/set-1-chaitra-2080.md",
     "past-papers/electronics-set1-chaitra-2080.md",
     "NEC Electronics past question set — Set 1 (Chaitra 2080 BS) overview (secondary)",
     "Chaitra 2080 BS (~March/April 2023 AD)"),
    ("https://nec-license.gitbook.io/books/electronics/questions-sets/set-1-chaitra-2080/short-questions-60-1-60-marks.md",
     "past-papers/electronics-set1-chaitra-2080-short-60x1.md",
     "Electronics Set 1 (Chaitra 2080) — Short questions 60×1 (secondary)",
     "Chaitra 2080 BS (~March/April 2023 AD)"),
    ("https://nec-license.gitbook.io/books/electronics/questions-sets/set-1-chaitra-2080/long-questions-20-2-40-marks.md",
     "past-papers/electronics-set1-chaitra-2080-long-20x2.md",
     "Electronics Set 1 (Chaitra 2080) — Long questions 20×2 (secondary)",
     "Chaitra 2080 BS (~March/April 2023 AD)"),
    ("https://nec-license.gitbook.io/books/electronics/questions-sets/model-set-computer-engineering-by-nec.md",
     "past-papers/electronics-model-set-computer-eng-by-nec.md",
     "NEC Electronics branch — Model set: Computer Engineering (secondary)",
     "NEC official model set (date not stated)"),
    ("https://nec-license.gitbook.io/books/electronics/questions-sets/model-set-computer-engineering-by-nec/short-questions-60-1-60-marks.md",
     "past-papers/electronics-model-set-computer-eng-short-60x1.md",
     "Electronics-branch model set (Computer Engineering) — Short 60×1 (secondary)",
     "NEC official model set (date not stated)"),
    ("https://nec-license.gitbook.io/books/electronics/questions-sets/model-set-computer-engineering-by-nec/long-questions-20-2-40-marks.md",
     "past-papers/electronics-model-set-computer-eng-long-20x2.md",
     "Electronics-branch model set (Computer Engineering) — Long 20×2 (secondary)",
     "NEC official model set (date not stated)"),
    # --- MCQ SETS: chapter index pages + set-1/set-2 of each chapter ---
    # ch.1 basic electrical & electronics
    ("https://nec-license.gitbook.io/books/1.-concept-of-basic-electrical-and-electronics-engineering/mcqs.md",
     "mcq-sets/ch1-mcqs-index.md",
     "Computer book ch.1 — MCQs index (basic electrical & electronics)",
     "unknown"),
    ("https://nec-license.gitbook.io/books/1.-concept-of-basic-electrical-and-electronics-engineering/mcqs/mcqs-on-basic-electrical.md",
     "mcq-sets/ch1-mcqs-on-basic-electrical.md",
     "Computer book ch.1 — MCQs on basic electrical (index page)",
     "unknown"),
    ("https://nec-license.gitbook.io/books/1.-concept-of-basic-electrical-and-electronics-engineering/mcqs/mcqs-on-basic-electronics.md",
     "mcq-sets/ch1-mcqs-on-basic-electronics.md",
     "Computer book ch.1 — MCQs on basic electronics (index page)",
     "unknown"),
    ("https://nec-license.gitbook.io/books/1.-concept-of-basic-electrical-and-electronics-engineering/mcqs/mcqs-on-basic-electronics/set-1.md",
     "mcq-sets/ch1-basic-electronics-set1.md",
     "Computer book ch.1 — Basic electronics MCQ set 1",
     "unknown"),
    ("https://nec-license.gitbook.io/books/1.-concept-of-basic-electrical-and-electronics-engineering/mcqs/mcqs-on-basic-electronics/set-2.md",
     "mcq-sets/ch1-basic-electronics-set2.md",
     "Computer book ch.1 — Basic electronics MCQ set 2",
     "unknown"),
    # ch.2 digital logic & microprocessor
    ("https://nec-license.gitbook.io/books/2.-digital-logic-and-microprocessor/mcqs.md",
     "mcq-sets/ch2-mcqs-index.md",
     "Computer book ch.2 — MCQs index (digital logic & microprocessor)",
     "unknown"),
    ("https://nec-license.gitbook.io/books/2.-digital-logic-and-microprocessor/mcqs/mcqs-on-digital-logic.md",
     "mcq-sets/ch2-mcqs-on-digital-logic.md",
     "Computer book ch.2 — MCQs on digital logic (index page)",
     "unknown"),
    ("https://nec-license.gitbook.io/books/2.-digital-logic-and-microprocessor/mcqs/mcqs-on-digital-logic/set-1.md",
     "mcq-sets/ch2-digital-logic-set1.md",
     "Computer book ch.2 — Digital logic MCQ set 1",
     "unknown"),
    ("https://nec-license.gitbook.io/books/2.-digital-logic-and-microprocessor/mcqs/mcqs-on-digital-logic/set-2.md",
     "mcq-sets/ch2-digital-logic-set2.md",
     "Computer book ch.2 — Digital logic MCQ set 2",
     "unknown"),
    ("https://nec-license.gitbook.io/books/2.-digital-logic-and-microprocessor/mcqs/mcqs-on-microprocessor.md",
     "mcq-sets/ch2-mcqs-on-microprocessor.md",
     "Computer book ch.2 — MCQs on microprocessor (index page)",
     "unknown"),
    ("https://nec-license.gitbook.io/books/2.-digital-logic-and-microprocessor/mcqs/mcqs-on-microprocessor/set-1.md",
     "mcq-sets/ch2-microprocessor-set1.md",
     "Computer book ch.2 — Microprocessor MCQ set 1",
     "unknown"),
    ("https://nec-license.gitbook.io/books/2.-digital-logic-and-microprocessor/mcqs/mcqs-on-microprocessor/set-2.md",
     "mcq-sets/ch2-microprocessor-set2.md",
     "Computer book ch.2 — Microprocessor MCQ set 2",
     "unknown"),
    # ch.3 programming language
    ("https://nec-license.gitbook.io/books/3.-programming-language-and-its-applications/mcqs.md",
     "mcq-sets/ch3-mcqs-index.md",
     "Computer book ch.3 — MCQs index (programming language & applications)",
     "unknown"),
    ("https://nec-license.gitbook.io/books/3.-programming-language-and-its-applications/mcqs/set-1.md",
     "mcq-sets/ch3-programming-set1.md",
     "Computer book ch.3 — Programming language MCQ set 1",
     "unknown"),
    ("https://nec-license.gitbook.io/books/3.-programming-language-and-its-applications/mcqs/set-2.md",
     "mcq-sets/ch3-programming-set2.md",
     "Computer book ch.3 — Programming language MCQ set 2",
     "unknown"),
    # ch.4 computer organization & embedded
    ("https://nec-license.gitbook.io/books/4.-computer-organization-and-embedded-system/mcqs.md",
     "mcq-sets/ch4-mcqs-index.md",
     "Computer book ch.4 — MCQs index (computer organization & embedded system)",
     "unknown"),
    ("https://nec-license.gitbook.io/books/4.-computer-organization-and-embedded-system/mcqs/set-1.md",
     "mcq-sets/ch4-computer-org-set1.md",
     "Computer book ch.4 — Computer organization MCQ set 1",
     "unknown"),
    ("https://nec-license.gitbook.io/books/4.-computer-organization-and-embedded-system/mcqs/set-2.md",
     "mcq-sets/ch4-computer-org-set2.md",
     "Computer book ch.4 — Computer organization MCQ set 2",
     "unknown"),
    # ch.5 computer networks & security
    ("https://nec-license.gitbook.io/books/5.-concept-of-computer-network-and-network-security-system/mcqs.md",
     "mcq-sets/ch5-mcqs-index.md",
     "Computer book ch.5 — MCQs index (computer networks & network security)",
     "unknown"),
    ("https://nec-license.gitbook.io/books/5.-concept-of-computer-network-and-network-security-system/mcqs/basic-networking.md",
     "mcq-sets/ch5-basic-networking.md",
     "Computer book ch.5 — Basic networking MCQs (index page)",
     "unknown"),
    ("https://nec-license.gitbook.io/books/5.-concept-of-computer-network-and-network-security-system/mcqs/basic-networking/set-1.md",
     "mcq-sets/ch5-basic-networking-set1.md",
     "Computer book ch.5 — Basic networking MCQ set 1",
     "unknown"),
    ("https://nec-license.gitbook.io/books/5.-concept-of-computer-network-and-network-security-system/mcqs/basic-networking/set-2.md",
     "mcq-sets/ch5-basic-networking-set2.md",
     "Computer book ch.5 — Basic networking MCQ set 2",
     "unknown"),
    ("https://nec-license.gitbook.io/books/5.-concept-of-computer-network-and-network-security-system/mcqs/advanced-networking.md",
     "mcq-sets/ch5-advanced-networking.md",
     "Computer book ch.5 — Advanced networking MCQs (index page)",
     "unknown"),
    ("https://nec-license.gitbook.io/books/5.-concept-of-computer-network-and-network-security-system/mcqs/advanced-networking/set-1.md",
     "mcq-sets/ch5-advanced-networking-set1.md",
     "Computer book ch.5 — Advanced networking MCQ set 1",
     "unknown"),
    # ch.7 DSA, DBMS, OS
    ("https://nec-license.gitbook.io/books/7.-data-structures-and-algorithm-database-system-and-operating-system/mcqs.md",
     "mcq-sets/ch7-mcqs-index.md",
     "Computer book ch.7 — MCQs index (DSA, DBMS, OS)",
     "unknown"),
    ("https://nec-license.gitbook.io/books/7.-data-structures-and-algorithm-database-system-and-operating-system/mcqs/mcqs-on-dsa.md",
     "mcq-sets/ch7-mcqs-on-dsa.md",
     "Computer book ch.7 — MCQs on DSA (index page)",
     "unknown"),
    ("https://nec-license.gitbook.io/books/7.-data-structures-and-algorithm-database-system-and-operating-system/mcqs/mcqs-on-dsa/set-1.md",
     "mcq-sets/ch7-dsa-set1.md",
     "Computer book ch.7 — DSA MCQ set 1",
     "unknown"),
    ("https://nec-license.gitbook.io/books/7.-data-structures-and-algorithm-database-system-and-operating-system/mcqs/mcqs-on-dsa/set-2.md",
     "mcq-sets/ch7-dsa-set2.md",
     "Computer book ch.7 — DSA MCQ set 2",
     "unknown"),
    ("https://nec-license.gitbook.io/books/7.-data-structures-and-algorithm-database-system-and-operating-system/mcqs/mcqs-on-dbms.md",
     "mcq-sets/ch7-mcqs-on-dbms.md",
     "Computer book ch.7 — MCQs on DBMS (index page)",
     "unknown"),
    ("https://nec-license.gitbook.io/books/7.-data-structures-and-algorithm-database-system-and-operating-system/mcqs/mcqs-on-dbms/set-1.md",
     "mcq-sets/ch7-dbms-set1.md",
     "Computer book ch.7 — DBMS MCQ set 1",
     "unknown"),
    ("https://nec-license.gitbook.io/books/7.-data-structures-and-algorithm-database-system-and-operating-system/mcqs/mcqs-on-operating-system.md",
     "mcq-sets/ch7-mcqs-on-operating-system.md",
     "Computer book ch.7 — MCQs on operating system (index page)",
     "unknown"),
    ("https://nec-license.gitbook.io/books/7.-data-structures-and-algorithm-database-system-and-operating-system/mcqs/mcqs-on-operating-system/set-1.md",
     "mcq-sets/ch7-operating-system-set1.md",
     "Computer book ch.7 — Operating system MCQ set 1",
     "unknown"),
    ("https://nec-license.gitbook.io/books/7.-data-structures-and-algorithm-database-system-and-operating-system/mcqs/mcqs-on-operating-system/set-2.md",
     "mcq-sets/ch7-operating-system-set2.md",
     "Computer book ch.7 — Operating system MCQ set 2",
     "unknown"),
    # ch.8 software engineering & OOAD
    ("https://nec-license.gitbook.io/books/8.-software-engineering-and-object-oriented-analysis-and-design/mcqs.md",
     "mcq-sets/ch8-mcqs-index.md",
     "Computer book ch.8 — MCQs index (software engineering & OO analysis/design)",
     "unknown"),
    ("https://nec-license.gitbook.io/books/8.-software-engineering-and-object-oriented-analysis-and-design/mcqs/set-1.md",
     "mcq-sets/ch8-software-engineering-set1.md",
     "Computer book ch.8 — Software engineering MCQ set 1",
     "unknown"),
    ("https://nec-license.gitbook.io/books/8.-software-engineering-and-object-oriented-analysis-and-design/mcqs/set-2.md",
     "mcq-sets/ch8-software-engineering-set2.md",
     "Computer book ch.8 — Software engineering MCQ set 2",
     "unknown"),
    # ch.9 AI & neural networks
    ("https://nec-license.gitbook.io/books/9.-artificial-intelligence-and-neural-networks/mcqs.md",
     "mcq-sets/ch9-mcqs-index.md",
     "Computer book ch.9 — MCQs index (AI & neural networks)",
     "unknown"),
    ("https://nec-license.gitbook.io/books/9.-artificial-intelligence-and-neural-networks/mcqs/set-1.md",
     "mcq-sets/ch9-ai-set1.md",
     "Computer book ch.9 — AI/NN MCQ set 1",
     "unknown"),
    ("https://nec-license.gitbook.io/books/9.-artificial-intelligence-and-neural-networks/mcqs/set-2.md",
     "mcq-sets/ch9-ai-set2.md",
     "Computer book ch.9 — AI/NN MCQ set 2",
     "unknown"),
    # ch.10 project planning / professional practice (Day 6)
    ("https://nec-license.gitbook.io/books/10.-project-planning-design-and-implementation/mcqs.md",
     "mcq-sets/ch10-mcqs-index.md",
     "Computer book ch.10 — MCQs index (project planning, economics, professional practice)",
     "unknown"),
    ("https://nec-license.gitbook.io/books/10.-project-planning-design-and-implementation/mcqs/mcqs-on-engineering-economics.md",
     "mcq-sets/ch10-engineering-economics.md",
     "Computer book ch.10 — MCQs on engineering economics",
     "unknown"),
    ("https://nec-license.gitbook.io/books/10.-project-planning-design-and-implementation/mcqs/mcqs-on-engineering-regulatory-body.md",
     "mcq-sets/ch10-engineering-regulatory-body.md",
     "Computer book ch.10 — MCQs on engineering regulatory body (NEC etc.)",
     "unknown"),
]

def looks_like_html(text: str) -> bool:
    head = text.lstrip()[:200].lower()
    return head.startswith("<!doctype") or head.startswith("<html") or "<head>" in head

def fetch(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (exam-prep)"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")

def main() -> None:
    lines = ["# Download Log", "", f"Generated: {datetime.date.today().isoformat()}", "",
             "Exam branch: ACtE (Computer Engineering). Computer-book sets are primary;",
             "electronics-book sets kept as secondary resources.", ""]
    ok = fail = 0
    for url, dest, desc, date in JOBS:
        path = BASE / dest
        path.parent.mkdir(parents=True, exist_ok=True)
        status = None
        body = None
        for attempt in range(1, 4):  # initial + max 2 retries
            try:
                body = fetch(url)
                if looks_like_html(body):
                    status = f"FAILED (returned HTML, not markdown) on attempt {attempt}"
                else:
                    status = f"OK on attempt {attempt}"
                    break
            except Exception as e:
                status = f"FAILED ({type(e).__name__}: {e}) on attempt {attempt}"
        if status and status.startswith("OK"):
            header = f"> Source: {url}\n> What: {desc}\n> Date: {date}\n\n"
            path.write_text(header + body)
            ok += 1
            lines.append(f"- ✅ `{dest}` — {url} ({path.stat().st_size} bytes) — {status}")
        else:
            fail += 1
            lines.append(f"- ❌ `{dest}` — {url} — {status} (gave up after 3 attempts)")
    lines.append("")
    lines.append(f"**Summary: {ok} succeeded, {fail} failed of {len(JOBS)} URLs.**")
    LOG.write_text("\n".join(lines) + "\n")
    print(f"done: {ok} ok / {fail} failed; log -> {LOG.name}")
    if fail:
        sys.exit(2)

if __name__ == "__main__":
    main()