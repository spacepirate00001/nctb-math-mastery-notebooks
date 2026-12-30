# EGM Goldfish #1 Audit Report — First-Time Class 6 Student Perspective

- **Target:** `chapters/class-06/ch-02-ratio-percentage/verified/ch02_content.json`
- **Persona:** Weak / First-Time Class 6 Bangladeshi Student (zero prior project context)
- **Rule Check:** English ASCII digits (`0-9`) in Bangla prose/math are mandatory — **not flagged**.
- **Summary Counts:** **CRITICAL: 0** | **MAJOR: 9** | **MINOR: 15**

> Overall impression: The chapter is well-structured, friendly in tone, and **all mathematical answers and solutions checked out accurately** with **no hint leaks in `mixed_challenge`**. However, there is a stark MCQ option bias (`ঘ` is correct only 1 time in 50), several exact duplicate/leaked problems right below worked examples, a few abrupt step skips for weak students, and one logically awkward CQ stem (`5.C2`).

---

## CRITICAL (0)

None found. All equations, conversions, ratio simplifications, option keys, and `mixed_challenge` hint-freedom checks passed.

---

## MAJOR (9)

### MAJ-1: Severe MCQ Answer-Key Distribution Bias (`ঘ` almost never correct)
- **Items:** All 50 MCQs (`1.1`–`6.10`, `M.1`–`M.6`)
- **Distribution:** `ক`: **8** | `খ`: **20** | `গ`: **21** | `ঘ`: **1** (only `6.2`).
- **Issue:** In T1, T2, T3, T4, T5, and `mixed_challenge`, **`ঘ` is never the correct answer**; in T3 (`3.1`–`3.7`) and T6 (`6.1`–`6.10`), **`ক` is never correct**. In `mixed_challenge`, the key pattern is `ক, ক, ক, খ, খ, গ`. A student quickly catches on and can guess `খ`/`গ` for ~82% accuracy.
- **Fix:** Shuffle options across MCQs so each of `ক, খ, গ, ঘ` is correct roughly 25% of the time (~12–13 each overall, balanced inside each Type and in `mixed_challenge`).

### MAJ-2: Ambiguous MCQ Stem (`সরল অনুপাত` vs `লঘিষ্ঠ অনুপাত`)
- **Item:** `T1 / MCQ 1.3`
- **Issue:** Stem asks `"1 কেজি 200 গ্রাম ও 800 গ্রামের সরল অনুপাত কত?"`, and option গ is `"12 : 8"` while option ক is `"3 : 2"`. Technically `12 : 8` **is** a valid (unsimplified) simple ratio of `1200 : 800`. The `elimination_trick_bn` says `"12 : 8 লঘিষ্ঠ নয়"`, which confirms the author meant **লঘিষ্ঠ অনুপাত**.
- **Fix:** Change `"সরল অনুপাত কত?"` to `"লঘিষ্ঠ সরল অনুপাত কত?"` (or `"লঘিষ্ঠ অনুপাত কত?"`).

### MAJ-3: Skipped Mixed-Fraction Ratio Method & Cross-Multiplication Example in T1
- **Items:** `T1 / concept_bullets_bn`, `T1 / 1.S3`, `T1 / MCQ 1.4`
- **Issue:**
  - `concept_bullets_bn` tells students to convert mixed fractions to improper fractions and multiply by the LCM of denominators (`হরের ল.সা.গু. দিয়ে গুণ করো`), yet `1.S3` jumps directly to `(22 × 5) : (47 × 3) = 110 : 141` without mentioning LCM `15` (`22/3 × 15 : 47/5 × 15`).
  - Neither `model_problem` nor `half_solved_bridge` demonstrates **cross-multiplication** (`a/b = c/d`) or **mixed-fraction ratios**, even though `1.1`, `1.4`, `1.5`, `1.S1`, `1.S3`, and `1.C1(খ)(গ)` rely on them.
  - `1.4` jumps straight to `$x = \frac{52 \times 15}{60} = 13$` without showing `52/60 = x/15 ⇒ 60x = 52 × 15`.
- **Fix:** Show the explicit `× 15` step in `1.S3`, show the intermediate fraction equation in `1.4`, and add a short mini-example inside `concept_bullets_bn` for both LCM multiplication and cross-multiplication.

