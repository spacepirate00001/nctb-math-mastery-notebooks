# EGM Goldfish #2 — Strict NCTB Board Examiner Audit
**Chapter:** Class 8 Math — Chapter 2: মুনাফা (`class-08/ch-02-profit-interest`)  
**Audited File:** `/home/antigravity/nctb-math-mastery-notebooks/chapters/class-08/ch-02-profit-interest/verified/ch02_content.json` (read-only single-file audit)  
**Rule Compliance Note:** Strict English ASCII digits (`0-9`) are mandatory per user rule and are **NOT** flagged.

## Executive Summary
- **Arithmetic & Answer-Key Verification:** **122/122** independent exact checks (`fractions.Fraction`) **PASSED**, **48/48** `verification_suite` entries **PASSED**, all `correct_option` keys match valid unique options, all 12 CQs total **2 + 4 + 4 = 10 marks**, and zero items lack a `[source]` tag.
- **Finding Counts:**
  - **CRITICAL:** **4**
  - **MAJOR:** **7**
  - **MINOR:** **6**

> **Release Verdict:** **HOLD — Fix the 4 CRITICAL issues (ambiguous Type 6 stems, `NCTB 2.1 Q15` OCR distortion, `cheat_sheet` `100/r%` formula error, and unproved `Pr^2` in 4-mark CQ) and MAJOR items before final board-ready print.**

---

## CRITICAL Findings (4)

### C1. Missing `"চক্রবৃদ্ধি মূলধন"` in 5 Type 6 items creates mathematically ambiguous stems (2 MCQs have BOTH simple & compound answers in the options!)
- **Where:** `MCQ 6.3` (L1377), `MCQ 6.5` (L1407), `MCQ 6.8` (L1452), `MCQ 6.10` (L1484), `SQ 6.S4` (L1526).
- **Why it breaks grading:** In NCTB exams, `"1 বছরান্তে X টাকা ও 2 বছরান্তে Y টাকা"` without `"চক্রবৃদ্ধি মূলধন"` can validly be solved under **simple interest**:
  - `6.5`: Compound gives `18,750 টাকা` (**খ**), **simple gives `18,720 টাকা` (ক — literally in the options!)**
  - `6.8`: Compound gives `500 টাকা` (**খ**), **simple gives `498.75 টাকা` (ঘ — literally in the options!)**
  - `6.3`, `6.10`, `6.S4`: Simple gives `5.26%`, `624 টাকা`, `498.75 টাকা`.
  - *(Note: `6.4` and `M.5` correctly include `"চক্রবৃদ্ধি মূলধন"`.)*
- **Exact Fix:** Update all 5 stems to explicitly state `"1 বছরান্তে চক্রবৃদ্ধি মূলধন ... এবং 2 বছরান্তে চক্রবৃদ্ধি মূলধন ..."`.

### C2. `MCQ 3.8` (L629–639) & `C8-2-V13` (L1888) — Distorted `[NCTB 2.1 Q15]` figure (`9,900` → `1,900`) and missing `"প্রায়"`
- **Where:** `MCQ 3.8` (L629, L637–639) and `verification_suite` `C8-2-V13` (L1888–1890).
- **Issue:** In the actual NCTB Class 8 textbook Ex 2.1 Q15, Rodrick Gomez pays total profit **9,900 টাকা** (yielding exact **`11%`**). Changing it to **1,900 টাকা** (matching a known Satt Academy typo) yields the non-terminating decimal `19/9% = 2.111...%`, yet the item is tagged verbatim `[NCTB 2.1 Q15]` and option `ক` (`2.11%`) lacks `"প্রায়"` (approx.).
- **Exact Fix (preferred):** Change `1,900` → `9,900`, update options to include `11%` (correct), update solution to `90000r = 9900 ⇒ r = 11%`, and update `C8-2-V13` (`expected: "11"`). *(Fallback: keep `1,900`, change tag to `[NCTB 2.1 Q15 আদলে]`, and change option `ক` to `$2\frac{1}{9}\%$` or `প্রায় 2.11%`.)*

### C3. `cheat_sheet` (L1773) — Formula notation error: `n = 100/r%` and `n = 200/r%`
- **Where:** `cheat_sheet.quick_values_bn[1]` (L1773).
- **Issue:** Because `r% = r/100`, writing `100/r%` literally evaluates to `10,000/r` (e.g., for `10%`, `100 / 0.1 = 1,000`, NOT `10`!).
- **Exact Fix:** Replace with:
  `"দ্বিগুণ হতে সময়: n = 100/R (বা 1/r) | তিনগুণ হতে সময়: n = 200/R (বা 2/r) — যেখানে R হলো % ছাড়া হার (যেমন 10% হলে R = 10, r = 0.1)"`.

