---
name: print-design-and-layout
description: Render ink-saving, page-saving A4 duplex 2-column vertical-split B&W photocopy-friendly HTML+KaTeX+Playwright PDFs with fun study-themed line-art SVGs, QR codes, and visual PNG audit.
---
# Print Design & Layout (Ink-Saving 2-Column Duplex B&W)

Use this skill to compile verified chapter JSON into print-ready Student and Teacher PDFs.

## Hard Print Constraints
1. **Page Size & Duplex Margins:** A4 (`210mm × 297mm`), comfortable duplex-safe margins (`11mm` top/bottom, `10mm` outer, `14mm` inner gutter via `@page :left` / `@page :right` or balanced `12mm` margins for clean double-sided stapling/binding).
2. **2-Column Vertical Split:** Two crisp vertical columns (`column-count: 2` or 2-column grid layout with `column-rule: 0.7pt solid #777` / explicit center divider line) so both left and right halves of every page hold content, drastically reducing total sheet count.
3. **Ink-Saving High-Contrast B&W:** Pure `#ffffff` background, crisp `#111111` text, thin `#444444` solid/dashed borders. NO heavy solid black banners or dark grayscale fills that waste toner or smudge in cheap photocopiers.
4. **Fun Study-Themed Line-Art SVGs:** Minimal stroke-only SVG doodles (pencil, pen, ruler, compass, lightbulb, paper plane, star, calculator icons) subtly positioned in headers, section corners, and footer strips to keep students engaged and motivated without burning ink.
5. **Typography & Math:** `Noto Sans Bengali` / `Hind Siliguri` for flawless Bangla conjuncts (যুক্তবর্ণ) + `KaTeX` for crisp math rendering.
6. **QR Codes:** Crisp black-on-white inline SVG/PNG QR codes (Google Drive prerequisite notes + YouTube tutor video links).
7. **Visual Audit Gate:** Render pages to PNG with `pdftoppm -png -r 150` and inspect with `view_file` to verify zero clipping, clean conjuncts, sharp formulas, balanced columns, and working separation of Student/Teacher editions.