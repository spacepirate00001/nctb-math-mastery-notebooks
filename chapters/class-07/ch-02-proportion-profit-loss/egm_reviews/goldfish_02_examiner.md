# EGM Goldfish #2 — Strict NCTB Board Examiner Audit
**File Audited:** `chapters/class-07/ch-02-proportion-profit-loss/verified/ch02_content.json` (Class 7 Math, Ch 2: সমানুপাত ও লাভ-ক্ষতি)  
**Scope:** 7 Types • 57 MCQs (51+6) • 28 Short Qs • 14 CQs (12+2, 10 marks each) • 7 `model_problem` • 7 `half_solved_bridge` • 48 `verification_suite` items • `cheat_sheet`

---

## Executive Summary & Severity Counts

- **Arithmetic & Computation Accuracy:** **PASS (0 calculation errors)**. All 48/48 `verification_suite` items, all 57 MCQ keys vs solutions, all 28 Short Qs, all 14 CQs (`ক=2, খ=4, গ=4`), all 7 `model_problem`s, and all 7 `half_solved_bridge`s are mathematically exact (verified via Python `sympy` + `fractions.Fraction`).
- **ASCII Digit Rule:** **PASS** (0 Bengali digits `০–৯` found).
- **LaTeX `$` Parity & Option Uniqueness:** **PASS** (0 odd `$` strings; 0 duplicate MCQ options; consistent option units).

| Severity | Count |
| --- | :---: |
| **CRITICAL** | **3** |
| **MAJOR** | **7** |
| **MINOR** | **7** |

---

## CRITICAL Findings (3)

### C1. Unlinked/orphaned stem & off-stem Part (গ) in `M.C1` (lines 1895–1919)
- **Issue:** Stem states `"খ তার প্রাপ্ত টাকার ওপর একটি ব্যবসা করে 15% লাভ করল"`, which is **never used** in (ক), (খ), or (গ). Worse, Part (গ) introduces a completely unrelated pipes-and-cisterns problem (`15, 20, -30 min`). Under NCTB Creative Question (`সৃজনশীল`) rules, all 3 parts must connect to the stem.
- **Exact Fix:** Replace Part (গ) with a question using `খ`-এর 15% লাভ (e.g., *"খ 15% লাভে ব্যবসা করার পর তার মোট টাকা কত হলো এবং তা ক ও গ-এর টাকার সাথে তুলনা করো?"*), and ensure `M.C1` uses a total divisible by 35 (see `m1`).

### C2. Undefined variables in `1.C2` stem (lines 346–369)
- **Issue:** Stem says `"অন্য দুটি অনুপাত 4 : 7 ও 10 : 7 দেওয়া আছে"` without declaring `ক : খ = 4 : 7` and `খ : গ = 10 : 7`. Parts (ক) and (গ) cannot be solved unambiguously without those labels.
- **Exact Fix:** Update stem to: `"… এবং ক : খ = 4 : 7 ও খ : গ = 10 : 7 দেওয়া আছে।"`.

### C3. 100% deterministic MCQ answer-key cycle (`ক, খ, গ, ঘ…`) across all 57 MCQs
- **Issue:** Every single consecutive MCQ from `1.1` through `M.6` rotates strictly `ক → খ → গ → ঘ → ক → খ → গ → ঘ` (T1: `কখগঘকখগঘকখ`, T2: `গঘকখগঘক`, T3: `খগঘকখগঘকখগ`, T4: `ঘকখগঘ`, T5: `কখগঘকখগ`, T6: `ঘকখগঘ`, T7: `কখগঘকখগ`, Mixed: `ঘকখগঘক`). Total counts look balanced (15/14/14/14), but any student spotting the cycle scores 57/57 without solving a single problem.
- **Exact Fix:** Randomly shuffle option order per MCQ independently (seeded RNG) so keys stay balanced (~14 each) with no sequential cycle.

---

## MAJOR Findings (7)

### M1. Non-existent NCTB exercise tag `[NCTB 2.4]` (`7.2`, line 1627; `7.S1`, line 1721)
- **Issue:** NCTB Class 7 Math Chapter 2 only has **অনুশীলনী 2.1, 2.2 ও 2.3** — there is NO `2.4`.
- **Exact Fix:** Re-tag both to `[NCTB 2.3]` or `[NCTB 2.3 আদলে]`.

