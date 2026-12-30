# EGM Goldfish #1 — First-Time Student Audit Report

- **Target File:** `/home/antigravity/nctb-math-mastery-notebooks/chapters/class-10/ch-01-real-numbers-ssc-pack/verified/ch01_content.json`
- **Auditor Persona:** Bangladeshi Class 10 SSC candidate revising Chapter 1 (Real Numbers) independently at home (zero prior memory).
- **Policy Note:** ASCII digits (`0–9`) are an explicit project requirement and were NOT flagged.

---

## Executive Summary
Overall, the 6-type structure (`T1`–`T6`), Bangla motivation tone, and step-by-step worked examples are engaging and well-aligned with SSC traps. However, from a self-studying student's perspective, there are **2 Critical** and **6 Major** issues that would either confuse me mathematically, leave me stuck on skipped steps, or prevent genuine practice because numbers are heavily recycled and spoiled right on the same page.

---

## Critical Findings

1. **Broken arithmetic & backwards borrowing note in `T3` `repeating_column_grid` (`types[2].visual_block`, `T3_ComplexRepeatingDecimals`)**
   - In `2.05̇ − 0.87̇`, the result row shows `"non_rep": "1 . 1", "rep": "7", "extra": "7 7"`. Subtracting the displayed digits `2.0555 − 0.8777` column-by-column gives **`1.1778`** (rightmost digit `8`, not `7`), and no `−1` borrow indicator is shown.
   - `arrow_note_bn` reads: *"অতিরিক্ত ঘরে 5 < 7 হওয়ায় বামে থেকে ধার (−1) এসে 15−7 = 8 না হয়ে ডানেও ধার চলবে → সঠিক আবৃত্ত ফল 1.17̇ (= 53/45)!"* — Saying borrowing moves right (*"ডানেও ধার চলবে"*) and claiming `15−7 = 8` doesn't happen because of a borrow from the *left* is contradictory and incomprehensible to a student doing column subtraction.

2. **Severe question/number recycling across worked examples, bridges, MCQs, Short Questions, CQs, and Mixed Challenge**
   - **T1 (`T1_BoardTrapClassification`):**
     - MCQ `1.4` (`[দিনাজপুর বোর্ড 2025 MCQ #1]`) is an **exact word-for-word, option-for-option duplicate** of `T1.model_problem`.
     - MCQ `1.6` (`√(5/80)`, `[সিলেট বোর্ড 2024]`) is an **exact duplicate** of `T1.half_solved_bridge`.
     - `0.69̇` is reused across `T1.trigger_clue_bn`, `T1.concept_bullets_bn`, `1.1`, `1.S1`, `1.C1`, `M.1`, `M.C1`, and `cheat_sheet`.
     - `√32/√64` and `∛8/∛27` in `1.3` are recycled directly in `1.S2`.
   - **T3 (`T3_ComplexRepeatingDecimals`):**
     - MCQ `3.3` (`0.27̇ ÷ 0.5̇`) is an **exact duplicate** of `T3.half_solved_bridge`.
     - `2.42̇ ÷ 12.1̇` from `T3.model_problem` is recycled in `3.S3`, and `0.3̇ × 0.62̇` in `3.6` is recycled in `3.C1 (খ)`.
   - **T4 (`T4_MultiConstraintBetweenNumbers`):**
     - MCQ `4.1` (between `1/√2` and `√2`, answer `1.1`) duplicates `T4.model_problem` and `T4.visual_block`.
     - Every item in T4 reuses only three pairs (`1/√2 & √2`, `√5 & √7`, `1/√3 & √3`), e.g., `4.S1`, `4.S2`, and `4.C1` all use `1/√3` & `√3`.
   - **T6 (`T6_SqrtApproxAndCalculatorHacks`):**
     - Virtually no fresh square-root practice problems exist: `6.1` (`√13`) duplicates `T6.visual_block`; `6.4` and `6.C1 (গ)` (`5.127̇46̇`) duplicate `T6.model_problem`; `6.5` and `6.C1 (খ)` (`1.34̇`) duplicate `T6.half_solved_bridge`; `6.2` and `6.S2` both use `√29`; and `6.3` (`12–14` fours for `2.34̇`) directly tests the literal `2.344444444444` string printed in `T6.concept_bullets_bn`.
   - **Mixed Challenge (`M.1`–`M.4`, `M.C1`):**
     - Every item recycles exact numbers from earlier types (`0.69̇` in `M.1` & `M.C1`, `7+4√3` in `M.2`, `n² mod 8` in `M.3` & `M.C1`, `5.127̇46̇` & `1.34̇` in `M.4`, `P = 3+2√2` in `M.C1`).

