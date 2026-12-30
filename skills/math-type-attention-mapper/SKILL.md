---
name: math-type-attention-mapper
description: Map an NCTB chapter into 5-10 core technique types, compute Weighted Frequency Scores, deduplicate isomorphic problems, allocate Tier A/B/C question counts, and construct the Cross-Chapter Attention Matrix with Vertical Knowledge Bridge tags.
---
# Math Type & Attention Mapper

Use this skill after harvesting raw questions to design a chapter's blueprint.

## Workflow
1. **Core Technique Taxonomy:** Break the chapter into **5–10 core types** (with optional sub-types `1A`, `1B`) strictly anchored to NCTB textbook syllabus techniques—never copy messy guide numbering.
2. **Weighted Frequency Scoring:** Score each question/sub-topic using:
   - Board exam (`board_exam`): **×3**
   - Top school / Cadet college (`top_school_or_cadet`): **×2**
   - Guide / Telegram / Online note (`guide_or_online_note`, `telegram_preview`, `drive_slide`): **×1**
3. **Tier Classification & Question Allocation:**
   - **Tier A (High importance):** ~12–15 MCQs, 8–10 Short Qs, 4–6 CQs (or chapter-calibrated high coverage).
   - **Tier B (Medium importance):** ~8–10 MCQs, 5–7 Short Qs, 2–4 CQs.
   - **Tier C (Low importance):** ~4–6 MCQs, 3–5 Short Qs, 1–2 CQs.
4. **Concept Deduplication:** Merge isomorphic questions that differ only in numbers. Keep 1 complete Model Problem + 1–2 meaningfully varied practice variants per difficulty band.
5. **Cross-Chapter Attention Matrix:** Inspired by *Attention Is All You Need* Self-Attention, compute directional relevance weights (`0.0` to `1.0`) linking each chapter type to:
   - **Prerequisites** (earlier classes/chapters, for Vertical Knowledge Bridge QR tags).
   - **Downstream chapters** (future chapters in the same class, for Full-Book Mixed CQ design).
6. **Output:** Save `chapters/class-XX/ch-YY-<slug>/scored/chYY_scored_matrix.json` and `attention_matrix/chYY_attention.json`.