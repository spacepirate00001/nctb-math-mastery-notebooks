# EGM Goldfish #2 — NCTB Board Examiner Audit Report

- **Target File:** `chapters/class-06/ch-01-natural-numbers-fractions/verified/ch01_content.json`
- **Role:** NCTB Class 6 Mathematics Board Examiner (Zero Prior Memory)
- **Scope Checked:** 7 Types (`T1`–`T7`), 44 Type MCQs, 22 SQs, 9 Type CQs, `mixed_challenge` (4 MCQs, 1 CQ), `cheat_sheet`, `visual_block`s, and 36 `verification_suite` entries.

## Executive Summary & Checklist

| Audit Criterion | Status | Summary |
|---|---|---|
| Mathematical Accuracy | **PASS (with 1 wording flaw)** | All 48 MCQs, 22 SQs, 10 CQs, 7 model problems, 7 bridges, and 36 SymPy/Fraction checks compute to the exact right values. Only `T2.model_problem` has a question–answer scope mismatch. |
| MCQ `correct_option` & `elimination_trick_bn` | **PASS (1 minor precision issue)** | All 48 `correct_option` keys (`ক`–`ঘ`) are valid and mathematically verified; `4.5` uses `=` instead of `≈` in its decimal trick. |
| CQ Step Completeness (Board Marks) | **FAIL (1 Major, several Minor)** | `M.C1 (খ)` (4 marks) contains zero solution steps (answer-only). Several other 4-mark parts omit brief Bangla reasoning/statement lines. |
| Zero Bengali Digits (`0-9` only) | **PASS** | 0 Bengali digits (`০–৯`) found anywhere in `ch01_content.json`. |
| Zero Hints in `mixed_challenge` | **PASS** | No `hint_bn` fields or hint text in `mixed_challenge` (`M.1`–`M.4`, `M.C1`). |
| Factual `[source]` Tags | **PASS (minor imprecision)** | Source tags align with `harvested_sources.json` and `nctb_ch01_anchor.json`; `1.1` cites `[NCTB অনুশীলনী 1.1]` instead of `পাঠ 1.4` / `আদলে`. |
| JSON / LaTeX Rendering | **FAIL (2 Major backtick defects)** | Valid JSON and 0 KaTeX parse errors, but 2 strings contain literal Markdown backticks (`` ` ``) that `safe_rich()` does not strip. |

---

## Critical Findings
- **None.** No wrong MCQ `correct_option`, no wrong final answers, no Bengali digits, no hints in `mixed_challenge`, and no broken JSON or KaTeX syntax.

---

## Major Findings

1. **`M.C1` part `(খ)` (`mixed_challenge.cqs[0].parts[1]`, line 540) — Answer-Only Solution for a 4-Mark CQ:**
   - `teacher_solution_bn` is only `"গ.সা.গু. $= 6$, ল.সা.গু. $= 72$।"`, with **no derivation steps**.
   - Under Bangladeshi board/school marking rubrics, a 4-mark CQ part requires explicit prime factorization or short/Euclidean division for `12, 18, 24` to derive HCF (`6`, 2 marks) and LCM (`72`, 2 marks). Answer-only would receive at most 1/4 marks.

2. **`2.C1` stem (`types[1].cqs[0].stem_bn`, line 174) — Contradictory Number Count in Stem:**
   - Reads `"তিনটি সংখ্যা হলো 234, 1542 এবং 27 ও 40।"` ("Three numbers are..."), while actually listing **four** numbers (`234, 1542, 27, 40`). Should be corrected to `"চারটি সংখ্যা"` or phrased as `"234, 1542 এবং অপর এক জোড়া সংখ্যা 27 ও 40"`.

3. **`T2_Primes_Coprimes_Divisibility.trigger_clue_bn` (line 133) & `T5_Fraction_MulDiv_BODMAS.concept_bullets_bn[0]` (line 349) — Literal Markdown Backticks:**
   - Line 133 uses `` (`*`) ``; line 349 uses `` (`( )`, `{ }`, `[ ]`) ``.
   - Because `scripts/build_pdf.py` (`safe_rich`) only handles `<b>`, `<i>`, `<br>` and KaTeX `$...$`, literal backticks render verbatim in the PDF. Replace with `$*$` (or plain `*`) and `$( )$, $\{ \}$, $[ ]$` (or plain `( ), { }, [ ]`).

4. **`T2` `model_problem` (`types[1].model_problem`, lines 141–147) — Question–Answer Wording Mismatch:**
   - `question_bn` asks: `"...কোন ক্ষুদ্রতম অঙ্ক বসালে সংখ্যাটি 3 এবং 9 দ্বারা বিভাজ্য হবে?"` ("divisible by 3 **and** 9"), whose unique answer is `7` (`4512` is not divisible by 9).
   - However, `answer_bn` gives two answers: `"3 দ্বারা বিভাজ্য: 1; এবং 3 ও 9 উভয় দ্বারা বিভাজ্য: 7।"`. Change `question_bn` to `"যথাক্রমে 3 দ্বারা এবং 9 দ্বারা বিভাজ্য হবে?"` or keep `answer_bn` strictly as `7`.

---

## Minor Findings

1. **Above-Grade Notation in Class 6 (`2.S3`, `3.S1`, `3.C1`, `3.C2`, `6.C1`, `7.C2`):**
   - `2.S3` (line 167), `3.S1` (line 228), `3.C1 (ক)/(খ)` (lines 239–240), and `3.C2 (গ)` (line 252) use exponential powers ($2^4, 3^2$) before exponents are taught in NCTB Class 7. Expanded factors ($2 \times 2 \times 2 \times 2 \times 3$) or Euclidean/short division (`ইউক্লিডীয় / সংক্ষিপ্ত পদ্ধতি`) match Class 6 textbook style better.
   - `3.C1 (গ)` (line 241) uses `$\lfloor 300 \div 72 \rfloor = 4$`. Floor brackets are non-standard for Class 6; write `300 ÷ 72` এর পূর্ণ ভাগফল `4` (ভাগশেষ `12`).
   - Solutions in `3.5`, `3.6`, `3.7`, `3.S3`, `3.C1`, `4.1`–`6.C1`, `7.C2` use English `\text{gcd}` / `\text{lcm}` inside Bangla prose; Bangla `গ.সা.গু.` / `ল.সা.গু.` is preferred for Bangla-medium exams.

2. **Minor CQ Statement Brevity & Unreduced Formula Caveat (`3.C2`, `4.C1`, `5.C1`, `6.C1`, `7.C1`, `7.C2`, `T6`):**
   - `3.C2 (গ)` (4 marks, line 252), `4.C1 (খ)` (4 marks, line 329), `5.C1 (খ)` (4 marks, line 387), `6.C1 (খ)` (4 marks, line 445), and `7.C1 (ক)/(খ)` (lines 506–507) are mathematically correct but omit standard Bangla introductory/reasoning lines (`দেওয়া আছে...`, `১ কেজি চালের দাম...`, why remainders are subtracted first).
   - `T6.concept_bullets_bn` (lines 407–408) states the fraction HCF/LCM formulas without noting that fractions must first be in **lowest form (`লঘিষ্ঠ আকার`)**.
   - `7.C2 (খ)` (line 518) converts `0.6, 0.9` to `6/10, 9/10` ("সমান হর করে") and applies `\text{gcd}(6,9)/\text{lcm}(10,10)` to unreduced `6/10` (instead of `3/5, 9/10` from `(ক)`). While numerically valid when both share denominator `10`, it risks teaching students to apply the general fraction HCF/LCM formula to unreduced fractions.

3. **MCQ `elimination_trick_bn` & `hint_bn` Precision (`4.5`, `7.7`):**
   - `4.5` (line 314): `"$2.33 - 1.5 = 0.83 = 5/6$!"` uses exact `=` for a rounded decimal (`0.83 ≠ 5/6`). Use `≈` or exact fraction splitting (`$1 + \frac{1}{3} - \frac{1}{2} = \frac{5}{6}$`).
   - `7.7` (line 491): `hint_bn` says `"10 দিয়ে গুণ করে পূর্ণসংখ্যায় নিয়ে ল.সা.গু. করো।"` without reminding the student to divide the result back by `10`.

4. **`[source]` Precision, Intra-Type Overlap, & Layout Details:**
   - `1.1` (line 92) is tagged `[NCTB অনুশীলনী 1.1]`, though `"1 মিলিয়ন সমান কত লক্ষ?"` is a textbook lesson fact (পাঠ 1.4) / guide MCQ rather than one of Ex 1.1's 7 questions; `[NCTB পাঠ 1.4 / 1.1 আদলে]` is more accurate. Similarly `1.4` and `3.5` use `[ক্যাডেট মডেল টেস্ট]` without `আদলে`.
   - Several items duplicate numbers from their own Type's `model_problem` or `half_solved_bridge` (`4.3` vs `T4` bridge, `4.4` vs `T4` model, `5.5` vs `T5` bridge, `7.4`/`7.5` vs `T7` model, `7.C2 (খ)` vs `7.6`/`7.7`).
   - `T4.visual_block.caption_bn` (`1/4 < 1/2 < 3/4`, line 291) and `4.3` `elimination_trick_bn` (`45 > 42`, line 312) use bare ASCII `<` / `>` outside `$...$`; `safe_rich()` escapes them safely, but `$...$` is cleaner.
   - `T1`, `T2`, `T3`, `T4`, `T7` item counts are slightly below `scored/ch01_scored_matrix.json` targets (e.g., `T3`/`T7` have 8 MCQs & 3 SQs vs target 10 & 5; `T1`/`T2`/`T4` have 1 CQ vs target 2).