### C4. Unproved off-syllabus shortcut `$CI - SI = Pr^2$` used directly in 4-mark CQ answers (`M.C2গ`, `5.C2খ`, `4.C2গ`)
- **Where:**
  - `M.C2গ` (L1730, **4 marks**): Single line `"$CI - SI = Pr^2 = 3750 \times (0.1)^2 = \mathbf{37.50}$ টাকা।"` — Under NCTB board rubric, quoting an unproved shortcut in 1 line earns at most 1–2/4 marks.
  - `5.C2ক/খ` (L1278–1285): Asks for `"CI - SI-এর সূত্র"` as if `Pr^2` is a named textbook formula, and substitutes without deriving it.
  - `4.C2গ` (L1043–1044): Prompts `"$P r^2$ সূত্র দিয়ে যাচাই করো"` without showing its algebraic origin.
- **Exact Fix:**
  - In `M.C2গ`: Show full NCTB-valid solution (`$C = 3750(1.1)^2 = 4,537.50$`, `চক্রবৃদ্ধি মুনাফা = 787.50`, `সরল মুনাফা = 750`, `পার্থক্য = 37.50 টাকা`, with `Pr^2` only as optional check).
  - In `5.C2ক/খ` and `4.C2গ`: Add the 2-line derivation `$P(1+r)^2 - P - 2Pr = P(1+2r+r^2-1-2r) = Pr^2$` (or remove `"$Pr^2$ সূত্র দিয়ে"` from the prompt in `4.C2গ`).

---

## MAJOR Findings (7)

### M1. Misnumbered NCTB source tag: `[NCTB 2.2 Q9]` should be `[NCTB 2.2 Q10]` (5 references)
- **Fact Check:** NCTB Class 8 Ex 2.2 **Q9** is `"6,500 টাকা / 6,760 টাকা"` (1y/2y compound principal → find `P`). The `8.50% / 10,000 টাকা / 2 বছর` problem is **Q10**.
- **Where:** Type 4 `half_solved_bridge` (L844), `MCQ 4.6` (L932), `CQ 4.C2` (L1026), `C8-2-V22` (L1981), `C8-2-V23` (L1992).
- **Exact Fix:** Update all 5 labels from `Q9` to `Q10` (`CQ 4.C2` → `[NCTB 2.2 Q10 আদলে]`).

### M2. Type 2 title misstates NCTB exercise range (L290)
- **Where:** `T2_ProfitLossCostSelling.title_bn` (L290): `"(NCTB 2.1 Q1-5)"`.
- **Issue:** NCTB Ex 2.1 **Q4** (`10.5%, 2000, 5y`) and **Q5** (`10%→8%, 3000, 3y`) are simple profit (`I = Prn`), NOT profit-loss cost/selling problems.
- **Exact Fix:** Change `(NCTB 2.1 Q1-5)` → `(NCTB 2.1 Q1-3)`.

### M3. `CQ 5.C1গ` (L1262–1266) — Severe board-marks imbalance (1 subtraction for 4 marks)
- **Where:** `5.C1গ` (4 marks): `"2য় কিস্তির পর বাকি ঋণ = 3,672 - 2,000 = 1,672 টাকা।"`.
- **Issue:** A Bangladeshi board examiner will not assign 4 full marks to a single subtraction.
- **Exact Fix:** Rebalance the 10-mark split, e.g.:
  - `ক` (2m): 1ম বছরের চক্রবৃদ্ধি মুনাফা নির্ণয় করো (`400 টাকা`).
  - `খ` (4m): 1ম কিস্তি পরিশোধের পর অবশিষ্ট ঋণ এবং 2য় বছরের মুনাফা নির্ণয় করো (`3,400 টাকা`; `272 টাকা`).
  - `গ` (4m): 2য় কিস্তি পরিশোধের পর অবশিষ্ট ঋণ এবং 2 বছরে মোট কত টাকা মুনাফা হলো তা নির্ণয় করো (`1,672 টাকা`; `672 টাকা`).

### M4. Systemic Teacher CQ board-rigor gaps (missing justification lines, formulas, cross-part refs, and `উত্তর:` lines)
- **Most critical specific gaps:**
  - `3.C1ক` (L727) & `M.C2ক` (L1718): Jump directly to `1830 - 1578 = 252` / `5625 - 4500 = 1125` without writing the 2-equation subtraction (`আসল + n_2 বছরের মুনাফা = ...` minus `আসল + n_1 বছরের মুনাফা = ...`). Risks losing 0.5–1 mark out of 2.
  - `3.C2গ` (L765): Uses shortcut `$n = 100/9.2$` directly without showing `$n = \frac{I}{Pr} = \frac{5000}{5000 \times 0.092}$`.
  - `M.C1ক` (L1693): Jumps to `$1+r = 7260/6600$` without declaring `P, r` and writing equations `(i) P(1+r)=6600`, `(ii) P(1+r)^2=7260`.
  - `6.C1খ` (L1556): Missing `"মনে করি..."`, `"আমরা জানি, C = P(1+r)^n"`, and explicit `r = 1.04 - 1 = 0.04 = 4%` step.
  - Across **all 12 CQs**: teacher solutions generally omit `"দেওয়া আছে"`, `"আমরা জানি"`, `"'ক'/'খ' হতে পাই"`, and final `"উত্তর: ... [একক]"` lines expected in Bangladeshi board model scripts.
