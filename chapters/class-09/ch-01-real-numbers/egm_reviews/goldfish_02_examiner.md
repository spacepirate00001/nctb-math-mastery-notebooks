# Goldfish Reviewer #2 — Strict SSC Board Examiner & Logic Audit

**Audited File:** `verified/ch01_content.json`  
**Persona:** Strict SSC General Mathematics Board Examiner & Mathematical Proof Auditor  
**Audit Scope:** Cold read & mathematical verification of all 8 Types (`T1`–`T8`), `mixed_challenge`, and `verification_suite`.

---

## Executive Summary

Overall, `ch01_content.json` has strong pedagogical structure, accurate core MCQ keys (all 70 Type MCQs + 4 Mixed MCQs have unique options and correct `correct_option` mappings), and a solid `T8` parity proof that avoids the common `p = 2k` fallacy. However, a strict board-level audit uncovered **2 Critical**, **6 Major**, and **13 Minor** defects—most notably:
1. A broken arithmetic draft + self-correction left inside `5.C1(গ)` (`17.118000 = 17.11\dot{7} — সঠিক: ...`).
2. A false square-root approximation (`2.26499...` instead of `2.265001...`) + stray `SymPy` chatter inside `7.11`.
3. A mathematical misstatement in `1.C1(গ)` (`\sqrt{10}` is not a perfect square, instead of `10` is not a perfect square).
4. A direct answer leak in `2.C2` `hint_bn`, missing rigor qualifiers (`p, q \in \mathbb{Z}`, lowest-terms condition, `p, q \in \mathbb{N}`) in `T1`/`T2`, unsorted difficulty in `mixed_challenge.mcqs`, and multiple stray internal/slide references (`Slide 20`, `Slide 32`, `FT TYPE-1`, `সংশোধিত`).

---

## 1. Critical Findings

### [CRIT-01] Broken Arithmetic Draft & Internal Self-Correction in `5.C1(গ)`
- **Location:** `types[4].cqs[0].parts[2].teacher_solution_bn` (`id: "5.C1"`, part `গ`, line 983)
- **Defect:**
  1. **False arithmetic:** States `$2.055555 + 8.044444 + 7.018000 = 17.118000 = 17.11\dot{7}$`, which contains two false equalities (`2.055555 + 8.044444 + 7.018000 = 17.117999`, not `17.118000`; and `17.118000 \neq 17.11\dot{7}`).
  2. **Internal chatter:** Leaves author self-correction (`— সঠিক: ...`) in the final teacher solution.
- **Exact Replacement Text:**
  ```text
  সদৃশ করে ২ অতিরিক্ত ঘরসহ কলাম যোগ: $2.055|55 + 8.044|44 + 7.018|00 = 17.117|99... = 17.117\dot{9} = 17.117 + 0.000\dot{9} = 17.117 + 0.001 = 17.118$। (ভগ্নাংশে যাচাই: $\frac{37}{18}+\frac{724}{90}+\frac{7018}{1000}=\frac{185+724}{90}+7.018=\frac{909}{90}+7.018=10.1+7.018=17.118$।)
  ```

### [CRIT-02] False Square-Root Value & Stray `SymPy` Chatter in `7.11`
- **Location:** `types[6].mcqs[10].teacher_solution_bn` (`id: "7.11"`, line 1412)
- **Defect:**
  1. **Mathematical error:** Claims `$\sqrt{5.1302302...} = 2.26499...$`. In fact, $5.1\dot{3}0\dot{2} = \frac{51251}{9990} \approx 5.13023023...$, and $(2.265)^2 = 5.130225 < 5.13023023...$, so $\sqrt{5.1302302...} = 2.26500115...$, **not** `2.26499...`. This also contradicts `7.11`'s own `elimination_trick_bn` and `7.C3(গ)` (`2.265001...`).
  2. **False rounding rationale:** Because the 5th decimal digit is `0`, both the 4-decimal truncated value (`মান`) and rounded value (`আসন্ন মান`) are `2.2650` without rounding up from `2.26499...`.
  3. **Internal chatter:** Contains `— দাঁড়াও, SymPy দিয়ে যাচাইকৃত মান`.
