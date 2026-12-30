# EGM Goldfish #1 — First-Time Student Audit Report

- **Target File:** `/home/antigravity/nctb-math-mastery-notebooks/chapters/class-07/ch-01-rational-irrational/verified/ch01_content.json`
- **Persona:** First-time Class 7 Bangladeshi student learning Chapter 1 (*মূলদ ও অমূলদ সংখ্যা*) without a teacher.
- **Scope:** Pedagogy, skipped steps, Bangla clarity / AI slop, literal markdown/backticks, hints/spoilers, visual blocks & cheat sheet, number recycling, and `[source]` tags (English digits `0–9` intentionally excluded per requirements).

---

## Summary Verdict

Formatting is clean (no literal backticks, no raw `**` markdown, no broken `$...$` delimiters, and every question carries a `[source]` tag). However, from a self-study Class 7 student's perspective, there are **critical** pedagogical gaps and errors: an off-topic AI-hallucinated MCQ (`7.8`), a mathematically false Bangla prompt (`1.S1`), division-method worked examples that skip the actual division steps (`T3.model_problem`, `T4.model_problem`), a spoiler MCQ hint (`7.6`), and heavy number recycling across examples, MCQs, CQs, and the Mixed Challenge.

---

## Critical Findings

1. **`7.8` — Off-topic AI-hallucinated MCQ (not a Chapter 1 / square-root problem)**
   - Stem asks: `"কোন সংখ্যার 12 গুণ ও 1-এর যোগফল 25-এর সমান? (বর্গমূলের মাধ্যমে যাচাই)"`.
   - Solution is `$12x + 1 = 25 \implies x = 2$`. Square roots play zero role here; `(বর্গমূলের মাধ্যমে যাচাই)` is nonsensical AI slop and will confuse a student looking for a square-root relation.
   - **Fix:** Replace `7.8` with a genuine square-root word problem (e.g., perimeter/area or rows/columns).

2. **`1.S1` — Mathematically incorrect Bangla phrasing**
   - Prompt reads: `"11 থেকে 15 পর্যন্ত পূর্ণবর্গ সংখ্যাগুলো লেখো।"` — Between 11 and 15 there are **no** perfect square numbers!
   - The `teacher_solution_bn` gives `$11^2=121, \dots, 15^2=225$`, meaning the intended question is `"11 থেকে 15 পর্যন্ত সংখ্যাগুলোর বর্গ নির্ণয় করো"`.
   - **Fix:** Change `"পূর্ণবর্গ সংখ্যাগুলো"` to `"সংখ্যাগুলোর বর্গ"`.

3. **`T3.model_problem` & `T4.model_problem` — Skipped division-method steps in core worked examples**
   - **`T3.model_problem` (`5605`):** Jumps straight to `"ভাগ প্রক্রিয়ায় 5605: $74^2 = 5476 < 5605 < 5625 = 75^2$ | ভাগফল 74 ও ভাগশেষ 129"` without showing a single step of the division method (`56 | 05`, `7² = 49`, remainder `7`, bring down `05`, `7×2 = 14`, `144×4 = 576`, remainder `129`).
   - **`T4.model_problem` (`√2`):** Explicitly asks `"ভাগ প্রক্রিয়ায় ... √2 (3 দশমিক স্থান পর্যন্ত আসন্ন মান) বের করো"`, then skips all division steps and prints `"$\sqrt{2} = 1.41421... \approx 1.414$"`. Also for `10.24`, skips where `6` in `62 × 2` came from (`3 × 2 = 6`).
   - A first-time student without a teacher cannot learn `ভাগ প্রক্রিয়া` if the worked examples omit the procedure.
   - **Fix:** Show full step-by-step division calculations (or a `sqrt_division_grid`) for both `5605` and `√2`.

4. **`T5` (entire section) — Title promises approximate roots, but zero examples or exercises cover them**
   - `T5.title_bn` states `"পূর্ণবর্গ ও সাধারণ/মিশ্র ভগ্নাংশের বর্গমূল (লঘিষ্ঠীকরণ ও আসন্ন মান)"`, yet **none** of `T5.concept_bullets_bn`, `T5.model_problem`, `T5.half_solved_bridge`, `5.1–5.5`, `5.S1–5.S3`, or `5.C1` teach or test non-square fractions / approximate values (e.g., `√(2/3)` or `√(1 1/2)` to 2 decimal places).
   - **Fix:** Either add a worked example and practice items for approximate square roots of non-square fractions, or remove `"ও আসন্ন মান"` from `T5.title_bn`.

5. **`7.6` — Spoiler `hint_bn` gives away the answer path**
   - `7.6` is the only MCQ with a `hint_bn` field, and it states `"63² কত হয় তা হিসাব করে 4005 থেকে বিয়োগ করো।"` — giving away `63` (the entire non-trivial step of finding `⌊√4005⌋`).
   - **Fix:** Remove the `63` spoiler (hint only to use the division method to find the remainder of `4005`).

---

## Major Findings

