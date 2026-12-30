---
name: tutor-pedagogy-extractor
description: Search user-selected YouTube math tutors across all their channels and collaborations, harvest descriptions/Drive links and transcripts, and use Gemini to extract zero-to-hero step-by-step pedagogy and timestamps.
---
# Tutor Pedagogy Extractor

Use this skill ONLY for YouTube tutors explicitly selected by the user.

## Workflow
1. **Multi-channel discovery:** Search YouTube and the web for the tutor across their primary channel, secondary channels, and institutional collaborations (e.g., Amader School, 10 Minute School, Fahad's Tutorial, Rakib's Classroom, Chamok Hasan's math channels).
2. **Priority order:** Respect user pedagogy priorities (e.g., Rakib Bhai for zero-to-hero step clarity; Fahad Sir for board-ready structure; Chamok Hasan for deep intuition/why it works).
3. **Artifact & link mining:** Extract video URLs, titles, descriptions, pinned comments, and any public Google Drive / PDF / slide links shared by the tutor.
4. **Transcript & Gemini analysis:** Retrieve transcripts via `youtube-transcript-api` or `yt-dlp` (or public metadata/notes if captions are disabled). Analyze with `$GEMINI_API_KEY` (`gemini-2.5-flash`) to extract:
   - Exact teaching sequence from zero.
   - "এই লাইনটা কীভাবে আসলো / কোন নিয়ম" micro-explanations.
   - Common student mistakes highlighted by the tutor.
   - Memory hooks, mental math tricks, and MCQ shortcuts.
   - Exact verified topic start timestamps (`?t=SECONDS`) extracted from video chapters, pinned comments, or `bn-orig` auto-captions (`yt-dlp --dump-single-json` `json3`).
5. **Output:** Save JSON + Markdown insights in `tutor_insights/class-XX-ch-YY/`.
6. **Mandatory Topic-Jump QR Rule (HARD GATE):** Every `types[*].tutor_qr_url` MUST jump directly to the topic's exact verified YouTube timestamp (`https://youtu.be/<id>?t=<SECONDS>`) or point to a dedicated short topic video. NEVER link to `00:00` of a multi-hour One-Shot/marathon video or use a `youtube.com/playlist?list=` URL on a per-type QR (playlists belong only on cover `selected_tutors`). Enforced automatically by `scripts/verify_math.py`.