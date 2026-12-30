# EGM Goldfish #2 — Strict NCTB SSC Board Examiner Audit
**Chapter:** Class 9 General Math — Chapter 2: Sets & Functions (`সেট ও ফাংশন`)  
**Audited File:** `/home/antigravity/nctb-math-mastery-notebooks/chapters/class-09/ch-02-sets-functions/verified/ch02_content.json`  
**Scope Verified:** 7 types, 7 `model_problem`, 7 `half_solved_bridge`, 57+6 = 63 MCQs, 30 Short Qs, 12+2 = 14 CQs (all `2+4+4 = 10` marks), `cheat_sheet`, `visual_block`s, and 45 `verification_suite` entries.  
**Note:** Strict English ASCII digits (`0-9`) rule respected (not flagged).

## Severity Summary

| Severity | Count | Status |
|---|---|---|
| `CRITICAL` | **1** | Must fix before print |
| `MAJOR` | **6** | Strongly recommended before print |
| `MINOR` | **7** | Rigor, polish & QA improvements |

## Section-by-Section Sign-Off Checks
- **Math accuracy of MCQs / SQs / CQs / bridges / models:** All numerical answers and algebraic identities verified with Python/SymPy — **PASS**, except `2.C2` (invalid universal set) and `7.8`'s broken elimination trick (`x = 1` tie).
- **`P(A)` braces & empty-set rigor:** Every `P(...)` listing (`T2 model`, `2.S1`, `2.C1খ`, `2.C1গ`, `2.C2খ`, `6.C2গ`, `M.C1খ`, `2.4`) includes outer `{ ... }` braces and bare `\emptyset` (never `{\emptyset}` for empty set) — **PASS**.
- **Relation domain/range bounds:** All `y ∈ B` / `y ∈ A` membership exclusions (`(5,10)`, `(3,4)`, `(±2,4)`, `(1..3, 5/7/9)`, `(±2,3)`) correctly applied — **PASS** (minor domain nuance noted in `m-06`).
- **CQ mark allocations:** All 14 CQs strictly follow `[2, 4, 4] = 10` marks — **PASS** (step-completeness deductions noted in `M-04`).
- **Rational function undefined denominators:** **FAIL** — missing domain restrictions across `T7` & `M.C1` (`M-02`).
- **Factual `[source]` tags & tutor credits:** **FAIL** — `T1` tutor/video mismatch, unlisted `T7` video ID, vague board/guide tags (`M-03`, `M-06`).

---

## `CRITICAL` Findings (1)

### `C-01` — `2.C2` (L534–L553) & `C9-2-V15` (L2335–L2354): Universal Set Violation (`A ⊄ U`)
- **Issue:** Stem defines `U = {x ∈ ℕ : x মৌলিক সংখ্যা এবং x ≤ 7} = {2, 3, 5, 7}` and `A = {x ∈ ℕ : x² - 3x + 2 = 0} = {1, 2}`. Since `1 ∈ A` and `1 ∉ U`, **`A` is NOT a subset of `U`**. Under NCTB/standard set theory, the complement `A' = U \ A` is invalid unless `A ⊆ U`. `verification_suite` entry `C9-2-V15` blindly computes `U \ A = {3, 5, 7}` without asserting `A ⊆ U`.
- **Exact Fix (Option A — preserves `গ` ratio `2:1`):** Change `A` in `2.C2` stem to `$A = \{x \in \mathbb{N} : x$ জোড় মৌলিক সংখ্যা$\}$` (giving `A = {2} ⊆ U`, `A' = {3, 5, 7}`, `n(P(U)) = 16 = 2 × 8 = 2·n(P(A'))`) and relabel source tag `[সিলেট বোর্ড 2023 আদলে]`. Update `C9-2-V15` to `A: [2]`.
- **Alternative (Option B):** Change `U` to `{1, 2, 3, 5, 7}` (`n = 5`, `n(P(U)) = 32`) and update `2.C2গ` from `দ্বিগুণ` to `চারগুণ` (`32 : 8 = 4 : 1`). Add `assert set(A).issubset(set(U))` to the `complement` verifier.

