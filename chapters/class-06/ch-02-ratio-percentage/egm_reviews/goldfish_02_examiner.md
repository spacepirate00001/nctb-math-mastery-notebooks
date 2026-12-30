# EGM Goldfish #2 — Strict NCTB Board Examiner Audit
**Target:** `chapters/class-06/ch-02-ratio-percentage/verified/ch02_content.json`  
**Role:** Strict Bangladeshi Math Board Examiner (Class 6, Ch 2: অনুপাত ও শতকরা)  
**Scope Audited:** 6 Types, 50 MCQs (incl. 6 Mixed), 24 Short Qs, 12 CQs (120 marks total, all `2+4+4=10`), 6 `model_problem`, 6 `half_solved_bridge`, `cheat_sheet`, and 48 `verification_suite` entries.  
**Rule Check:** English ASCII digits (`0-9`) treated as mandatory (not flagged).

## Executive Summary
| Severity | Count | Key Headline |
|---|---:|---|
| **CRITICAL** | **0** | Zero wrong final answers or arithmetic errors across all 50 MCQs, 24 Short Qs, 12 CQs, 6 model problems, 6 bridges, and 48 verification checks. |
| **MAJOR** | **9** | Discrete half-student error (`5.9`), area-vs-weight mismatch (`5.C2`), ambiguous MCQ stem (`1.3`), off-syllabus theorem CQ (`4.C2 ক`), unstated assumption (`3.C2`), stem-disconnected CQ (`1.C1`), wrong NCTB section citation (`3.S4`), skipped unitary/inline-ratio rigor (`M.C2 খ–গ`, `4.C2 খ`), and heavy MCQ key skew (`খ/গ` = 82%, `ঘ` = 2%). |
| **MINOR** | **12 groups** | Missing `"উত্তর:"` statements and `"খ হতে পাই"` links, `: ` vs `\frac{}{}` conflation, `"দেখাও যে"`/`"প্রমাণিত"` mismatch, ambiguous wording, skipped intermediate steps, typo (`"আমাদার স্কুল"`), tautological verification check (`C6-2-V26`), source-tag precision, and bridge-to-practice duplicates. |

---

## 1. CRITICAL (0)
None found. Every `correct_option`, Short Q answer, CQ numerical result, `model_problem`, `half_solved_bridge`, and `verification_suite` assertion is arithmetically sound.

*(Note: All 12 CQs sum strictly to `2 + 4 + 4 = 10` marks. All 50 MCQs have unique option values and valid `correct_option` keys.)*

---

## 2. MAJOR (9)

### M1. `MCQ 5.9` — Impossible non-integer students (discrete-quantity flaw)
- **Location:** `types[4].mcqs[8]` (L1173–1187)
- **Issue:** Stem gives `7%` new admissions and `3%` dropouts resulting in `676` current students, solving to `650` initial students. Individually, `650 × 7% = 45.5` students and `650 × 3% = 19.5` students — **half-students are physically impossible**, even though the net difference (`+4% = +26`) is an integer.
- **Exact Fix:** Either change rates to `6%` admission and `2%` dropout (`650 × 6% = 39`, `650 × 2% = 13`, net `+26 = 676`), **or** change initial count to a multiple of 100 (e.g., `600` initial → `42` join, `18` leave → `624` current). Update `teacher_solution_bn`, `elimination_trick_bn`, `hint_bn`, and `C6-2-V36` accordingly.

### M2. `CQ 5.C2` — Unstated land-area vs crop-weight assumption
- **Location:** `types[4].cqs[1]` (L1275–1299)
- **Issue:** Stem specifies **land area** fractions (`একটি জমির 2/5 অংশে মরিচ, 1/4 অংশে টমেটো, 16.5% অংশে পুদিনা`), then Part `খ` equates the remaining area percentage (`18.5%`) directly to **crop weight** (`740 কেজি আলু`) to find total crop weight (`4,000 কেজি`). Equal land areas of different crops do not yield equal weights per unit area without an explicit assumption.
- **Exact Fix:** Rephrase stem to `"একজন কৃষকের উৎপাদিত মোট ফসলের 2/5 অংশ মরিচ, 1/4 অংশ টমেটো, 16.5% অংশ পুদিনা এবং বাকি 740 কেজি আলু।"` (or explicitly add `"প্রতি একক জমিতে সমান ওজনের ফসল উৎপন্ন হয়"`).