### M2. Invalid CQ part label `[মেধাবী CQ-3ঘ]` & conflicting `[মেধাবী CQ-1]` / `[মেধাবী CQ-3]` tags
- **Issue:**
  1. NCTB Math CQs strictly have **ক, খ, গ** (2+4+4 = 10 marks), never **`ঘ`** (`7.5`, line 1672; `7.S4`, line 1745).
  2. `[মেধাবী CQ-3]` is assigned to **both** pipes-and-cisterns (`6.model_problem`, `6.C1`) **and** train-speed (`7.1`, `7.5`, `7.S4`).
  3. `[মেধাবী CQ-1]` is assigned to **both** 4-number proportion (`1.S1`) **and** calculator/watch profit-loss (`4.2`, `4.4`, `4.S2`, `4.C1`).
- **Exact Fix:** Audit against source sheet and assign unique CQ IDs (remove `ঘ` — use `ক/খ/গ` or `আদলে`/`অন্য স্কুল` tag).

### M3. Contextually absurd ratio order in `2.S3` (line 553)
- **Issue:** `"পিতা ও পুত্রের বয়সের ক্রমিক সমানুপাতী সম্পর্ক 1 : 3 = 3 : x"` implies **father : son = 1 : 3** (father younger than son!).
- **Exact Fix:** Change to `"পুত্র ও পিতার বয়সের…"` (or `"পুত্র, পিতা ও দাদার বয়সের ক্রমিক সমানুপাত 1 : 3 = 3 : x"`).

### M4. Ambiguous / extraneous discount clause in `M.C2(গ)` (line 1940)
- **Issue:** `"1,100 টাকা বিক্রয়মূল্যের ওপর 4% ভ্যাট যোগ করলে এবং 10% ছাড় না দিয়ে বিক্রি করলে ক্রেতাকে কত টাকা দিতে হবে?"` — no 10% discount is ever introduced in the stem, confusing students.
- **Exact Fix:** Delete `"এবং 10% ছাড় না দিয়ে বিক্রি করলে"` so it reads `"1,100 টাকা বিক্রয়মূল্যের ওপর 4% ভ্যাট যোগ করলে ক্রেতাকে মোট কত টাকা দিতে হবে?"` (or explicitly introduce a 10% marked-price discount scenario in the stem).

### M5. Specified method not executed in `1.C1(খ)` (4 marks, lines 334–335)
- **Issue:** Prompt explicitly asks `"ত্রৈরাশিক পদ্ধতিতে পিতা ও কন্যার বর্তমান বয়স নির্ণয় করো।"`, but the solution uses unitary `ভাগ` (`6 ভাগ = 12 ⇒ 1 ভাগ = 2`) and only puts one cross-product in parentheses for father, omitting the proportion setup for daughter.
- **Exact Fix:** Write both `ত্রৈরাশিক`/proportional setups explicitly:
  - পিতার বয়স $x$: `21 : 6 :: x : 12` $\Rightarrow x = \frac{21 \times 12}{6} = 42$ বছর।
  - কন্যার বয়স $y$: `6 : 4 :: 12 : y` $\Rightarrow y = \frac{4 \times 12}{6} = 8$ বছর।

### M6. Incomplete Teacher CQ board-marking steps (risk of losing 1–2 marks per CQ)
- **`5.C2(খ)` (4 marks, line 1338):** Only 1 line (`সম্পূর্ণ কাজ = 480/47 = 10 10/47 দিনে।`). Add: `(ক) থেকে পাই, 1 দিনে করে 47/480 অংশ` → `47/480 অংশ করে 1 দিনে` → `1 বা সম্পূর্ণ অংশ করে 480/47 = 10 10/47 দিনে`.
- **`5.C1(ক)` (2m, line 1306) & `6.C1(ক)` (2m, line 1511):** Add individual 1-day/1-minute rate lines before adding fractions.
- **`2.C2(ক)` (2m, line 603):** State `ধরি মধ্য সমানুপাতী b` and formula `b^2 = ac = 144`.
- **`3.C1(ক)` (2m, line 879) & `3.C2(ক)` (2m, line 905):** Add `দেওয়া আছে` lines (`1 ডলার = 120 টাকা`; `1 বছর = 12 মাস`).
- **`6.C1(খ)` (4m, line 1517):** List each pipe's 1-minute rate and explicit unitary inversion (`1/15 অংশ পূর্ণ হয় 1 মিনিটে ⇒ 1 অংশ পূর্ণ হয় 15 মিনিটে`).
- **`7.C1(খ)` (4m, line 1767):** Cite `(ক) থেকে পাই`, `দূরত্ব = বেগ × সময়`, and `মোট অতিক্রান্ত দূরত্ব = ট্রেনের দৈর্ঘ্য + সেতুর দৈর্ঘ্য`.
- **`7.C2(খ)` (4m, line 1793):** Write the two equations (`নৌকা + স্রোত = 12`, `নৌকা − স্রোত = 4`) before adding/subtracting and dividing by 2 (or cite the formula explicitly).
- **`1.C2(খ)` (4m, line 361):** Also show the product check for the 2nd proportion `24 : 12 :: 16 : 8` (`24 × 8 = 192 = 12 × 16`).
- **`M.C2(ক)` (2m, line 1929):** Show `8% ক্ষতিতে বিক্রয়মূল্য = 100 − 8 = 92 টাকা` and `10% লাভে বিক্রয়মূল্য = 100 + 10 = 110 টাকা` before `110 − 92 = 18 টাকা`.

