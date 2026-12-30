# EGM Goldfish #2 — NCTB Board Examiner Audit Report
**Target File:** `chapters/class-08/ch-01-patterns/verified/ch01_content.json`  
**Reviewer Persona:** Strict Bangladeshi NCTB Class 8 Mathematics Board Examiner (Zero Prior Memory)  
**Audit Date:** 2026-12-30  

---

## Executive Summary
- **Overall Mathematical Accuracy:** All 55 MCQs (`correct_option`), 28 Short Questions, 13 Creative Questions (39 parts), 7 Model Problems, 7 Half-Solved Bridges, magic square matrices, prime counts (25 primes in 1–100; decade code `44-22-322-321`), and two-square counts (4 in 1–10; 35 in 1–100) are **numerically accurate**.
- **Format & Hygiene Checks:**
  - **Bengali Digits (`০–৯`):** **0 found** (100% ASCII `0–9` compliant).
  - **JSON / HTML / LaTeX Escaping:** Valid JSON, **0 backticks**, **0 unescaped/broken HTML tags**, **0 unbalanced `$` or `{}`** across 452 inline math blocks.
  - **`mixed_challenge` Hint Isolation:** **PASS** — zero `hint_bn`, `starter_bn`, or embedded hints in `M.1`–`M.4` or `M.C1`.
- **Findings Requiring Action:** **1 Critical**, **4 Major** (covering 3 broken MCQ elimination tricks, 1 circular CQ prompt/incomplete solution, 1 out-of-syllabus `\pmod 4` proof, and missing board-mark steps across several CQs), and **4 Minor** polish items.

---

## Critical Findings

### [CRIT-01] `4.C1 (ক)` — Nonsensical / Corrupted Question Wording (`"ব্যতীত"`)
- **Location:** `types[3].cqs[0].parts[0]` (`id: "4.C1"`, part `ক`, 2 marks)
- **Issue:** `question_bn` reads: `"তালিকার 1ম ও শেষ সংখ্যা (10 ও 38) ব্যতীত পরবর্তী সংখ্যাটি নির্ণয় করো।"` In Bengali, `"ব্যতীত"` means *"excluding / except"*, making the prompt mathematically incoherent (*"find the next number excluding the 1st and last numbers 10 and 38"*). Meanwhile, `teacher_solution_bn` (`"পার্থক্য 7। তাই পরবর্তী সংখ্যা $= 38 + 7 = \mathbf{45}$।"`) ignores the `"ব্যতীত"` clause entirely.
- **Required Fix:** Replace `question_bn` with a valid 2-mark board question, e.g., `"তালিকাটির পরবর্তী দুইটি সংখ্যা নির্ণয় করো।"` (and show explicit differences `$17-10=7, 24-17=7, \dots$` in the solution) or restore the authentic Sylhet Board 2019 (ক) question (`"10 ও 17-কে দুইটি স্বাভাবিক সংখ্যার বর্গের সমষ্টিরূপে প্রকাশ করো"`).

---

## Major Findings

### [MAJ-01] MCQs `3.1`, `3.9`, and `5.4` — Misleading / Non-Unique `elimination_trick_bn`
Several `elimination_trick_bn` notes claim a shortcut uniquely identifies the answer when multiple options satisfy the test:
1. **`3.1`** (`1, 3, 5, 7, ...`): `elimination_trick_bn` claims `"$k=1$ বসিয়ে যেটি 1 দেয় সেটিই উত্তর!"` — **False:** Both **(খ)** `$2k-1$` and **(ঘ)** `$3k-2$` yield `1` at $k=1$. Must also test $k=2$ (`3` vs `4`) or use common difference $=2$.
2. **`3.9`** (`20, 16, 12, 8, ...`): `elimination_trick_bn` claims `"$k=1$ বসালে 20 শুধু $24-4k$-তে!"` — **False:** Option **(ক)** `$4k+16$` also gives $4(1)+16=20$ at $k=1$. Must note decreasing pattern ($d=-4$) or test $k=2$ ($24-4(2)=16 \neq 24$).
3. **`5.4`** (`7, 12, 17, ...`): `elimination_trick_bn` says `"$k=1$ বসিয়ে 7!"` — **Ineffective:** Three options—**(খ)** `$5k+2$`, **(গ)** `$7k$`, and **(ঘ)** `$4k+3$`—all evaluate to `7` at $k=1$. Must pair with common difference $=5$ (`$5k+2$`) or test $k=2$ ($5(2)+2=12$).