### M3. `MCQ 1.3` — Ambiguous stem allows two valid options (`ক` and `গ`)
- **Location:** `types[0].mcqs[2]` (L145–158)
- **Issue:** Stem asks `"1 কেজি 200 গ্রাম ও 800 গ্রামের সরল অনুপাত কত?"`. Both `ক` (`3 : 2`) and `গ` (`12 : 8`) are mathematically valid `সরল অনুপাত` (simple ratios of two terms). Even `elimination_trick_bn` relies on `"লঘিষ্ঠ নয়"`.
- **Exact Fix:** Change stem to `"1 কেজি 200 গ্রাম ও 800 গ্রামের লঘিষ্ঠ সরল অনুপাত কত?"` (or `"লঘিষ্ঠ আকারের অনুপাত কত?"`).

### M4. `CQ 4.C2 ক` — Off-syllabus theorem tested as a 2-mark CQ + missing coprime check
- **Location:** `types[3].cqs[1].parts[0]` (L982–987)
- **Issue:** Testing whether `7/20` is a terminating decimal (`সসীম দশমিক`) via prime factors `{2, 5}` of the denominator is a **Class 9–10 General Math (Ch 1)** theorem, not NCTB Class 6 Ch 2. Moreover, the theorem requires checking the **reduced** fraction first (`গ.সা.গু.(7, 20) = 1`), which the solution omits.
- **Exact Fix:** Replace or reframe as Class 6 equivalent-fraction conversion: `7/20 = (7×5)/(20×5) = 35/100 = 0.35` (hence terminating), or tag the prime-factor argument explicitly as optional enrichment and note that `7/20` is already in lowest terms (`লঘিষ্ঠ আকারে`).

### M5. `CQ 3.C2 খ–গ` — Unstated assumption linking birth order to ratio order
- **Location:** `types[2].cqs[1]` (L684–708)
- **Issue:** Stem states `"তিন ভাই 4,200 টাকাকে 6 : 7 : 8 অনুপাতে ভাগ করে নিল"` without stating birth order matches the ratio order. Part `গ` introduces `"সবচেয়ে ছোট ভাই"` and `"বড় ভাই"`, and the solution silently assigns `1ম ভাই = 6 ভাগ` to ছোট ভাই and `3য় ভাই = 8 ভাগ` to বড় ভাই.
- **Exact Fix:** Write `"তিন ভাই (ছোট, মেজ ও বড়) যথাক্রমে 6 : 7 : 8 অনুপাতে..."` in `stem_bn`, or explicitly state the assumption in `খ` and `গ` solutions and keep labels consistent (`ছোট/মেজ/বড় ভাই`).