### M7. Concept & cheat-sheet formula imprecision
- **`T5.concept_bullets_bn[2]` (line 1118):** `"তাই 1 জনের হিসাব আনতে হরকে 2 দিয়ে গুণ (অর্থাৎ ভাগ 2) করতে ভুলো না!"` is **wrong wording** — dividing by 2 gives **তিনজনের একত্রে (`ক+খ+গ`)** 1-day work, NOT 1 person's work. Fix to: `"তাই (ক+খ+গ)-এর একত্রে 1 দিনের কাজ পেতে 2 দিয়ে ভাগ (অর্থাৎ হরকে 2 দিয়ে গুণ) করো!"`.
- **`cheat_sheet.items[3]` (line 1968):** `"ক্ষতি% + লাভ% = পার্থক্য"` omits the condition. Fix to: `"একটি ক্ষতি ও একটি লাভ হলে: ক্ষতি% + লাভ% = পার্থক্য (একই চিহ্ন হলে বিয়োগ)।"`.

---

## MINOR Findings (7)

1. **Unrealistic fractional Taka in `M.C1(খ)` (lines 1909–1910):** `5,400 ÷ 35` yields `1234 2/7`, `1851 3/7`, `2314 2/7` টাকা (mathematically exact; sum = `5,400`). Using a multiple of 35 (e.g., `5,250` or `7,000` টাকা) produces realistic integer Taka amounts.
2. **Missing Bangla `(প্রায়)` & exact fraction in `4.C1(গ)` (line 1096):** Add exact mixed fraction `12\frac{42}{109}\%` alongside `12.39% (প্রায়)`.
3. **Positive-root justification in `1.10` (line 271):** Add `"যেহেতু অনুপাতের রাশিগুলো ধনাত্মক, তাই k = 3"` when taking square root of `k^2 = 9`.
4. **Heavy verbatim duplication across sections:** Same problems repeated 3–5× (e.g., Swapan 24d/Ratan 16d ×5; 190g alloy ×3; 25m/20m cloth ×3; Nilim 22,250/mo ×3; 20/30/−60 pipes ×4; 100m train 48 km/h ×3; 15m 3km/1km boat ×3). Vary numbers slightly for stronger transfer practice.
5. **Minor phrasing, unit, & step polish:**
   - `5.C1(গ)` (line 1318): End with `"সুতরাং, 7\frac{1}{5} দিন পর স্বপন চলে গিয়েছিল।"` to answer the exact question.
   - `3.S3` (line 849): Show `25 − 20 = 5` before `\frac{5}{20}`.
   - `3.S5` (line 865): Prefer `\times \frac{120}{100}` and `\times \frac{104}{100}` over `× 1.2` and `× 1.04` for Class 7 board style.
   - `T4.concept_bullets_bn[1]` (line 938): Clarify `(+ লাভে, − ক্ষতিতে)` for `±`.
   - `T7.concept_bullets_bn[3]` (line 1546): Clarify `"স্থির খুঁটি/মানুষ"`.
6. **Metadata & markup inconsistency:**
   - `টাইপ 1` (`weighted_score: 61`) is `tier: "A"`, while `টাইপ 2` (`weighted_score: 61`) is `tier: "B"` (lines 34–35 vs 377–378) — harmonize tier rule.
   - `6.C1(গ)` (line 1523) uses raw HTML `<b>8 মিনিট পর</b>` once, whereas all other CQs use `\mathbf{...}`.
   - `2.C2` stem (line 597) stitches two unrelated scenarios (`144` product + `4,800` টাকা division).
7. **Bengali glyphs directly inside KaTeX math mode:** `1.7` (`\frac{ক}{গ}`), `5.7`/`5.C2` (`2(ক+খ+গ)`), `cheat_sheet` (`\frac{অনু+প্রতি}{2}`, `\frac{অনু-প্রতি}{2}`). Wrap Bengali letters in `\text{...}` for reliable KaTeX font rendering.
