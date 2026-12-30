# EGM Goldfish #2 — NCTB SSC Board Examiner Audit Report

- **Target File:** `verified/ch01_content.json` (`class-10/ch-01-real-numbers-ssc-pack`)
- **Auditor Role:** NCTB SSC Mathematics Board Examiner (zero prior memory)
- **Overall Verdict:** **PASS WITH REVISIONS** — **0 Critical**, **4 Major**, **6 Minor** findings. All 42 `verification_suite` checks, every `repeating_column_grid` / `sqrt_division_grid` digit, and all MCQ answer keys are mathematically accurate, with 0 Bengali digits, 0 backticks, and 0 leaked hints in `mixed_challenge`. Revisions are needed for CQ domain/proof rigor and two Drive QR link mismatches before final print.

---

## Audit Checklist Summary

| Audit Dimension | Status | Notes |
|---|---|---|
| JSON Validity & `verification_suite` (42/42) | PASS | Valid JSON; all 42 SymPy/Fraction checks pass |
| `T3` `repeating_column_grid` (`2.05̇ − 0.87̇`) | PASS | All digits exact (`1.17̇ = 53/45`); minor raw `<` in `arrow_note_bn` |
| `T6` `sqrt_division_grid` (`√13`) & `5.127̇46̇` | PASS | Every divisor, partial product, and rounding digit exact |
| MCQ `correct_option` & `elimination_trick_bn` | PASS (1 Minor) | All 44 MCQs have valid unique options & correct keys; `2.4` trick needs clarification |
| CQ Step Completeness & Rigor | **MAJOR** | Domain flaw in `2.C1`/`2.S2`; missing `p,q ∈ ℕ` / `q>1` / `\gcd(p,q)=1` & parity rigor |
| Zero Bengali Digits (`0-9` only) | PASS | 0 Bengali digits (`০-৯`) found across 1,923 lines |
| Zero Hints in `mixed_challenge` | PASS | No `starter_bn`, `trap_alert_bn`, or hint leaks in student stems/parts |
| Factual `[source]` Tags & QR Bridges | **MAJOR** | `[source]` tags trace to `harvested_questions.json`; `T3`/`T5` QR links mismatched |
| LaTeX / HTML Rendering Safety | PASS (1 Minor) | Balanced `<b>`/`<code>` & `$...$`, 0 backticks; 2 raw `<` outside `$...$` |

---

## Critical Findings

_None._ No wrong MCQ answer keys, incorrect grid digits, broken JSON/LaTeX delimiters, Bengali numerals, or hint leaks in `mixed_challenge` were found.

---

## Major Findings

### [MAJOR-1] Unprovable Domain Assumption (`x > 0` vs `x > 1`) in `2.C1` (`ক`, `খ`) and `2.S2`
- **Item IDs:** `T2` → `2.S2` (L459), `2.C1` stem & parts `(ক)`, `(খ)` (L477–490)
- **Examiner Issue:** The stem gives only `$x > 0$`, not `$x > 1$`. Since `$x^2 + \frac{1}{x^2} = 322$` has two positive roots, `$x = 9 + 4\sqrt{5} > 1$` and `$x = 9 - 4\sqrt{5} \in (0, 1)$`, the second root gives `$x - \frac{1}{x} = -8\sqrt{5}$`, `$\sqrt{x} - \frac{1}{\sqrt{x}} = -4$`, and `$x\sqrt{x} - \frac{1}{x\sqrt{x}} = -76 \neq 76$`. Thus `2.C1(খ)` ("প্রমাণ করো যে $x\sqrt{x} - \frac{1}{x\sqrt{x}} = 76$") cannot be proved from `$x > 0$` alone, and `2.C1(ক)`/`2.S2` drop the `$\pm$` sign without justification.
- **Additionally in `2.C1(খ)` (L489):** `$u$` is used abruptly (`$u^3 + 3u = 4^3 + 3(4)$`) without defining `$u = \sqrt{x} - \frac{1}{\sqrt{x}}$` or showing `$x\sqrt{x} - \frac{1}{x\sqrt{x}} = (\sqrt{x})^3 - (\frac{1}{\sqrt{x}})^3$`.
- **Required Fix:** Update stems in `2.S2` and `2.C1` to `$x > 1$` (or explicitly handle `$\pm$` in `(ক)` and state `$x > 1$` before `(খ)`), and define `$u$` / expand the cube identity in `2.C1(খ)`.

