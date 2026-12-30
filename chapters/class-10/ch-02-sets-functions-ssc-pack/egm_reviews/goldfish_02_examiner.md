# EGM Goldfish #2 — Strict NCTB SSC Board Examiner Audit
**Target:** `/home/antigravity/nctb-math-mastery-notebooks/chapters/class-10/ch-02-sets-functions-ssc-pack/verified/ch02_content.json`  
**Scope Audited:** 6 types, 53 MCQs, 25 Short Qs, 12 CQs (all 10 marks: ক 2 + খ 4 + গ 4), 6 `model_problem`s, 6 `half_solved_bridge`s, `cheat_sheet`, `verification_suite` (40/40 pass via SymPy/Python).  
**Digit Rule:** Strict English ASCII digits (`0-9`) respected — NOT flagged (0 Bengali digits found).

## Severity Summary
| Severity | Count |
|---|---|
| **CRITICAL** | **1** |
| **MAJOR** | **7** |
| **MINOR** | **10** |

> **Overall Math Status:** Core mathematical answers and keys across all 53 MCQs, 25 Short Qs, 12 CQs, 6 model problems, 6 half-solved bridges, and 40 `verification_suite` items are **correct** (40/40 pass in Python/SymPy; `{\emptyset}` is never misused for the empty set). The sole **CRITICAL** item is a contradictory MCQ elimination trick pointing to the wrong option.

---

## CRITICAL (1)

1. **MCQ `5.3` `elimination_trick_bn` points to wrong option (`খ` instead of `ঘ`) and ties 3 options** (line 1068)
   - `correct_option` is **`ঘ`** (`$\frac{2}{x}$`), which is mathematically correct ($f(1/x)=\frac{2+x}{2-x} \Rightarrow \frac{f(1/x)+1}{f(1/x)-1}=\frac{4}{2x}=\frac{2}{x}$).
   - `elimination_trick_bn` currently says: `"$x=1 \Rightarrow f(1)=3 \Rightarrow \frac{4}{2}=2$ -> খ!"`
   - At $x=1$, **three options tie at 2**: `ক` ($2x=2$), `খ` ($2$), and `ঘ` ($\frac{2}{x}=2$). Worse, recommending `খ` directly contradicts `correct_option: "ঘ"`.
   - **Exact fix:** Test $x=4$ (uniquely gives `1/2`: `ক=8, খ=2, গ=2, ঘ=1/2`). Replace with:  
     `"$x=4$ বসাও: $f(1/4)=-3 \Rightarrow \frac{-3+1}{-3-1}=\frac{1}{2}$; শুধু ঘ ($\frac{2}{4}=\frac{1}{2}$) মেলে!"`

---

## MAJOR (7)

1. **Casio key-sequence inaccuracies & missing CW / fx-100MS caveats** (`T6` lines 1291–1322; `cheat_sheet` line 1772)
   - `ক্রমজোড় সমতা` lists `MODE → 5 (EQN) → 1` under header `Casio ES Plus / MS`. That sequence is **ES Plus only**. On **fx-100MS / fx-991MS**, EQN is `MODE → MODE → MODE → 1 (EQN) → 2 (Unknowns?)`.
   - Line 1321 names **`fx-100MS`** as a model for these hacks without warning that **`fx-100MS` has NO `CALC` key and NO `SOLVE` key** (only `fx-991MS`, `ES Plus`, and `CW` support them).
   - `SOLVE` row (`SHIFT → CALC`) omits the mandatory `ALPHA + CALC` (`=`) entry key and final `=` to execute (`Solve for X` → `=`).
   - Title/trigger promise **Casio MS/ES/CW**, yet **zero `fx-991CW` sequences** are given (`HOME → Equation → Simul Equation → 2 Unknowns`; `HOME → Equation → Solver`; `HOME → Calculate`).
   - **Exact fix:** Split table columns/notes into `MS (991MS/100MS)`, `ES Plus`, and `CW`, add the `fx-100MS` no-CALC/SOLVE warning, and add `ALPHA + CALC (=)` + `=` for `SOLVE`.

2. **Four `n = 4` Power-Set CQs omit the full 16-element `P(...)` listing in Teacher Master Answer Sheet** (`2.C1(খ)` line 467, `2.C2(খ)` line 493, `6.C1(গ)` line 1567, `M.C1(খ)` line 1704)
   - All four write placeholders (`"16টি উপসেট {} বন্ধনীসহ লিখলে..."`) instead of enumerating the 16 subsets inside outer `{ ... , \emptyset }`. A 4-mark SSC board key must display all 16 subsets explicitly (unlike `1.C1(খ)`, `2.C1(গ)`, `6.C2(খ)`, `M.C2(গ)`, which do list them).
   - **Exact fix:** Expand all four `teacher_solution_bn` fields to print the full 16-element power set with outer `{}` and trailing `\emptyset` (ordered `4 → 3 → 2 → 1 → 0`), plus `n(P(...)) = 16 = 2^4 = 2^n`.