---

## Major Findings

1. **Undefined variable `u` & skipped intermediate cube step in `2.C1 (খ)` (and unaddressed `x > 1` condition in `2.C1 (ক, খ)`, `2.S2`)**
   - In `2.C1 (খ)` `teacher_solution_bn`: jumps straight to `"ঘন সূত্র: u^3 + 3u = 4^3 + 3(4)"` without defining `u = √x - 1/√x` or showing `(√x)³ - (1/√x)³ = x√x - 1/(x√x)`.
   - The stem only gives `x > 0` (which allows `0 < x < 1`, where `x - 1/x = -8√5` and `√x - 1/√x = -4`), yet `2.C1 (ক)`, `2.C1 (খ)`, and `2.S2` silently discard the negative root without explanation.

2. **Insufficient decimal pairs in `T6.half_solved_bridge` (`starter_bn`)**
   - The question asks for `√1.34̇` rounded to **3 decimal places** (`3 দশমিক স্থান পর্যন্ত আসন্ন মান`), which requires finding the **4th decimal digit** (i.e., **4 pairs / 8 decimal digits**: `1.34 44 44 44`). However, `starter_bn` instructs *"আগে বিস্তৃত করো: 1.34 44 44..."* (only 3 pairs = 6 digits), which stops at 3 decimal places (`1.159`) and fails to give the 4th digit (`5`) needed to round to `1.160`.

3. **Spoiler hints & answer leaks across sections**
   - **`T1.trap_alert_bn`** explicitly explains why `0.21` is a proper fraction (`প্রকৃত ভগ্নাংশ`), spoiling statement `(ii)` of MCQ `1.5`.
   - **`T3.trap_alert_bn`** warns that `2.34̇` has denominator `90` (not `900`), spoiling MCQ `3.2` (whose main distractor is `211/900`).
   - **`T4.concept_bullets_bn[1]`** gives `"যেমন 1.1"`, the exact answer to `T4.model_problem` and MCQ `4.1`.
   - **`T2.half_solved_bridge.starter_bn`** completely solves the algebraic core (`P = (√2+1)² => √P - 1 = √2`), leaving only the boilerplate contradiction step.
   - **`cheat_sheet.quick_values_bn`** prints exact answers to practice items (`√13 ≈ 3.6056` = `6.1`; `√29 ≈ 5.39` = `6.2`, `6.S2`; `0.69̇ = 7/10` = `1.1`, `1.S1`; `2.34̇ = 211/90` = `3.2`). If rendered in the Student Edition, it leaks practice answers directly.

4. **Misleading `elimination_trick_bn` in MCQ `2.4`**
   - For `P = 3 + 2√2`, finding `P³ - 1/P³ = 140√2`, `elimination_trick_bn` says *"আসন্ন মান ≈ 197.99!"*. Because distractor **(ক) is `198`**, a student who uses `197.99` without also computing `140 × 1.414 ≈ 197.96` is easily tricked into picking `198` instead of `140√2`!

5. **Untaught concept prerequisite in `T1` (`T1_BoardTrapClassification`)**
   - `1.10`, `1.S4`, and `1.C1 (খ)` all require the rule for distinguishing **terminating vs. repeating decimals** from a reduced fraction's denominator (`2^a × 5^b` vs. other prime factors like `3`), yet `T1.concept_bullets_bn` and `T1.model_problem` never introduce or explain this rule.

6. **Skipped proof explanations & `math_bn` / `rule_bn` mixing in `T2`, `T3`, and `T6`**
   - **`T2.model_problem` Steps 3–4:** Step 3 places the next algebraic assumption (`ধরি √5 = p/q...`) inside `rule_bn` instead of `math_bn`. Step 4 jumps straight to `p²/q = 5q` without showing `5 = p²/q²` and without explaining *why* `p²/q` cannot simplify to an integer (`p, q` coprime `=> p², q` share no factor `> 1`, and `q > 1`). The same key step is compressed/skipped in `1.C1 (গ)`, `2.C1 (গ)`, `2.C2 (খ)`, `4.C1 (গ)`, and `M.C1 (খ)`.
   - **`T3.model_problem` Steps 3–4:** Places key calculations (`p × y = 101` in Step 3; `4√529 = 92` in Step 4) inside `rule_bn` instead of `math_bn`.
   - **`T6.visual_block` (`sqrt_division_grid` for `√13`) & `T6.model_problem`:** The grid does not explain how `66`, `720`, `7205`, `72105` come from doubling the current quotient (`3×2=6`, `36×2=72`, etc.), and cuts off abruptly at `72105 × 5 = 360525` without the final subtraction (`36975`). In `T6.model_problem`, 3 division steps are jammed into single lines of `math_bn`, and phrasing like `(বাকি 112)` omits that `1` was the remainder and `12` was brought down.