---

## `MAJOR` Findings (6)

### `M-01` — `7.8` (L1793–L1794): False `elimination_trick_bn` & `hint_bn` (`x = 1` Tie)
- **Issue:** Claims `"দ্রুত x=1 বসাও: f(1)=2 ⇒ (2+1)/(2-1)=3 -> কেবল খ দেয় 3!"`. At `x = 1`, **both** `ক` (`3x² = 3`) and `খ` (`3/x² = 3`) evaluate to `3` (`গ = 1/3`, `ঘ = 1/3`). Students using this trick cannot distinguish `ক` from `খ`.
- **Exact Fix:** Replace `x = 1` with `x = 2`:
  - `f(1/2²) = f(1/4) = (3/4 + 1)/(3/4 - 1) = -7 ⇒ (-7 + 1)/(-7 - 1) = 3/4`.
  - Options at `x = 2`: `ক = 12`, `খ = 3/4` (unique match), `গ = 4/3`, `ঘ = 1/12`.

### `M-02` — Missing Undefined-Denominator / Domain Restrictions on Rational Functions
- **Affected items & exact fixes:**
  - `T7 model_problem` (L1648) & `7.8` (L1784): Append `($x \ne 0, \pm\sqrt{3}$)` (`x = 0` breaks `1/x²`; `x = ±√3` zeroes `3/x² - 1`).
  - `7.9` (L1800) & `7.C1` (L1876, L1887): Append `($x \ne 0, \frac{3}{2}, \frac{1}{3}$)` (`x = 0` breaks `x⁻¹`; `x = 3/2` zeroes `3/x - 2`; `x = 1/3` zeroes `f(x⁻¹) - 1`). In `7.C1গ` (L1894), note `x = 5` is valid since `5 ∉ {0, 3/2, 1/3}`.
  - `7.10` (L1816): Append `($y \ne 0$)` and explicitly state `a ≠ 0` before dividing `a² + 1 = 7a` by `a`.
  - `M.C1` stem (L2019): Append `($x \ne 1$)` to `f(x) = (x+2)/(x-1)`. In `M.C1গ` (L2037), note `f(x) ≠ 1` holds identically (`x + 2 = x - 1 ⇒ 2 = -1`, impossible).
  - `cheat_sheet` (L2104): Append `$b \ne 0, d \ne 0, a \ne b, c \ne d$` to the componendo-dividendo rule.

### `M-03` — Tutor Attribution Mismatch (`T1` L36–L37) & Unlisted Video ID (`T7` L1635–L1636)
- **Issue:** `selected_tutors` (L24–L26) maps `https://youtu.be/nBN8pE0khts` to `রাকিব ভাই (Rakib's Classroom)`, whereas `T1_SetRepresentation` (L36–L37) credits `চমক হাসান ভাই (nBN8pE0khts)`. Also `T7_FunctionsEvaluation` cites `yCCzPNvnXXw` (`চমক হাসান ভাই`), which is missing from `selected_tutors`.
- **Exact Fix:** Change `T1_SetRepresentation.tutor_credit_bn` to `"রাকিব ভাই (nBN8pE0khts) + NCTB 2.1"` (or switch its URL to `gCe1DMMxAFk` if crediting Chamok Hasan). Add `yCCzPNvnXXw` to `selected_tutors`.

