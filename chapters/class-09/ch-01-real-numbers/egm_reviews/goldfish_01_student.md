# EGM Goldfish Audit #1 — First-Time Class 9 Student (Cold Review)

- **Target File:** `/home/antigravity/nctb-math-mastery-notebooks/chapters/class-09/ch-01-real-numbers/verified/ch01_content.json`
- **Persona:** Average Bangladeshi Class 9 student studying alone at home with **no teacher lecture**.
- **Audit Scope:** Self-sufficiency (`concept_bullets_bn`, `model_problem`, `half_solved_bridge`, `trap_alert_bn`), skipped steps, answer/teacher-solution leaks, Bangla/LaTeX/HTML formatting glitches, author chatter, and hint/bridge quality across `T1`–`T8` + `mixed_challenge`.

---

## Executive Summary

| Severity | Count | Key Themes |
| :--- | :---: | :--- |
| **Critical** | 5 | Author self-correction/SymPy chatter leaked (`7.11`, `5.C1(গ)`); wrong multiplication wording in hint (`4.8`); missing lowest-terms condition in terminating-decimal rule (`T1`); skipped division-method steps & missing decimal-point rule in `T7` `model_problem`. |
| **Major** | 13 | Unexplained concepts/missing worked examples in self-study flow (`T1` basic axioms & set symbols, `T2` composite surds, `T4` fraction→repeating & multi-dot rule, `T5` terminating→similar, `T6` subtraction borrowing & `$0.4\dot{9}=0.5$`, `T8` 3-consecutive/even-product rules); external slide/taxonomy leaks (`Slide 20`, `Slide 32`, `FT TYPE-1`, `সংশোধিত!`); spoiler hints (`2.C2`, `6.10`, `8.7`, `6.S5`, `1.S5`). |
| **Minor** | 12 | Raw Markdown backticks/asterisks inside HTML strings (`T4`, `T5`, `T6`); minor Bangla punctuation/notation inconsistencies (`3.S1`, `T1`, `T5`, `T7`, `T8`). |

---

## 1. Critical Issues (Must Fix Before Print)

### [CRIT-01] Internal SymPy Author Chatter & Wrong Value in `7.11`
- **Location:** `T7_SqrtApprox` → `mcqs` → `7.11` → `teacher_solution_bn` (Line 1412)
- **Current Text:** `"$\\sqrt{5.1302302...} = 2.26499...$ — দাঁড়াও, SymPy দিয়ে যাচাইকৃত মান $2.2650$ (৪র্থ স্থানে রাউন্ড করলে)!"`
- **Why It Fails:**
  1. `"দাঁড়াও, SymPy দিয়ে যাচাইকৃত মান"` is raw internal author chatter that must never appear in a printed teacher/student sheet.
  2. `2.26499...` is **mathematically false** ($2.265^2 = 5.130225 < 5.1302302...$, so the true value is $2.26500115...$, as correctly stated in `7.C3`!).
- **Fix:** Replace with: `"$5.1\\dot{3}0\\dot{2} = 5.13023023...$; ভাগ প্রক্রিয়ায় $\\sqrt{5.13023023...} = 2.265001...$, তাই ৪ দশমিক স্থান পর্যন্ত মান $2.2650$।"`

### [CRIT-02] Draft Self-Correction & False Equality Leaked in `5.C1(গ)`
- **Location:** `T5_SimilarRepeating` → `cqs` → `5.C1` → `parts[2]` (`গ`) → `teacher_solution_bn` (Line 983)
- **Current Text:** `"$2.055555 + 8.044444 + 7.018000 = 17.118000 = 17.11\\dot{7}$ — সঠিক: $2.05555 + 8.04444 + 7.01800 = 17.11799...$ অর্থাৎ $17.117\\dot{9} = 17.118$! ..."`
- **Why It Fails:** Contains rough-draft author self-correction (`— সঠিক:`) and prints a false mathematical statement (`17.118000 = 17.11\dot{7}`).
- **Fix:** Clean up to: `"সদৃশ করে কলামে যোগ: $2.05555... + 8.04444... + 7.01800... = 17.11799... = 17.117\\dot{9} = 17.118$। (যাচাই: $\\frac{37}{18}+\\frac{724}{90}+7.018 = 10.1 + 7.018 = 17.118$।)"`

