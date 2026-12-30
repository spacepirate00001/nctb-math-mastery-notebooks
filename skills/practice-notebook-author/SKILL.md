---
name: practice-notebook-author
description: Author self-sufficient Bangla NCTB math practice notebooks using Worked-Example + Faded Scaffolding with strict Student Practice vs Teacher Master Answer Sheet separation.
---
# Practice Notebook Author

Use this skill to author warm, student-friendly, zero-lecture practice notebooks written in natural, professional Bangladeshi teacher Bangla (zero AI slop or robotic translation).

## Strict English Digits Rule
- **ALL numbers everywhere MUST use English digits (`0–9`)** — phone number (`01404-793202`), chapter/type numbers, page numbers, years, question IDs, scores, percentages, marks, and class ordinals (e.g., `7ম`, `9ম`, `10ম`). **ZERO Bengali digits (`০–৯`) anywhere.**

## Author Branding, Dual Editions & Cover Language Rules
- **Two Brand Editions for every chapter:**
  1. **Normal (Open MIT) Edition** — stored in public GitHub repo (`আব্দুল্লাহ আল মাহমুদ` | `মোবাইল: 01404-793202`, no watermark).
  2. **Different Education Center (`DEC`) Edition** — stored privately in Google Drive folder `NCTB Math Mastery Notebook/Different Education Center` (cover shows **Different Education Center**, author `আব্দুল্লাহ আল মাহমুদ`, `মোবাইল: 01404-793202`, diagonal watermark on every page, and footer address: `ঠিকানা: আরসিআরসি রোড, কোর্টপাড়া, কুষ্টিয়া (বারো শরীফ দরবারের বিপরীত পাশে)`).
- Never print internal labels like `"PILOT v1.0 • MIT"`, printing slogans like `"কালি ও পৃষ্ঠা সাশ্রয়ী ২-কলাম ডুপ্লেক্স সংস্করণ"`, `"কোনো ধাপ বাদ নেই"`, or `"অনুশীলনের উত্তর এই শিটে নেই..."`.
- Roadmap legend shows Tier A/B/C meanings and the score formula **directly** with **NO prefix headings**.

## Mandatory Visual & Pedagogical Modules (v1.3)
1. **`visual_block` (per Type, B&W photocopy-friendly SVG / HTML grid):**
   - `tree_diagram` — Crisp hierarchy flowchart (e.g., Real Numbers tree: `বাস্তব সংখ্যা → মূলদ ও অমূলদ → পূর্ণসংখ্যা ও ভগ্নাংশ → সসীম ও আবৃত`).
   - `number_line` — Crisp B&W SVG number line marking intervals/irrational bounds (e.g., `2 < √5 < 3`, `1/√3` to `√3`).
   - `sqrt_division_grid` — Authentic Bangladeshi exam-notebook long-division square root grid (doubled divisor on the left, brought-down pairs underneath).
   - `repeating_column_grid` — Labeled 3-zone column arithmetic table (`পূর্ণ ও অনাবৃত | আবৃত | অতিরিক্ত 2 ঘর`) with arrows showing carry (`+1`) / borrow (`-1`).
   - `magic_square_grid` — Optional `3x3` / `4x4` visual magic square grid (for Class 8 patterns).
2. **Proof Side Notes (`টীকা`) for Hard Proofs:** Add short `side_note_bn` clues on challenging algebraic/contradiction proof steps (e.g., `T2`, `T8`, and Teacher CQ proofs).
3. **1-Page `"এক নজরে পুরো অধ্যায়"` Cheat Sheet (`cheat_sheet` object):** End-of-chapter Student quick-revision page summarizing all Types' core formulas, key memorized values, and top exam traps.

## Mandatory Per-Type Structure
1. **মিনি কনসেপ্ট ও চেনার উপায়** (with `visual_block` where helpful).
2. **আগের শ্রেণির বেসিক ঝালাই** + scannable Google Drive QR code.
3. **দেখে শেখো (Annotated Model Problem):** Zero skipped steps, every line explained (`কীভাবে আসলো`) + optional `side_note_bn` (`টীকা`).
4. **হাত ধরে করো (Half-Solved Bridge Problem):** Starter step + lined workspace.
5. **সতর্কতা বক্স (Trap Alert):** Natural human warning.
6. **নিজে করো (3-Tier Practice: সহজ → মধ্যম → কঠিন):** Factual `[source]` tag on EVERY MCQ, SQ, and CQ; hints allowed only on hard Type questions; **NO hints in `mixed_challenge`**.
7. **Tutor Video QR.**

## Strict Edition Separation & Teacher CQ Standard
- **Student Edition:** NO independent practice answers; ends with Self-Diagnostic Tracker + 1-page `এক নজরে পুরো অধ্যায়` Cheat Sheet + GitHub QR footer.
- **Teacher Master Edition:** ALL complete step-by-step SSC board-marks-ready solutions (`দেওয়া আছে`, line-by-line derivations, full contradiction proofs with `টীকা` clues) + MCQ Option Elimination Tricks.