### `M-04` — Board-Marks CQ Step-Completeness Gaps (10-Mark Rubric Deductions)
- **`5.C1খ` (L1266, 4 marks):** Jumps from `(i) - (ii)` straight to `(c² - d²)x = cd(c - d)` without writing `(i)×c - (ii)×d` (or substituting `y = -x` from `(c - d)(x + y) = 0`), writes redundant `(যদি c ≠ d)` even though `c² ≠ d²` guarantees both `c ≠ d` and `c + d ≠ 0` (the actual divisor), and skips deriving `y = -cd/(c+d)` (`"একইভাবে"`). **Fix:** From `(c-d)(x+y)=0` and `c² ≠ d²` (`c≠d, c+d≠0`), write `y = -x`, substitute into `(i)` to get `(c+d)x = cd ⇒ x = cd/(c+d)`, then `y = -x = -cd/(c+d)`.
- **`5.C2খ` (L1292, 4 marks):** Jumps from `4x = 20 ⇒ x = 5, y = 2` without showing substitution of `x = 5` into `x - 2y = 1`. **Fix:** Add explicit step `5 - 2y = 1 ⇒ 2y = 4 ⇒ y = 2`.
- **`4.C1ক–গ` (L1043–L1055, 10 marks):** Omits `% → জন` conversion (`100 এর 70% = 70 জন`), omits Venn formula `n(B∪E) = n(B) + n(E) - n(B∩E)`, and omits diagram note/step in `গ` (`n(E \ B) = 60 - 45 = 15` + draw labeled Venn diagram). **Fix:** Add explicit `n(U), n(B), n(E), n((B∪E)')` assignments and formulas.
- **`7.C1খ` (L1888, 4 marks):** Jumps directly to `f(x⁻¹) = (4-5x)/(3-2x)`. **Fix:** Show `f(1/x) = (4/x - 5)/(3/x - 2)` and multiplying numerator & denominator by `x` (`x ≠ 0`).
- **`7.C2খ` (L1914, 4 marks):** Skips dividing `a² + 1 = 7a` by `a` (`a ≠ 0`) and skips the identity `(a + 1/a)² - 2·a·(1/a)`. **Fix:** Show both algebraic steps explicitly.
- **`M.C2ক–গ` (L2050–L2062, 10 marks):** `ক` omits checking `x = 1, 2, 3 ∈ A` in `B`; `খ` claims `এক-এক ফাংশন` without first verifying `R` is a function; `গ` asserts `R ⊂ A × B` without listing `A × B = {(1,2),(1,4),(1,6),(2,2),(2,4),(2,6),(3,2),(3,4),(3,6)}`. **Fix:** Add those 3 steps.
- **`1.C1খ` (L244, 4 marks):** Omits prime-square check (`2²=4, 3²=9, 5²=25, 7²=49 ≤ 50; 11²=121 > 50`) and explicit `U \ A` set-difference line. **Fix:** Add both lines.

### `M-05` — Syllabus Scope Mismatch: `এক-এক` / `সার্বিক ফাংশন` (`6.S5` L1569, `M.C2খ` L2055, `6.3` L1414/1416)
- **Issue:** In Bangladesh's NCTB curriculum, injective (`এক-এক`) and surjective (`সার্বিক`) functions belong to **Higher Math Ch 1.2**, NOT General Math Ch 2.2. Neither `T6 concept_bullets_bn` nor `cheat_sheet` defines `এক-এক ফাংশন`, yet `6.S5` (tagged `[Ch 2.2]`) and `M.C2খ` (4 marks) directly test it.
- **Exact Fix:** Either add a short `"উচ্চতর সেতু"` definition of `এক-এক ফাংশন` in `T6 concept_bullets_bn` and update the source tags, OR replace the `এক-এক` prompt in `6.S5`/`M.C2খ` with standard General Math Ch 2.2 checks (`ফাংশন কি না`, `ডোমেন/কোডোমেন/রেঞ্জ` comparison).