### [CRIT-03] Missing "Lowest Terms" Condition in Terminating Decimal Rule (`T1`)
- **Location:** `T1_Classification` → `concept_bullets_bn[2]` (Line 40)
- **Current Text:** `"হরে শুধু $2$ ও/অথবা $5$ থাকলে সসীম দশমিক।"`
- **Why It Fails:** A Class 9 student testing $\frac{6}{15}$ or $\frac{3}{6}$ sees $3$ in the denominator ($15 = 3 \times 5$) and will falsely conclude it is repeating, even though $\frac{6}{15} = \frac{2}{5} = 0.4$ is terminating! The rule ONLY holds after reducing to lowest terms (`লঘিষ্ঠ আকার`).
- **Fix:** `"ভগ্নাংশটিকে <b>লঘিষ্ঠ আকারে</b> নেওয়ার পর হরে শুধু $2$ ও/অথবা $5$ থাকলে সসীম দশমিক হবে।"`

### [CRIT-04] Mathematically Wrong Hint in `4.8`
- **Location:** `T4_RepeatingToFraction` → `mcqs` → `4.8` → `hint_bn` (Line 763)
- **Current Text:** `"আগে $\\frac{8}{15}$ কে ৬ দিয়ে গুণ করে $\\frac{48}{90}$ আকারে দেখো।"`
- **Why It Fails:** Multiplying $\frac{8}{15}$ by $6$ gives $\frac{48}{15}$, NOT $\frac{48}{90}$! A struggling student following this literally will be confused.
- **Fix:** `"আগে $\\frac{8}{15}$-এর <b>লব ও হরকে $6$ দিয়ে গুণ করে</b> $\\frac{48}{90}$ আকারে দেখো।"`

### [CRIT-05] Skipped Steps & False Equalities in Long-Division Square Root (`T7` Model Problem)
- **Location:** `T7_SqrtApprox` → `model_problem` → Steps 2–5 (Lines 1274–1288)
- **Issues:**
  1. **Missing decimal point instruction:** Step 2 gets `প্রথম অঙ্ক = 3`, Step 3 immediately uses `ভাজ্য = 300`, never telling the student to place the **decimal point** in the quotient (`3.`) before bringing down the first `00` pair after `12`.
  2. **Lumped steps & unexplained doubled quotients:** Step 5 packs two division steps (`4` and `1`) into one line and writes `$28400 \div 6924 = 4$ (বাকি $704$)` and `$70400 \div 69281 = 1$` — both are false `=` equations, and a student reading cold will ask *"হঠাৎ $692$ আর $6928$ কোথা থেকে আসলো?"* (Steps 3–4 explained `3×2=6` and `34×2=68`, then Step 5 skipped explaining `346×2=692` and `3464×2=6928`!).
- **Fix:** Split Step 5 into two separate steps, state explicitly *"দশমিকের পরের জোড়া `00` নামানোর সাথে সাথে ভাগফলে দশমিক বিন্দু বসাও"*, replace `=` with `×` notation (`$6924 \\times 4 = 27696$, ভাগশেষ $= 28400 - 27696 = 704$`), and explicitly write `$346 \\times 2 = 692$` and `$3464 \\times 2 = 6928$`.

---

## 2. Major Issues (Self-Sufficiency Gaps, Spoilers & Meta-Chatter)

### A. Missing Explanations / Worked Examples for Self-Study (`T1`–`T8`)

1. **[MAJ-01] `T1` (`concept_bullets_bn`, `model_problem`, `half_solved_bridge`):**
   - **Title vs Content Mismatch:** The title promises `বাস্তব সংখ্যার শ্রেণিবিন্যাস ও মৌলিক বিধি`, yet `concept_bullets_bn` completely omits **আবদ্ধতা, বিনিময়, সংযোগ, বণ্টন, যোগের একক ($0$), গুণের একক ($1$)**, and **সহমৌলিক (Co-prime)** — all of which are directly tested in `1.8`, `1.12`, `1.S2`, `1.C1(ক)`, and `1.C2(ক)`.
   - **Unexplained Set Symbols:** Bullet 1 uses `$\mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q} \subset \mathbb{R}$` and `$\cup$` without explaining what $\mathbb{R}$, $\subset$, or $\cup$ mean (Class 9 students learn Sets in Chapter 2, *after* Chapter 1!).
   - **Unexplained Cube Root:** `half_solved_bridge` uses `$\sqrt[3]{8}$`, which was never introduced in `concept_bullets_bn` or `model_problem`.