### MAJ-4: Unneeded Distractor Information & Skipped Conversion in `3.S4`
- **Item:** `T3 / short_questions / 3.S4`
- **Issue:** Stem reads `"জেসমিন ও আবিদার বয়সের অনুপাত 3 : 2 এবং আবিদা ও আনিকার অনুপাত 5 : 1। আনিকার বয়স 3 বছর 6 মাস হলে আবিদার বয়স কত?"`. Because it only asks for **আবিদা's** age, the first ratio (`জেসমিন ও আবিদা 3 : 2`) is completely unused and will confuse a weak student into trying to form a continuous ratio (`ধারাবাহিক অনুপাত`). Also, the solution jumps from `3 বছর 6 মাস` to `$3\frac{1}{2} = \frac{7}{2}$ বছর` without showing `6/12 = 1/2`.
- **Fix:** Either ask for **জেসমিনের বয়সও** (or remove the unused first ratio), and write `3 বছর 6 মাস = 3 + 6/12 = 3 1/2 = 7/2 বছর`.

### MAJ-5: T3 Lacks Worked Examples for Non-Division Patterns & Uses Abstract `$i$-তম` Notation
- **Items:** `T3 / concept_bullets_bn`, `T3 / model_problem`, `T3 / half_solved_bridge`
- **Issue:** Both `model_problem` and `half_solved_bridge` only demonstrate splitting a total (`550` in `5:6`, `20g` in `3:1`). Yet MCQs/short/CQ test **missing partner from 1st value** (`3.3`, `3.S3`, `3.C1`), **average → sum** (`3.4`), and **age sum 5 years later** (`3.6`) with no worked step-by-step model. Also, bullet 1 writes `"$i$-তম অংশ"`, which feels robotic and intimidating for a Class 6 student.
- **Fix:** Replace `"$i$-তম অংশ"` with `"প্রতিটি অংশ (যেমন 1ম অংশ বা 2য় অংশ)"`, and add a 2-line mini-example in bullet 2 (e.g., `5 ভাগ = 85 ⇒ 1 ভাগ = 17 ⇒ 7 ভাগ = 119`).

### MAJ-6: Logically Flawed Word-Problem Phrasing (Land Fraction vs Crop Weight) in `5.C2`
- **Item:** `T5 / cqs / 5.C2`
- **Issue:** Stem says `"একটি জমির 2/5 অংশে মরিচ, 1/4 অংশে টমেটো, 16.5% অংশে পুদিনা এবং বাকি অংশে 740 কেজি আলু উৎপন্ন হলো।"` Then `(খ)` assumes `18.5%` of the **total weight of crops** = `740 কেজি` (`মোট ফসল = 4,000 কেজি`). In real life, different crops planted on equal land areas do not weigh the same, so equating land area % to crop weight % confuses careful students. Also, `740 × 100 / 18.5 = 40 × 100` skips clearing the decimal (`740 × 1000 / 185 = 4 × 1000`).
- **Fix:** Reword the stem to `"একটি খামারে মোট উৎপন্ন ফসলের 2/5 অংশ মরিচ, 1/4 অংশ টমেটো, 16.5% পুদিনা এবং বাকি 740 কেজি আলু।"` (so percentages consistently refer to total harvest), and clear the decimal in `(খ)`.

### MAJ-7: Exact Duplicate / Answer-Leaking Problems Immediately Below Worked Examples
- **Items:** `T2` (`visual_block` caption → `2.5`), `T5` (`trap_alert_bn` → `5.5`; `half_solved_bridge` → `5.4`; `model_problem` → `5.S1`), `T6` (`half_solved_bridge` → `6.2`; `model_problem` → `6.5`)
- **Issue:** Weak students end up remembering numbers from two inches above instead of practicing the technique:
  - `T5 / trap_alert_bn` literally gives away the exact problem and answer of **`5.5`** (`1,280 টাকায় 20% ক্ষতি → 1,600 টাকা`).
  - `T5 / 5.4` repeats **`T5.half_solved_bridge`** (`125` cover price, `95` purchase → `24%`).
  - `T5 / 5.S1` repeats **`T5.model_problem`** (`10%` commission, `180` paid → `200`).
  - `T6 / 6.2` repeats **`T6.half_solved_bridge`** (`50` people, `15` days → `25` people = `30` days).
  - `T6 / 6.5` repeats **`T6.model_problem`** (`360` workers, `25` days → `18` days = `140` extra).
- **Fix:** Change the numbers in those MCQs/short questions (or change the `trap_alert_bn` example numbers) so every practice item tests genuine transfer.

