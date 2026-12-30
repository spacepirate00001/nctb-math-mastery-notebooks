# EGM Goldfish #1 Review — First-Time Class 6 Student Auditor

- **Target File:** `chapters/class-06/ch-01-natural-numbers-fractions/verified/ch01_content.json`
- **Persona:** Average Bangladeshi Class 6 student learning Chapter 1 (*স্বাভাবিক সংখ্যা ও ভগ্নাংশ*) at home without a teacher.
- **Audit Scope:** Skipped steps, clarity of Bangla phrasing & AI slop, Bengali digits (`০–৯`), visual blocks & cheat sheet, spoiler hints, and `[source]` tags.

---

## Critical Findings

1. **C1 — Zero Bengali Digits (`০–৯`) Across the Entire File (`global` / all `*_bn` fields)**
   - Every single number in Bangla prose, labels, and math uses ASCII digits (`0–9`), including hybrid Class-6-unfriendly forms like `6ষ্ঠ শ্রেণি` (`class_label_bn`), `অধ্যায় 1` (`chapter_title_bn`), `টাইপ 1`–`টাইপ 7`, `2য় স্থানে` (`T1`), `9টি` (`2.C1`), `500 টাকার নোট` (`7.C1`), and `1 মিনিট 12 সেকেন্ড` (`3.C1`).
   - Unless the downstream PDF renderer automatically converts every digit in both prose and KaTeX math to `০–৯`, a Class 6 Bangla-medium student will see English digits everywhere.

2. **C2 — Question vs. Answer Contradiction & Missing Core Definitions in Type 2 (`T2_Primes_Coprimes_Divisibility`)**
   - **`T2` `model_problem`:** The question asks for *"কোন ক্ষুদ্রতম অঙ্ক বসালে সংখ্যাটি 3 এবং 9 দ্বারা বিভাজ্য হবে?"* (one condition: divisible by **both** 3 and 9, whose only answer is `7`), yet `answer_bn` outputs two answers (*"3 দ্বারা বিভাজ্য: 1; এবং 3 ও 9 উভয় দ্বারা বিভাজ্য: 7"*). A self-studying student will be confused why `1` is listed when `4512` is not divisible by `9`.
   - **`T2` `concept_bullets_bn`:** Completely omits what **মৌলিক সংখ্যা** (prime), **যৌগিক সংখ্যা** (composite), and **`1` (neither)** mean, even though `2.1`, `2.2`, `2.S1`, and `2.C1(ক)` immediately test them.

3. **C3 — Unexplained Higher-Class / University Notation & Skipped Working (`T2`, `T3`, `T6`, `T7`, `M.3`, `M.C1`)**
   - **`T3` `model_problem` (Steps 1–2) & `2.S3`, `3.S1`, `3.C1(ক–খ)`, `3.C2(গ)`:** Uses exponent notation (`2^2 \times 3`, `2^4`, `3^2`) and the phrase *"সর্বোচ্চ ঘাত"* without showing the short-division / factor-tree steps or explaining what an exponent (`ঘাত`) is. Class 6 NCTB Ch 1 uses expanded prime products (`2 × 2 × 3`) or Euclidean/short division (`ইউক্লিডীয়/সংক্ষিপ্ত পদ্ধতি`), not index laws.
   - **`3.C1(গ)` (`teacher_solution_bn`):** Uses floor brackets `\lfloor 300 \div 72 \rfloor = 4`, which is completely unknown to Class 6 students (should be simple division with quotient/remainder).
   - **`3.5`, `3.6`, `3.7`, `T6` (`model_problem`, `half_solved_bridge`, `6.2`–`6.5`, `6.S2`, `6.C1`), `7.C2(খ)`, `M.3`:** Uses unexplained English abbreviations `\text{gcd}(...)` and `\text{lcm}(...)` instead of বাংলা `গ.সা.গু.` and `ল.সা.গু.`. A student encountering `\text{gcd}(3,9)` inside `T6` `half_solved_bridge` `starter_bn` will not know what `gcd` or `lcm` means.
   - **`M.C1(খ)` (`teacher_solution_bn`):** For a 4-mark CQ, skips **all** solution steps and prints only `"গ.সা.গু. = 6, ল.সা.গু. = 72।"`.

---

## Major Findings