- **Exact Replacement Text:**
  ```text
  $5.1\dot{3}0\dot{2} = 5.13023023...$; ভাগ প্রক্রিয়ায় $\sqrt{5.13023023...} = 2.265001...$, ফলে ৪ দশমিক স্থান পর্যন্ত মান $2.2650$।
  ```

---

## 2. Major Findings

### [MAJ-01] Mathematical Misstatement (`\sqrt{10}` Called Non-Perfect-Square) in `1.C1(গ)`
- **Location:** `types[0].cqs[0].parts[2].teacher_solution_bn` (`id: "1.C1"`, part `গ`, line 261)
- **Defect:** States `$\sqrt{10}$ পূর্ণবর্গ নয় তাই $B$ অমূলদ`. A radical $\sqrt{10}$ cannot be described as "not a perfect square"—it is **$10$** that is not a perfect square, making $\sqrt{10}$ irrational.
- **Exact Replacement Text:**
  ```text
  $B = \sqrt{0.4} = \sqrt{\frac{4}{10}} = \frac{2}{\sqrt{10}}$; যেহেতু $10$ পূর্ণবর্গ সংখ্যা নয়, তাই $\sqrt{10}$ অমূলদ এবং ফলে $B$ অমূলদ। ভাগ প্রক্রিয়ায় $\sqrt{0.4} = 0.63245...$, ফলে ৩ দশমিক স্থানে আসন্ন মান $0.632$।
  ```

### [MAJ-02] Incomplete Rational & Terminating-Decimal Definitions in `T1` Concept Bullet
- **Location:** `types[0].concept_bullets_bn[2]` (line 40)
- **Defect:**
  1. Writes `$\frac{p}{q}$ ($q \neq 0$)` without specifying `$p, q \in \mathbb{Z}$` (otherwise $\frac{\sqrt{2}}{1}$ satisfies $q \neq 0$).
  2. States `হরে শুধু $2$ ও/অথবা $5$ থাকলে সসীম দশমিক` without requiring the fraction to be in **lowest terms** (`লঘিষ্ঠ আকার` / `p, q` সহমৌলিক). Counterexample: $\frac{3}{6} = \frac{1}{2} = 0.5$ is terminating despite $6 = 2 \times 3$.
- **Exact Replacement Text:**
  ```text
  <b>মূলদ চেনার ১০-ভিত্তিক নিয়ম (চমক হাসান):</b> $\frac{p}{q}$ ($p, q \in \mathbb{Z}, q \neq 0$) আকারে লেখা যায় এবং দশমিক রূপ সসীম বা আবৃত। লঘিষ্ঠ আকারের $\frac{p}{q}$-এর হরে শুধু $2$ ও/অথবা $5$ থাকলে সসীম দশমিক।
  ```

### [MAJ-03] Student-Side Answer Leak in `2.C2` Hint
- **Location:** `types[1].cqs[1].hint_bn` (`id: "2.C2"`, line 474)
- **Defect:** Part `ক` asks `"$a$ কে পূর্ণবর্গ আকারে প্রকাশ করো।"` (2 marks), and `hint_bn` directly prints the answer: `প্রথমে $a = (\sqrt{5}+2)^2$ প্রমাণ করতে পারলেই...`.
- **Exact Replacement Text:**
  ```text
  $9$ কে $5 + 4$ আকারে ভেঙে $(x+y)^2$ পূর্ণবর্গ সূত্র বানাতে পারলেই (গ) হয়ে যাবে সহজ $\sqrt{5}$ প্রমাণ!
  ```

### [MAJ-04] Stray Slide References (`Slide 20`, `Slide 32`) & Tutor Callout in Print Copy
- **Locations:**
  - `types[5].mcqs[8].elimination_trick_bn` (`id: "6.9"`, line 1124): `ফাহাদ'স টিউটোরিয়াল Slide 20 রুল: সর্বডানে ধার গেলে $-1$!`
  - `types[7].trap_alert_bn` (line 1564): `ফাহাদ'স টিউটোরিয়াল Slide 32-এ থাকা একটি সাধারণ ভুল এড়িয়ে চলো: <b>'$p=2k$ ধরি'</b> লিখলে প্রমাণটি অসম্পূর্ণ হয় (যদি $p$ বিজোড় হয়?)। সঠিক যুক্তি: <b>'$p$ ও $p+1$ ক্রমিক হওয়ায় $p(p+1)=2k$'</b>!`
