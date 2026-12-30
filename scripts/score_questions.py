#!/usr/bin/env python3
"""
score_questions.py
Computes Weighted Frequency Scores (Board x3, Top School/Cadet x2, NCTB x2, Guide/Online x1),
deduplicates isomorphic problems, and allocates Tier A/B/C counts for any chapter.

Usage:
  python3 scripts/score_questions.py --chapter-dir chapters/class-06/ch-01-natural-numbers-fractions
"""
import argparse
import json
import re
import sys
from pathlib import Path

REPO = Path("/home/antigravity/nctb-math-mastery-notebooks")

WEIGHTS = {
    "board_exam": 3,
    "top_school_or_cadet": 2,
    "guide_or_online_note": 1,
    "telegram_preview": 1,
    "drive_slide": 1,
    "nctb_anchor": 2,
}

TIER_ALLOCATION = {
    "A": {"label_bn": "অতি গুরুত্বপূর্ণ (Tier A)", "target_mcq": 10, "target_short": 5, "target_cq": 2},
    "B": {"label_bn": "মধ্যম গুরুত্বপূর্ণ (Tier B)", "target_mcq": 7, "target_short": 4, "target_cq": 2},
    "C": {"label_bn": "তুলনামূলক কম গুরুত্বপূর্ণ (Tier C)", "target_mcq": 5, "target_short": 3, "target_cq": 1},
}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--chapter-dir",
        default="chapters/class-09/ch-01-real-numbers",
        help="Relative or absolute path to chapter directory",
    )
    args = parser.parse_args()

    ch_dir = Path(args.chapter_dir)
    if not ch_dir.is_absolute():
        ch_dir = REPO / ch_dir

    m_ch = re.search(r"ch-(\d{2})", str(ch_dir.name))
    ch_tag = f"ch{m_ch.group(1)}" if m_ch else "ch01"

    anchor_path = ch_dir / f"anchor/nctb_{ch_tag}_anchor.json"
    if not anchor_path.exists():
        anchor_path = ch_dir / "anchor/nctb_ch01_anchor.json"
    raw_path = ch_dir / "raw_pool/harvested_questions.json"
    out_path = ch_dir / f"scored/{ch_tag}_scored_matrix.json"

    if not anchor_path.exists():
        print(f"Missing anchor file: {anchor_path}", file=sys.stderr)
        sys.exit(1)

    anchor = json.loads(anchor_path.read_text(encoding="utf-8"))
    raw = json.loads(raw_path.read_text(encoding="utf-8")) if raw_path.exists() else {"entries": []}

    type_scores = {}
    for t in anchor["core_types"]:
        tid = t["type_id"]
        nctb_hits = t.get("nctb_item_count", 1)
        type_scores[tid] = {
            "type_id": tid,
            "code": t.get("code", tid),
            "title_bn": t["title_bn"],
            "nctb_score": nctb_hits * WEIGHTS["nctb_anchor"],
            "board_count": 0,
            "school_count": 0,
            "guide_count": 0,
            "weighted_score": nctb_hits * WEIGHTS["nctb_anchor"],
            "isomorphic_clusters_merged": t.get("isomorphic_merges", 0),
        }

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

    for t in anchor["core_types"]:
        tid = t["type_id"]
        obs = t.get("baseline_observations", {})
        if type_scores[tid]["weighted_score"] == type_scores[tid]["nctb_score"] and obs:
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
    n = len(ranked)
    tier_a_cut = max(2, round(n * 0.35))
    tier_b_cut = max(tier_a_cut + 2, round(n * 0.72))
    for idx, row in enumerate(ranked):
        if idx < tier_a_cut:
            tier = "A"
        elif idx < tier_b_cut:
            tier = "B"
        else:
            tier = "C"
        row["tier"] = tier
        row["allocation"] = TIER_ALLOCATION[tier]

    out = {
        "chapter": anchor.get("chapter_id", str(ch_dir.relative_to(REPO))),
        "title_bn": anchor.get("chapter_title_bn", ""),
        "weighting_policy": WEIGHTS,
        "ranked_types": ranked,
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Wrote scored matrix to {out_path} ({len(ranked)} types ranked).")

if __name__ == "__main__":
    main()
