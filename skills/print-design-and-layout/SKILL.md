---
name: print-design-and-layout
description: Render ink-saving, page-saving A4 duplex 2-column vertical-split B&W photocopy-friendly HTML+KaTeX+Playwright PDFs with fun study-themed line-art SVGs, QR codes, and visual PNG audit.
---
# Print Design & Layout (Ink-Saving 2-Column Duplex B&W — A4, Normal & DEC)

Use this skill to compile verified chapter JSON into print-ready Student and Teacher PDFs in BOTH editions (`normal` and `dec`).

## Hard Print Constraints
1. **Strict English Digits (`0–9`) Everywhere:** Convert every digit in rendered HTML (`bn_to_en_digits()`) so ZERO Bengali digits (`০–৯`) ever appear anywhere (phone `01404-793202`, page numbers, years, counts, ordinals).
2. **Page Size & Duplex Margins:** Strictly **A4 (`210mm × 297mm`)**, duplex-safe mirror margins (`10mm` top/bottom, `9mm` outer, `12mm` inner gutter via `@page :left` / `@page :right`).
3. **2-Column Vertical Split:** Two crisp vertical columns (`column-count: 2` with `column-rule: 0.75pt solid #777`).
4. **Zero Huge Blank Column Gaps:** Tall Model Problem boxes use `break-inside: auto` (while individual `.model-step` rows use `break-inside: avoid` and `.box-title` uses `break-after: avoid`).
5. **Ink-Saving High-Contrast B&W:** Pure `#ffffff` background, crisp `#111111` text, thin `#444444` solid/dashed borders. Never use heavy toner-wasting black fills.
6. **Typography, Math Clarity & Repeating Dots (পৌনঃপুনিক):**
   - Body font: `Noto Sans Bengali` / `Hind Siliguri`, `8.1–8.4pt` with generous `line-height: 1.54`–`1.68` on math-heavy lines and MCQ options (`7.8–8pt`).
   - KaTeX scale: `.katex { font-size: 1.07em; }` so stacked roots/fractions and **পৌনঃপুনিক বিন্দু (repeating dots)** never collide or look tiny.
   - Escape raw `<` and `>` inside math strings (`safe_rich()`), and strip duplicate `"কীভাবে আসলো:"` prefixes (`clean_rule()`).
7. **Dual Brand Editions & Auto Drive Archiving:**
   - **`normal` (Open MIT / GitHub + Drive):** Author `আব্দুল্লাহ আল মাহমুদ`, `মোবাইল: 01404-793202`, no watermark. Save in GitHub AND upload to private Google Drive subfolder **`NCTB Math Mastery Notebook/Normal Edition`** (`1ozye23hMzbPtAy9wLDBlbuz7us2iBrao`).
   - **`dec` (Different Education Center / Private Google Drive):**
     - Cover prominently displays **Different Education Center** (`ডিফারেন্ট এডুকেশন সেন্টার`) + `আব্দুল্লাহ আল মাহমুদ` + `মোবাইল: 01404-793202`.
     - Clearly visible diagonal center watermark (`Different Education Center`) on **EVERY page** (`position: fixed`, `42pt`, `font-weight: 800`, `rgba(0,0,0,0.15)`).
     - Full address in `@page` bottom-left footer AND bottom footer box: `আরসিআরসি রোড, কোর্টপাড়া, কুষ্টিয়া (বারো শরীফ দরবারের বিপরীত পাশে)`.
     - Upload privately to Google Drive subfolder **`NCTB Math Mastery Notebook/Different Education Center`** (`1hg8fwaMPJ7ZOG18Sb-C08CfQZMhGFrFV`) and gitignore from the public MIT repo (`chapters/**/output/dec/`).
   - Root Google Drive folder: **`NCTB Math Mastery Notebook`** (`1WdY8J9XwgRl0gIz99j4rMAZjsQDdxwu6`, private to owner).
8. **Clean Copy Rules:**
   - No `"PILOT v1.0 • MIT"`, no printing slogans in cover subtitle, no `"কোনো ধাপ বাদ নেই"` pill, no `"অনুশীলনের উত্তর এই শিটে নেই..."` quote suffix, no `"টিয়ার ও গুরুত্বমানের অর্থ:"` or `"গুরুত্বমান স্কোর হিসাব:"` prefix headings.
   - Enforce in renderer code that `mixed_challenge` never outputs `.hint` blocks.
9. **Scannable QR Codes:** Top tutor cards `42px`, per-Type tutor QR `40px`, prerequisite Drive QR `38px`, bottom GitHub QR `44px` next to `"নতুন উৎস বা নতুন নিয়ম সংযোজন করে সহযোগিতা করুন"`.
10. **Fun Study-Themed Line-Art SVGs:** Minimal stroke-only SVG doodles (pencil, pen, ruler, compass, lightbulb, star).
11. **Visual Audit Gate:** Render pages to PNG via `pdftoppm -png -r 140` and inspect both Normal and DEC editions with `view_file` before uploading/pushing.