### [MAJ-02] `3.C2 (গ)` — Circular Question Framing & Incomplete 4-Mark Board Solution
- **Location:** `types[2].cqs[1].parts[2]` (`id: "3.C2"`, part `গ`, 4 marks)
- **Issue:**
  1. `question_bn` asks: `"দেখাও যে (ii) নং রাশির 15তম পদ এবং 100তম পদের মধ্যে প্রথমটি 28 দিয়ে বিভাজ্য।"` Giving away `"প্রথমটি 28 দিয়ে বিভাজ্য"` makes computing the 100th term pointless unless comparing divisibility of both.
  2. `teacher_solution_bn` computes `"100তম পদ $= 100^2 - 1 = 9999$"` and stops abruptly without checking or stating whether `9999` is divisible by `28` (`$9999 = 28 \times 357 + 3$, ভাগশেষ $3 \neq 0$, তাই বিভাজ্য নয়).
- **Required Fix:** Rephrase to ask `"(ii) নং রাশির 15তম ও 100তম পদ নির্ণয় করো এবং কোনটি 28 দ্বারা নিঃশেষে বিভাজ্য তা যাচাই করো"` (or show both divisibility checks explicitly in `teacher_solution_bn`).

### [MAJ-03] `7.C1 (খ)` — Out-of-Syllabus Proof Notation (`\equiv`, `\pmod 4`) for Class 8
- **Location:** `types[6].cqs[0].parts[1]` (`id: "7.C1"`, part `খ`, 4 marks)
- **Issue:** `teacher_solution_bn` writes `"$130 \equiv 2 \pmod 4$, কিন্তু দুটি বর্গের অন্তর কখনো $4k+2$ আকারের হয় না"` — modular congruence (`\equiv`, `\pmod 4`) is **not** in the Class 8 NCTB syllabus, and the claim is stated without proof (insufficient for a 4-mark Class 8 board answer). Also, `question_bn` says `"দুটি বর্গের ... অন্তররূপে"` without specifying `"দুটি স্বাভাবিক/পূর্ণসংখ্যার বর্গের"` (real numbers like $(\sqrt{131})^2 - 1^2$ aren't excluded in the prompt).
- **Required Fix:** Specify `"দুটি পূর্ণ/স্বাভাবিক সংখ্যার বর্গের"` in `question_bn`, and prove impossibility using Class-8-standard factorization: $a^2 - b^2 = (a+b)(a-b) = 130$. Testing all factor pairs $(1,130), (2,65), (5,26), (10,13)$ shows one factor is always odd and one even, so $a = \frac{\text{sum}}{2}$ is never a whole number.

### [MAJ-04] CQ Step Completeness Gaps for Full Board Marks (2+4+4 Rubric)
Strict Bangladeshi board examiners deduct 1 mark per omitted justification step on 4-mark (খ/গ) solutions:
- **`2.C1 (খ)` & `2.C2 (গ)` [4 marks each]:** List differences (`11, 13, 15, 17` and `3, 6, 9, 12`) without showing the explicit subtractions (`$49-38=11, 62-49=13,\dots$` and `$4-1=3, 10-4=6,\dots$`) and second-order difference (`$13-11=2$`).
- **`4.C1 (খ)` & `5.C2 (খ)` [4 marks each]:** Only decompose **2 terms** (`k=1, 2`) before stating `$7k+3$` / `$5k+3$`, violating Type 3's own rubric note (Line 633: `"অন্তত 3টি পদ ভেঙে দেখালে বোর্ডে পূর্ণ নম্বর নিশ্চিত হয়"`). Similarly, **`M.C1 (খ)` [4 marks]** jumps directly from `"পার্থক্য 6"` to `"রাশি $= 6k+1$"` with 0 term decompositions.
- **`4.C1 (গ)`, `7.C2 (গ)`, `M.C1 (গ)` [4 marks each]:** Skip writing the explicit formula (`সমষ্টি = ((১ম পদ + শেষ পদ) × পদসংখ্যা) / 2`) and declaring `১ম পদ` before substitution. Additionally, `7.C2 (গ)` checks $16-1^2, 16-2^2, 16-3^2$ and should explicitly show `$16-4^2=0$` before stating `0` is not a natural number.
- **`1.C1 (খ)` [4 marks]:** Uses `$(10x+y)+(10y+x)=11(x+y)$` without defining variables $x, y$ (`x=6, y=9`).
- **`6.C1 (খ), (গ)` [4 marks each]:** Verify row sums and diagonal sums, but omit **column sum** verification (columns = 15 for $3\times 3$; columns = 34 for $4\times 4$) and a brief note on the construction steps.

---

## Minor Findings

1. **Source Tag Precision (`[source]`):**
   - **`1.S1` & `4.1`:** Tagged `[NCTB অনু. 1]`, whereas Sieve of Eratosthenes is in text section `NCTB অনুচ্ছেদ 1.1` (1–100) and `1+2+...+10` is in `NCTB অনুচ্ছেদ 1.3` (compare `4.7` which accurately uses `[NCTB 1.3]`).
   - **`types[2].half_solved_bridge`:** Tagged `[ময়মনসিংহ বোর্ড 2019 CQ (খ)]` without `আদলে`, though `"ও 20তম পদ নির্ণয় করো"` was added.
2. **Stem / Question Clarity:**
   - **`5.C2`:** Stem defines `(ii) $5k+2$` without mentioning geometric figures/line segments, while `(গ)` asks for `"প্রথম 91টি চিত্র তৈরি করতে মোট কতটি রেখাংশ দরকার?"`.
   - **`types[0].model_problem`:** Asks `"বিয়োগফল কত দ্বারা নিঃশেষে বিভাজ্য হবে?"` (297 has divisors 3, 9, 11, 27, 33, 99, 297); phrasing as `"99 দ্বারা নিঃশেষে বিভাজ্য কি না যাচাই করো"` (as in `1.C1 (গ)`) is sharper.
3. **Prose & Typography Polish:**
   - **`types[5].concept_bullets_bn[2]`:** Contains self-contradictory conversational phrasing (`"রেখে দাও? নয়—কর্ণের সংখ্যাগুলো ... উল্টো ক্রমে বদলে দাও!"`); state the rule directly.
   - **`types[5].title_bn`:** Uses ASCII `3x3 ও 4x4` instead of `3×3 ও 4×4`.
4. **KaTeX `unicodeTextInMathMode`:**
   - `types[3].concept_bullets_bn[0]` and `cheat_sheet.items[3].formula_bn` place Bengali inside `\text{...}` inside `$...$` (`$\text{সমষ্টি} = \frac{(\text{1ম পদ} + \text{শেষ পদ}) \times \text{পদসংখ্যা}}{2}$`). It renders with `throwOnError: false`, though KaTeX logs strict-mode warnings and falls back to system font inside fractions.