### [MAJOR-2] Incomplete Irrationality Proof Steps for 4-Mark SSC Marking
- **Item IDs:** `1.C1(গ)` (L279), `T2.half_solved_bridge` (L336), `2.C1(গ)` (L495), `2.C2(খ),(গ)` (L515, L521), `4.C1(গ)` (L984), `M.C1(খ)` (L1545)
- **Examiner Issue:** In SSC Board marking schemes (especially for 4-mark Part `গ`), omitting the integer/natural-number domain, `$q > 1$`, or proper `$\gcd(p,q)=1$` notation loses 1–2 marks:
  1. `1.C1(গ)` omits `$p, q \in \mathbb{N}$` and `$q > 1$` (justified by `$1 < \sqrt{3} < 2$`); without `$q > 1$`, `$\gcd(p,1)=1$` would still allow integers.
  2. `2.C1(গ)` and `2.C2(খ)` omit `$p, q \in \mathbb{N}$` (স্বাভাবিক সংখ্যা), and `2.C2(খ)` does not cite `$2 < \sqrt{7} < 3$` from `(ক)` to justify `$q > 1$`.
  3. `T2.half_solved_bridge`, `4.C1(গ)`, and `M.C1(খ)` write malformed `$\gcd=1$` instead of `$\gcd(p,q)=1$` and omit `$p, q \in \mathbb{N}$`.
  4. `2.C2(গ)` does not justify why `$\frac{r^2-5}{2}$` is rational when `$r$` is rational, and compresses the 4-mark irrationality of `$\sqrt{6}$` into a parenthetical without defining `$p, q \in \mathbb{N}$`, `$\gcd(p,q)=1$`, and `$q > 1$`.
- **Required Fix:** Standardize all CQ irrationality teacher solutions to explicitly state `$p, q \in \mathbb{N}$`, `$\gcd(p,q)=1$`, `$q > 1$` (from bounding inequalities), and why `$p^2/q$` cannot equal an integer.

### [MAJOR-3] Parity & Divisibility Rigor Gaps in Number-Theory CQs
- **Item IDs:** `5.C1(খ),(গ)` (L1189, L1195), `5.C2(খ),(গ)` (L1215, L1221), `M.C1(গ)` (L1551)
- **Examiner Issue:**
  1. `5.C1(খ)` and `M.C1(গ)` write `$x(x-1) = 2k$` / `$k(k-1) = 2m$` without specifying `$k, m$` as **non-negative integers** (`অঋণাত্মক পূর্ণসংখ্যা`), even though `$x=1$` (or `$k=1$`) produces `$0 = 2 \cdot 0$`.
  2. `5.C1(গ)` splits natural number `$p$` into `$p = 2k$` and `$p = 2k+1$`, which excludes `$p = 1$` unless `$k \ge 0$` is specified (NCTB convention uses `$p = 2k-1, k \in \mathbb{N}$` for odd natural numbers). It should also explicitly write `$8m = 4(2m)$` to show divisibility by 4.
  3. `5.C2(খ)` omits stating `$p^2+3p+1 \in \mathbb{N}$` when `$p \in \mathbb{N}$` (unlike `T5.model_problem`, L1027).
  4. `5.C2(গ)` (4 marks) proves `$p(p+1)(p+2)$` is divisible by 6 in two summary sentences without showing the explicit `$p = 3k, 3k+1, 3k+2$` cases (for divisibility by 3) and `$p(p+1)=2m$` parity (for divisibility by 2).