3. **CQ `1.C1(গ)` Teacher Solution skips RHS computation** (line 201)
   - Shows `A × (B ∩ C)` (6 pairs), then writes `"(A×B) ও (A×C)-এর সাধারণ উপাদানও একই 6টি জোড় (প্রমাণিত)।"` — skipping `A × B` (8 pairs), `A × C` (10 pairs), and `(A × B) ∩ (A × C)`. Loses 2–3 marks in SSC board grading.
   - **Exact fix:** Explicitly write:
     - $A \times B = \{(2,2),(2,3),(2,5),(2,7),(3,2),(3,3),(3,5),(3,7)\}$
     - $A \times C = \{(2,3),(2,4),(2,5),(2,7),(2,9),(3,3),(3,4),(3,5),(3,7),(3,9)\}$
     - $(A \times B) \cap (A \times C) = \{(2,3),(2,5),(2,7),(3,3),(3,5),(3,7)\} =$ বামপক্ষ (দেখানো হলো)।

4. **Internal tutor / YouTube ID attribution mismatch** (`T2` lines 213–214, `T3` lines 511–512 vs `selected_tutors` lines 12–27)
   - `selected_tutors[0]` assigns `gCe1DMMxAFk` to **রাকিব ভাই (Rakib's Classroom — Casio hacks)**.
   - Yet `T2_BoardPowerSetProof` and `T3_BoardSetIdentities` credit `gCe1DMMxAFk` to **চমক হাসান ভাই**.
   - Meanwhile `selected_tutors[2]`'s ID `yCCzPNvnXXw` (চমক হাসান ভাই — `2^n` ও ফাংশন) is unused in every type, and `T1` uses `nBN8pE0khts` (not listed in `selected_tutors`).
   - **Exact fix:** Reconcile `tutor_qr_url`/`tutor_credit_bn` in `T2` and `T3` to Chamok Hasan's actual video ID (e.g. `yCCzPNvnXXw`) and verify `nBN8pE0khts` in `selected_tutors`.

5. **Factual NCTB exercise-number error (`Q15` → `Q16`)** (`MCQ 5.6` line 1104, `5.C1` line 1223)
   - Both cite `[NCTB 2.2 Q15]` for $\frac{x^4+x^2+1}{x^2}$ / $g(t)=\frac{t^4+t^2+1}{t^2}$.
   - In the classic NCTB Class 9–10 General Math textbook, $g(x)=\frac{1+x^2+x^4}{x^2}$ (`g(1/x²)=g(x²)`) is **Exercise 2.2 Q16** (not Q15).
   - **Exact fix:** Change `[NCTB 2.2 Q15]` → `[NCTB 2.2 Q16]` in `5.6` and `5.C1`.

6. **Unhandled `c = 0` division in `T4 model_problem`** (lines 749, 756)
   - Stem only assumes `$a \ne \pm c$` (does **not** state `$c \ne 0$`), yet Step 2 divides by `c` (`$y = \frac{ax}{c}$ (যদি $c \ne 0$)`) and never resolves the `c = 0` branch (`ax=0 ⇒ x=0=c`, `ay=a² ⇒ y=a`).
   - **Exact fix:** Either add `c ≠ 0` to line 749 (matching `4.C1(গ)` line 942) OR solve by elimination (`a·(i) - c·(ii) ⇒ (a² - c²)x = c(a² - c²) ⇒ x = c`, explicitly noting `a ≠ ±c ⇒ a² - c² ≠ 0`) with zero division by `c`.

7. **Systematic missing domain restrictions on rational functions** (`T5 model_problem`, `5.3`, `5.4`, `5.5`, `5.6`, `5.8`, `5.10`, `5.S3`, `5.S4`, `5.C1`, `M.6`, `M.C1`)
   - In `5.C2` (line 1249) `y ≠ 0` is properly included, but other rational function stems omit non-zero denominator conditions:
     - `T5 model_problem` (994), `5.4` (1074), `5.S3` (1197): add `$y \ne 0$`
     - `5.6` (1104), `5.8` (1134), `5.C1` (1223 for `g(t)`): add `$x \ne 0$` / `$t \ne 0$`
     - `5.3` (1059): add `$x \ne 0, 2$` (and `$x \ne \frac{1}{2}$` for $f(x)$)
     - `5.5` (1089): add `$x \ne 0, \frac{3}{2}$` (and `$x \ne \frac{2}{3}$` for $f(x)$)
     - `5.10` (1164): add `$x \ne 1$`
     - `5.S4` (1205), `5.C1` (1223, 1240): add `$x \ne \frac{1}{3}$` for $f(x)$, and `$x \ne 0, \pm\sqrt{3}$` for $f(1/x^2)$
     - `M.6` (1676): add `$x \ne 2$`
     - `M.C1` (1692, 1709): add `$x \ne \frac{3}{2}$` for $f(x)$, and `$x \ne 0, \frac{2}{3}$` for $f(1/x)$

---

## MINOR (10)

1. **`T2 model_problem` missing combined `P(A)` line with outer braces** (lines 225–247): Lists subsets across Steps 2–4 and says `"বাইরে { } দিয়ে P(A) সম্পন্ন"`, without printing the actual combined expression `P(A) = { {2,3,5,7}, ..., \emptyset }`. Add it explicitly so students see exact board notation.
2. **Terminology slip in `T5 trap_alert_bn`** (line 1022): Calls `$\frac{f(1/x^2)+1}{f(1/x^2)-1}$` a `"বিপরীত ফাংশন"` (inverse function). Replace with `"মূলদ ফাংশনের যোজন-বিয়োজন রাশি"`.
3. **`MCQ 4.4` missing `$a \ne \pm c$`** (line 829): Without it, e.g. $a=c=1$ allows $(x,y)=(1,1)$ matching option `ক` as well as `গ`. Add `($a \ne \pm c$)`.
4. **Inverse componendo-dividendo missing `$k \ne 1$`** (`T5` line 990, `cheat_sheet` line 1767): Add `$k \ne 1$` to `$\frac{u+1}{u-1}=k \Rightarrow u=\frac{k+1}{k-1}$`.
5. **Short Q `2.S1` teacher solution incomplete** (line 415): Prompt asks to show the `1+4+6+4+1` breakdown for `n=4`, but solution only writes `"মোট 16টি = 2^4।"`. Show the 5 subgroup counts (4-elem: 1, 3-elem: 4, 2-elem: 6, 1-elem: 4, 0-elem: 1).
6. **CQ wording & minor intermediate steps:**
   - Questions asking `"দেখাও যে"` conclude with `(প্রমাণিত)` in `1.C1(খ)`, `1.C1(গ)`, `2.C1(খ)`, `2.C2(খ)`, `3.C1(গ)`, `5.C1(খ)`, `6.C1(খ)`, `6.C1(গ)`, `M.C1(খ)` — standard SSC convention is `(দেখানো হলো)`.
   - Add explicit intermediate checks: `U = {1,2,3,4,5,6,7}` in `3.C1(ক)/(খ)`; `A ∩ B = {1,3,5} ∩ {2,4,6} = ∅` in `3.C1(ক)`; `x=5 ⇒ y=10 ∉ B` in `4.C1(খ)`; `x=4 ⇒ y=5 ∉ P` in `M.C2(খ)`; `a ≠ ±c ⇒ a² - c² ≠ 0` in `4.C1(গ)`; `((3+x²)+(3-x²))/((3+x²)-(3-x²))` in `5.C1(গ)`; `15x = 15` step in `6.C2(খ)`.
7. **Calculator MCQ minor gaps** (`6.4` line 1409, `6.10` line 1499, `6.S3` line 1525): `6.4` trick mentions `log2(32)` (absent on MS models); `6.10` should mention typing `X` in place of `k` for `SOLVE`; `6.S3` should note `HOME → Calculate` for `fx-991CW`.
8. **Wording precision in `T1`** (lines 61, 149): `T1 model_problem` says `"ধনাত্মক পূর্ণসংখ্যা"` — prefer `"স্বাভাবিক সংখ্যা (ℕ)"` to match stem. `1.5` trick says `"2 বাদ, 9 বাদ"` — add `"1 বাদ"` (since `1 ∈ C` is not prime).
9. **`T4 visual_block` label & `4.C2(গ)` syllabus note** (lines 714–715, 968): Mapping diagram says `"ডোমেন S"`, `"রেঞ্জ S"` without defining `S` in title/caption. Note that `"এক-এক ফাংশন"` in `4.C2(গ)` is formally Higher Math Ch 1.2 (fine for SSC enrichment/Cadet, worth tagging).
10. **Redundant / repeated problems across sections:** `6.1` ≈ `T6 model_problem`; `6.4` = `2.2`; `6.6` ≈ `4.2`; `6.8` = `T6 half_solved_bridge`; `1.S1` ≈ `T1 model_problem`; `2.C2(ক,খ)` ≈ `T2 model_problem`. Consider fresh numerical variants for better practice coverage.

---

## Checklist Verification Summary
- **Math accuracy:** 53/53 MCQs, 25/25 Short Qs, 12/12 CQs, 6/6 `model_problem`s, 6/6 `half_solved_bridge`s verified correct (only `5.3` `elimination_trick_bn` fails).
- **CQ 10-mark structure:** All 12 CQs sum to 10 marks (`2 + 4 + 4`).
- **`P(A)` braces & `\emptyset`:** Zero `{\emptyset}` misuse; outer-brace rule stressed correctly; 4 CQs + `T2 model_problem` need explicit full 16-element listings.
- **Casio key sequences:** Needs MS vs ES Plus vs CW separation and `fx-100MS` no-CALC/SOLVE warning (MAJOR #1).
- **Rational domain restrictions:** Missing across 12 items (MAJOR #7).
- **Factual `[source]` tags:** Two concrete issues found (`gCe1DMMxAFk` misattributed to Chamok Hasan in T2/T3; `NCTB 2.2 Q15` should be `Q16` in `5.6` and `5.C1`).
- **`verification_suite`:** All 40 entries contain valid Python syntax (`**` intact in raw JSON) and pass 40/40.
