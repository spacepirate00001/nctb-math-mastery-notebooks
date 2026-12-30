# EGM Goldfish #2 — NCTB Board Examiner Audit Report

- **Target:** `chapters/class-07/ch-01-rational-irrational/verified/ch01_content.json`
- **Auditor Role:** NCTB Class 7 Mathematics Board Examiner (Zero Prior Memory)
- **Scope Verified:** Mathematical accuracy, all 48 MCQ keys & elimination tricks, CQ step completeness for board marks, 0 Bengali digits (`0–9` only), 0 hints in `mixed_challenge`, factual `[source]` tags, and JSON/LaTeX/HTML safety.

---

## Executive Summary & Automated Gate Results

| Audit Gate | Status | Evidence / Notes |
|---|---|---|
| **JSON Validity & Backticks** | **PASS** | Valid JSON; 0 backticks (`` ` ``) anywhere. |
| **Zero Bengali Digits (`০–৯`)** | **PASS** | 0 Bengali digits across all 592 lines. |
| **LaTeX / HTML Tag Safety** | **PASS (1 Minor)** | Balanced `$...$`; only `<b>`, `<br>` tags used; `esc()` fields clean; `4.7` has `2 < 5` outside `$...$`. |
| **Zero Hints in `mixed_challenge`** | **PASS** | 0 `hint_bn` fields and 0 embedded hints in `M.1`–`M.4` & `M.C1`. |
| **MCQ Answer Keys & Tricks (48/48)** | **PASS** | All 44 Type MCQs + 4 Mixed MCQs have accurate `correct_option`, unique options, and valid `elimination_trick_bn`. |
| **Factual `[source]` Tags** | **PASS (2 Minor)** | All tags trace to verified entries in `harvested_sources.json` / `harvested_questions.json` (`NCTB 1.1/1.2`, `লৌহজং গার্লস পাইলট হাই স্কুল`, `স্যাট একাডেমি`, `চমক হাসান`, `অনুশীলন`). |
| **Verification Suite (`C7-V01`–`C7-V38`)** | **PASS** | 38/38 independent SymPy checks confirmed. |

**Overall Verdict:** **Conditional Pass — Needs Major Revisions** before final board-examiner sign-off (0 Critical, 8 Major, 7 Minor findings).

---

## Critical Findings

*None.* No wrong MCQ answer keys, no incorrect final numerical answers, no leaked Bengali digits, no hints in `mixed_challenge`, and no broken JSON/LaTeX syntax.

---

## Major Findings

1. **`2.S2` (Type 2 Short Question) — Mathematical Terminology Error (`ভাগফল` vs `ভাজক`)**
   - `teacher_solution_bn` states: `"$972 = 2^2 \\times 3^5$; জোড়াবিহীন 3 → ভাগফল 3 ($972/3 = 324 = 18^2$)।"`.
   - `3` is the **divisor (`ভাজক` / যে ক্ষুদ্রতম সংখ্যা দ্বারা ভাগ করতে হবে)**, **not** the quotient (`ভাগফল`, which is `324`). Confusing `ভাজক` and `ভাগফল` loses marks in board exams.

2. **`7.8` (Type 7 MCQ) — Off-Topic / Nonsensical Square-Root Reference**
   - `stem_bn`: `"কোন সংখ্যার 12 গুণ ও 1-এর যোগফল 25-এর সমান? (বর্গমূলের মাধ্যমে যাচাই) [অনুশীলন]"`, with solution `"$12x + 1 = 25 \\implies 12x = 24 \\implies x = 2$"`.
   - There is no square or square root anywhere in `$12x + 1 = 25$`; `(বর্গমূলের মাধ্যমে যাচাই)` is mathematically irrelevant, and linear equations do not belong in Class 7 Chapter 1. Replace with a genuine square-root word problem (e.g., Ex 1.2 #18–19 style).

3. **`1.S1` (Type 1 Short Question) — Ambiguous Bangla Question Stem**
   - `question_bn`: `"11 থেকে 15 পর্যন্ত পূর্ণবর্গ সংখ্যাগুলো লেখো।"`.
   - Literally reads as "Write the perfect squares between 11 and 15" (of which there are **none**, since `9 < 11` and `16 > 15`). Change to `"11 থেকে 15 পর্যন্ত সংখ্যাগুলোর বর্গ (পূর্ণবর্গ সংখ্যা) লেখো।"` to match the intended answer (`121, 144, 169, 196, 225`).

4. **`3.C1(ক)` & `7.C1(ক)` (Type 3 & Type 7 CQs, 2 marks each) — Imprecise Digit-Count Question on Non-Perfect Squares**
   - Both ask `"$N$ সংখ্যাটির বর্গমূলে কয়টি অঙ্ক থাকবে?"` for `N = 5605` and `N = 4005`.
   - Neither `5605` nor `4005` is a perfect square, so their square roots have infinitely many decimal digits. While the solutions carefully specify `"পূর্ণ অংশে 2টি অঙ্ক"`, the question stems must explicitly ask `"বর্গমূলের পূর্ণ (অখণ্ড) অংশে কয়টি অঙ্ক থাকবে?"`.

5. **`1.C1(খ)` (Type 1 CQ, 4 marks) — Skipped Steps & Non-Standard Class 7 Exponent Shortcut**
   - `teacher_solution_bn` writes only `"$625 = 5^4 \\implies \\sqrt{625} = 5^2 = 25$"` and `"$1024 = 2^{10} \\implies \\sqrt{1024} = 2^5 = 32$"`.
   - For 4 board marks in Class 7 Ch 1, students must show either prime-factorization ladder + pairing (`(5×5)×(5×5)`) or the division method (`ভাগ প্রক্রিয়া`); exponent laws (`5^4 -> 5^2`) skip the required Ch 1 steps.

6. **`4.C1(গ)` (Type 4 CQ, 4 marks) — Division Steps Completely Omitted**
   - Asks for 3-decimal-place approximate square root of `0.4`, but `teacher_solution_bn` writes `"$0.4 = 0.40\\,00\\,00\\,00$। ভাগ প্রক্রিয়ায়: $0.6324...$।"`.
   - Skipping all 4 long-division steps in a 4-mark Teacher Master solution leaves students without a model for full marks (board examiners deduct 2–3 marks if the division steps are absent).

7. **`6.C1(গ)` (Type 6 CQ, 4 marks) — Division Steps Completely Omitted**
   - Asks for 3-decimal-place approximate square root of `3`, but writes `"ভাগ প্রক্রিয়ায় $\\sqrt{3} = 1.73205...$।"` with zero division steps shown. Same 4-mark board deduction risk as `4.C1(গ)`.

8. **`M.C1(খ)` & `M.C1(গ)` (Mixed Challenge CQ, 4 marks each) — Missing Formulas and Calculation Steps**
   - `M.C1(খ)` jumps directly to `"এক বাহুর দৈর্ঘ্য = $\\sqrt{10.24} = 3.2$ মিটার"` without stating `বর্গের বাহু = √ক্ষেত্রফল`, `পরিসীমা = 4 × বাহু`, or showing how `√10.24 = 3.2` was computed (division method or using `(ক)`'s `256/25`).
   - `M.C1(গ)` jumps directly to `"$70^2 = 4900 < 5000 < 5041 = 71^2$"` without showing the long-division square root on `5000` to obtain `70`.

---

## Minor Findings

1. **`T1_SquareAndProperties` `visual_block` (`tree_diagram`)**: Root `sub_bn` states `"n একটি ধনাত্মক সংখ্যা"` instead of `"n একটি ধনাত্মক পূর্ণসংখ্যা"`, which is imprecise for the `"পূর্ণবর্গ হলে"` vs `"পূর্ণবর্গ না হলে"` split (e.g., `0.09` or `π`).
2. **`1.C1(গ)` (Type 1 CQ, 4 marks)**: Writes `"62500 = 6|25|00"` and `"102400 = 10|24|00"`, misusing `=` for digit-grouping notation; also should explicitly link `$\sqrt{62500} = \sqrt{625 \times 100} = 25 \times 10$` to `(খ)`.
3. **`2.C1(গ)` & `5.C1(খ)` (Type 2 & Type 5 CQs, 4 marks each)**: `2.C1(গ)` skips showing the factorization steps of `972` before `$2^2 \times 3^4 \times 3$`; `5.C1(খ)` omits stating `"(ক) হতে পাই"` and the formula `"বর্গাকার জমির এক বাহুর দৈর্ঘ্য = √ক্ষেত্রফল"`.
4. **`7.6` (Type 7 MCQ)**: Only item in the entire file with `"hint_bn"`, and it reveals the exact quotient (`"63² কত হয় তা হিসাব করে 4005 থেকে বিয়োগ করো।"`), spoiling a `hard` MCQ.
5. **`3.6` (Type 3 MCQ)**: Stem asks `"ভাগ প্রক্রিয়ায় √1024 কত?"` (an odd phrasing for an MCQ), and `elimination_trick_bn` (`"$30^2=900$, ঠিক পরেই 32!"`) skips mentioning that unit digit `4` rules out `31` and `33`.
6. **`1.5`, `7.6`, `7.C1` `[source]` tags**: `1.5` (6-digit square-root digit count) is tagged `[NCTB 1.2 আদলে]` but belongs to **Section 1.3** (`ভাগের সাহায্যে বর্গমূল`); `7.6` and `7.C1` (`4005 জন সৈন্য`) are tagged `[NCTB 1.1 আদলে]`, whereas soldier-arrangement problems are in **Ex 1.2** (#15, #24).
7. **`4.7` (`elimination_trick_bn`)**: `"3য় অঙ্ক 2 < 5!"` leaves `<` outside `$...$` math delimiters (inconsistent with `$7 \ge 5$` in `4.6` and `$2 < 5$` in `T4` `model_problem`, though `build_pdf.py`'s `safe_rich()` escapes it safely).