- **Defect:** Internal slide numbers (`Slide 20`, `Slide 32`) are production metadata and must not appear in student/teacher print copies; moreover, `T8` `trap_alert_bn` should warn against the student exam mistake directly without referencing an external tutor's slide error.
- **Exact Replacement Text:**
  - For `6.9` `elimination_trick_bn`:
    ```text
    বিয়োজনের অতিরিক্ত অংশ থেকে ধার গেলে আবৃতের সর্বডানে $-1$!
    ```
  - For `T8` `trap_alert_bn`:
    ```text
    পরীক্ষার খাতায় অনেকেই ভুল করে <b>'$p=2k$ ধরি'</b> লিখে ফেলে—এতে প্রমাণ অসম্পূর্ণ থাকে (যদি $p$ বিজোড় হয়?)। সঠিক যুক্তি হলো: <b>'$p$ ও $p+1$ ক্রমিক হওয়ায় $p(p+1)=2k$'</b>!
    ```

### [MAJ-05] Missing Board-Mandatory Quantifiers & Step Citations in `T2` Irrationality Proofs
- **Locations & Defects:**
  - `types[1].half_solved_bridge.starter_bn` & `teacher_solution_bn` (lines 329, 331), `2.S3` (line 440), `3.C1(গ)` (line 627): State `$p, q$ সহমৌলিক, $q > 1$` without stating `$p, q \in \mathbb{N}$` (natural numbers). In SSC board marking, omitting `স্বাভাবিক সংখ্যা` / `p, q \in \mathbb{N}` invalidates the integer-vs-fraction contradiction.
  - `2.C1(খ)` (`types[1].cqs[0].parts[1].teacher_solution_bn`, line 460) and `2.C2(গ)` (`types[1].cqs[1].parts[2].teacher_solution_bn`, line 472): Jump straight to `n > 1` or `q > 1` without citing `'ক' হতে পাই 2 < p < 3` / `'খ' হতে পাই 2 < \sqrt{5} < 3` (i.e., not an integer).
- **Exact Replacement Text:**
  - `T2` `half_solved_bridge.starter_bn`: `...ধরি $\sqrt{3}=\frac{p}{q}$ ($p,q \in \mathbb{N}$, সহমৌলিক, $q>1$) → ...`
  - `T2` `half_solved_bridge.teacher_solution_bn`: `...কারণ $p, q \in \mathbb{N}$, সহমৌলিক ও $q>1$। তাই...`
  - `2.S3` `teacher_solution_bn`: `$3<\sqrt{10}<4$ (পূর্ণসংখ্যা নয়); ধরি $\sqrt{10}=\frac{p}{q}$ ($p,q\in\mathbb{N}$, সহমৌলিক, $q>1$) $\implies 10q=\frac{p^2}{q}$ (পূর্ণসংখ্যা $\neq$ ভগ্নাংশ)। অতএব $\sqrt{10}$ অমূলদ।`
  - `2.C1(খ)` `teacher_solution_bn`: `(ক) হতে পাই $2 < p < 3$, তাই $p$ পূর্ণসংখ্যা নয়। ধরি $p=\sqrt{7}=\frac{m}{n}$ ($m,n\in\mathbb{N}$, $n>1$, সহমৌলিক)। বর্গ করে $n$ গুণ: $7n=\frac{m^2}{n}$। এখানে $7n$ পূর্ণসংখ্যা কিন্তু $\frac{m^2}{n}$ পূর্ণসংখ্যা নয়। সুতরাং $\sqrt{7}$ অমূলদ।`
  - `2.C2(গ)` `teacher_solution_bn`: `খ হতে $\sqrt{a}-2 = \sqrt{5}$ এবং $2 < \sqrt{5} < 3$ (পূর্ণসংখ্যা নয়)। ধরি $\sqrt{5}=\frac{p}{q}$ ($p,q\in\mathbb{N}$, $q>1$, সহমৌলিক) $\implies 5q=\frac{p^2}{q}$। $5q$ পূর্ণসংখ্যা কিন্তু $\frac{p^2}{q}$ পূর্ণসংখ্যা নয়। তাই $\sqrt{5}$ তথা $(\sqrt{a}-2)$ অমূলদ।`
  - `3.C1(গ)` `teacher_solution_bn`: `$1<\sqrt{2}<2$ (পূর্ণসংখ্যা নয়) → ধরি $\sqrt{2}=\frac{p}{q}$ ($p,q\in\mathbb{N}$, সহমৌলিক, $q>1$) $\implies 2q=\frac{p^2}{q}$ (পূর্ণসংখ্যা $\neq$ ভগ্নাংশ)। সুতরাং $y$ অমূলদ।`

