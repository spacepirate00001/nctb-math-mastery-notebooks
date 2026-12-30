# EGM Goldfish #1 — First-Time Class 8 Student Audit

**Target:** `chapters/class-08/ch-02-profit-interest/verified/ch02_content.json`  
**Persona:** Weak / first-time Class 8 student reading only this notebook to learn Chapter 2 (মুনাফা).  
**Digit Rule:** Strict English ASCII digits (`0-9`) are a mandatory user rule and are **NOT** flagged.

## Summary Counts

| Severity | Count |
|---|---:|
| **CRITICAL** | **6** |
| **MAJOR** | **13** |
| **MINOR** | **8** |

---

## CRITICAL (6)

1. **`MCQ-ALL-NUMERIC` (47/52 numeric MCQs — all except `1.2`, `4.1`, `4.2`, `5.1`, `6.2`) — 100% Extreme-Value Elimination Bias:**  
   Out of 46 plain numeric MCQs, correct-answer rank from smallest (`0`) to largest (`3`) is `{0: 0, 1: 25, 2: 21, 3: 0}` — plus `3.10` (`$7\frac{1}{7}$ বছর`) is also rank `1`. **0/47 (0%)** are the smallest option and **0/47 (0%)** are the largest option! A weak student can cross out the smallest and largest numbers on *every* numeric MCQ without doing any math.
2. **`5.C2(গ)` — Self-Spoiler Inside CQ:**  
   Part `খ` asks `"মূলধন P-এর মান নির্ণয় করো।"`, and Part `গ` immediately prints `"উক্ত মূলধন 1,875 টাকার..."`, handing the exact answer of `খ` to the student.
3. **`M.C2(গ)` — Self-Spoiler Inside Mixed Challenge CQ:**  
   Part `খ` asks `"আসল ও বার্ষিক শতকরা মুনাফার হার নির্ণয় করো।"`, and Part `গ` immediately prints `"উক্ত আসল 3,750 টাকা একই 10% হারে..."`, giving away *both* answers of `খ` in the chapter-end test.
4. **`5.7` (`hint_bn`) — Spoils `5.6`:**  
   `5.7`'s student-visible hint says `"2য় বছরের মুনাফা 3,400 টাকার ওপর হিসাব করো।"`, revealing the exact answer (`3,400 টাকা`) to `5.6` directly above it.
5. **`6.8` (`hint_bn`) — Spoils `6.3`:**  
   `6.8`'s student-visible hint says `"আগে $r = \frac{26.25}{525} = 5\%$ বের করো।"`, revealing the exact answer (`5%`) to `6.3`.
6. **`3.10` (`stem_bn`) — Stem Leaks Derived Rate:**  
   Prints `"(হার 10.5%)"` right in the question stem, spoiling the rate derivation from `T3.model_problem` and `3.C1(খ)`.

---

## MAJOR (13)

1. **`T1` Duplicate Leaks:**  
   - `T1.model_problem` (13,000 টাকা, 5 বছর, 18,850 টাকা → 9%) is an exact duplicate of MCQ **`1.4`**.  
   - `T1.half_solved_bridge` (4 বছর, 4,760 টাকা, 8.50% → 14,000 টাকা) is an exact duplicate of MCQ **`1.5`**.  
   - MCQ **`1.1`** (1,250 টাকা, 8%, 6 বছর → 600 টাকা) repeats CQ **`1.C1(ক)`**.
2. **`T2` Duplicate Leaks:**  
   - `T2.model_problem` (হাসান সাহেব: 30 টাকা/কেজি, 20% ক্ষতি, 15,000 টাকা ক্ষতি → 2,500 কেজি, 33 টাকা/কেজি; `side_note_bn` also states `24 টাকা`) leaks MCQ **`2.2`**, short **`2.S2`**, and all 3 parts of CQ **`2.C1(ক, খ, গ)`**.  
   - `T2.half_solved_bridge` (350 → 357 টাকা = 2%) is a verbatim duplicate of MCQ **`2.1`**.
3. **`T3` Duplicate Leaks:**  
   - `T3.model_problem` (3 বছর 1,578, 5 বছর 1,830 → 252, 126, 378, 1,200, 10.5%) leaks **`3.1`**, **`3.4`**, **`3.S1`**, and **`3.C1(ক, খ)`**.  
   - `T3.half_solved_bridge` + **`T3.trap_alert_bn`** (which explicitly prints `"9.2%"`) leak **`3.5`**, **`3.S3`**, and **`3.C2(ক, খ)`**.
