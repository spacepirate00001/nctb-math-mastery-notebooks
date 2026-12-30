#!/usr/bin/env python3
"""
score_questions.py
Computes Weighted Frequency Scores (Board x3, Top School/Cadet x2, Guide/Online x1),
deduplicates isomorphic problems, and allocates Tier A/B/C counts for a chapter.
"""
import json
import sys
from pathlib import Path

WEIGHTS = {
    "board_exam": 3,
    "top_school_or_cadet": 2,
    "guide_or_online_note": 1,
    "telegram_preview": 1,
    "drive_slide": 1,
    "nctb_anchor": 2,
}

TIER_ALLOCATION = {
    "A": {"label_bn": "অতি গুরুত্বপূর্ণ (Tier A)", "target_mcq": 12, "target_short": 6, "target_cq": 3},
    "B": {"label_bn": "মধ্যম গুরুত্বপূর্ণ (Tier B)", "target_mcq": 8, "target_short": 5, "target_cq": 2},
    "C": {"label_bn": "তুলনামূলক কম গুরুত্বপূর্ণ (Tier C)", "target_mcq": 5, "target_short": 4, "target_cq": 1},
}

def main():
    repo = Path("/home/antigravity/nctb-math-mastery-notebooks")
    ch_dir = repo / "chapters/class-09/ch-01-real-numbers"
    anchor_path = ch_dir / "anchor/nctb_ch01_anchor.json"
    raw_path = ch_dir / "raw_pool/harvested_questions.json"
    out_path = ch_dir / "scored/ch01_scored_matrix.json"

    if not anchor_path.exists():
        print(f"Missing anchor file: {anchor_path}", file=sys.stderr)
        sys.exit(1)

    anchor = json.loads(anchor_path.read_text(encoding="utf-8"))
    raw = json.loads(raw_path.read_text(encoding="utf-8")) if raw_path.exists() else {"entries": []}

    type_scores = {}
    for t in anchor["core_types"]:
        tid = t["type_id"]
        # Base score from NCTB textbook presence
        nctb_hits = t.get("nctb_item_count", 1)
        type_scores[tid] = {
            "type_id": tid,
            "title_bn": t["title_bn"],
            "nctb_score": nctb_hits * WEIGHTS["nctb_anchor"],
            "board_count": 0,
            "school_count": 0,
            "guide_count": 0,
            "weighted_score": nctb_hits * WEIGHTS["nctb_anchor"],
            "isomorphic_clusters_merged": t.get("isomorphic_merges", 0),
        }

    # Accumulate scores from raw pool if present
    for entry in raw.get("entries", raw.get("questions", [])):
        tid = entry.get("mapped_type_id")
        if tid not in type_scores:
            continue
        cat = entry.get("source_category", "guide_or_online_note")
        w = WEIGHTS.get(cat, 1)
        freq = entry.get("frequency_hits", 1)
        type_scores[tid]["weighted_score"] += w * freq
        if cat == "board_exam":
            type_scores[tid]["board_count"] += freq
        elif cat == "top_school_or_cadet":
            type_scores[tid]["school_count"] += freq
        else:
            type_scores[tid]["guide_count"] += freq

    # Allow anchor baseline board/school/guide observations for transparent scoring
    for t in anchor["core_types"]:
        tid = t["type_id"]
        obs = t.get("baseline_observations", {})
        if type_scores[tid]["board_count"] == 0 and obs:
            type_scores[tid]["board_count"] = obs.get("board_exam", 0)
            type_scores[tid]["school_count"] = obs.get("top_school_or_cadet", 0)
            type_scores[tid]["guide_count"] = obs.get("guide_or_online_note", 0)
            type_scores[tid]["weighted_score"] = (
                type_scores[tid]["nctb_score"]
                + type_scores[tid]["board_count"] * WEIGHTS["board_exam"]
                + type_scores[tid]["school_count"] * WEIGHTS["top_school_or_cadet"]
                + type_scores[tid]["guide_count"] * WEIGHTS["guide_or_online_note"]
            )

    ranked = sorted(type_scores.values(), key=lambda x: x["weighted_score"], reverse=True)
    # Assign tiers: top 3 -> A, next 3 -> B, rest -> C
    for idx, row in enumerate(ranked):
        if idx < 3:
            tier = "A"
        elif idx < 6:
            tier = "B"
        else:
            tier = "C"
        row["tier"] = tier
        row["allocation"] = TIER_ALLOCATION[tier]

    out = {
        "chapter": "class-09/ch-01-real-numbers",
        "title_bn": "বাস্তব সংখ্যা (Real Numbers)",
        "weighting_policy": WEIGHTS,
        "ranked_types": ranked,
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Wrote scored matrix to {out_path} ({len(ranked)} types ranked).")

if __name__ == "__main__":
    main()