### MAJ-8: Missing Work-Rate Fraction (`1/n`) Pedagogy & Weak Elimination Trick in `T6`
- **Items:** `T6 / MCQ 6.7`, `T6 / 6.S3`, `T6 / 6.S4`, `T6 / 6.C2`
- **Issue:** Neither `concept_bullets_bn`, `visual_block`, nor `model_problem` introduces the `"1 দিনে করে 1/n অংশ"` work-rate method, yet `6.7`, `6.S3`, `6.S4`, and `6.C2` all assume it.
  - In **`6.7`**, converting `1/30 : 1/40 = 4 : 3` (multiplying by LCM `120`) is skipped completely. Worse, its `elimination_trick_bn` says `"যার দিন বেশি (খ), তার কাজের ক্ষমতা ও মজুরি কম = 300 টাকা!"` — that doesn't eliminate option **ক (`250 টাকা`)**, which is also lower than `350`!
  - In **`6.S4`**, flipping `7/120 অংশ (1 দিনে)` to `120/7 দিন (সম্পূর্ণ কাজ)` skips the unitary justification.
- **Fix:** Add a brief bullet in `T6` on `"সম্পূর্ণ কাজ = 1 অংশ; n দিনে করলে 1 দিনে করে 1/n অংশ"`, show `× 120` in `6.7` and fix its elimination trick (e.g., `"ক:খ ক্ষমতা = 40:30 = 4:3; 7 ভাগ = 700 ⇒ খ = 300"`), and show `1 ÷ (7/120) = 120/7` in `6.S4`.

### MAJ-9: Single-Line Compound Unitary Jump in `6.8`
- **Item:** `T6 / MCQ 6.8`
- **Issue:** `teacher_solution_bn` writes `$\frac{10 \times 12 \times 360}{480 \times 9} = 10$ দিন` with zero intermediate lines. A first-time Class 6 student cannot verify which numbers go in the numerator vs denominator or why!
- **Fix:** Show the 3 unitary steps explicitly (e.g., `480 কিমি 10 ঘণ্টায় = 12 দিন → 1 কিমি 1 ঘণ্টায় = (12×10)/480 → 360 কিমি 9 ঘণ্টায় = (12×10×360)/(480×9) = 10 দিন`), or match the `elimination_trick_bn` logic (`120 ঘণ্টায় 480 কিমি ⇒ ঘণ্টায় 4 কিমি ⇒ 360 কিমিতে 90 ঘণ্টা ÷ 9 = 10 দিন`).

---

## MINOR (15)

