# EGM Goldfish #1 Review — First-Time Class 10 SSC Student Auditor

- **Target file:** `verified/ch02_content.json` (read-only audit; strict English ASCII digits `0-9` rule respected and NOT flagged)
- **Scope:** Metadata, `T1`–`T6` (`concept_bullets_bn`, `visual_block`, `model_problem`, `half_solved_bridge`, `trap_alert_bn`, `mcqs`, `short_questions`, `cqs`), `mixed_challenge`, `cheat_sheet`, and `verification_suite` check.
- **Total MCQs audited:** 53 (`T1`: 5, `T2`: 10, `T3`: 5, `T4`: 7, `T5`: 10, `T6`: 10, `Mixed`: 6)
- **Math verification:** All numeric answers and algebraic identities checked with SymPy (all pass except the `5.3` trick and `4.4` logical step/domain below).

## Severity Summary

| Severity | Count |
|---|---|
| **CRITICAL** | **4** |
| **MAJOR** | **11** |
| **MINOR** | **10** |

> **Informational (resolved during audit):** On initial read (`95,633` bytes), 12 `verification_suite` entries (`C10-2-V08`, `V15`, `V16`, `V19`–`V22`, `V24`, `V27`–`V29`, `V40`) had Python `**` corrupted into `<b>`/`</b>`. By `2026-12-30T18:20:26Z` (`95,603` bytes), all 40 entries on disk were clean `**` syntax again. Not counted as active `CRITICAL`.

---

## CRITICAL (4)

1. **`5.3` (`elimination_trick_bn`) — Wrong answer key pointer & broken test value**
   - `correct_option` is `"ঘ"` (`$\frac{2}{x}$`), but `elimination_trick_bn` says: `$x=1 \Rightarrow f(1)=3 \Rightarrow \frac{4}{2}=2$ -> খ!` (points to wrong option `খ` = `$2$`).
   - Worse, substituting `$x = 1$` makes **three options** equal `2` (`ক`: `$2x=2$`, `খ`: `$2$`, `ঘ`: `$\frac{2}{x}=2$`).
   - **Fix:** Test `$x = 3$` or `$x = 4$` (e.g., `$x=4 \Rightarrow f(\frac{1}{4})=-3 \Rightarrow \frac{-3+1}{-3-1}=\frac{1}{2}$`, uniquely matching `ঘ`: `$\frac{2}{4}=\frac{1}{2}$`).

2. **`T6_CasioCalculatorMCQ` (`visual_block.rows[1]`, `cheat_sheet.items[5]`) — Wrong Casio key sequence for `fx-100MS` & missing `fx-991CW`**
   - Title advertises `Casio MS/ES/CW`, yet `MODE → 5 (EQN) → 1 (anX+bnY=cn)` works **only** on `fx-991ES Plus`.
   - On `fx-100MS`, students must press `MODE → MODE → MODE → 1 (EQN) → 2 (Unknowns?)` (prompts `a1? b1? c1?`).
   - On `fx-991CW`, there is **no `MODE` or `CALC` key** at all (`HOME → Equation → Simul Equation`; `f(x)`/`Solver` live in menus).
   - **Fix:** Add separate columns/notes for `MS`, `ES Plus`, and `CW`, or restrict the title/table explicitly to `fx-991ES Plus`.

3. **`4.4` (`teacher_solution_bn` & `stem_bn`) — Invalid one-equation deduction & missing domain restriction**
   - `teacher_solution_bn` says `$ax - cy = 0 \Rightarrow x=c, y=a$`. That is logically invalid — a single equation admits infinitely many solutions (e.g., `$(2c, 2a)$`) unless paired with `$ay - cx = a^2 - c^2$`.
   - `stem_bn` omits `$a \ne \pm c$`. If `$a = c$`, options `ক` `$(a, c)$` and `গ` `$(c, a)$` become identical (ambiguous answer).

