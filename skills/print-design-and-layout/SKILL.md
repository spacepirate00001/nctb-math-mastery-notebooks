---
name: print-design-and-layout
description: Render ink-saving, page-saving A4 duplex 2-column vertical-split B&W photocopy-friendly HTML+KaTeX+Playwright PDFs with fun study-themed line-art SVGs, QR codes, and visual PNG audit.
---
# Print Design & Layout (Ink-Saving 2-Column Duplex B&W — A4)

Use this skill to compile verified chapter JSON into print-ready Student and Teacher PDFs.

## Hard Print Constraints
1. **Page Size & Duplex Margins:** Strictly **A4 (`210mm × 297mm`)**, duplex-safe mirror margins (`10mm` top/bottom, `9mm` outer, `12mm` inner gutter via `@page :left` / `@page :right`).
2. **2-Column Vertical Split:** Two crisp vertical columns (`column-count: 2` with `column-rule: 0.75pt solid #777`).
3. **Zero Huge Blank Column Gaps:** Tall Model Problem boxes use `break-inside: auto` (while individual `.model-step` rows use `break-inside: avoid` and `.box-title` uses `break-after: avoid`) so columns fill evenly with no awkward empty half-pages under long types.
4. **Ink-Saving High-Contrast B&W:** Pure `#ffffff` background, crisp `#111111` text, thin `#444444` solid/dashed borders. Never use heavy toner-wasting black fills.
5. **Typography, Math Clarity & Repeating Dots (পৌনঃপুনিক):**
   - Body font: `Noto Sans Bengali` / `Hind Siliguri`, `8.1–8.4pt` with generous `line-height: 1.56`–`1.65` on math-heavy lines and MCQ options (`7.8–8pt`).
   - KaTeX scale: `.katex { font-size: 1.07em; }` so stacked roots/fractions (e.g., `\frac{\sqrt{12}}{\sqrt{3}}`) and **পৌনঃপুনিক বিন্দু (repeating dots)** never collide with borders or look too small to read.
   - Escape raw `<` and `>` inside math strings (`safe_rich()`) so inequalities like `$2<x<3$` are never eaten as HTML tags.
   - Strip duplicate leading `"কীভাবে আসলো:"` prefixes in step rule notes (`clean_rule()`).
6. **Scannable QR Codes:**
   - Top Tutor cards: `42px × 42px`
   - Per-Type Tutor video QR: `40px × 40px`
   - Prerequisite Bridge (Google Drive) QR: `38px × 38px`
   - Footer GitHub repository QR: `44px × 44px` next to `"নতুন উৎস বা নতুন নিয়ম সংযোজন করে সহযোগিতা করুন"`.
7. **Author Branding & Clean Copy:** Always display `আব্দুল্লাহ আল মাহমুদ` and `মোবাইল: ০১৪০৪-৭৯৩২০২` in the cover header. Never print `"PILOT v1.0 • MIT"` or internal printing slogans in the cover subtitle.
8. **No Hints in Mixed Challenge:** Enforce in renderer code that `mixed_challenge` never outputs `.hint` blocks.
9. **Fun Study-Themed Line-Art SVGs:** Minimal stroke-only SVG doodles (pencil, pen, ruler, compass, lightbulb, star).
10. **Visual Audit Gate:** Render pages to PNG via `pdftoppm -png -r 140` and inspect key pages with `view_file` to verify crisp Bangla conjuncts, visible repeating dots, clean fractions/roots, balanced columns, no large blank gaps, scannable QR codes, and detailed Teacher CQ solutions.