1. **`T5 / tutor_credit_bn` (typo):** `"আমাদার স্কুল"` → should be **`"আমাদের স্কুল"`**.
2. **`mixed_challenge / M.C1` (unnatural / "AI slop" wording):** `"একজন দোকানদার 800 টাকা দামের একটি ব্যাগে 15% ছাড় দিলেন। তবে তার আরও 250 টাকায় কেনা অন্য একটি কলমদানির দাম ব্যাগটির বিক্রয়মূল্যের সাথে যোগ করে 2 : 1 অনুপাতে দুই বন্ধুর মধ্যে ভাগ করলেন।"` — illogical story (why would a shopkeeper divide a customer bag + his own pen-holder price between two friends?). Also `"800 টাকা দামের"` should say `"800 টাকা ধার্যমূল্যের"`. **Fix:** Rewrite naturally around one buyer (e.g., তানভীর) splitting total shopping cost between two siblings/friends.
3. **`mixed_challenge / M.C2` (awkward tacked-on clause):** `"4 দিন পর 200 জন শ্রমিক নতুন করে কাজে যোগ দিল এবং প্রতি 5 জনে 2 জন দক্ষ শ্রমিক।"` — slightly ambiguous whether this applies to all workers or only the new 200 (doesn't affect `(ক)` math, still reads awkwardly). Move `"যেখানে প্রতি 5 জনে 2 জন দক্ষ শ্রমিক"` before `"4 দিন পর..."`.
4. **`cheat_sheet / quick_values_bn` (confusing fraction format):** `"33(1/3)% | 66(2/3)% | 14(2/7)%"` looks like multiplication (`33 × 1/3`) to a weak student. **Fix:** Use proper LaTeX mixed fractions (`$33\frac{1}{3}\%$`, `$66\frac{2}{3}\%$`, `$14\frac{2}{7}\%$`).
5. **`T1 / model_problem`, `half_solved_bridge`, `1.C1(ক)` (ratio → fraction jump):** Jumps from `14 : 7` to `\frac{14 \div 7}{7 \div 7}` without mentioning `a : b = a/b`. Adding `= \frac{14}{7}` first (or writing `(14 ÷ 7) : (7 ÷ 7)`) is clearer.
6. **`T1 / 1.C1` (stem awkwardness & disconnected `গ`):** `"টিফিন খরচের অনুপাত 7 : □ = 42 : 54"` sounds artificial, and part `(গ)` (`9 : 12`) has no link to the stem. Also in `1.C1(খ)`, cancelling `54/6 = 9` is friendlier than `378 ÷ 42 = 9`.
7. **`T2 / 2.S3` (slightly ambiguous answer format):** `"ব্যস্ত অনুপাত = 16 : 12 (লঘিষ্ঠ রূপ 4 : 3)"` — stem doesn't specify whether simplified form is required. State `"লঘিষ্ঠ ব্যস্ত অনুপাত"` in the question if `4 : 3` is expected.
8. **`T3 / trigger_clue_bn` (overly specific wording):** Says `"দুইটি কম্পিউটারের একটির দাম"` (copy-pasted from `3.C1`) instead of `"দুইটি জিনিসের একটির মান/দাম"`. Also `3.7` and `3.C1` reuse identical numbers (`5 : 6`, `25,000`, `+5,000`).
9. **`T3 / concept_bullets_bn` (Bangla inside `\text{...}`):** Line 483 puts `$2\text{য় রাশি} = 1\text{ম রাশি} \times ...$` inside math mode; double-check PDF rendering of Bangla matras inside KaTeX `\text{}` (moving `2য় রাশি =` outside `$...$` is safer).
10. **`T3 / 3.S1, 3.S3, 3.5, 3.6` (small skips & missing unit):** `3.S1` skips `300 × 1/3` and `300 × 2/3`; `3.5` skips how `40` and `60` were found; `3.S3` writes `"রনি 60 পেলে"` without `"নম্বর"`; `3.6` nicely could verify `50 + 10 = 60`.
11. **`T4 / model_problem`, `half_solved_bridge`, `4.4`, `4.S2` (minor step skips):** `model_problem` jumps `1/8 = 0.125` (could show `125/1000` or note division), `75/120 = 5/8` (`÷15`), and `125/2 = 62 1/2`; `half_solved_bridge` starter forgets to remind `3 : 10 = 3/10`; `4.4` omits `"অপর রাশি 100 ধরলে"`; `4.S2` skips `÷5` cancellation.
12. **`T4 / 4.C1(গ)` & `4.C2` (borrowing step & terminology match):** `4.C1(গ)` jumps `75% - 66 2/3% = 8 1/3%` — weak students often write `9 2/3%` unless shown `74 3/3 - 66 2/3`. `4.C2(ক)` uses `"সসীম দশমিক"`, whereas `T4 / concept_bullets_bn` called it `"পূর্ণ দশমিক"` — align the term! Also `4.C2(খ)` skips `25/2 × 1/100 = 25/200`.
13. **`T5 / 5.1, 5.4, 5.10, 5.S3, 5.S4, 5.S5, 5.C1(খ), 5.C2(গ)` (missing unit & small skips):**
    - `5.1` options omit `"জন"` (inconsistent with `5.7`, `5.9`, `6.5`, `6.10`).
    - `5.4` trick `"30 ÷ 1.25 = 24%"` is harder for weak students than `30 × 4 ÷ 5 = 24%`.
    - `5.10` skips explaining *why* `420`-এর `14 2/7%` = price of 10 extra bananas (savings = `60` টাকা buys 10 more bananas!) and skips `100/7 × 1/100 = 1/7`.
    - `5.S3` (`÷26`), `5.C1(খ)` (`÷72`), `5.C2(গ)` (`÷3000`) jump straight to large GCDs; `5.S4` skips `100 - 16 = 84%`; `5.S5` skips `33 1/3% = 100/300`.
14. **`T6 / 6.6, 6.9, 6.S2, 6.S5, 6.C2(গ)` (small intermediate skips):** `6.6` skips `8 - 2 = 6`; `6.9` skips `4 পুরুষ = 6 বালক, 6 পুরুষ = 9 বালক`; `6.S2` skips `15 - 5 = 10, 12 - 4 = 8`; `6.S5` skips `÷3` (`6:9 → 2:3`); `6.C2(গ)` jumps straight to dividing by GCD `625`.
15. **`mixed_challenge` schema/consistency:** Missing `time_target` on `M.1`–`M.6` and `M.C1`–`M.C2` (all chapter items have `time_target`). Also `T1 / 1.S2` skips dividing `7000 : 2300` by `100`, and `T2 / model_problem` skips noting `105 × 3 = 315`.
16. *(Bonus check note on `mixed_challenge`)*: **Zero hints leaked** — no `hint_bn`, no Type labels, all tags read `[মিশ্র অনুশীলন]` / `[মিশ্র সৃজনশীল]`. Well executed!