2. **[MAJ-02] `T2` (`concept_bullets_bn` Line 295 & `model_problem`):**
   - Bullet 3 jumps straight from `$a = 9 + 4\sqrt{5}$` to `$(\sqrt{5}+2)^2$` without showing *how* (`$9 + 4\sqrt{5} = 5 + 2\cdot\sqrt{5}\cdot 2 + 4 = (\sqrt{5})^2 + 2\cdot\sqrt{5}\cdot 2 + 2^2$`).
   - There is NO worked example for proving composite expressions like `$\sqrt{2}+3$` or `$\sqrt{a}-2$` irrational (by assuming `$\sqrt{2}+3 = r \implies \sqrt{2} = r-3$`), even though it is tested in `2.S2`, `2.S4`, `2.C1(গ)`, and `2.C2`.

3. **[MAJ-03] `T3` (`model_problem` Step 2 `rule_bn`, Line 506):**
   - **Misleading phrasing:** `"কেন হরে $\\sqrt{3}$ গুণ করলাম?"` — Multiplying *only* the denominator by $\sqrt{3}$ changes the value!
   - **Fix:** `"কেন <b>লব ও হরকে</b> $\\sqrt{3}$ দিয়ে গুণ করলাম? হর মূলদ করলে ($\frac{1\cdot\sqrt{3}}{\sqrt{3}\cdot\sqrt{3}} = \frac{\sqrt{3}}{3}$) ভাগ করা সহজ হয়।"`

4. **[MAJ-04] `T4` (`concept_bullets_bn` & `model_problem`):**
   - **One-way worked coverage:** Title says `সাধারণ ভগ্নাংশ ↔ আবৃত দশমিক`, but `concept_bullets_bn` and `model_problem` only show *repeating → fraction*. There is NO worked example for *fraction → repeating decimal* (tested in `4.5`, `4.6`, `4.8`, `4.S2`, `4.C2(ক)`).
   - **Multi-digit dot notation missing:** `model_problem` only shows 1 and 2 repeating digits (`$3.7\dot{8}$`, `$0.\dot{3}\dot{5}$`), then `half_solved_bridge` jumps to `$6.2\dot{3}0\dot{9}$`. Nowhere is it explained that when 3+ digits repeat, dots go *only* on the first and last repeating digits (so `0` in `309` also repeats).

5. **[MAJ-05] `T5` (`concept_bullets_bn`, `model_problem`, `5.C1(গ)`):**
   - **Terminating decimals missing:** `concept_bullets_bn` and `model_problem` never state how a terminating decimal (like `7.018` in `5.3`, `5.S3`, `5.C1(খ)`) is handled (`7.018\dot{0}`, i.e. 0 repeating digits initially).
   - **Skipped expansion in `model_problem` Steps 3–4 (Lines 865–870):** Jumping straight from `$2.2\dot{3}$` to `$2.23\dot{3}3333\dot{3}$` and `$5.2\dot{3}\dot{5}$` to `$5.23\dot{5}3535\dot{3}$` is abrupt without first writing out `$5.23535353...$`.
   - **Curriculum order slip:** `5.C1(গ)` asks for `$x + y + z$` in Type 5 before addition is taught in Type 6.

6. **[MAJ-06] `T6` (`concept_bullets_bn` & `model_problem`):**
   - **Missing subtraction worked example:** `concept_bullets_bn` Bullet 2 warns `"বিয়োজন ছোট হলে সর্বডানের অঙ্ক থেকে $1$ বিয়োগ করতে হয়!"`, yet `model_problem` has NO subtraction example! A student at home will have no idea how borrowing across the `|` boundary works (needed in `6.S2`, `6.C2(গ)`).
   - **Skipped step in `model_problem` Step 2 (Lines 1014–1015):** `$0.4\dot{9} = 0.5$` is stated without showing *why* (`$0.4\dot{9} = \frac{49-4}{90} = \frac{45}{90} = 0.5$`, or `$0.4 + 0.0\dot{9} = 0.4 + 0.1 = 0.5$`).

7. **[MAJ-07] `T7` (`half_solved_bridge`, Lines 1296–1300):**
   - The bridge gives `$\sqrt{7} = 2.64575...$` and only asks the student to round it. It provides **zero** scaffolding practice for the actual long-division square root method (`ভাগ প্রক্রিয়ায় বর্গমূল`).

