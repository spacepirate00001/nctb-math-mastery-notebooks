# EGM Goldfish #1 Audit — First-Time Class 7 Student

- **Target file:** `chapters/class-07/ch-02-proportion-profit-loss/verified/ch02_content.json`
- **Scope:** Types T1–T7 (`model_problem`, `half_solved_bridge`, `visual_block`, `concept_bullets_bn`, 51 MCQs, 28 short questions, 11 CQs), `mixed_challenge` (6 MCQs, 2 CQs), `cheat_sheet`.
- **Digits rule:** English ASCII digits (`0-9`) respected as mandatory (not flagged).
- **Arithmetic check:** Core math calculations across all solved examples, MCQs, short questions, and CQs verified accurate (except severe stem/design flaws noted below).

## Severity Summary

| Severity | Count | Summary |
| --- | :---: | --- |
| **CRITICAL** | **4** | Deterministic MCQ cycle (`56/56`), massive exact-duplicate leaks below worked examples/bridges across T1–T7, broken CQ stem/part (`M.C1`), and cross-part answer leak (`M.C2`) |
| **MAJOR** | **10** | Bare Bangla in KaTeX `$...$` (9x), raw HTML `<b>` tag (`6.C1(গ)`), missing conceptual bridge (`25 মি = 20 মি`), confusing unused discount (`M.C2(গ)`), ambiguous stem (`1.C2`), zero-step/skipped solutions, undefined formula vars, sloppy `% = টাকা` notation, method mismatch (`1.C1(খ)`), messy fractions (`M.C1(খ)`) |
| **MINOR** | **6** | Visual-block KaTeX inconsistency, minor unit omissions/clues, ASCII `->` arrows (11x), small skipped arithmetic lines, cross-section reuse / `[NCTB 2.4]` check, cheat-sheet completeness |

---

## CRITICAL (4)

### C-01 — Deterministic MCQ Answer Cycle Across All 57 MCQs
- **IDs:** `1.1`–`1.10`, `2.1`–`2.7`, `3.1`–`3.10`, `4.1`–`4.5`, `5.1`–`5.7`, `6.1`–`6.5`, `7.1`–`7.7`, `M.1`–`M.6`
- **Observation (current on-disk state, mtime `18:10:33Z`):** Although totals look balanced (`ক:15, খ:14, গ:14, ঘ:14`), the answer key follows a **100% predictable round-robin cycle (`ক → খ → গ → ঘ → ক ...`)** with **`56/56` consecutive `+1 mod 4` transitions**. A student who notices the pattern can answer every MCQ without solving math.
- **Side effect:** Forcing the cycle also scrambled natural ascending numeric order in options — e.g., `1.1` (`25, 20, 30, 45`), `2.1` (`6, 10, 8, 12`), `3.3` (`5,000; 7,200; 6,500; 6,000`), `4.1` (`5%, 10%, 20%, 15%`), `7.1` (`15, 12, 10, 18`).
- **Fix:** Replace deterministic cycling with seeded pseudo-random shuffling (keeping near-uniform letter counts without predictable streaks/cycles).

### C-02 — Massive Exact-Duplicate Leaks Right Below Worked Examples & Bridges (T1–T7)
A weak/first-time student simply copies the number they read seconds ago instead of practicing transfer:
- **T1:** `model_problem` (`7:5`, `8:9`) ≡ `1.S2`; `half_solved_bridge` (`3, 5, 15` → `25`) ≡ `1.1`.
- **T2:** `model_problem` (`190g` গহনা, `1:2`, `3:5`, `1:3`) ≡ `2.6` ≡ `2.C1` (3x!); `half_solved_bridge` (`4, 16` → `8`) ≡ `2.1`.
- **T3:** `model_problem` (`5 টাকায় 8টি / 6টি লেবু`) ≡ `3.8`; `half_solved_bridge` (`25m / 20m কাপড়`) ≡ `3.4` ≡ `3.S3` (3x!). Also `3.9` ≡ `3.S4` ≡ `3.C2` (নীলিম সাহেব, 3x!) and `3.3`/`3.10`/`3.S5`/`3.C1` recycle the same watch values (`6,000 → 6,600 → 7,920`).
- **T4:** `model_problem` (`10% ক্ষতি, +45 টাকা, 5% লাভ`) ≡ `4.3` (and `4.1` asks its intermediate `15%`); `half_solved_bridge` (`625, 10% ক্ষতি → 10% লাভ`) ≡ `4.5`. Also `4.2`/`4.4`/`4.S2`/`4.C1` reuse the same `1,280 / 900` values.
- **T5:** `model_problem` (`স্বপন 24, রতন 16, শেষ 4 দিন`) ≡ `5.6` ≡ `5.C1(গ)`; `half_solved_bridge` (`স্বপন 24, রতন 16 একত্রে`) ≡ `5.3` ≡ `5.C1(খ)`. Also `5.7`/`5.S4`/`5.C2` reuse `16, 12, 20`.
- **T6:** `model_problem` (`20, 30 পূর্ণ, 60 খালি`) ≡ `6.4` ≡ `6.C1(খ)`; `half_solved_bridge` (`12, 18 ঘণ্টা`) ≡ `6.2` ≡ `6.S2`; plus `6.5` ≡ `6.C1(গ)`.
- **T7:** `model_problem` (`100m, 48 কিমি/ঘণ্টা, 30s সেতু`) ≡ `7.6` ≡ `7.C1(খ)`; `half_solved_bridge` (`15 min: 3 কিমি / 1 কিমি`) ≡ `7.3`, `7.7`, `7.C2(ক,খ)`. Also `7.4` ≡ `7.S2` and `7.5` ≡ `7.S4`.
- **Fix:** Give `model_problem` and `half_solved_bridge` distinct numbers from the practice items immediately beneath them so students actually compute fresh answers.

