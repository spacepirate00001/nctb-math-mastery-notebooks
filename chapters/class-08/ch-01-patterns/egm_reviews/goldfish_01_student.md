# EGM Goldfish #1 Audit — First-Time Student Reviewer (Class 8, Chapter 1: প্যাটার্ন)

- **Target File:** `chapters/class-08/ch-01-patterns/verified/ch01_content.json`
- **Persona:** Average Bangladeshi Class 8 student reading Chapter 1 at home for the first time with no teacher.
- **Note on Digits:** ASCII digits (`0-9`) are used intentionally per project requirement and are NOT flagged.
- **Format & Source Check:**
  - Literal backticks / markdown (`**`, `__`, `` ` ``) in prose: **0 found** (clean).
  - Unbalanced LaTeX `$` delimiters: **0 found** (clean).
  - Missing `[source]` tags: **0 found** (every model problem, bridge, MCQ, short question, and CQ ends with a bracketed `[source]` tag, though generic `[অনুশীলন]` / `[মিশ্র অনুশীলন]` tags appear in several practice items).

---

## Critical Findings

1. **Class 8-Inappropriate University Notation (`\pmod 4`) & Missing Concept for "Difference of Two Squares" (`C8-CH01-T07`, `7.S3`, `7.C1(খ)`)**
   - `C8-CH01-T07` title, `trigger_clue_bn`, `7.S3`, and `7.C1(খ)` include expressing numbers as the **difference of two squares** (`দুটি বর্গের অন্তররূপে প্রকাশ`), yet `concept_bullets_bn` never explains any method for doing so (e.g., adding $1^2, 2^2, \dots$ or factoring $a^2 - b^2 = (a+b)(a-b)$).
   - Worse, `7.C1(খ)` `teacher_solution_bn` writes: `"$130 \equiv 2 \pmod 4$, কিন্তু দুটি বর্গের অন্তর কখনো $4k+2$ আকারের হয় না"`. A first-time Class 8 student has never learned modular arithmetic (`\equiv`, `\pmod 4`). Replace with a Class 8-accessible explanation using $a^2 - b^2 = (a+b)(a-b)$ (both factors must be even or both odd, so an even difference must be divisible by 4, whereas $130 = 2 \times 65$ is not).

---

## Major Findings

1. **Missing Sieve Procedure for "ইরাটোস্থিনিস ছাঁকনি" (`C8-CH01-T01`, `1.S1`, `1.C1`)**
   - `T01` `title_bn`, `trigger_clue_bn`, `1.S1` ("ইরাটোস্থিনিস ছাঁকনির সাহায্যে 1 থেকে 30 পর্যন্ত মৌলিক সংখ্যাগুলো লেখো"), and `1.C1` explicitly reference the Sieve of Eratosthenes, but `concept_bullets_bn` only gives the `44-22-322-321` memorization code and never explains *how* to run the sieve (crossing out 1, keeping 2 and crossing out multiples of 2, keeping 3 and crossing out multiples of 3, etc.).

2. **Unexplained Place-Value Algebra `10x+y` & `100a+10b+c` (`C8-CH01-T01` `concept_bullets_bn`, `model_problem` step 3 `side_note_bn`, `1.S3`, `1.C1(খ)`)**
   - Bullet 3 and `side_note_bn` jump straight into $(10x+y)$ and $(100a+10b+c)-(100c+10b+a) = 99(a-c)$ without stating what $x, y$ or $a, b, c$ represent (tens/ones or hundreds/tens/ones digits) or showing the middle expansion step ($100a - a + 10b - 10b + c - 100c = 99a - 99c$).

3. **Confusing `number_line` Visual Block (`C8-CH01-T02` `visual_block`)**
   - `visual_block` (`kind: "number_line"`) is titled `"সংখ্যারেখায় প্যাটার্নের লাফ: ফিবোনাচ্চি (1, 1, 2, 3, 5, 8)"`. Plotting point markers at `1, 2, 3, 5, 8` on a `0..9` axis causes labels `1`, `1+1=2`, `1+2=3` to crowd at consecutive ticks, hides the duplicate initial `1`, and calls them "jumps" (`লাফ`) without jump arcs—even though Fibonacci is formed by summing two previous values rather than jumping along a number line. A constant-difference or 2nd-order jump sequence would fit `number_line` much better.

4. **Incomplete Pattern Taxonomy & Misleading "3-স্তরের" Label (`C8-CH01-T02` `concept_bullets_bn`, `2.7`, `2.9`, `2.S3`)**
   - Bullet 1 says `"3-স্তরের পার্থক্য পরীক্ষা"`, but only describes 2 levels (constant difference and 2nd-order difference).
   - Furthermore, `concept_bullets_bn` never mentions geometric/multiplying patterns (`2.7`: $\times 3$), doubling-difference patterns (`2.S3`: $3, 6, 12, 24$), or Fibonacci-of-differences (`2.9`: $0, 1, 1, 2, 3$). A student without a teacher meets these patterns cold in practice.

5. **Undefined Class 9–10 Notation `$a_1$` & Skipped Decreasing-Rule Step (`C8-CH01-T03` `concept_bullets_bn`, `cheat_sheet`)**
   - `T03` Bullet 1 and `cheat_sheet` use `$c = a_1 - d$` without defining `$a_1$` as the 1st term (standard Class 8 textbooks do not use $a_1$ subscript notation).
   - `T03` Bullet 2 jumps from `20, 16, 12, 8` and `d = -4` straight to `-4k + 24 = 24 - 4k` without showing the $k=1$ test step ($-4(1) = -4$, so $+24$ is needed to reach $20$).

6. **Spoiler Hint in Half-Solved Bridge (`C8-CH01-T04` `half_solved_bridge`)**
   - `starter_bn` already reveals the algebraic rule (`রাশি = 7k + 3`), computes the 60th term (`423`), and sets up the full Gauss fraction (`\frac{(10 + 423) \times 60}{2}`), leaving the student only a single multiplication (`433 × 30`).

7. **Missing Partial-Sum & Term-Count Guidance (`C8-CH01-T04` `concept_bullets_bn`, `4.S3`, `4.S4`, `4.C2(গ)`)**
   - Bullet 3 tells students to use the starting term (`শুরু পদ`) for partial sums like `"শেষ 12টি পদ"`, without explaining how to avoid the classic off-by-one trap ($15 - 12 + 1 = 4$th term, not 3rd).
   - `4.S4` uses $\frac{100-50}{2} + 1 = 26$, a term-count formula never taught in `concept_bullets_bn` or `model_problem`.

8. **Missing Geometric Matchstick Diagrams & Drawing Practice (`C8-CH01-T05`)**
   - Although `title_bn` promises `"জ্যামিতিক প্যাটার্ন অঙ্কন ও দিয়াশলাইয়ের কাঠির/রেখাংশের সংখ্যা নির্ণয়"`, `T05` has **no `visual_block`** showing how adjacent triangles/squares/pentagons/hexagons share a side (explaining why squares go `4, 7, 10` instead of `4, 8, 12`), and no question asks the student to draw the next geometric figure (`পরবর্তী চিত্র অঙ্কন`).

9. **AI-Slop Phrasing & Incomplete Siamese Corner Rule (`C8-CH01-T06` `concept_bullets_bn`)**
   - Bullet 3 (`4×4 বর্গের নিয়ম`) contains confusing conversational self-correction: `"দুই কর্ণের সংখ্যাগুলো রেখে দাও? নয়—কর্ণের সংখ্যাগুলো ... উল্টো ক্রমে বদলে দাও!"`.
   - Bullet 2 (`3×3` Siamese rule) omits the top-right corner wrap edge case (when moving up-right exits *both* top and right, e.g., `6 → 7`, go straight down below the current cell), leaving a student stuck when tracing the `visual_block`.

10. **Wrong Term `ভাগফল` in Subtraction Method (`C8-CH01-T07` `concept_bullets_bn`)**
    - Bullet 1 reads `"বিয়োগ করে দেখো কখন ভাগফল/বাকিটি আরেকটি পূর্ণবর্গ হয়!"` — using `ভাগফল` (quotient) during subtraction is confusing and reads like an LLM slip.

11. **Extensive Problem & Number Recycling Across Worked Examples, Bridges, and Practice Items**
    - **`T01`**: `512` (`model_problem` = `1.C1(গ)`), `69` (`1.5` = `1.C1(খ)`).
    - **`T02`**: `38, 49, 62, 77, 94` (`model_problem` = `2.C1(খ)`), `1, 2, 4, 8, 11, 16, 22` (`2.8` = `2.C1(ক,গ)`), `0, 1, 1, 2, 3, 5, 8` (`2.S4` = `2.C2(খ)`), `1, 4, 10, 19, 31` (`half_solved_bridge` = `2.C2(গ)`).
    - **`T03`**: `7, 13, 19, 25` asking 52nd term `313` (`model_problem` = `3.C1(খ)`, and sequence reused in `T04 model_problem` & `M.C1`), `8, 13, 18, 23` (`half_solved_bridge`, `3.5`, `5.C2`), `20, 16, 12, 8` (`3.9` = `3.C2`), `$5k+2$` (`3.2` & `3.4`), `$3k+2$` (`3.10` & `3.S5`).
    - **`T04`**: `10, 17, 24, 31, 38` first 60 terms = `12990` (`half_solved_bridge` = `4.C1(গ)`).
    - **`T05`**: `5k+2` first 91 figures = `21112` (`model_problem` = `5.C2(গ)`), `4k+1` 3rd & 4th (`5.3` = `5.C2(ক)`, and `5.C2(ক)` does not match `5.C2`'s stem).
    - **`T06`**: 8th order = `260` (`half_solved_bridge` = `6.5`), 5th order = `65` (`model_problem` = `6.3`).
    - **`T07`**: `65` (`7.S2` = `7.C1(ক)`), `130` (`half_solved_bridge` = `7.C1(খ)`), `325` (`model_problem` = `7.C1(গ)`), `16` (`7.2` = `7.C2(গ)` = `M.3`), `425` (`7.7` = `M.C1(ক)`).

---

## Minor Findings

1. **Variable Naming Inconsistency (`an+b` vs `ak+b` / `dk+c`):** `C8-CH01-T01` `tree_diagram` (`sub_bn`) and `C8-CH01-T03` `title_bn` write `$an+b$`, whereas `T03` formulas, all problems, and `cheat_sheet` (`ak+b`) use `k`.
2. **Awkward Bangla Phrasing:**
   - `T01` `half_solved_bridge`: `"যোগ করলে যোগফলকে 11 দিয়ে ভাগ করলে"` (repetitive `করলে`; better: `"যোগ করে যোগফলকে..."`).
   - `1.5`: `"69 + 96 এর যোগফল 11 দ্বারা ভাগ করলে"` (missing `-কে` on `যোগফল`).
   - `3.C2(গ)`: `"15তম পদ এবং 100তম পদের মধ্যে প্রথমটি 28 দিয়ে বিভাজ্য"` is unnatural phrasing, and `teacher_solution_bn` computes `100তম পদ = 9999` without stating whether it is divisible by 28.
3. **Minor Hint Spoiler in `C8-CH01-T05` `half_solved_bridge`:** `starter_bn` gives away the algebraic expression `$2k + 1$` directly instead of asking the student to form it first.
4. **Small Worked-Example Skips:**
   - `T02` `model_problem` Step 2 skips explicitly showing `17+2=19, 19+2=21, 21+2=23`.
   - `T07` `model_problem` jumps from $1^2$ to $6^2$ for `325` without noting that $2^2, 3^2, 4^2, 5^2$ do not yield a square remainder.
5. **Opaque Shorthand in Chapter Map (`C8-CH01-T01` `tree_diagram`):** `$a^2+b^2$` has no Bangla gloss (`দুই বর্গের সমষ্টি`) for a first-time reader.
6. **Identical Prerequisite QR URLs (`C8-CH01-T01` to `T06`):** All six types point to the exact same Drive link despite type-specific labels (`টাইপ 3 ও 4`, `টাইপ 4`, etc.).
7. **Missing `time_target` in `mixed_challenge`:** `M.1`–`M.4` and `M.C1` omit `time_target` (present on all items inside `types`).