### M6. `CQ 1.C1 খ–গ` — Stem-disconnected Creative Question parts
- **Location:** `types[0].cqs[0]` (L219–243)
- **Issue:** Under Bangladeshi Board CQ guidelines (`সৃজনশীল প্রশ্ন প্রণয়ন নীতিমালা`), higher-order parts (`গ`, and preferably `খ`) must depend on the stem (`উদ্দীপক`). Here, `"2 : 3-এর তিনটি সমতুল অনুপাত"` (second half of `খ`) and `"9 : 12 অনুপাতটির... কত বিয়োগ করলে 2 : 3 হবে?"` (`গ`) do not use the stem at all.
- **Exact Fix:** Connect both parts to stem data (e.g., in `খ`, find 3 equivalent ratios of the age ratio `2 : 1` or `7 : 9`; in `গ`, ask how many months later Rahim and his sister's age ratio will become `3 : 2` or apply subtraction to `7 : 9` / `42 : 54`).

### M7. `Short Q 3.S4` — Factual `[source]` error (`[NCTB 2.2 উদাহরণ 1]`)
- **Location:** `types[2].short_questions[3]` (L648–654)
- **Issue:** Tagged `[NCTB 2.2 উদাহরণ 1]`, but NCTB Class 6 Math Section `2.2` is **Percentage (`শতকরা`)**. This problem (Jasmine/Abida/Anika age ratios) contains no percentage and belongs to Section `2.1` (Ratio).
- **Exact Fix:** Verify exact textbook example number in Section `2.1` and fix tag (or change to `[NCTB 2.1 উদাহরণ / আদলে]` until exact edition number is confirmed).

### M8. Teacher CQ Board-Rigor Gaps in `M.C2 খ–গ` and `4.C2 খ`
- **Locations:** `mixed_challenge.cqs[1].parts[1..2]` (L1767–1778); `types[3].cqs[1].parts[1]` (L989–993)
- **Issues:**
  - **`M.C2 খ` & `গ`:** Jump directly to `\frac{1200 \times 16}{1400}` and `\frac{1200 \times 16}{800}` **without** writing the mandatory unitary intermediate step (`1 জনের চলবে = 1200 × 16 দিন`), contradicting Type 6's own board-marks rubric.
  - **`4.C2 খ`:** Chains `12\frac{1}{2}\% = \frac{25}{200} = \frac{1}{8} = 0.125 = 1 : 8`, skipping `\frac{25}{2} \times \frac{1}{100}` and equating a decimal (`0.125`) directly to colon-ratio notation (`1 : 8`).
- **Exact Fix:** Insert the full 3-line unitary block (`1200 জনের... → 1 জনের... → 1400/800 জনের...`) in `M.C2 খ` and `গ`. In `4.C2 খ`, write `\frac{25}{2} \times \frac{1}{100} = \frac{25}{200} = \frac{1}{8} = 0.125`, then separately `"এবং অনুপাত = 1 : 8"`.

### M9. Severe MCQ Answer-Key Skew (across all 50 MCQs)
- **Distribution:** `ক = 8 (16%)`, **`খ = 20 (40%)`**, **`গ = 21 (42%)`**, **`ঘ = 1 (2%)`**.
  - `T3`: `খ = 4, গ = 3, ক = 0, ঘ = 0`
  - `T5`: `গ = 6, খ = 3, ক = 1, ঘ = 0`
  - `Mixed`: `ক = 3, খ = 2, গ = 1, ঘ = 0`
- **Issue:** 82% of answers are `খ` or `গ`, and only 1 of 50 is `ঘ` — poor exam-design validity.
- **Exact Fix:** Permute option positions so `ক`, `খ`, `গ`, `ঘ` each hold roughly 12–13 correct answers (24–26%).

---

## 3. MINOR (12 groups)

1. **Ratio vs. Fraction Notation Conflation (`T1 model_problem` L99, `T1 bridge` L109, `1.C1 ক` L228):**
   - Writes `14 : 7 = \frac{14 \div 7}{7 \div 7} = 2 : 1` (and similar for `200:40`, `18:9`). Fix to `14 : 7 = \frac{14}{7} = \frac{14 \div 7}{7 \div 7} = \frac{2}{1} = 2 : 1` or `(14 ÷ 7) : (7 ÷ 7) = 2 : 1`.
2. **Missing Formal Board Closings (`"উত্তর:"`), Cross-References (`"ক/খ হতে পাই"`), & Prose Framing (all 12 CQs):**
   - Add a closing `উত্তর: ...` line on every CQ part (`1.C1`–`M.C2`).
   - Add `"দেওয়া আছে,"` / `"উদ্দীপক হতে পাই"` / `"খ হতে পাই"` where prior parts feed forward (`4.C2 গ`, `5.C1 গ`, `5.C2 খ`, `6.C1 গ`, `6.C2 খ`, `M.C1 গ`).
   - Replace shorthand `"1ম দাম : 2য় দাম"` in `3.C1 খ` with full prose (`প্রথম কম্পিউটারের দাম : দ্বিতীয় কম্পিউটারের দাম`).
3. **Skipped Intermediate Steps in 4-mark CQ Solutions:**
   - `1.C1 খ`: Show `2×2 : 3×2 = 4 : 6`, `2×3 : 3×3 = 6 : 9`, `2×4 : 3×4 = 8 : 12` explicitly.
   - `2.C1 খ`: Show `60 ÷ 60 : 60 ÷ 60 = 1 : 1`.
   - `4.C1 ক–গ`: Show `÷ 300`, `÷ 25`, and fraction subtraction `75 - \frac{200}{3} = \frac{225 - 200}{3} = \frac{25}{3} = 8\frac{1}{3}\%`.
   - `5.C1 খ`: State `গ.সা.গু.(936, 864) = 72` or show step-by-step reduction.
   - `5.C2 খ–গ`: Show `1% = \frac{740}{18.5}` unitary line, state `"15% লাভে, ক্রয়মূল্য 100 টাকা হলে বিক্রয়মূল্য 115 টাকা"` (and same for 10%), and show `÷ 3000`.
   - `6.C1 ক, গ`: State `"সম্পূর্ণ কাজ = 1 অংশ"`; in `গ` show `\frac{5}{15} \times 100\% = \frac{1}{3} \times 100\% = \frac{100}{3}\% = 33\frac{1}{3}\%`.
   - `6.C2 ক–গ`: Show `\frac{5}{60} = \frac{1}{12}` in `ক`; keep mixed fraction `25\frac{1}{2}` consistent in `খ` (instead of switching `22\frac{1}{2}` → `22.5` → `25.5`); in `গ` state daily-wage proration assumption (`আনুপাতিক হারে দৈনিক মজুরি`) and `÷ 625`.
   - `M.C1 গ`: State `"ধরি, 1ম বন্ধু 2 ভাগ ও 2য় বন্ধু 1 ভাগ পাবে"`.
4. **`"দেখাও যে"` vs `"(প্রমাণিত)"` Mismatch (`CQ 2.C1 গ`, L461–462):**
   - Question asks `"দেখাও যে"`, so close with `"(দেখানো হলো)"` instead of `"(প্রমাণিত)"`.
5. **Ambiguous Percentage Wording (`CQ 4.C1 গ`, L971):**
   - `"কত শতাংশ বেশি পেয়েছে?"` can mean percentage points (`75% - 66 2/3% = 8 1/3%`) OR relative percent higher (`12.5%`). Rephrase to `"তাদের প্রাপ্ত শতকরা নম্বরের পার্থক্য কত?"` (or `"শতকরা হিসেবে কত নম্বর বেশি পেয়েছে?"`).
6. **Unit / Step / Completeness Tweaks in Short Qs:**
   - `1.S2` (L206): Add `"1 কেজি = 1000 গ্রাম"`.
   - `1.S3` (L214): Mention `"হর 3 ও 5-এর ল.সা.গু. 15 দিয়ে গুণ করে"`.
   - `3.S3` (L645): Add unit `"নম্বর"` (`80` → `80 নম্বর`).
   - `3.S4` (L651–653): Note that `"জেসমিন ও আবিদার 3 : 2"` is extra/unused info; present final age as `"17 বছর 6 মাস"` (not leading with decimal `17.5 বছর`).
   - `5.S5` (L1244): Show `33\frac{1}{3}\% = \frac{100}{3}\% = \frac{100}{300}`.
7. **Typo in Tutor Credit (`types[4].tutor_credit_bn`, L1010):**
   - `"আমাদার স্কুল"` → **`"আমাদের স্কুল"`**.
8. **Wording / Class-6 Accessibility Tweaks:**
   - `T1 concept_bullets_bn` (L44): Replace `"ভাগফলের তুলনা"` with NCTB phrasing `"দুটি সমজাতীয় রাশির একটি অপরটির কত গুণ বা কত অংশ তা ভগ্নাংশে প্রকাশ"`.
   - `T3 concept_bullets_bn` (L482): Replace `"$i$-তম অংশ"` with `"প্রত্যেক অংশ"`.
   - `T2` caption (L306) & `2.5` (L400): Note implicit assumption that ratio terms are nonzero/positive (`a, b > 0`).
   - `M.C1 stem_bn` (L1734): `"কলমদানির দাম ব্যাগটির বিক্রয়মূল্যের সাথে যোগ করে 2 : 1 অনুপাতে দুই বন্ধুর মধ্যে ভাগ করলেন"` reads awkwardly → `"মোট বিক্রয়মূল্যের টাকা 2 : 1 অনুপাতে দুই বন্ধুর মধ্যে ভাগ করলেন"`.
9. **Tautological Test in `verification_suite` (`C6-2-V26`, L2068):**
   - Currently `"expr": "81/1000 - 81/1000", "expected": "0"`, which always passes. Fix to `"expr": "(81/10) * (1/100)", "expected": "81/1000"`.
10. **Source-Tag Precision & Future-Exam Labels:**
    - `[Cadet College 2027 ...]` (`1.4`, `1.5`, `4.7`, `T5 bridge`, `5.4`, `5.9`, `5.S3`, `5.C2`): Verify whether these are **Model/Prep Test** items vs actual held exams (especially given `5.9`'s half-student bug) and label accurately.
    - `[NCTB অনুশীলনী 2.1 Q9]` used identically on both `T3 model_problem` (`5 : 6`) and `3.1` (`4 : 7`) — add sub-part/edition label (`ক`/`খ` or `আদলে`).
    - `5.S5` (L1242): Tagged `[NCTB 2.2 Q13]`, though it is a follow-up extension (`33 1/3%` profit on 72 taka); tag `[NCTB 2.2 Q13 আদলে]`.
    - `PECE 2019` (L1021, L1055, L1252): Note PECE is a discontinued/archived exam.
    - `T4` table (L773): `0.466...` uses informal ellipsis; fine as preview, since recurring decimals (`পৌনঃপুনিক`) are Class 9–10.
11. **Exact/Near Duplicate Practice Items Right After Worked Boxes:**
    - `T4 bridge` = `4.S1` (`3 : 10`), `T5 model` = `5.S1` (`10%`, 180 টাকা), `T5 bridge` = `5.4` (125/95 টাকা), `T6 model` = `6.5` (360 শ্রমিক, 25→18 দিন), `T6 bridge` = `6.2` (50 জন, 15 দিন → 25 জন). Vary numbers slightly in practice items so students compute fresh.
12. **Algebraic `x` Usage Note in Ch 2 (`1.5`, `1.C1 গ`):**
    - Solving linear equations with `x` is formally introduced in Class 6 **Ch 5 (`সরল সমীকরণ`)**. Acceptable for annual/Cadet exams, but worth tagging as `"সমীকরণ পদ্ধতি (অধ্যায় 5)"` if taught strictly chapter-by-chapter.