8. **[MAJ-08] `T8` (`concept_bullets_bn`, `model_problem`, `half_solved_bridge`):**
   - **Uncovered question types:** `8.1`, `8.2`, `8.8`, `8.S3`, `8.S4` test *product of 3 consecutive integers divisible by 6*, *product of 2 consecutive even integers divisible by 8*, and *product of 4 consecutive integers divisible by 4*, none of which are explained in `concept_bullets_bn` or `model_problem`.
   - **Skipped algebra in `half_solved_bridge` (Line 1560):** Jumps from `$[p(p+3)][(p+1)(p+2)] + 1$` straight to `$(p^2+3p)(p^2+3p+2) + 1$` without showing the intermediate product expansion.

---

### B. External Slide References & Internal Editor Labels Leaked

| ID / Location | Leaked Text | Issue & Fix |
| :--- | :--- | :--- |
| `T6` → `MCQ 6.9` → `elimination_trick_bn` (Line 1124) | `"ফাহাদ'স টিউটোরিয়াল Slide 20 রুল"` | Students have no `Slide 20`. Replace with `"আবৃত বিয়োগের রুল: সর্বডানে ধার গেলে $-1$!"` |
| `T8` → `trap_alert_bn` (Line 1564) | `"ফাহাদ'স টিউটোরিয়াল Slide 32-এ থাকা একটি সাধারণ ভুল"` | Student-facing trap references an unseen slide deck! Replace with `"একটি অতি সাধারণ ভুল এড়িয়ে চলো:"` |
| `T8` → `tutor_credit_bn`, `concept_bullets_bn[1]`, `model_problem` Step 4 `rule_bn` (Lines 1520, 1529, 1549) | `"(সংশোধিত প্রমাণ)"`, `"(সংশোধিত!)"`, `"(সংশোধিত লজিক!)"` | Internal QA/revision notes exposed to students. Remove `"সংশোধিত"` tags (e.g., use `"সঠিক প্রমাণ"`, `"গোল্ডেন রুল"`, `"সতর্কতা"`). |
| `T8` → `8.C2` → `stem_bn` (Line 1707) | `"[গভ. ল্যাবরেটরি হাই স্কুল / FT TYPE-1]"` | `"FT TYPE-1"` is internal tutor-video taxonomy in a student-facing stem. Remove `/ FT TYPE-1`. |

---

### C. Spoiler Hints (`hint_bn` Giving Away Answers / Core Tricks)

1. **[MAJ-12] `2.C2` `hint_bn` (Line 474):** `"প্রথমে $a = (\\sqrt{5}+2)^2$ প্রমাণ করতে পারলেই (গ) হয়ে যাবে সহজ $\\sqrt{5}$ প্রমাণ!"` — **Spoils Part (ক) (`2 marks`)!** Part (ক) literally asks to express $a$ as a perfect square.
   - **Fix:** `"প্রথমে $9$ কে $5+4$ ভেঙ্গে $a$-কে $(x+y)^2$ আকারে সাজানোর চেষ্টা করো।"`
2. **[MAJ-13] `6.10` `hint_bn` (Line 1135):** `"আগের দুই অংশের মান বসাও: $\\frac{5}{18}$, $\\frac{1}{18}$, এবং $4$।"` — **Spoils 90% of the calculation**, leaving only `5+4=9`.
   - **Fix:** `"প্রতিটি আবৃত দশমিককে $\\frac{p}{q}$ আকারে নিয়ে তারপর গুণ-ভাগ করো; দেখবে হরগুলো কাটাকাটি যাচ্ছে!"`
3. **[MAJ-14] `8.7` `hint_bn` (Line 1635):** `"মনে করো $(p^2+3p+1)^2$ যেখানে $p=5$।"` — **Spoils the pairing trick** by handing over the closed-form formula.
   - **Fix:** `"সবচেয়ে ছোট ও সবচেয়ে বড় সংখ্যা ($5\\times 8$) এবং মাঝের দুটি ($6\\times 7$) আলাদাভাবে গুণ করে দেখো!"`
4. **[MAJ-15] `6.S5` `hint_bn` (Line 1197):** `"লক্ষ্য করো $0.0\\dot{5}+0.0\\dot{4}=0.0\\dot{9}=0.1$!"` — Gives away the trick of the sum.
   - **Fix:** `"সদৃশ করে যোগ করলে দশমিকের পর $0.0999...$ আসে—মনে করে দেখো $0.\\dot{9}$ এর প্রকৃত মান কত!"`