4. **`T4` Duplicate Leaks:**  
   - `T4.visual_block` table (`P=10,000, r=10%`) and caption leak **`4.2`** (1st year equal), **`4.3`** (`12,100`), and **`4.S4`** (reverse).  
   - `T4.model_problem` + **`T4.trap_alert_bn`** (explicitly prints `C = 10,648` and `2,648`) leak **`4.4`**, **`4.S3`**, and **`4.C1(খ)`**.  
   - `T4.half_solved_bridge` (asks only for `C`, yet `teacher_solution_bn` appends `মুনাফা 1,772.25 টাকা`) leaks **`4.6`** and **`4.C2(খ)`**.
5. **`T5` Duplicate Leaks:**  
   - `T5.model_problem` (10%, 5,000, 3y → 155) leaks **`5.3`** and **`5.S2`**.  
   - `T5.half_solved_bridge` (4%, 2y, diff=3 → 1,875) leaks **`5.4`** and **`5.C2(খ)`**.  
   - **`5.6`–`5.7`** duplicate CQ **`5.C1(খ, গ)`** (exact same 5,000 loan, 8%, 2,000 installment).
6. **`T6` Duplicate Leaks:**  
   - `T6.model_problem` + **`T6.trap_alert_bn`** (prints `r = 4%`) leak **`6.4`**, **`6.5`**, and **`6.C1(খ)`**.  
   - `T6.half_solved_bridge` (**`starter_bn` prints `"হার r = 10%"` on the student page!**) leaks **`6.1`**, **`6.7`**, **`6.S3`**, and **`6.C2(ক, গ)`**.  
   - **`6.9`** duplicates **`6.C1(গ)`** (91.20), and **`6.S4`** duplicates **`6.8`** (500).
7. **`mixed_challenge` Leaks & Missing Type 2:**  
   - No `hint_bn` leaks exist in `mixed_challenge` (good!). However, **`M.C1(খ)`** repeats `+310 টাকা` from `T4.visual_block`, and **`M.C2`** repeats **`3.S4`**'s exact stem (`4,500` in 2y, `5,625` in 5y).  
   - **Type 2 (লাভ-ক্ষতি)** has **0 questions** in `mixed_challenge`.
8. **Inconsistent `r` Definition (`T1.concept_bullets_bn`, `cheat_sheet`):**  
   `T1.concept_bullets_bn[0]` defines `$r = \frac{\text{হার}}{100}$` (decimal), `T1.concept_bullets_bn[2]` writes `$r = \frac{I}{Pn} \times 100\%$`, `cheat_sheet` line `1742` writes `$r = \frac{I}{Pn}$` (no `× 100%`), and `cheat_sheet.quick_values_bn[1]` writes `n = 100/r%`. A weak student plugging `r = 0.10` into `100/r` gets `1,000` years instead of `10`.
9. **Untaught Formulas / Out-of-Order Concepts (`T1`, `T4`, `T5`):**  
   - **`T1` `1.S3`, `1.S4`** use doubling (`I = P` and `n = 100/12`) *before* doubling is taught in `T3`.  
   - **`T4` `4.6`** (`elimination_trick_bn`) and **`4.C2(গ)`** ask for/use `$Pr^2$` *before* it is taught in `T5`.  
   - **`T5.concept_bullets_bn`** omits the growth/depreciation formula `$P(1 \pm r)^n$`, yet **`5.5`** (population growth) and **`5.S4`** (10% depreciation) require it (`5.S4` is the first place students see `$P(1-r)^n$`!).
10. **Skipped / Confusing Solution Steps & Symbol Collision:**  
    - **`2.3`**: Jumps to `"24টির ক্রয় 20 টাকা"` without showing `ল.সা.গু.(12, 8) = 24`.  
    - **`2.5`**: Uses `C` and `S` in `hint_bn` and solution without defining them (`C` also collides with `চক্রবৃদ্ধি মূলধন`!), and skips algebra steps to `2C = S`.  
    - **`2.S3`**: Jumps straight to `440 × 115/88 = 575` without explaining `88%` (`100−12`) and `115%` (`100+15`).  
    - **`3.8`**: Writes `90000r = 1900 ⇒ r = 19/9%` without showing `× 100%` (confusing to weak students).  
    - **`4.5`** (`elimination_trick_bn`): Contains a sloppy self-correction mid-sentence (`"400×5% (20? না 1ম বছরের 200×5%=10)"`).  
    - **`T6.model_problem.steps[1]`**: Reduces `20280/19500` directly to `26/25` without showing division by `780` (or `20280−19500 = 780`), and skips `1.04 − 1 = 0.04`.
