---
name: math-source-harvester
description: Harvest NCTB textbook anchors, SSC Board questions, top school/cadet test papers, 3-4+ guides/websites, Telegram public previews, and Drive/Facebook PDF notes with unique Source IDs.
---
# Math Source Harvester

Use this skill whenever gathering questions, syllabus requirements, or reference materials for any NCTB Class 6–10 mathematics chapter.

## Workflow
1. **NCTB Master Anchor first:** Always locate and record the latest NCTB textbook chapter contents, definitions, worked examples, "কাজ" (activities), and exercise items before looking at any external guide.
2. **Minimum multi-source diversity:** Never stop after 1 guide. Collect from at least:
   - 5–7 years of SSC Board questions (all Bangladesh boards where applicable).
   - Top school & cadet college test papers (e.g., Viqarunnisa, Ideal, Rajuk, St. Joseph, Cadet Colleges).
   - 3–4 public guide/education websites.
   - Public Telegram channel web previews (`https://t.me/s/abswerchat`, `https://t.me/s/educationblog24_official`).
   - Public Drive/PDF/class slide links referenced in YouTube video descriptions or public Facebook coaching notes.
3. **Provenance tracking:** Assign every harvested source a unique `source_id` (`SRC-YYYY-NNN`), record its `category` (`nctb_anchor`, `board_exam`, `top_school_or_cadet`, `guide_or_online_note`, `telegram_preview`, `drive_slide`), URL/citation, and date in `sources/source_registry.json`.
4. **Copyright hygiene:** Use guides and school papers strictly for research, type taxonomy discovery, and frequency weighting. Rewrite explanations originally in student-friendly Bangla inspired by the user's selected YouTube tutors.
5. **Output:** Store structured raw question pools in `chapters/class-XX/ch-YY-<slug>/raw_pool/`.