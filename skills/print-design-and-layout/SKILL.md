---
name: print-design-and-layout
description: Render ink-saving, page-saving A4 duplex 2-column vertical-split B&W photocopy-friendly HTML+KaTeX+Playwright PDFs with fun study-themed line-art SVGs, QR codes, and visual PNG audit.
---
# Print Design & Layout (Ink-Saving 2-Column Duplex B&W — A4, Normal & DEC, v1.3)

Use this skill to compile verified chapter JSON into print-ready Student and Teacher PDFs in BOTH editions (`normal` and `dec`).

## Hard Print Constraints
1. **Strict English Digits (`0–9`) Everywhere:** Convert every digit in rendered HTML (`bn_to_en_digits()`) so ZERO Bengali digits (`০–৯`) ever appear anywhere.
2. **Page Size & Duplex Margins:** Strictly **A4 (`210mm × 297mm`)**, mirror gutters (`10mm` top/bottom, `9mm` outer, `12mm` inner gutter via `@page :left` / `@page :right`).
3. **2-Column Vertical Split:** Two crisp vertical columns (`column-count: 2`, `column-rule: 0.75pt solid #777`).
4. **Zero Huge Blank Column Gaps:** Tall Model Problem boxes use `break-inside: auto` (`.model-step` uses `break-inside: avoid`).
5. **Ink-Saving High-Contrast B&W:** Pure `#ffffff` background, `#111111` text, thin `#444444` solid/dashed borders.
6. **Typography, Math Clarity & Repeating Dots:** `Noto Sans Bengali`, `8.1–8.4pt` body, generous `line-height: 1.54–1.68`, `.katex { font-size: 1.07em; }`, `safe_rich()`, `clean_rule()`.
7. **Visual Diagram Renderers (`visual_block`):**
   - `tree_diagram` — Stroke-only B&W SVG hierarchy tree.
   - `number_line` — Stroke-only B&W SVG number line with labeled ticks/interval highlight.
   - `sqrt_division_grid` — Authentic exam-notebook long-division grid with doubled-divisor column.
   - `repeating_column_grid` — 3-zone (`পূর্ণ ও অনাবৃত | আবৃত | অতিরিক্ত 2 ঘর`) column table with carry (`← +1`) / borrow (`-1 →`) arrow callouts.
   - `magic_square_grid` — Clean bordered `n×n` grid for magic squares.
8. **Proof Side Notes (`.side-note`):** Subtle dashed badge/inline pill rendering `টীকা: ...` on hard proof steps.
9. **1-Page `"এক নজরে পুরো অধ্যায়"` Cheat Sheet:** Forced fresh page (`page-break-before: always;`) at the end of Student Edition in crisp 2-column formula + trap + quick-value layout.
10. **Dual Brand Editions, 4-Level Drive Tree & Role-First Naming:**
    - **Drive Hierarchy:** `NCTB Math Mastery Notebook / <Edition> / Class XX / <Subject> / Ch YY - <Title> /` (Class 06–08: `Math`, Class 09–10: `General Math`; ready for `Higher Math`, `Physics`, etc. Zero-padded `Ch 01`–`Ch 17`, `Ch 99 - Full Book Mixed`).
    - **Canonical PDF Filenames:**
      - `normal` (Open MIT / GitHub + Drive): `STU_C<XX>_<SUBJ>_Ch<YY>_<ShortTitle>.pdf` & `TCH_C<XX>_<SUBJ>_Ch<YY>_<ShortTitle>.pdf`
      - `dec` (Different Education Center / Private Drive, `42pt` `rgba(0,0,0,0.15)` watermark + Kushtia footer, gitignored): `STU_C<XX>_<SUBJ>_Ch<YY>_DEC_<ShortTitle>.pdf` & `TCH_C<XX>_<SUBJ>_Ch<YY>_DEC_<ShortTitle>.pdf`
      - Subject codes: Class 06–08 = `MATH`, Class 09–10 = `GM` (`HM`, `PHY`, `CHEM`, `SCI` for future subjects).
    - **Automation:** Sync via `python3 scripts/sync_drive.py --chapter-dir <path>` (idempotent lookup, in-place PDF updates preserving links, cached IDs in `sources/drive_qr_links.json`).
11. **Clean Copy & Exact Topic-Jump QR Codes:** No `"PILOT v1.0 • MIT"`, no printing slogans, no `"কোনো ধাপ বাদ নেই"`, no hints in `mixed_challenge`, scannable QR codes (`38–44px`), GitHub contribution QR + `"নতুন উৎস বা নতুন নিয়ম সংযোজন করে সহযোগিতা করুন"`. Every per-type `tutor_qr_url` MUST use a verified `?t=SECONDS` YouTube deep-link (or dedicated short topic video), and `build_pdf.py` prints `▶ HH:MM:SS থেকে` (or `▶ সরাসরি টপিক`) in ASCII digits directly under the QR.
12. **CLI Support:** `build_pdf.py --chapter-dir <path> [--dry-run-html]` (supports in-memory HTML validation without generating PDFs when requested).