1. **M1 — Missing Concept Explanations Before Practice (`T3`, `T4`, `T5`, `T7`)**
   - **`T3` `concept_bullets_bn`:** Never teaches *how* to actually find গ.সা.গু. or ল.সা.গু. (jumps straight to `গুণফল = গ.সা.গু. × ল.সা.গু.` and remainder tricks).
   - **`T4` `concept_bullets_bn`:** Never explains **প্রকৃত, অপ্রকৃত, ও মিশ্র ভগ্নাংশ** conversion (e.g., `2 1/3 -> 7/3` and `25/6 -> 4 1/6`) or **লঘিষ্ঠ আকার**, yet immediately tests them in `4.5`, `4.S1`, and `4.S2`.
   - **`T5` `concept_bullets_bn`:** Never states that **`'এর'` means multiplication (`×`)** (only assumes it in `half_solved_bridge`), never defines **বিপরীত ভগ্নাংশ** (tested in `5.1`), and never expands what **`BODMAS`** stands for (only `B = Bracket` appears hidden in `5.4`'s trick).
   - **`T7` `concept_bullets_bn`:** Completely omits the rule for **দশমিকের ভাগ** (decimal division) and **decimal-to-fraction conversion** (`1.5 = 15/10`), though both are tested in `model_problem` (ii), `7.3`, `7.4`, `7.S2`, and `7.C2(ক)`.

2. **M2 — Skipped Intermediate Steps in Worked Examples & Solutions (`T1`, `T5`, `T7`, `7.C1`)**
   - **`T1` `model_problem`:** Uses a 5-digit number (`30,579`) whose দেশীয় and আন্তর্জাতিক comma placement and word forms are identical, so a first-time student never sees an example where the two systems actually differ (`লক্ষ` vs `মিলিয়ন`) before facing `50,00,000` in `half_solved_bridge`.
   - **`T5` `model_problem`:** Step 1 skips showing the common denominator for `1/2 + 1/4 = 3/4`; Step 2 skips flipping the divisor (`3/4 ÷ 3/4 = 3/4 × 4/3 = 1`).
   - **`T7` `model_problem`:** Step (i) doesn't explain why trailing zeros vanish (`0.100 = 0.1`); Step (ii) doesn't explain *why* `100` was chosen (2 decimal places in `0.12`) or how `3.6 × 100 = 360`.
   - **`7.C1(খ)`:** Jumps from `60.50` to `605/10` without showing `60.50 = 60.5`, which looks like a missing zero to a beginner.
   - **`7.C2(খ)`:** Ignores `A = 3/5` that the student just computed in part `(ক)` and reverts to `6/10` without explanation.

3. **M3 — Broken / Disconnected Stems & Mismatched Bridge (`T1`, `2.C1`, `3.C2`, `6.4`)**
   - **`T1` `prerequisite_bridge`:** Label reads *"প্রাথমিক ভগ্নাংশ ও দশমিকের ভিত্তি ঝালাই করো"* inside Type 1 (Natural Numbers & Place Value, which has no fractions/decimals). Furthermore, all 7 types (`T1`–`T7`) point to the exact same Drive URL.
   - **`2.C1` stem:** Claims *"তিনটি সংখ্যা হলো 234, 1542 এবং 27 ও 40"* — that is **four** numbers, not three.
   - **`3.C2(গ)`:** Asks *"কোন বৃহত্তম সংখ্যা দ্বারা 27 ও 40 কে ভাগ করলে যথাক্রমে 3 ও 4 অবশিষ্ট থাকবে?"* — completely unrelated to the stem (`গ.সা.গু. 6, ল.সা.গু. 72, একটি সংখ্যা 18`).
   - **`6.4` stem:** `"গুণফল যাচাই: 2/9 × 4/3 = ?"` has no standalone meaning without assuming the student remembers `6.2` and `6.3`.

4. **M4 — Heavy Recycling of Exact Worked-Example Numbers in Practice Items (`T2`–`T7`)**
   - A student practicing gets minimal fresh drills because MCQs/SQs repeat the exact numbers just solved above:
     - `T2`: `2.4` repeats `(16, 25)` from `half_solved_bridge`.
     - `T3`: `model_problem`, `3.S3`, and `3.C1(গ)` all repeat `12, 18, 24` with remainder `5` (`77`).
     - `T4`: `4.4` repeats `model_problem`; `4.3` repeats `half_solved_bridge`.
     - `T5`: `5.S3` repeats `model_problem`; `5.5` repeats `half_solved_bridge`.
     - `T6`: `6.2`, `6.3`, `6.4` repeat `(2/3, 4/9)` from `model_problem`; `6.S2`, `6.S3`, `6.C1` repeat `(3/4, 9/10)` from `half_solved_bridge`.
     - `T7`: `7.4` & `7.5` repeat `model_problem`; `7.8` repeats `half_solved_bridge`; `7.6`, `7.7`, `7.C2` all repeat `(0.6, 0.9)`.

5. **M5 — Spoiler / Misleading Hints & Over-Solved Bridges (`2.5`, `7.7`, `T1`, `T2`, `T5`)**
   - **`2.5` `hint_bn`:** *"অঙ্কগুলোর যোগফল বের করে 18-এর সাথে তুলনা করো"* spoils the exact target multiple (`18`), reducing the problem to `18 - 12`.
   - **`7.7` `hint_bn`:** *"10 দিয়ে গুণ করে পূর্ণসংখ্যায় নিয়ে ল.সা.গু. করো"* omits dividing back by `10` at the end, which misleads a student into getting `18` instead of `1.8`.
   - **`T1`, `T2`, `T5` `half_solved_bridge` `starter_bn`:** `T1` already converts to `5,000,000` (giving away the `5`); `T2` lists both complete factor sets using Class 8+ set braces `{1, 2, 4, 8, 16}` and `{1, 5, 25}`; `T5` already computes `2/3 × 3/4 = 1/2`, leaving only `1/2 ÷ 1/2`.

---

## Minor Findings

1. **m1 — Confusing Visual Block (`T1`) & Incomplete Cheat Sheet (`cheat_sheet`)**
   - **`T1` `visual_block`:** Places the full-chapter overview tree inside Type 1 before primes/fractions are introduced, and labels `1` as `"নয় মৌলিক/যৌগিক"` — `"নয়"` looks like the digit `9` in Bangla; `"মৌলিক বা যৌগিক কোনোটিই নয়"` is unambiguous.
   - **`cheat_sheet`:** Combines Types 4 & 5 into one card, omits the fraction division rule (`উল্টে গুণ`), omits `2` & `5` divisibility rules, and leaves `BODMAS` unexpanded.

2. **m2 — Awkward Bangla Phrasing, AI Slop & Formatting Artifacts**
   - **Literal markdown backticks** in JSON strings: `` `*` `` (`T2` `trigger_clue_bn`) and `` `( )`, `{ }`, `[ ]` `` (`T5` `concept_bullets_bn`).
   - **Inconsistent blank symbol in `T2`:** `\square` in `model_problem` (`45\square 2`) vs. `*` in `2.5` (`35*4`).
   - **Untaught symbols/terms for Class 6:** Algebraic `$r$` (`T3` `concept_bullets_bn`), `\implies` / `\neq` (`2.S3`, `3.S1`), and `2.33 - 1.5 = 0.83` repeating-decimal shortcut (`4.5` `elimination_trick_bn`).
   - **English/mixed labels:** `"Priority 1/2/3"` (`selected_tutors`), `"Class 6 Ch 1"` (`mixed_challenge.title_bn`), `"অধ্যায় মিক্সড মাস্টার CQ"` (`M.C1`), and awkward parenthetical `"১/২ অংশ (পূর্ণ অংশের)"` (`5.C1`).
   - **Minor inconsistencies:** `T1` `concept_bullets_bn` doesn't note that `হাজার+অযুত` and `লক্ষ+নিযুত` are read in pairs; `6.S2` converts `9/2 = 4 1/2` while `6.C1(খ)` leaves `9/2`; `M.1`–`M.4` and `M.C1` lack `time_target` fields.

3. **m3 — `[source]` Tag Quality (`7.6`, `7.7`, `7.S3`, `7.C2`, `M.1`–`M.4`, `M.C1`)**
   - All items have `[...]` tags (none are missing), **but** `[BD Math Ex 1.6 আদলে]` (`7.6`, `7.7`, `7.S3`, `7.C2`) reads like an unnatural generic/AI tag, and `[মিশ্র অনুশীলন]` / `[অধ্যায় মিক্সড মাস্টার CQ]` / `[ক্যাডেট আদলে]` lack specific school/test-paper attributions.