### C-03 — `M.C1` Broken CQ Stem & Disconnected Part (গ)
- **ID:** `M.C1` (`mixed_challenge.cqs[0]`)
- **Issues:**
  1. Unused/orphaned premise: Stem says *"খ তার প্রাপ্ত টাকার ওপর একটি ব্যবসা করে 15% লাভ করল"*, which is **never used** in (ক), (খ), or (গ). A first-time student gets stuck wondering what they missed.
  2. Unrelated part (গ): Jumps from three friends dividing money straight into an unrelated pipes-and-cisterns problem (`15`, `20`, `30` min), breaking NCTB CQ stem-cohesion.
- **Fix:** Either use খ's 15% profit inside `M.C1(গ)` and move the pipes problem to its own CQ, or rewrite the stem to match all three parts.

### C-04 — `M.C2(গ)` Directly Leaks Answer to `M.C2(খ)`
- **ID:** `M.C2` (`mixed_challenge.cqs[1]`)
- **Issue:** `M.C2(খ)` asks *"পণ্যটির ক্রয়মূল্য এবং 10% লাভে বিক্রয়মূল্য নির্ণয় করো।"* Then `M.C2(গ)` immediately states ***"1,100 টাকা বিক্রয়মূল্যের ওপর 4% ভ্যাট যোগ করলে..."*** — handing out the exact answer (`1,100 টাকা`) to (খ) (and letting students back-solve cost price `1,100 ÷ 1.1 = 1,000`).
- **Other `mixed_challenge` hint check:** Good news — none of `M.1`–`M.6` or `M.C1`–`M.C2` have `hint_bn` or type-name spoilers. Only `M.C2(গ)` leaks the answer.
- **Fix:** Replace `"1,100 টাকা বিক্রয়মূল্যের ওপর"` with `"প্রাপ্ত বিক্রয়মূল্যের ওপর"` (or `"(খ)-এ প্রাপ্ত বিক্রয়মূল্যের ওপর"`).

---

## MAJOR (10)

1. **M-01 — Bare Bangla Unicode inside KaTeX `$...$` without `\text{}` (9 occurrences):**
   - `1.7` (`\frac{ক}{গ}`), T5 `concept_bullets_bn[2]` (`(ক+খ)+(খ+গ)+(গ+ক) = 2(ক+খ+গ)`), `5.7` (`2(ক+খ+গ)`, `ক+খ+গ`), `5.C2(ক)` (`2(ক+খ+গ)`, `(ক+খ+গ)`), `5.C2(গ)` (`(ক+খ+গ) - (খ+গ)`), `cheat_sheet` item 5 (`(ক+খ+গ)`), `cheat_sheet` item 7 (`\frac{অনু+প্রতি}{2}`, `\frac{অনু-প্রতি}{2}`).
   - Risk: KaTeX warnings, broken glyphs, or misaligned fractions. Wrap in `\text{...}`.
2. **M-02 — Raw HTML `<b>` tag in `6.C1(গ)`:**
   - `teacher_solution_bn` contains `<b>8 মিনিট পর</b>` instead of `\mathbf{...}` (the only non-`<br>` HTML tag in the entire JSON). Inconsistent and risks showing literal tags if escaped.
