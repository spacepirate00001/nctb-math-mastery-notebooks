# EGM Goldfish #1 Audit — First-Time Class 9 Student Perspective

**Target:** `chapters/class-09/ch-02-sets-functions/verified/ch02_content.json`
**Scope:** Types T1–T7, `model_problem`, `half_solved_bridge`, diagrams, MCQs (63 total), short questions, CQs, `mixed_challenge`, `cheat_sheet`.
*(English ASCII digits `0-9` are ignored per mandatory user rule.)*

## Summary Counts

| Severity | Count |
|---|---:|
| **CRITICAL** | **4** |
| **MAJOR** | **12** |
| **MINOR** | **9** |

### Clean Checks (0 Issues)
- **Bare Bangla inside KaTeX (`$...$`):** 0 occurrences; all `$` delimiters are balanced.
- **Duplicate options inside any MCQ:** 0 occurrences.
- **Hint leaks in `mixed_challenge`:** 0 (`M.1`–`M.6`, `M.C1`, `M.C2` contain no `hint_bn`).
- **Overall MCQ key balance (n=63):** `ক: 16`, `খ: 16`, `গ: 16`, `ঘ: 15` (excellent globally; see local skew in Major #12).
- **SymPy arithmetic/algebra check:** All evaluated answers in T1–T7 and `mixed_challenge` match their solutions (subject to the missing condition in `4.2`).

---

## CRITICAL (4)

1. **`4.2` (MCQ) — Missing condition makes two options valid**
   - Stem omits `"প্রত্যেকেই অন্তত একটি বিষয় পছন্দ করলে"`. Without it, overlap can be anywhere from `13%` to `48%`, so **both `গ` (13%) and `ঘ` (15%)** are mathematically valid (e.g., if 2% like neither, 15% like both).
2. **`T4_VennDiagramWord` `visual_block` — Wrong shaded region (`shade: "diff_ab"`)**
   - Title covers all 4 regions (`শুধু A, উভয়, শুধু B, বাইরে`), caption highlights `"মাঝের 13 (উভয়) আগে বসিয়ে..."`, and the model problem solves for `both = 13`. Yet `"shade": "diff_ab"` shades only `A \ B` (`52`), visually misleading a weak student.
3. **`T6_RelationsDomainRange` `visual_block` — Wrong/misleading left oval label**
   - `"left_title": "ডোমেন (x ∈ M)"` labels all of `{2, 3, 5}` as the domain, even though `5` maps to `10 ∉ N` and is excluded (`Dom R = {2, 3}`). Directly contradicts `caption_bn` and reinforces a classic board mistake. Change to `"সেট M (x ∈ M)"`.
4. **Undefined core terminology tested in `6.3`, `6.S5`, `M.C2(খ)`**
   - `"এক-এক ফাংশন"` (tested directly in `6.S5`, `M.C2(খ)`, and option ক of `6.3`) and `"সার্বিক ফাংশন"` (option গ of `6.3`) are **never defined** anywhere in T6 or `cheat_sheet`.

---

## MAJOR (12)

1. **T1 duplicate leaks (`1.3`, `1.C1(ক)`, `1.C1` stem, `1.1`↔`1.S1`)**
   - `1.3` and `1.C1(ক)` repeat `T1.model_problem` (`x^2 - 5x + 6 = 0` → `{2, 3}`).
   - `1.C1` stem reuses `T1.half_solved_bridge` (`x মৌলিক ও x^2 ≤ 50`).
   - `1.1` and `1.S1` are reverse duplicates of `{2, 3, 5, 7}`.
2. **T2 duplicate leak (`2.1`, `2.2`↔`2.S3`)**
   - `2.1` (first MCQ right below `half_solved_bridge`) is identical (`উপসেট সংখ্যা 32` → `n = 5`).
   - `2.2` and `2.S3` are isomorphic 4-element proper-subset repeats (both answer `15`).
3. **T3 duplicate leaks (`3.1`, `3.C1(খ)`, `3.S1`↔`3.C1(ক)`)**
   - `3.1` (first MCQ right below `half_solved_bridge`) is identical (`P={2,3,4}, Q={3,4,7}`, `Q \ P = {7}`).
   - `3.C1(খ)` repeats `T3.model_problem` on identical sets `M={2,3,5}, N={2,4,6}`; `3.S1` repeats `3.C1(ক)`.
4. **T4 duplicate leaks (`4.2`, `4.3`, `4.4`/`4.5`↔`4.C1`)**
   - `4.2` mirrors `T4.model_problem` (`65, 48, 100 → 13`); `4.3` repeats `T4.half_solved_bridge` (`50, 30, 25, 10 → 5`).
   - `4.4` and `4.5` reuse `4.C1`'s exact numbers (`70%, 60%, 15% → 45, 25`).
5. **T5 duplicate leaks (`5.2`, `5.3`, `5.C2(খ)`, `5.6`↔`5.S3`, `5.7`↔`5.S2`, `5.S4`↔`5.C1(গ)`)**
   - `5.2` repeats `T5.half_solved_bridge`; `5.3` and `5.C2(খ)` repeat `T5.model_problem`.
   - `5.7`=`5.S2`, `5.6` reuses `5.S3`'s exact system, and `5.S4` repeats `5.C1(গ)`'s LHS on identical sets.
6. **T6 duplicate leaks (`6.4`, `6.S2`, `6.6`↔`6.S4`, `6.7`↔`6.C1`)**
   - `6.4` and `6.S2` repeat `T6.model_problem` (`M={2,3,5}, N={2,4,6}, y=2x`).
   - `6.6`=`6.S4` (`y=x^2` on `{-2..2}`); `6.7`=`6.C1` (`y=2x+3` on `{-3..3}`).
7. **T7 duplicate leaks (`7.8`, `7.4`/`7.S4`/`7.C1(ক)`, `7.7`↔`7.S2`, `7.9`↔`7.C1(গ)`, `7.10`↔`7.C2(খ)`)**
   - `7.8` repeats `T7.model_problem` (`3/x^2`).
   - `2a^3 + ka^2 - 32, f(2)=0 → k=4` appears **four times** (`half_solved_bridge`, `7.4`, `7.S4`, `7.C1(ক)`).
   - `7.7`=`7.S2`, `7.9`=`7.C1(গ)`, and `7.10`=`7.C2(খ)`.
8. **`M.C1(খ)` duplicate leak**
   - Repeats `P(A ∩ B)` for `{3, 5, 7}` already solved in `2.C1(খ)`.
9. **Forward-referencing untaught concepts in sequential order**
   - `1.C1(খ)/(গ)`, `2.C1`, and `2.C2` require `∩`, `\`, and `'` **before** Type 3 teaches set operations.
   - `2.S5` asks `P(A × A)` **before** Type 5 teaches Cartesian product.
   - `M.C1(গ)` tests `f(f(x))` composition (never modeled in T7) and skips explaining multiplying numerator & denominator by `(x - 1)`.
10. **Skipped steps & missing rules in T5/T7 (`5.C1(খ)`, `T7.model_problem`, `7.9`, `7.C1(খ)`, `7.C2(খ)`)**
    - `5.C1(খ)`: Jumps from `(c-d)(x+y)=0` to `(c^2-d^2)x = cd(c-d)` without explaining how `y` was eliminated (using `y = -x` directly is much simpler), and redundantly says `(যদি c ≠ d)` when `c^2 ≠ d^2` is given.
    - `T7.concept_bullets_bn[1]` & `T7.model_problem` step 2: Writes undefined `(N+D)/(N-D)` and inline `÷` instead of the full rule `a/b = c/d ⇒ (a+b)/(a-b) = (c+d)/(c-d)` and fails to explain treating `f(1/x^2)` as `f(1/x^2)/1`.
    - `7.9`: Skips reverse componendo-dividendo steps leading to `f(x^{-1}) = 3`, and neither `7.9` nor `7.C1(খ)` states `x^{-1} = 1/x`.
    - `7.C1(খ)`: Skips substituting `1/x` and multiplying numerator/denominator by `x`.
    - `7.C2(খ)`: Jumps from `a^2 + 1 = 7a` to `a + 1/a = 7` without stating "উভয় পক্ষকে `a` (`a ≠ 0`) দিয়ে ভাগ করে" and skips the formula `(a + 1/a)^2 - 2`.
11. **Mixed raw Markdown `**...**` and HTML `<b>...</b>` markup**
    - Raw `**...**` appears 6 times (`T2.concept_bullets_bn[2]`, `T4.trap_alert_bn`, `T6.concept_bullets_bn[0..3]`), while `6.C1(গ)` and `M.C2(খ)` use raw `<b>...</b>` and `<br>`. Unless the renderer parses Markdown bold, literal `**` will print in student PDFs.
12. **Local MCQ answer-key skew & missing `খ` option**
    - `T4` (`খ: 0/5`: `ক:2, গ:2, ঘ:1`) and `mixed_challenge` (`খ: 0/6`: symmetric pattern `ক, ক, ঘ, গ, গ, ঘ`) have **zero `খ` keys**.
    - Skew in `T3` (`গ:4, খ:1`), `T6` (`খ:4, গ:1`), `T7` (`খ:4, ক:1`), `T5` (`খ:3/7`), plus 11 consecutive same-key pairs (`1.1–1.2`, `3.1–3.2`, `3.4–3.5`, `3.9–3.10`, `5.4–5.5`, `6.1–6.2`, `6.8–6.9`, `7.1–7.2`, `7.3–7.4`, `M.1–M.2`, `M.4–M.5`).

---

## MINOR (9)

1. **Tutor credit/QR mismatch (`selected_tutors` vs `T1`):** `selected_tutors` assigns `nBN8pE0khts` to `রাকিব ভাই`, but `T1.tutor_credit_bn` credits `চমক হাসান ভাই (nBN8pE0khts)`.
2. **Order-dependent stems (`4.5`, `6.2`, `6.3`, `3.S3`, `6.S5`):** Phrases like `"উপরের প্রশ্নে..."` or `"একই সেটগুলোর জন্য..."` break if questions are shuffled.
3. **Giveaway distractor shape in `6.3`:** `খ` is the only `"না"` option and the longest choice; `"প্রতিচ্ছবি"` is also undefined in T6 concepts.
4. **Minor undefined micro-terms/tips:**
   - `T1.visual_block` lists `R` without defining real numbers `ℝ`.
   - `1.S3` asks for factors of `28` with no factor-pair method tip in T1.
   - `T6.concept_bullets_bn` never explicitly defines `"কোডোমেন"` (only implied by `visual_block` & `trap_alert_bn`).
   - `7.S3` asks about `"সংজ্ঞায়িত"` without noting division by zero in T7 concepts/trap.
   - `3.C2(খ)` names `"বণ্টন বিধি"` without introducing the term beforehand.
5. **Negative-number bracket habit skipped in solutions (`7.6`, `7.S1`, `M.5`):** T7 warns to always write brackets like `(-1)^4`, yet these solutions omit the bracketed substitution line.
6. **Minor notation/wording polish:**
   - `1.4` `elimination_trick_bn` uses `($Z$)` instead of `($\mathbb{Z}$)`.
   - `7.C1(খ)` switches mid-sentence from `f(1/x)` to `f(x^{-1})`.
   - `3.S5` places `($U=\{1,2,3,4,5\}$)` awkwardly after the target expression.
   - `4.C1` converts `%` directly to `জন` without noting `"100 জনের 15% = 15 জন"`.
   - `M.4` `elimination_trick_bn` just states `"x = 3, y = 0!"` instead of a shortcut.
7. **Missing domain restrictions in rational-function items:** `T7.model_problem` / `7.8` implicitly assume `x ≠ 0, ±√3`; `7.C1(খ)/(গ)` assumes `x ≠ 0, 2/3, 1/3`.
8. **`cheat_sheet` gaps (`T2`, `T6`, `T7`):** `T2` doesn't state what `n` means; `T6` phrasing `"1ম উপাদান রিপিট না হলে"` is slightly looser than `"একই 1ম উপাদানের জন্য ভিন্ন 2য় উপাদান না থাকলে"` (and omits `এক-এক`); `T7` omits `f(a)=1 → a + 1/a` and componendo-dividendo nonzero guards.
9. **Difficulty/visual alignment:** `M.2` (`medium`) feels `easy`; `M.4` (`hard`) feels `medium`. `T3.visual_block` shades `intersection` while `T3.model_problem` proves union decomposition `(M\N) ∪ (N\M) ∪ (M∩N)`.