- **Exact Fix:** Standardize Teacher CQ solutions to follow: (1) `"দেওয়া আছে / 'ক' হতে পাই"` → (2) named formula → (3) substitution & simplification → (4) `"উত্তর: [মান] [একক]"`.

### M5. Redundant/broken Bangla phrasing in `CQ 5.C2` stem (L1273)
- **Where:** `"একই হার মুনাফায় 4% হারে একটি মূলধনের 2 বছরের সরল ও চক্রবৃদ্ধি মুনাফার পার্থক্য 3 টাকা।"`
- **Exact Fix:** `"বার্ষিক 4% মুনাফায় কোনো মূলধনের 2 বছরের সরল ও চক্রবৃদ্ধি মুনাফার পার্থক্য 3 টাকা।"`

### M6. Undefined non-NCTB symbols `$CI - SI$` inside student question stems (6 items)
- **Where:** `MCQ 5.2` (L1119), `MCQ 5.3` (L1134), `SQ 5.S1` (L1213), `SQ 5.S3` (L1229), `CQ 5.C2ক` (L1278), `MCQ M.4` (L1643).
- **Issue:** NCTB Class 8 textbook uses **`I`** for simple profit (never `SI`) and words (`"চক্রবৃদ্ধি মুনাফা"` or `C - P`) instead of `CI`. Using bare `$CI - SI$` in exam stems is non-standard.
- **Exact Fix:** Replace `$CI - SI$` in question stems with `"সরল ও চক্রবৃদ্ধি মুনাফার পার্থক্য"` (keep `CI - SI` only in concept notes/tricks once defined).

### M7. Sloppy draft self-correction left inside `MCQ 4.5` trick (L925)
- **Where:** `MCQ 4.5.elimination_trick_bn` (L925): `"400 (সরল) + 400×5% (20? না 1ম বছরের 200×5%=10) = 410!"`.
- **Exact Fix:** `"400 (সরল) + 1ম বছরের মুনাফার 5% (200 × 5% = 10) = 410!"`.

---

## MINOR Findings (6)

1. **`MCQ M.2` (L1623) `%` equality slip:** Writes `$r = \frac{100}{4} = 25\%$`, equating `25` to `0.25`. **Fix:** `"$r = \frac{1}{4} = 0.25 = 25\%$"`, or `"মুনাফার হার $= \frac{100}{4}\% = 25\%$"`.
2. **`MCQ 5.5` (L1165–1169) missing unit in options:** Add `"জন"` to all 4 options (`"11,025 জন"`, etc.).
3. **`MCQ 6.6` (L1422) & `CQ 6.C2খ` (L1581) implicit simple interest:** Add `"একই সরল মুনাফার হারে"` before `"আরও 3 বছর পর"` for complete clarity.
4. **`CQ 6.C1` stem grammar (L1544) & `6.C2গ` wording (L1588):** Change `"কোনো মূলধন 1 বছরান্তে..."` → `"কোনো মূলধনের 1 বছরান্তে..."`. In `6.C2গ`, note `"2 বছরের সরল মুনাফা-আসল 3,600 টাকা"` before `3,630 - 3,600 = 30`.
5. **`cheat_sheet` (L1742) rate formula consistency:** Type 1 (L46) writes `$r = \frac{I}{Pn} \times 100\%$`, whereas L1742 omits `× 100%`. **Fix:** `"$r = \frac{I}{Pn}$ (শতকরা হারে নিতে $\times 100\%$)"`.
6. **Sub-part provenance tags & verbatim repeats:**
   - `MCQ 1.3` `[NCTB 2.2 Q8]` asks only the SI sub-part of Q8 → tag `[NCTB 2.2 Q8 অংশ]` (similarly consider `অংশ`/`আদলে` for `3.1`, `3.3`, `3.4`, `6.1`, `6.4`, `6.5`, `6.6`, `6.7`, `6.9`, `6.S5`).
   - `MCQ 6.10` (L1492): Insert `$\frac{(25\times 26)(25\times 26)}{26\times 26}$` before `$\frac{25\times 25}{1}$` for clarity.
   - `MCQ 1.4, 1.5, 4.4, 4.6, 5.3, 5.4` and `SQ 2.S2, 4.S3, 5.S2` repeat their own type's `model_problem` / `half_solved_bridge` numbers verbatim (optional pedagogical variety improvement).