11. **Ambiguous Problem Wording (Missing Essential Terms):**  
    - **`6.3`, `6.5`, `6.8`, `6.10`, `6.S4`**: Omit `"চক্রবৃদ্ধি মূলধন"` (say only `"1 বছরান্তে X ও 2 বছরান্তে Y টাকা"`), making them look like simple-interest problems.  
    - **`3.4`, `3.6`, `3.10`, `3.S5`, `M.C2`**: Omit `"মুনাফা-আসলে"`, so weak students may confuse the amount with interest alone.  
    - **`T3.concept_bullets_bn[2]`**: Weighted average rate formula omits `"সময় 1 বছর হলে"`.
12. **Missing Unit in MCQ Options (`5.5`):**  
    All 4 options (`11,025`, `11,000`, `11,050`, `11,100`) and `teacher_solution_bn` omit the unit **`জন`**.
13. **Subgroup MCQ Letter Skew (`T2`, `medium`, `hard`):**  
    Global distribution is balanced (`ক=13, খ=13, গ=13, ঘ=13`), *but* **`T2`** has **0 `খ`** out of 5 (`['গ','ক','ঘ','ঘ','গ']`), **`medium`** difficulty has **40% `ঘ`** (8/20), and **`hard`** difficulty has only **11.8% `ঘ`** (2/17).

---

## MINOR (8)

1. **Bangla Inside KaTeX `\text{...}` (4 places; 0 bare Bangla outside `\text{}`):**  
   `T1.concept_bullets_bn[0]`, `T2.concept_bullets_bn[1]`, `T2.mcq 2.5 teacher_solution_bn`, and `T4.concept_bullets_bn[0]`. Zero bare Bangla and zero odd `$` delimiters, but verify PDF font/matra rendering for `\text{...}` Bangla.
2. **Consecutive Identical Correct MCQ Letters (5 pairs):**  
   `1.3–1.4` (`ঘ, ঘ`), `2.3–2.4` (`ঘ, ঘ`), `4.4–4.5` (`ঘ, ঘ`), `6.3–6.4` (`ক, ক`), `M.5–M.6` (`ক, ক`).
3. **Minor Missing Units / Nouns in Solutions & Captions:**  
   - Missing word `মুনাফা`: `T3.model_problem.steps[2]`, `3.6`, `3.S4`, `M.C2(ক)`, `M.C2(খ)` (e.g., `"1 বছরের = 126 টাকা"`).  
   - Missing `টাকা` on intermediate values: `1.7` (`P=4000, I=1600`), `3.6` (`আসল = 25,000`), `4.4` (`C=10,648`), `4.5` (`C=4,410`), `4.6` (`C=11,772.25`), `4.S2` (`C=8,820`), `4.S3` (`C=10,648`), and `T4.visual_block.caption_bn` (`1,000 মুনাফার`).
4. **Minor Skipped Intermediate Arithmetic:**  
   `T1.half_solved_bridge` (`476000/34=14000`), `1.6` (`120/0.125`), `1.7` (`5600×5/7`), `T2.model_problem.steps[2]` (`110=100+10`), `2.4` (`120%`), `2.C1(গ)` (missing `মোট ক্রয় = 75,000` before `লাভ 7,500`), `3.10` (`75/10.5 → 150/21 → 50/7`), `3.C2(গ)` (`100/9.2` without `I/Pr`), `4.C1(গ)` (`248/24 = 31/3`; also clearer to ask `"সরল মুনাফার কত শতাংশ বেশি?"`), `T5.model_problem.steps[3]` (`r^2=0.01, 3+r=3.1`), `5.S2` (no work shown), `5.S3` (`r^2=0.01`), `T6.concept_bullets_bn[1]` (no derivation of `C₁²/C₂`), `6.9` (omits `1.04³ = 1.124864`), `6.10` (omits `÷ 26`), `M.C1(গ)` (could note alternative `6000(1.1)³`).
5. **Over-Scaffolded Hint (`3.9`):**  
   `hint_bn` gives away both the first-half answer (`হার 9%`) and the full equation (`1.36P = 10200`).
6. **Redundant / Awkward Wording (`5.C2`):**  
   `"একই হার মুনাফায় 4% হারে..."` — drop `"একই হার মুনাফায়"`.
7. **Missing `time_target` in `mixed_challenge`:**  
   `M.1`–`M.6`, `M.C1`, and `M.C2` omit `time_target`, unlike all items in `T1`–`T6`.
8. **Cheat Sheet Polish (`cheat_sheet`):**  
   `টাইপ 2` omits explicit `বিক্রয়মূল্য = ক্রয়মূল্য × (100 ± হার)/100`; `quick_values_bn` omits `1.085² = 1.177225` (used in `4.6`/`4.C2`); uses plain Unicode (`1.1²`, `C1, C2`) rather than KaTeX.