1. **Missing foundational concepts & premature syllabus jumps for a self-study Class 7 student**
   - **`T1.concept_bullets_bn`:** Never defines what **বর্গ** ($a^2 = a \times a$) or **বর্গমূল** ($\sqrt{\phantom{a}}$) means before using `4²`, `√1600`, and `√n`.
   - **`T1.visual_block`:** Placed in Type 1 before decimals/fractions/rational numbers are taught, it introduces `মূলদ সংখ্যা (p/q আকারে লেখা যায়)` and `অসীম অনাবৃত দশমিক` with no explanation. It also labels `n একটি ধনাত্মক সংখ্যা` instead of `ধনাত্মক পূর্ণসংখ্যা` (if $n = 2.25$, it is not a whole-number perfect square, yet $\sqrt{2.25} = 1.5$ is rational).
   - **`T2.model_problem`:** Title includes `"মৌলিক গুণনীয়কের সাহায্যে বর্গমূল"`, but the worked example only demonstrates finding the smallest multiplier/divisor for `147` (and skips showing how `147` is factored into `3 × 49`), without showing a worked example of finding the square root of a perfect square (needed for `2.S1`).
   - **`T3.concept_bullets_bn` & `T3.visual_block`:** Bullets only state subtraction/addition rules and never explain the division-method algorithm. The `sqrt_division_grid` for `√2304` prints `"ভাগফল: 48"` on row 1 (spoiling the second digit before step 2), omits the explicit subtraction `23 - 16 = 7`, and writes `"পাশে 8"` without explaining *how* the trial digit `8` is chosen.
   - **`T4.concept_bullets_bn`:** `"$k$ দশমিক স্থান পর্যন্ত চাইলে $(k+1)$-তম অঙ্ক দেখো: 0–4 হলে বাদ, 5–9 হলে $+1$ যোগ!"` — does not tell students they must first compute to $k+1$ decimal places (making $k+1$ pairs after the decimal point), and `$+1$ যোগ` is ambiguous (could be misread as adding 1 to the whole number rather than the $k$-th decimal digit).
   - **`T6.concept_bullets_bn` & `6.S1`:** Uses high-school set notation `$p,q\in\mathbb{Z}$`, which Class 7 students have not learned yet (`$p$ ও $q$ পূর্ণসংখ্যা` is the NCTB Class 7 phrasing). Also never defines `অসীম অনাবৃত দশমিক` or explains *how* to locate $\sqrt{2}, \sqrt{3}$ on a number line.
   - **`7.C2(খ)` & `M.4`:** Use Class 7 Chapter 5 algebraic identities `$(x+1)^2 = x^2 + 2x + 1$` and `$a^2 - b^2 = (a+b)(a-b)$` in Chapter 1 without a brief justification.

2. **Wrong or misleading math terminology in Bangla (`2.S2`, `2.3`, `T1.model_problem`, `1.C1`, `3.C1(ক)`, `7.C1(ক)`)**
   - **`2.S2` (`teacher_solution_bn`):** Writes `"জোড়াবিহীন 3 → ভাগফল 3 ($972/3 = 324 = 18^2$)"`. Here `3` is the **ভাজক** (divisor / নির্ণেয় সংখ্যা), whereas the `ভাগফল` (quotient) is `324`!
   - **`2.3` (`teacher_solution_bn`):** Writes `"$147 = 3 \times 7^2$ → গুণফল 3"` — `3` is the multiplier (`নির্ণেয় সংখ্যা`), not the `গুণফল` (which is `441`).
   - **`T1.model_problem`:** Asks `"হিসাব না করেই বলো"` (without calculating), then concludes `576` is a perfect square by citing `24² = 576` — contradicting the question and `T1.trap_alert_bn` (`6` at the end does not guarantee a perfect square without calculating).
   - **`1.C1(খ)` (`teacher_solution_bn`):** Uses index-halving (`$5^4 \implies 5^2$`, `$2^{10} \implies 2^5$`) before prime factorization (Type 2) or exponent laws are introduced.
   - **`3.C1(ক)` & `7.C1(ক)` (`teacher_solution_bn`):** Refer to digits of an integer's square root as `"পূর্ণ অংশে 2টি অঙ্ক"` (copied from decimal terminology when there is no fractional part).

3. **Spoiler `starter_bn` in `half_solved_bridge` items**
   - **`T1.half_solved_bridge`:** `starter_bn` already splits `2 | 89 | 00`, leaving the student only to count `3`.
   - **`T2.half_solved_bridge`:** `starter_bn` gives the full prime factorization `$2450 = 2 \times 5 \times 5 \times 7 \times 7$`, making `2` immediately obvious.
   - **`T3.half_solved_bridge`:** `starter_bn` hands over `$68^2 = 4624$` and writes `($4639 - 4624$)`, skipping all division-method practice.
   - **`T4.half_solved_bridge`:** `starter_bn` already pairs `00 | 81` and tells the student `"উত্তরে দশমিকের পর 2 ঘর!"`.
   - **`T7.half_solved_bridge`:** `starter_bn` already substitutes `47` into both formulas.