4. **`T5_BoardRationalFunction` (`trap_alert_bn`, line 1022) — Wrong terminology ("বিপরীত ফাংশন")**
   - Refers to `$\frac{f(1/x^2)+1}{f(1/x^2)-1}$` as `"বিপরীত ফাংশন"` (inverse function). This is NOT `$f^{-1}(x)$` and will badly confuse Class 10 students studying inverse functions separately.
   - **Fix:** Change to `"মূলদ ফাংশনের যোজন-বিয়োজন"` or `"$f(1/x^2)$-এর যোজন-বিয়োজন"`.

---

## MAJOR (11)

1. **`T2` & `T3` (`tutor_credit_bn`, `tutor_qr_url`) — Tutor name / QR URL mismatch**
   - `T2` and `T3` credit `"চমক হাসান ভাই (gCe1DMMxAFk)"` with `https://youtu.be/gCe1DMMxAFk`, but `selected_tutors` assigns `gCe1DMMxAFk` to **রাকিব ভাই** and assigns `yCCzPNvnXXw` to **চমক হাসান ভাই**.
2. **`T6` (`visual_block.rows[3]`, `SOLVE` row) — Incomplete Casio `SOLVE` steps**
   - Says only `"সমীকরণ তুলে SHIFT → CALC (SOLVE)"`. Omits typing `ALPHA + CALC` (`=`) to form an equation, omits substituting `x = -2` (using `X` for unknown `k` in `6.10`), and omits pressing `=` after the initial guess prompt (on `MS`, pressing `SHIFT → CALC` a second time).
3. **`T6` (`model_problem` Step 1) — Missing `▶` exit-exponent step on ES Plus**
   - On `fx-991ES Plus` (MathIO mode), after `$X^4$` students must press `▶` before typing `$+ 7X^2 - 5$`, otherwise the entire expression gets typed inside the exponent.
4. **`T4` (`model_problem` `question_bn` & Step 2) — Missing `$c \ne 0$` domain restriction**
   - Prompt states only `$(a \ne \pm c)$`, yet Step 2 divides by `$c$` (`যদি $c \ne 0$`) and never handles `$c = 0$` (where `$ax=0 \Rightarrow x=0=c, ay=a^2 \Rightarrow y=a$`). Inconsistent with `4.C1(গ)`, which explicitly states `$a \ne \pm c, c \ne 0$`.
5. **`T3` `model_problem` Steps 1 & 3, `M.C1(গ)` — Bangla text inside KaTeX `\text{...}`**
   - `\text{বামপক্ষ }` (line 540), `\text{ডানপক্ষ }` (line 548), and `\text{যোজন-বিয়োজন}` (line 1710) sit inside `$...$`. KaTeX frequently breaks Bangla conjunct shaping (যুক্তাক্ষর) and font metrics inside `\text{...}`. Move Bangla prose outside `$...$`. (No bare non-`\text{}` Bangla was found inside `$...$`.)
6. **Skipped steps in 4-mark CQs, key SQs, and `5.5`**
   - `1.C1(গ)`: never lists `$A \times B$` (8 pairs) or `$A \times C$` (10 pairs).
   - `2.C1(খ)`, `2.C2(খ)`, `6.C1(গ)`, `M.C1(খ)`: teacher solutions only say `"16টি উপসেট {} বন্ধনীসহ লিখে..."` instead of listing all 16 subsets.
   - `2.S1`: asks for the `1+4+6+4+1` breakdown for `$n=4$`, but solution only says `"মোট 16টি = 2^4"`.
   - `4.S4`: jumps to `$x = \frac{13}{5}, y = \frac{11}{5}$` with zero solving steps.
   - `5.5`: jumps to `$4-5x = 9-6x$` without showing `$x^{-1}=\frac{1}{x}$` substitution and clearing the denominator.
   - `5.S4`: jumps to `$\frac{3}{x^2}=12$` without showing `$f(1/x^2)$` or componendo-dividendo.
   - `6.C2(খ)`: jumps straight to `$x=1, y=5$` with zero solving steps.