3. **M-03 — Major Pedagogical Skip in `T3` `half_solved_bridge`, `3.4`, `3.S3`:**
   - Problem: *"25 মিটার কাপড় যে মূল্যে ক্রয় করে, সেই মূল্যে 20 মিটার বিক্রি..."*
   - Starter jumps straight to `5/20 × 100%` without the 1-line bridge explaining why the denominator is `20` (not `25`): *"ধরি 1 মিটারের ক্রয়মূল্য 1 টাকা; তাহলে 20 মিটারের ক্রয়মূল্য 20 টাকা ও বিক্রয়মূল্য 25 টাকা — তাই লাভ 5 টাকা ক্রয়মূল্য 20 টাকার ওপর।"* Weak students constantly divide by `25` here.
4. **M-04 — Confusing Unused Discount Clause in `M.C2(গ)`:**
   - *"এবং 10% ছাড় না দিয়ে বিক্রি করলে"* introduces a fake "not giving a 10% discount" condition that confuses weak Class 7 students into subtracting 10%. Remove it.
5. **M-05 — Ambiguous Stem in `1.C2`:**
   - *"এবং অন্য দুটি অনুপাত 4 : 7 ও 10 : 7 দেওয়া আছে"* does not state which is `ক : খ` and which is `খ : গ` (only revealed inside part ক). Clarify explicitly in the stem.
6. **M-06 — Zero-Step / Heavily Skipped Teacher Solutions:**
   - `2.S2`: Final answers only, zero division steps (`যোগফল = 12, প্রতি ভাগ = 800`).
   - `4.S2`: Skips the entire `4k = 400 → k = 100 → ক্রয় = 900` equation.
   - `6.S2`: Jumps straight to `36/5 = 7 ঘণ্টা 12 মিনিট` (neither `1/12 + 1/18` nor `1/5 × 60 = 12`).
   - T6 `half_solved_bridge` & `6.2`: Skip showing `1/5 × 60 = 12` / `0.2 × 60 = 12 মিনিট` inside `teacher_solution_bn` (weak students confuse `0.2 ঘণ্টা` with `20 মিনিট`).
   - `3.S5`: Uses unintroduced decimal multipliers (`× 1.2`, `× 1.04`) instead of Class 7 NCTB fraction form (`× 120/100`, `× 104/100`).
7. **M-07 — Undefined Variables & Unexplained Shortcuts:**
   - `cheat_sheet` item 4: `S`, `r_1`, `r_2` are never defined anywhere in T4 or the cheat sheet.
   - T4 `concept_bullets_bn[1]`: doesn't specify `+` = লাভ, `−` = ক্ষতি; bullet 3 drops `(m+1)×ক্ষতি` without derivation.
   - T7 `visual_block` (`comparison_table`): uses Class 9 notation `u`, `v`, `L_{\text{train}}`, `L_{\text{bridge}}` without defining them.
   - `5.2`, `5.5`, `6.3`, `M.5`: `elimination_trick_bn` uses `(a×b)/(a±b)` (`150/25`, `240/8`, `600/10`, `288/36`) with no explanation in concept bullets.
   - T1 `model_problem` step 3 & `1.4`: drops **"উল্টো N-পদ্ধতি"** with no mini alignment/arrow diagram showing why `7×8, 5×8, 5×9`.
8. **M-08 — Sloppy Equation Notation (`% = টাকা`):**
   - `4.3` (`$15\% = 45$`), `4.S3` (`$12\% = 60$`), `4.C1(ক)` (`125% $= 1,600$ টাকা`), `M.6` (`$20\% = 100$`). Write *"ক্রয়মূল্যের 15% = 45 টাকা"* instead of equating a pure percentage to taka.
9. **M-09 — Method Mismatch in `1.C1(খ)`:**
   - Asks *"ত্রৈরাশিক পদ্ধতিতে"*, yet primary solution uses unitary `1 ভাগ = 2 বছর` and relegates rule-of-three to parentheses for father only (omitting it for daughter).
10. **M-10 — Unfriendly Non-Terminating Fractions in `M.C1(খ)`:**
    - `5,400 ÷ 35` yields `$1234\frac{2}{7}, 1851\frac{3}{7}, 2314\frac{2}{7}$ টাকা` — needlessly painful without a calculator for Class 7 (e.g., `5,600` or `7,000` টাকা divides evenly by `35`).

---

## MINOR (6)

1. **m-01 — `visual_block` KaTeX / Scope Inconsistency:**
   - T1 `tree_diagram` child 3 uses `"$b^2 = a \\times c$"` while sibling child 2 uses plain text `"1ম × 4র্থ = 2য় × 3য়"` (verify SVG renderer parses KaTeX inside `tree_diagram` and `comparison_table`). Also T1's tree diagram introduces ক্রমিক সমানুপাত before T2 explains `a, b, c` / মধ্য সমানুপাতী.