- **Required Fix:** Define non-negative integer parameters in `5.C1(খ)`/`M.C1(গ)`, use `$p=2k-1$` (or `$k \ge 0$`) in `5.C1(গ)`, add `$p^2+3p+1 \in \mathbb{N}$` in `5.C2(খ)`, and expand `5.C2(গ)` to show mod-3 cases + parity.

### [MAJOR-4] Mismatched `prerequisite_bridge.qr_url` Targets in `T3` and `T5`
- **Item IDs:** `T3_ComplexRepeatingDecimals.prerequisite_bridge` (L536–539), `T5_NumberTheoryParityDivisibility.prerequisite_bridge` (L999–1002)
- **Examiner Issue:** Per `sources/drive_qr_links.json`:
  - `T3` (`আবৃত্ত দশমিকের ভগ্নাংশ রূপান্তর রিভিশন নোট`) points to `1a89sltqd1TAY0r2DAJn1WjCpQm85Qg4V` (`Prereq_Class07_Ch01_SquareRoot_Rational_Basics.pdf`) instead of `1wc98aP56f06lo637Ta1oiHvgA2oYNZA0` (`Prereq_Class06_07_Fractions_Decimals_Basics.pdf`).
  - `T5` claims `"বীজগাণিতিক সূত্র ও উৎপাদকে বিশ্লেষণের বেসিক নোট"`, yet points to `1wc98aP56f06lo637Ta1oiHvgA2oYNZA0` (`Prereq_Class06_07_Fractions_Decimals_Basics.pdf`).
- **Required Fix:** Point `T3.prerequisite_bridge.qr_url` to `1wc98aP56f06lo637Ta1oiHvgA2oYNZA0`, and either link `T5` to an algebra-basics prerequisite file or update `T5.prerequisite_bridge.label_bn` to match the linked PDF.

---

## Minor Findings

1. **`2.4` `elimination_trick_bn` Trap (L398):** States `"আসন্ন মান \approx 197.99!"` while option `ক` is `198` and the correct answer `খ` is `140\sqrt{2}`. Without clarifying `$140\sqrt{2} \approx 197.99 \neq 198$` (irrational vs integer), students using the trick may pick `ক`.
2. **`2.C2` Stem Wording Mismatch (L503):** Reads `"তিনটি সেট ও রাশি: $C = \{\sqrt{7}\}$ এবং একটি যোগফল $\sqrt{2} + \sqrt{3}$।"` — announces "তিনটি" (three) items but lists only two. Change `"তিনটি সেট ও রাশি"` to `"একটি সেট $C = \{\sqrt{7}\}$ ও একটি রাশি $\sqrt{2} + \sqrt{3}$"`.
3. **`4.3` Option `খ` Ambiguous Ellipsis (L896):** `"2.303003..."` shows only two zero-blocks (`0`, `00`); write `"2.3030030003..."` so the non-repeating growth pattern is unambiguous.
4. **`T6.sqrt_division_grid` Trailing Remainder (L1295–1300):** All shown digits for `√13 = 3.60555...` are exact, though adding the final product row `3 60 525` (underlined) and remainder `36 975` would visually complete the long-division grid.
5. **Raw `<` Outside Math Mode (L144, L572):** `1.5.elimination_trick_bn` (`0.21 < 1`) and `T3.visual_block.arrow_note_bn` (`5 < 7`) contain `<` outside `$...$`. Wrap as `$0.21 < 1$` and `$5 < 7$` to prevent any HTML/XML sanitizer issues.
6. **Source Tag & Credit Precision (L292–293, L374, L419):**
   - `2.3` (`[কুমিল্লা বোর্ড 2025]`) and `2.6` (`[রাজশাহী বোর্ড 2024]`) are MCQ adaptations of board CQs and are more accurately tagged `[কুমিল্লা বোর্ড 2025 আদলে]` / `[রাজশাহী বোর্ড 2024 আদলে]`.
   - `T2.tutor_credit_bn` lists `"ফাহাদ স্যার + রাকিব ভাই"`, whereas `T2.tutor_qr_url` links to Projonmo Care's Cumilla 2025 walkthrough (`wuZqF6B0c_Q`).