5. **[MAJ-16] `1.S5` `hint_bn` (Line 239):** `"$\\sqrt{8}/\\sqrt{7}$ কাটাকাটি যায় না; আর আবৃত দশমিক সবসময় $\\frac{p}{q}$ আকার।"` — Practically gives away both answers.
   - **Fix:** `"প্রথমটির লব ও হরকে মৌলিক রুটে ভেঙে দেখো কাটাকাটি যায় কি না; দ্বিতীয়টির পৌনঃপুনিক চিহ্ন লক্ষ্য করো।"`

---

## 3. Minor Issues (Formatting, Markdown-in-HTML, Punctuation & Polish)

1. **[MIN-01] Raw Markdown Backticks/Asterisks Inside HTML Strings:** The file uses HTML `<b>...</b>` everywhere, yet mixes raw Markdown `` `...` `` and `**...**` in the following lines (which will print literal backticks/asterisks if rendered as HTML without Markdown):
   - Line 659 (`T4` `model_problem` Step 2 `rule_bn`): `` `.888...` `` → `$0.888...$`
   - Line 870 (`T5` `model_problem` Step 4 `rule_bn`): `` `35`, `3`, `53`, `535353` `` → `$35$`, `$3$`, `$53$`, `$535353$`
   - Line 874 (`T5` `model_problem` Step 5 `rule_bn`): `` `12`, `547` `` → `$12$`, `$547$`
   - Line 885 (`T5` `trap_alert_bn`): `` `5.23`, `35`, **`53`**, `3`, `5` `` → `$5.23$`, `$35$`, `<b>$53$</b>`, `$3$`, `$5$`
   - Line 925 (`T5` `5.4` `elimination_trick_bn`): `` `3.24 | 54 | 54...`, `54` `` → `$3.24\\,|\\,54\\,|\\,54...$`, `$54$`
   - Line 970 (`T5` `5.S4` `hint_bn`): `` `2` `` → `$2$`
   - Line 1015 (`T6` `model_problem` Step 2 `rule_bn`): `` `3+6=9` `` → `$3+6=9$`
   - Line 1155 (`T6` `6.12` `elimination_trick_bn`): `` `2.255 - 1.133 = 1.122...` `` → `$2.255 - 1.133 = 1.122...$`
2. **[MIN-02] Line 59 (`T1` `model_problem` Step iv):** `$\pi \approx 3.1415926...$` mixes `≈` with `...`; use `$=$` with `...` (`$\pi = 3.1415926...$`).
3. **[MIN-03] Line 261 (`1.C1(গ)`):** Asks for 3-decimal-place square root of $0.4$ in Type 1 before division-method square root is taught in Type 7.
4. **[MIN-04] Line 389 (`2.6` `stem_bn`):** `"$2$টি অমূলদ সংখ্যার"` reads awkwardly; write `"দুটি অমূলদ সংখ্যার"`.
5. **[MIN-05] Line 590 (`3.S1` `teacher_solution_bn`):** Ends with an English period `.` instead of Bangla dari `।`.
6. **[MIN-06] Line 881 (`T5` `half_solved_bridge` `starter_bn`):** Uses English `$\max(1,2)$` and `$\text{lcm}(1,2)$` instead of Bangla `সর্বোচ্চ` and `ল.সা.গু.` used in `concept_bullets_bn`.
7. **[MIN-07] Line 1485 (`7.C1(খ)` `teacher_solution_bn`):** Question asks for `৪ দশমিক স্থান পর্যন্ত মান` (defined as truncation in `T7` `concept_bullets_bn`), but solution adds `(বা রাউন্ড $3.6056$)`, creating ambiguity.
8. **[MIN-08] Line 1709 (`8.C2(ক)` `question_bn`):** Says `"প্রথম চারটি সংখ্যার"` when the stem only defines four numbers (`"সংখ্যা চারটির"` is clearer).
9. **[MIN-09] Line 1710 (`8.C2(খ)` `teacher_solution_bn`):** Uses `$p = 2k+1$` for odd $p \in \mathbb{N}$ (requires $k=0$ for $p=1$); `$p = 2k-1$` ($k \in \mathbb{N}$) matches `8.C1` cleanly.