4. **Severe number & problem recycling across examples, bridges, MCQs, CQs, and Mixed Challenge**
   - `147`: `1.S2` → `T2.model_problem` → `2.3` (exact duplicate of `T2.model_problem`).
   - `2450` & `972`: `T2.half_solved_bridge` (`2450`) and `2.S2` (`972`) are **both** reused together in `2.C1`.
   - `5605`: `T3.model_problem` → `3.4` (exact duplicate) → `3.C1`.
   - `4639`: `T3.half_solved_bridge` → `3.3` (exact same problem).
   - `10.24` & `0.4`: `T4.model_problem` (`10.24`) → `4.4` → `4.C1(খ)` → `M.C1(ক),(খ)`; `T4.trap_alert_bn` (`0.4`) → `4.5` → `4.S3` → `4.C1(গ)`; `T4.half_solved_bridge` (`0.0081`) → `4.C1(ক)`.
   - `1 9/16` & `18/50` & `6 1/4`: `T5.model_problem` (`1 9/16`, `18/50`) → `5.2`, `5.3`, `M.2`; `5.5` (`6 1/4`) → `5.C1`.
   - `0, √3, √25`: `T6.visual_block` (`√3`, literally answering `6.3`) → `6.1` (`√3`), `6.2` (`0`, also answered in `T6.trap_alert_bn`), `6.3` (`√3`), `6.4` (`√25`) → `6.C1` (`0, √3, √25`).
   - `2025`: `T7.model_problem` → `7.4` (exact duplicate) → `M.1`.
   - `47`: `T7.half_solved_bridge` → `7.S2` → `7.C2` (all three use `47`).
   - `4005` & `5000`: `7.6` (`4005`) → `7.C1` (`4005`); `7.7` (`5000`) → `M.C1(গ)` (`5000`).
   - `625 / 62500` & `1024 / 102400`: `1.3` (`62500`) → `1.C1` (`625, 1024, 62500, 102400`) → `3.6` (`1024`) → `7.3` (`625`) → `7.S3` (`625`) → `7.C2(গ)` (`625`) → `M.1` (`625, 1024`).
   - `12`: `2.1` → `M.3`.

---

## Minor Findings

1. **`T1.concept_bullets_bn`:** Uses `"ফোঁটায় অঙ্কসংখ্যা"` without explaining what `ফোঁটা` means (marking pairs with dots from the right in NCTB), and `"অযুগ্ম অঙ্কসহ মোট দল"` — in Bangla, `অযুগ্ম অঙ্ক` is easily misread as "odd digits (1, 3, 5, 7)" rather than "an unpaired leftover digit".
2. **`T7.model_problem` (`2025`):** Explains `√2025 = 45` via an untaught mental squaring shortcut (`4×5 = 20, পাশে 25`) rather than prime factorization or division method.
3. **`T3.model_problem` (`answer_bn`), `3.S1`, `4.S2`, `4.C1(গ)`, `6.C1(খ),(গ)`:**
   - `T3.model_problem` answer `"ক্ষুদ্রতম যোগফল সংখ্যা 20"` is awkward phrasing (`"নির্ণেয় ক্ষুদ্রতম সংখ্যা 20"` is clearer).
   - `3.S1`, `4.S2`, `4.C1(গ)`, and `6.C1(খ),(গ)` compress or skip division-method steps in their `teacher_solution_bn`.
   - `3.C1(গ)` references `"(খ) হতে ভাগফল 74"`, though `3.C1(খ)` never explicitly states `"ভাগফল = 74"`.
   - `4.C1(ক)` (`0.0081`) is unrelated to `4.C1`'s stem (`10.24 এবং 0.4`).
   - `6.C1(খ)` already computes `√3 ≈ 1.732`, making `6.C1(গ)` (`√3`-এর 3 দশমিক স্থান পর্যন্ত আসন্ন মান) redundant.
4. **`prerequisite_bridge` QR links:** `T1, T2, T3, T4, T6, T7` all point to the exact same Drive file ID (`1a89sltqd1TAY0r2DAJn1WjCpQm85Qg4V`) despite different labels, and `T3`'s label mentions `"ও সহমৌলিক বেসিক"` (coprime numbers), which is irrelevant to Type 3.
5. **`cheat_sheet`:**
   - `টাইপ 6` entry states `মূলদ: p/q (q ≠ 0)` without noting `p, q পূর্ণসংখ্যা`.
   - `টাইপ 7` formula omits remainder/shortage word problems (`অবশিষ্ট থাকা` / `কম পড়া`).
   - `quick_values_bn` omits squares frequently used in the questions (`18²=324`, `21²=441`, `31²=961`, `33²=1089`, `35²=1225`, `63²=3969`, `64²=4096`, `70²=4900`, `71²=5041`, `74²=5476`, `75²=5625`).
6. **`T1.motivation_bn` & `mixed_challenge` `time_target`:** Only `T1` has `motivation_bn` (`T2–T7` omit it), and `mixed_challenge` items omit `time_target`.

---

## Clean Checks (No Issues Found)

- **Literal backticks / markdown / LaTeX syntax:** No literal `` ` `` or `**` markdown in student-facing fields; all `$...$` delimiters are balanced and no raw LaTeX commands appear outside math mode.
- **`[source]` tags:** Present on all worked examples, bridges, MCQs, short questions, and CQs.