### [MAJ-06] Imprecise Subtraction Borrow Phrasing in `T6` & `6.9`
- **Locations:**
  - `types[5].concept_bullets_bn[1]` (line 1003): `বিয়োজন ছোট হলে সর্বডানের অঙ্ক থেকে <b>$1$ বিয়োগ</b> করতে হয়!`
  - `types[5].mcqs[8].stem_bn` (`id: "6.9"`, line 1120): `আবৃত দশমিকের বিয়োগে বিয়োজন (উপরের সংখ্যা) ছোট হলে সর্বডানের অঙ্ক থেকে কত বিয়োগ করতে হয়?`
- **Defect:** In `বিয়োগফল = বিয়োজন - বিয়োজ্য`, if the entire minuend (`বিয়োজন`) were smaller than the subtrahend (`বিয়োজ্য`), the result would be negative. The rule applies specifically when, in the **rightmost repeating/extra digits** (`ডানদিকের অতিরিক্ত/আবৃত অংশে`), the upper digit(s) are smaller than the lower digit(s), causing a borrow from the rightmost repeating digit.
- **Exact Replacement Text:**
  - `T6` `concept_bullets_bn[1]`:
    ```text
    <b>বিয়োগের হাতে-থাকা ট্র্যাপ (ফাহাদ স্যার):</b> ডানদিকের অতিরিক্ত অংশে বিয়োজনের অঙ্ক বিয়োজ্যের চেয়ে ছোট হলে আবৃত অংশের সর্বডানের অঙ্ক থেকে <b>$1$ বিয়োগ</b> করতে হয়!
    ```
  - `6.9` `stem_bn`:
    ```text
    আবৃত দশমিকের বিয়োগে ডানদিকের অতিরিক্ত অংশে বিয়োজনের অঙ্ক (উপরের অঙ্ক) ছোট হয়ে ধার নিতে হলে আবৃত অংশের সর্বডানের অঙ্ক থেকে কত বিয়োগ করতে হয়?
    ```

---

## 3. Minor Findings

### [MIN-01] Unsorted Difficulty Ordering in `mixed_challenge.mcqs`
- **Location:** `mixed_challenge.mcqs` (lines 1720–1757)
- **Defect:** Order is `M.1` (`medium`) → `M.2` (`hard`) → `M.3` (`hard`) → `M.4` (`medium`). Violates Easy → Medium → Hard progression.
- **Fix:** Move `M.4` before `M.2` and `M.3` (and renumber `M.2`, `M.3`, `M.4` sequentially as `medium, medium, hard, hard`).

### [MIN-02] Remaining Internal Revision / Tag Chatter in `T8`
- **Locations:**
  - `types[7].tutor_credit_bn` (line 1520): `রাকিব ভাই + ফাহাদ স্যার (সংশোধিত প্রমাণ)` → Remove `(সংশোধিত প্রমাণ)`.
  - `types[7].concept_bullets_bn[1]` (line 1529): `<b>গোল্ডেন রুল (সংশোধিত!):</b>` → Replace with `<b>গোল্ডেন রুল:</b>`.
  - `types[7].model_problem.steps[3].rule_bn` (line 1549): `<b>সতর্কতা (সংশোধিত লজিক!):</b>` → Replace with `<b>সতর্কতা:</b>`.
  - `types[7].cqs[1].stem_bn` (`id: "8.C2"`, line 1707): `[গভ. ল্যাবরেটরি হাই স্কুল / FT TYPE-1]` → Replace with `[গভ. ল্যাবরেটরি হাই স্কুল]`.