7. **Hint leaks across linked/adjacent items**
   - `6.C2(গ)` explicitly writes `"$A = \{x, y\} = \{1, 5\}$"`, spoiling the exact answer to `6.C2(খ)`.
   - `6.8` is an exact repeat of `T6` `half_solved_bridge` (`$f(x) = x^4 - 7x^3 - 5, f(-1) = 3$`).
   - `6.2` and `6.3` use the exact same set `$P = \{1,4,5,6\}$` back-to-back (total subsets `16` → proper subsets `15`).
   - `T2` `half_solved_bridge` gives `$B \cap C = \{3, 5, 7, 11\}$`, leaking `1.5` and `2.C1(খ)`.
8. **Heavy exact/near duplication across sections**
   - `x² - 5x + 6 = 0`: `T1 model_problem` = `1.S1` = `1.C1(ক)`.
   - `{x ∈ N : x মৌলিক ও x² ≤ 50}`: `T1 model_problem` (`R`) = `1.3` = `2.C2` stem.
   - `(ax - cy, a² - c²) = (0, ay - cx)`: `T4 model_problem` = `4.4` = `4.C1(গ)`.
   - `f(y) = (7y-1)/y², f(a)=1 → a⁴ = 2207 - 1/a⁴`: `T5 model_problem` = `5.C2(খ, গ)`.
   - `(x - 2y, 3x + 2y) = (1, 19)`: `4.2` = `6.6` = `6.S1`.
   - `f(x) = x⁴ + 7x² - 5, f(-1)`: `T6 model_problem` = `6.1`.
   - `x² - 7x + 12 = 0`: `T1 half_solved_bridge` = `M.C1(ক)`.
   - `n(P(A)) = 32 → n = 5`: `2.2` = `6.4`.
   - `A = {2, 3, 5, 7}` power-set `2^n` proof: `T2 model_problem` = `2.C2(খ)` = `6.C1(গ)`.
9. **`T3` `trigger_clue_bn` promise gap ("বণ্টন বিধি")**
   - Advertises distributive law (`বণ্টন বিধি`), yet **zero** bullets, model steps, MCQs, SQs, or CQs in `T3` teach or test it.
10. **Missing domain restrictions in `T5` & `cheat_sheet`**
    - `T5 concept_bullets_bn` (line 990) & `cheat_sheet` (line 1767): `$\frac{u+1}{u-1}=k \Rightarrow u=\frac{k+1}{k-1}$` omits `$u \ne 1, k \ne 1$`.
    - Also missing: `T5 model_problem` (`$y \ne 0$`), `5.3` (`$x \ne 0, x \ne 2$`), `5.5` (`$x \ne 0, x \ne \frac{3}{2}$`), `5.6` (`$x \ne 0$`), `5.10` (`$x \ne 1$`), `5.C1(খ)` (`$t \ne 0$`), `5.C1(গ)` (`$x \ne 0, x \ne \pm\sqrt{3}$`), `M.C1(গ)` (`$x \ne 0, x \ne \frac{2}{3}$`).
11. **MCQ answer key skew within sections (`mixed_challenge` & per-type)**
    - Global 53-MCQ total is balanced (`ক`: 14, `খ`: 13, `গ`: 13, `ঘ`: 13).
    - However, `mixed_challenge` (`M.1`–`M.6`) has **`ঘ` = 3/6 (50%) and `গ` = 0/6 (0%)** (`ঘ, খ, ঘ, ক, ঘ, ক`).
    - Section skews: `T3` has **`খ` = 0/5**; `T2` & `T6` have `গ` = 4/10 vs `ঘ` = 1/10; `T5` has `গ` = 1/10; `T4` has `খ` = 3/7.

---

## MINOR (10)

