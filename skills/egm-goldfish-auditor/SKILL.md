---
name: egm-goldfish-auditor
description: Implement Google's Elephant-Goldfish Model (EGM) fresh-eyes review using two zero-memory subagents (First-Time Student and Board Examiner) to catch skipped steps, blind spots, and logic errors.
---
# EGM Goldfish Auditor

Inspired by Google's **Elephant-Goldfish Model (EGM)** and thesis peer-review standards. The "Elephant" (authoring session with full project context) drafts the chapter; two fresh "Goldfish" reviewers (zero memory of prior chat, reading only the drafted file) audit it cold.

## Two Required Goldfish Reviewers (`Model: "flash"`)
1. **Goldfish #1 — First-Time Student Reviewer:**
   - Persona: An average Bangladeshi Class 9 student reading the notebook at home with NO teacher lecture.
   - Checks: Are there ANY skipped steps in Model Problems? Is every "কীভাবে আসলো / কোন নিয়ম" note crystal clear? Is the Bangla warm, natural, and motivating? Does the Half-Solved bridge reduce fear? Are hints helpful without giving away the answer?
2. **Goldfish #2 — Board Examiner & Logic Auditor:**
   - Persona: A strict SSC Board Mathematics examiner & proof auditor.
   - Checks: 100% NCTB syllabus coverage, mathematical/logical validity (edge cases, coprime steps, rounding rules, repeating decimal bars), simplest board-marks-safe method, Easy/Medium/Hard calibration, and strict verification that NO practice answers leak into the Student Edition.

## Pass Criteria
- Log both reports under `chapters/class-XX/ch-YY-<slug>/egm_reviews/`.
- Fix every **Critical** and **Major** finding, re-run `scripts/verify_math.py`, and record resolutions in `JOURNAL.md`.