### `M-06` — Factual `[source]` Tag Precision & Missing Provenance
- **Issue:**
  - Bare `[সিলেট বোর্ড 2023]` appears on 8 items across MCQ/SQ/CQ (`1.1`, `1.S2`, `2.C2`, `3.2`, `3.3`, `7.1`, `7.10`, `7.C2`) without distinguishing `MCQ` vs `ক`/`খ`/`গ` (and `2.C2` cannot be verbatim given `C-01`).
  - Vague/unverifiable placeholders appear on `T2 model_problem` (`[SSC Board #1 (খ) আদলে]`), `4.3`/`4.S2` (`[Guide]`), `4.bridge` (`[eNoteShare আদলে]`), `7.6` (`[Rakib Calc Hacks]`), `7.S1` (`[Rakib Slide 12]`), `2.S2` (`[Board MCQ আদলে]`), `2.S4`/`4.5`/`4.S3`/`3.S4` (`[SSC আদলে]`), and `2.10` (`[চমক হাসান ভাই]`).
- **Exact Fix:** Standardize tags to `[<Board> <Year> <MCQ|ক|খ|গ>]` or `[NCTB <Ex> <Q#>]`, add `আদলে` whenever modified, and replace bare `[Guide]` / `[SSC আদলে]` placeholders with verified board/textbook IDs.

---

## `MINOR` Findings (7)

1. **`m-01` — `C9-2-V32` (L2701):** Uses Python float `-1/3`, giving `-5.00000000000000 != -5` under strict SymPy equality. **Fix:** Use `Rational(-1, 3)`.
2. **`m-02` — Context-dependent stems:** `3.S3` (`একই সেটগুলোর জন্য`), `4.5` (`উপরের প্রশ্নে`), `6.2` (`উপরের S অন্বয়ের`), `6.3` (`উপরের S = ...`), `6.S5` (`উপরের R অন্বয়টি`). **Fix:** Inline the referenced sets/data so items stand alone if reordered.
3. **`m-03` — `T4` `visual_block.shade` mismatch (L893–L898):** `shade: "diff_ab"` shades only `A \ B` (`52`), while `caption_bn` emphasizes filling the middle `13` first (`52+13+35=100`). **Fix:** Switch `shade` to `"intersection"` (or note in caption that shaded area is `শুধু বাংলা = 52`).
4. **`m-04` — Minor step polish in remaining CQs:** Add `$2, 3 \in \mathbb{N}$` (`1.C1ক`), prime list `≤ 6` (`3.C1ক`), `n(P)=2, n(Q)=3` (`5.C2ক`), squaring check `(-3)²..3² ≤ 9` (`6.C1ক`), explicit `g(2)` substitution (`7.C1ক`), intermediate `U \ M`, `U \ N`, `(A∪B) ∩ C`, `(A×B) ∩ (A×C)` lines (`3.C1গ`, `3.C2খ`, `5.C1গ`), `a²·(1/a²)=1` (`7.C2গ`), and `n(A∩B)=3` grouped subset listing (`M.C1খ`).
5. **`m-05` — Subset symbol legend:** `\subset` (4×) is used consistently for proper subset and `\subseteq` (2×) for general subset. **Fix:** Add a 1-line symbol key in `T1`/`T2` (`⊂` = প্রকৃত উপসেট, `⊆` = উপসেট) so students do not conflate them.
6. **`m-06` — `6.S5` strict relation-vs-function nuance (L1569–L1571):** For `A = {-2,-1,0,1,2}` and `R = {(-1,1),(0,0),(1,1)}`, `Dom R = {-1,0,1} ≠ A`. Clarify briefly that `R` is a function on its domain `Dom R → A` (since no 1st coordinate repeats), though `-2, 2 ∈ A` have no image in `A`.
7. **`m-07` — `5.4` framing & minor duplication:** `5.4` (`x+y=7` and `x-y=5`) is linear equations rather than ordered-pair equality; rewrite as `(x+y, x-y) = (7, 5)` to fit Type 5. Note intentional spaced-recall repeats across sections (`1.3`/`T1 model`, `3.1`/`T3 bridge`, `5.2`/`T5 bridge`, `5.3`/`T5 model`, `5.6`/`5.S3`, `5.7`/`5.S2`, `6.4`/`6.S2`, `7.4`/`T7 bridge`/`7.S4`, `7.7`/`7.S2`, `7.8`/`T7 model`).