---

## Minor Findings

1. **Misplaced & miscalibrated MCQ `2.7`:** `$n = 2x - 1$ ও $x = 3$ হলে $\sqrt{n}$ কী?` is placed in Type 2 (Compound Surds) and tagged `"difficulty": "hard"`, `"time_target": "50s"`, despite being a 5-second substitution problem belonging in Type 1 or Type 5.
2. **Unrequested rounding in `3.S2` & skipped factor in `3.C1 (গ)`:** `3.S2` asks to simplify (`সরল করো`) and gives `2825/306 ≈ 9.232` instead of an exact mixed fraction (`9 71/306`) or explaining why it was rounded. `3.C1 (গ)` equates `450179/99900 = 12167/2700` without noting cancellation by `37`.
3. **Generic placeholder `[source]` tags on 23 items:** While every item has trailing brackets, many use vague labels instead of specific board/school/textbook/guide names: `1.9` (`[বোর্ড চ্যালেঞ্জার]`), `1.10` (`[বোর্ড অনুশীলন]`), `1.S3` (`[বোর্ড আদলে]`), `1.S4` (`[SSC রিভিশন]`), `2.2`/`2.5`/`2.S1` (`[টেস্ট পেপার]`), `2.S3` (`[বোর্ড অনুশীলন]`), `3.4`/`5.5` (`[বোর্ড MCQ]`), `4.4` (`[বোর্ড ধারণা]`), `5.3` (`[ক্যাডেট আদলে]`), `5.7`/`6.2`/`6.S1`/`6.S2` (`[অনুশীলন]`), `6.1` (`[বোর্ড অনুশীলন]`), `M.1`–`M.4` (`[মিশ্র অনুশীলন]`), `M.C1` (`[SSC মিক্সড মাস্টার CQ]`), `T5.half_solved_bridge` (`[ক্যাডেট/বোর্ড প্রমাণ]`).
4. **Formatting & KaTeX/Unicode inconsistencies:**
   - `T1.trigger_clue_bn` uses `<code>0.69̇</code>` (monospace combining dot often misaligns in PDFs) while the rest of T1 uses `$0.6\dot{9}$`; `T1.motivation_bn`, `T3.visual_block`, and `cheat_sheet.quick_values_bn` also use plain Unicode combining dots (`0.69̇`, `2.05̇`, `1.17̇`, `2.34̇`).
   - `2.5` `elimination_trick_bn` writes `2√6` in plain Unicode instead of `$2\sqrt{6}$`; `1.S2` uses inline `/` instead of `\frac`; `2.S2` writes `$(x-1/x)^2 = 320 \implies 8\sqrt{5}$` (sloppy implication notation).
5. **Minor Bangla phrasing & clarity:**
   - `5.6` uses *"সর্বোচ্চ নিশ্চিতভাবে কত দ্বারা বিভাজ্য?"* (slightly unnatural; *"সর্বদা কোন বৃহত্তম সংখ্যা দ্বারা বিভাজ্য?"* reads cleaner).
   - `5.C1 (গ)` says *"সংখ্যা দুটিকে (p ও p+1) 2 দিয়ে গুণ করে"* — slightly ambiguous (could be misread as multiplying their product once by 2 rather than each number by 2).
   - `T6.concept_bullets_bn[1]` says *"লিখে = চাপলে ও S⇔D দিলেই"* (awkward conjunction; also older fx-100MS/570MS students use `a b/c` rather than `S⇔D`).
   - `1.8` `elimination_trick_bn` (*"পৌনঃপুনিক 9 মানেই পরবর্তী ঘরে +1!"*) could mislead students if applied to multi-digit cycles like `0.9̇1̇` instead of trailing `.9̇`.
   - `4.2` stem omits *"3 দশমিক স্থান পর্যন্ত"*, and `T4.visual_block` (`number_line`) omits the irrational example `1.010010001...` from `T4.model_problem` while placing ticks `1.0`/`1.1` and `1.414`/`1.5` very close together.