### [MIN-03] Ambiguous Rounding Label in `7.C1(খ)`
- **Location:** `types[6].cqs[0].parts[1].teacher_solution_bn` (`id: "7.C1"`, part `খ`, line 1485)
- **Defect:** Question asks for `৪ দশমিক স্থান পর্যন্ত মান` (`3.6055`). Solution writes `৪ স্থানে মান $3.6055$ (বা রাউন্ড $3.6056$)`, which blurs the `মান` vs `আসন্ন মান` distinction emphasized in `T7`.
- **Exact Replacement Text:**
  ```text
  $\sqrt{13} = 3.60555...$; ৪ দশমিক স্থান পর্যন্ত মান $3.6055$ (আসন্ন মান চাইলে $3.6056$) এবং ৩ দশমিক স্থান পর্যন্ত আসন্ন মান $3.606$।
  ```

### [MIN-04] Option Ambiguity in `1.7`
- **Location:** `types[0].mcqs[6]` (`id: "1.7"`, lines 141–142)
- **Defect:** Stem asks `"কোনটি অঋণাত্মক পূর্ণসংখ্যার সঠিক উদাহরণ?"` Both `খ` (`$0, 1, 2, 3$`) and `গ` (`$1, 2, 3$`) consist exclusively of non-negative integers (`1, 2, 3` are non-negative integers too!).
- **Exact Replacement Text (stem or option `গ`):** Change option `গ` from `"$1, 2, 3$"` to `"$-1, 1, 2$"` (or `"$\\frac{1}{2}, 1, 2$"`), and update `elimination_trick_bn` to match (`ভগ্নাংশ থাকলে (গ) বাদ`).

### [MIN-05] Incomplete Reduction Hint in `4.S5`
- **Location:** `types[3].short_questions[4].hint_bn` (`id: "4.S5"`, line 805)
- **Defect:** Says `শেষে $9$ দিয়ে কাটাকাটি যাচাই করো`, which leaves `2106/990` at `234/110` instead of the lowest form `117/55` (divisible by `18`).
- **Exact Replacement Text:**
  ```text
  হরে $990$ হবে (২টি আবৃত, ১টি অনাবৃত)। শেষে $18$ (অর্থাৎ $9$ ও $2$) দিয়ে কাটাকাটি করে লঘিষ্ঠ আকার যাচাই করো।
  ```

### [MIN-06] Method Mismatch Between `hint_bn` and Question Stem in `8.S5`
- **Location:** `types[7].short_questions[4].hint_bn` (`id: "8.S5"`, line 1687)
- **Defect:** The question explicitly asks `(বীজগাণিতিক জোড়া পদ্ধতিতে)`, and the teacher solution pairs `(2\cdot 5)(3\cdot 4)+1`, whereas `hint_bn` tells students to plug `p=2` into a memorized formula `(p^2+3p+1)^2`.
- **Exact Replacement Text:**
  ```text
  প্রথম ও শেষ সংখ্যা ($2 \cdot 5$) এবং মাঝের দুটি ($3 \cdot 4$) জোড়া করে $(a)(a+2)+1$ আকারে সাজাও।
  ```

### [MIN-07] Undefined Variable `c` in `1.S2`
- **Location:** `types[0].short_questions[1]` (`id: "1.S2"`, lines 213–215)
- **Defect:** Question stem introduces only `$a, b$ বাস্তব সংখ্যা`, while `teacher_solution_bn` writes `(a+b)+c = a+(b+c)` without introducing `$c \in \mathbb{R}$`.
- **Fix:** In `teacher_solution_bn`, add `(যেখানে $c \in \mathbb{R}$)` or change stem to `$a, b, c$ বাস্তব সংখ্যা হলে`.

### [MIN-08] Overly Revealing Hints (`1.S5`, `4.8`, `6.10`)
- **Locations:** Lines 239 (`1.S5`), 763 (`4.8`), 1135 (`6.10`).
- **Defect:** Each `hint_bn` practically gives away the exact intermediate/final numeric step (e.g., `6.10` gives `\frac{5}{18}, \frac{1}{18}, এবং 4`; `1.S5` essentially states irrational vs rational).
- **Fix:** Soften hints to process prompts (e.g., for `6.10`: `আবৃত দশমিকগুলোকে সাধারণ ভগ্নাংশে নিয়ে ধাপে ধাপে সরল করো।`).