2. **m-02 — Minor Unit Omissions & Visual Clues:**
   - `M.3` `teacher_solution_bn`: writes `ক্রয় 40, বিক্রয় 50` (missing `টাকা`).
   - `1.S1`: stem has `সেমি`, solution drops `সেমি` without noting ratios are unitless or explaining why `14` and `10` swapped order.
   - `4.C1(গ)`: rounds to `≈ 12.39%` without stating `(দুই দশমিক স্থান পর্যন্ত)` in the question.
   - `6.2`: only two options include `মিনিট` (exact-hour distractors make them stand out slightly).
3. **m-03 — ASCII `->` Arrows & Mixed Formatting in `elimination_trick_bn` (11 occurrences):**
   - `1.5`, `1.7`, `1.8`, `1.10` (also `4k²`), `3.2`, `4.3`, `4.4`, `4.5`, `5.7`, `6.4`, `M.6` use ASCII `->` instead of `→`/`⇒`.
4. **m-04 — Small Skipped Arithmetic Lines (Weak-Student Polish):**
   - **T1:** `model_problem` step 4 & `1.S3` don't note GCD = 1 for লঘিষ্ঠ আকার; `half_solved_bridge` omits *"ধরি চতুর্থ সমানুপাতী $x$"*; `1.S4` skips *"ধরি দাম $x$ টাকা"* / `চাল:চাল :: দাম:দাম`; `1.S5` skips `\frac{1}{12} \div \frac{1}{2} = \frac{1}{12} \times 2`; `1.C1(ক)`, `1.C2(ক)` skip LCM multiplication lines; `1.C2(খ)` doesn't check `24×8 = 192 = 12×16` for the 2nd proportion; `1.10` omits *"ধনাত্মক বলে $k=3$"*.
   - **T2:** `concept_bullets_bn[0]` skips `a/b = b/c`; bullet 3 vague (*"মোট পরিমাণ ÷ অনুপাতের যোগফল"*); `model_problem` step 2–4 & `2.C1(গ)` skip `3×10=30` and cross-multiplication `30×3 = 60+x`; `2.S4` skips LCM `6` line.
   - **T3:** `model_problem` step 4 skips `5/15 = 1/3 → 100/3 = 33 1/3%`; `3.2` skips `100−20=80`; `3.5` & `3.S2` skip decimal clearing (`×100/85`); `3.7`, `3.8`, `3.10`, `3.S1`, `3.S4` skip 1 setup line each.
   - **T4:** `half_solved_bridge` skips `6875 ÷ 9` quotient/remainder; `4.4` uses `k` without defining it in `teacher_solution_bn`; `4.C1(গ)` skips reducing `270/2180 × 100` to `1350/109`.
   - **T5:** `concept_bullets_bn[1]` doesn't note *why* to flip (`সম্পূর্ণ কাজ = 1`); bullet 2/3 phrasing *"হরকে 2 দিয়ে গুণ (অর্থাৎ ভাগ 2)"* reads awkwardly; `5.3`, `5.7`, `5.S1`–`5.S4` skip LCM lines.
   - **T6:** `6.4`, `6.S1`, `6.S3`, `6.5` skip LCM / `÷ 1/20 = × 20`.
   - **T7:** `model_problem` step 1 skips dividing by `6`; `half_solved_bridge` & `7.C2(ক)` skip `60 ÷ 15 = 4`; `7.4`, `7.6`, `7.7`, `7.S2`–`7.S4`, `7.C1(গ)` skip `× 5/18` or `× 3/40` lines.
   - **Mixed:** `M.3` skips LCM(5,4)=20; `M.C1(খ)` skips cancelling `5400/35` by `5`.
5. **m-05 — Cross-Section Reuse & `[NCTB 2.4]` Source Check:**
   - Reuse: `1.2` ≈ `1.S1`; `1.6` ≈ `1.C2(খ)`; `1.8` ≈ `1.C2(ক)`; `1.S3` ratios reused in `2.S4`; `2.5` ≈ `2.S2`; `3.5` ≡ `3.S2`; `M.2` reuses `16, 25` from `2.7`.
   - Verify `[NCTB 2.4]` tags in `7.2` and `7.S1` (all other textbook refs cite `2.1`, `2.2`, `2.3`).
6. **m-06 — `cheat_sheet` & Formula Completeness:**
   - Item 6 (`নল ও চৌবাচ্চা`) omits the reminder to invert the 1-minute fraction to get total time and omits noting units can be minutes or hours.
   - T3 `concept_bullets_bn` lacks the explicit formula `বিক্রয়মূল্য = ক্রয়মূল্য × (100 ± লাভ/ক্ষতি%)/100`.
   - `quick_values_bn` includes only speeds; add quick fractions/percents (`1/3 = 33 1/3%`, `1/4 = 25%`, `1/5 = 20%`).