1. **Unlisted / reused QR videos:** `T1` links `nBN8pE0khts` (missing from `selected_tutors`); `yCCzPNvnXXw` in `selected_tutors` is unused; `gCe1DMMxAFk` is reused across `T2`, `T3`, and `T6`.
2. **Inline HTML `<b>`/`</b>` in 4 content strings & bare `<`:** `T2 trap_alert_bn`, `T3 half_solved_bridge.teacher_solution_bn`, `4.C2(গ) teacher_solution_bn`, `T6 trap_alert_bn` contain raw `<b>` tags (fragile if renderer escapes HTML). `1.4 elimination_trick_bn` has bare `<` (`216 < 220 ->`).
3. **Minor skipped algebra steps:**
   - `T1 model_problem` Step 3 (skips middle-term break `x² - 3x - 2x + 6`).
   - `T1 half_solved_bridge` solution (skips writing `x = 3, 4` and checking `∈ N`).
   - `1.4` solution (skips boundary exclusions `3² = 9 ≯ 15` and `7³ = 343 ≮ 220`).
   - `1.5` solution (does not remind students that `1` is neither prime nor composite).
   - `T3 model_problem` Step 1 (does not display `$U \setminus (A \cup B)$`).
   - `4.2`, `4.S1` (skip elimination addition/subtraction line); `4.C1(খ)` (skips checking `x = 5 ⇒ y = 10 ∉ B`).
   - `5.C1(গ)`, `M.C1(গ)` (skip writing the full `((a+b)+(a-b))/((a+b)-(a-b))` line); `5.C2(ক)` (skips `2(2)³+k(2)²-32=0`).
   - `2.S5` (does not briefly note why `(5, 3)` is the unique non-negative solution to `$2^a - 2^b = 24$`).
4. **Difficulty label mismatches:** All 6 `mixed_challenge` MCQs (`M.1`–`M.6`) are labeled `"hard"` even though `M.1`, `M.4`, `M.5`, `M.6` are easy/medium; `5.8` (`f(1)` for `(1+x²+x⁴)/x²`) is labeled `"hard"` despite taking ~2s.
5. **Formatting inconsistencies:** `4.1` options omit `$...$` (`"(2, 3)"`) unlike `4.4` (`"$(a, c)$"`); `T3 visual_block` uses `A \ B` while prose/MCQs use `\setminus`; `cheat_sheet` line 1747 uses plain `N`, `Z` instead of `$\mathbb{N}, \mathbb{Z}$`; `T5 trap_alert_bn` writes bare `-(3 - x²) = -3 + x²` without `$...$`; `T6 caption_bn` says `CW` instead of `fx-991CW`.
6. **`T4 visual_block` (`mapping_diagram`) phrasing:** Uses non-standard label `"অপুনরাবৃত্তি যাচাই"` and `"ডোমেন S"` / `"রেঞ্জ S"` without defining set `$S$`.
7. **`T4 trigger_clue_bn` mismatch:** Mentions `(cx−dy, cd) = (cd, dx−cy)`, which is not included anywhere in `T4`.
8. **`M.4` stem wording:** References `$P(A)$` without naming the set `$A$` (`"একটি সেটের প্রকৃত উপসেট 15টি হলে"` → `"একটি সেট $A$-এর..."`).
9. **`4.S3` standalone dependency:** `"উপরের $R$-এর ডোমেন ও রেঞ্জ লেখো।"` breaks if shuffled or extracted from `4.S2`.
10. **Strict BD board phrasing & diagram nuance:** `1.C1(খ)` asks `"দেখাও যে"` but concludes `"(প্রমাণিত)"` instead of `"(দেখানো হলো)"`; `T1 side_note_bn` discusses rejecting roots `∉ N` on a model problem with no rejected root; `T3 visual_block` caption says one shaded diagram proves De Morgan's equality rather than illustrating `$(A \cup B)'$` (showing equivalence to `$A' \cap B'$` needs explanation); `1.S3` omits `"ধনাত্মক"` before গুণনীয়ক.