### [MIN-09] Skipped Intermediate `17.117\dot{9}` Step in `6.S5`
- **Location:** `types[5].short_questions[4].teacher_solution_bn` (`id: "6.S5"`, line 1198)
- **Defect:** Jumps from `2.055\dot{5}+8.044\dot{4}+7.018\dot{0}` directly to `= 17.118` without showing `= 17.117\dot{9} = 17.118`.
- **Exact Replacement Text:**
  ```text
  $2.055\dot{5}+8.044\dot{4}+7.018\dot{0} = 17.117\dot{9} = 17.118$।
  ```

### [MIN-10] Truncation Without Ellipsis in `M.1`
- **Location:** `mixed_challenge.mcqs[0]` (`id: "M.1"`, lines 1727–1728)
- **Defect:** Writes `0.2\dot{7} = \frac{5}{18} \approx 0.277` instead of `0.277...` (since `0.2777...` rounds to `0.278` at 3 decimal places).
- **Fix:** Replace `0.277` with `0.277...` (or `0.278`) in both `teacher_solution_bn` and `elimination_trick_bn`.

### [MIN-11] Integer Domain Precision for `k` in `8.C1(গ)` and `8.C2(খ)`
- **Locations:** `8.C1(গ)` (line 1700) and `8.C2(খ)` (line 1710)
- **Defect:** Since `x \in \mathbb{N}` includes `x=1`, `x(x-1) = 0 = 2(0)` gives `k = 0`; similarly in `8.C2(খ)`, if `p=1`, `p = 2k+1` requires `k = 0`. Strictly speaking, `k` is a non-negative integer (`অঋণাত্মক পূর্ণসংখ্যা`), not restricted to positive naturals.
- **Fix:** Add `(যেখানে $k$ অঋণাত্মক পূর্ণসংখ্যা)` in `8.C1(গ)` and `8.C2(খ)` (or use `2k-1` with `k \in \mathbb{N}` in `8.C2(খ)`).

### [MIN-12] Minor Phrasing in `1.5` `elimination_trick_bn`
- **Location:** `types[0].mcqs[4].elimination_trick_bn` (`id: "1.5"`, line 125)
- **Defect:** Groups $\pi$ under `"কোনোটিতেই রুট কাটে না"`.
- **Fix:** `"$\pi$ অমূলদ এবং $\sqrt{11}, \frac{5}{\sqrt{3}}$ তে রুট কাটে না; শুধু $\frac{27}{48}$ কে $3$ দিয়ে কাটলে $\frac{9}{16}$ পূর্ণবর্গ হয়।"`

### [MIN-13] Fraction Type Wording in `T2` Model Problem
- **Location:** `types[1].model_problem.steps[4].math_bn` (line 317)
- **Defect:** Writes `(প্রকৃত/অপ্রকৃত ভগ্নাংশ)`. Since $\sqrt{5} > 1 \implies p > q \implies p^2 > q$, $\frac{p^2}{q}$ is strictly an improper fraction (`অপ্রকৃত ভগ্নাংশ`).
- **Fix:** Replace `(প্রকৃত/অপ্রকৃত ভগ্নাংশ)` with `(অপ্রকৃত ভগ্নাংশ, পূর্ণসংখ্যা নয়)`.

---

## Verification Checklist Summary
- **All 74 MCQs (`T1`–`T8` + `mixed_challenge`):** Options `ক, খ, গ, ঘ` present and distinct; `correct_option` mathematically verified (1 minor ambiguity in `1.7`; 1 critical solution flaw in `7.11`).
- **T8 Parity Logic:** Confirmed zero occurrences of the flawed `p = 2k` assumption in proofs (`x(x-1)=2k` and both-cases parity used properly).
- **Student/Teacher Separation:** Clean field separation except the `2.C2` `hint_bn` answer leak and minor overly-revealing hints (`1.S5`, `4.8`, `6.10`).
