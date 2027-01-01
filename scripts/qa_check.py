#!/usr/bin/env python3
"""
qa_check.py (v2.2) — 1-Command Automated Quality Gate for NCTB Math Mastery Notebooks.

Checks every chapter JSON (and optionally built PDFs) BEFORE publishing:
  1. Zero Bengali digits (০–৯) and zero full-width Unicode digits (０–９) anywhere in JSON.
  2. KaTeX '$' parity (no odd unescaped '$' in any string) + bare Bangla Unicode inside $...$ outside \\text{...}.
  3. Zero raw Markdown '**...**' outside verification_suite.
  4. Duplicate consecutive Bangla words (length >= 3), excluding valid Bangla reduplications.
  5. MCQ integrity: exact keys {ক, খ, গ, ঘ}, 4 distinct options, valid correct_option,
     no 3 identical consecutive keys, no 8-long deterministic ক,খ,গ,ঘ cycle,
     balanced key distribution, valid distractor_traps_bn (no correct_option key inside traps),
     and >= 2 multiple-completion (i, ii, iii) MCQs per chapter.
  6. Per-Type over-starring cap: <= 50% of practice questions (MCQ + SQ + CQ) may have ★/★★.
  7. Zero hints in mixed_challenge (hint_bn absent/empty).
  8. Source & QR hygiene + global source quorum summary (nctb_anchor >= 1, Tier-2 >= 3).
  9. v2.2 schema validation (find_mistake, readiness_check, teacher_class_planner,
     cheat_sheet.quick_values_bn, cheat_sheet.decision_flowchart, cumulative_review, 25 visual kinds).
 10. With --check-pdfs: verify all 6 canonical PDFs (STU/TCH/SUG × Normal/DEC), A4 size,
     exact 2 pages for SUG/SUG_DEC, zero Answer-Key leak on STU_DEC/SUG_DEC, even Student PDFs,
     sparse-page check, and output/dec/ gitignore.
"""
import argparse
import collections
import glob
import json
import math
import re
import subprocess
import sys
from pathlib import Path

REPO = Path("/home/antigravity/nctb-math-mastery-notebooks")
BN_DIGITS = set("০১২৩৪৫৬৭৮৯")
FULLWIDTH_DIGIT_RE = re.compile(r"[\uFF10-\uFF19]")
VALID_KEYS = {"ক", "খ", "গ", "ঘ"}
ALLOWED_VISUAL_KINDS = {
    "tree_diagram",
    "number_line",
    "sqrt_division_grid",
    "repeating_column_grid",
    "magic_square_grid",
    "venn_diagram",
    "mapping_diagram",
    "comparison_table",
    "bar_model",
    "algebra_area_model",
    "geometry_diagram",
    "decision_flowchart",
    # v2.2 B&W parametric SVG renderers
    "rect_with_border",
    "cross_roads",
    "nested_border",
    "tile_grid",
    "rect_with_diagonal",
    "square_and_rect",
    "triangle_height",
    "cuboid_3d",
    "power_chain",
    "venn_three",
    "histogram_svg",
    "pie_chart_svg",
    "linear_graph_svg",
}
VALID_BN_REDUPLICATIONS = {
    "মুখে", "ধাপে", "আলাদা", "একে", "ছোট", "বড়", "বড়", "এক", "সাথে", "পাশে",
    "দিন", "বার", "নতুন", "ধীরে", "হাতে", "মনে", "কথা", "বেশি", "কম", "মাঝে",
    "বিন্দু", "কোণ", "সমান", "কাছে", "দূরে", "নিজে", "বারবার", "ভিন্ন", "ঘরে",
}
DUP_BN_RE = re.compile(r"\b([\u0980-\u09ff]{3,})\s+\1\b")
SOURCE_TAG_RE = re.compile(r"\[[^\]]{2,}\]")
INLINE_MATH_RE = re.compile(r"(?<!\\)\$(?!\$)(.*?)(?<!\\)\$(?!\$)", re.DOTALL)
BN_CHAR_RE = re.compile(r"[\u0980-\u09ff]")
TEXT_CMD_RE = re.compile(r"\\text\{[^{}]*\}")


def walk_strings(obj, path="root", skip_keys=()):
    if isinstance(obj, str):
        yield path, obj
    elif isinstance(obj, dict):
        for k, v in obj.items():
            if k in skip_keys:
                continue
            yield from walk_strings(v, f"{path}.{k}", skip_keys)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from walk_strings(v, f"{path}[{i}]", skip_keys)


def find_content_json(ch_dir: Path) -> Path | None:
    m_ch = re.search(r"ch-(\d{2})", ch_dir.name)
    if m_ch:
        cand = ch_dir / f"verified/ch{m_ch.group(1)}_content.json"
        if cand.exists():
            return cand
    matches = sorted(ch_dir.glob("verified/ch*_content.json"))
    return matches[0] if matches else None


def count_unescaped_single_dollars(s: str) -> int:
    # Remove display $$ delimiters first, then count unescaped single $
    s_clean = re.sub(r"(?<!\\)\$\$", "", s)
    return len(re.findall(r"(?<!\\)\$", s_clean))


def has_bare_bn_in_math(s: str) -> bool:
    for m in INLINE_MATH_RE.finditer(s):
        expr = TEXT_CMD_RE.sub("", m.group(1))
        if BN_CHAR_RE.search(expr):
            return True
    return False


def build_expected_pdf_names(data: dict, ch_dir: Path) -> dict[str, str]:
    rel = str(ch_dir.resolve())
    m_cls = re.search(r"class-(\d{2})", rel)
    cls_num = int(m_cls.group(1)) if m_cls else 9
    c_tag = f"C{cls_num:02d}"
    m_ch = re.search(r"ch-(\d{2})", rel)
    ch_tag = f"Ch{m_ch.group(1)}" if m_ch else ("Ch99" if "mixed" in rel.lower() else "Ch00")
    subj_code = data.get("subject_code") or ("MATH" if cls_num <= 8 else "GM")
    short_title = data.get("short_title") or data.get("output_prefix", ch_dir.name)
    return {
        "student_normal": f"STU_{c_tag}_{subj_code}_{ch_tag}_{short_title}.pdf",
        "teacher_normal": f"TCH_{c_tag}_{subj_code}_{ch_tag}_{short_title}.pdf",
        "suggestion_normal": f"SUG_{c_tag}_{subj_code}_{ch_tag}_{short_title}.pdf",
        "student_dec": f"STU_{c_tag}_{subj_code}_{ch_tag}_DEC_{short_title}.pdf",
        "teacher_dec": f"TCH_{c_tag}_{subj_code}_{ch_tag}_DEC_{short_title}.pdf",
        "suggestion_dec": f"SUG_{c_tag}_{subj_code}_{ch_tag}_DEC_{short_title}.pdf",
    }


def check_chapter(ch_dir: Path, check_pdfs: bool = False, strict_katex: bool = False) -> tuple[list[str], list[str], dict]:
    errors: list[str] = []
    warnings: list[str] = []
    info: dict = {"chapter": ch_dir.name}

    content_path = find_content_json(ch_dir)
    if not content_path:
        return [f"Missing verified/ch*_content.json in {ch_dir}"], [], info

    raw_text = content_path.read_text(encoding="utf-8")
    data = json.loads(raw_text)

    # 1. Zero Bengali digits & zero full-width digits anywhere in JSON
    bn_hits = sum(1 for c in raw_text if c in BN_DIGITS)
    if bn_hits:
        errors.append(f"Found {bn_hits} Bengali digit(s) (০–৯) in {content_path.name}")
    fw_hits = len(FULLWIDTH_DIGIT_RE.findall(raw_text))
    if fw_hits:
        errors.append(f"Found {fw_hits} full-width Unicode digit(s) in {content_path.name}")

    # 2, 3, 4: KaTeX parity, bare Bangla in math, raw Markdown **, duplicate Bangla words
    odd_dollar_paths = []
    bare_bn_math_paths = []
    md_bold_paths = []
    dup_word_hits = []
    for path, text in walk_strings(data, skip_keys=("verification_suite",)):
        if count_unescaped_single_dollars(text) % 2 == 1:
            odd_dollar_paths.append(path)
        if "$" in text and has_bare_bn_in_math(text):
            bare_bn_math_paths.append(path)
        if "**" in text:
            md_bold_paths.append(path)
        for m in DUP_BN_RE.finditer(text):
            w = m.group(1)
            if w not in VALID_BN_REDUPLICATIONS:
                dup_word_hits.append(f"{path}: '{w} {w}'")

    if odd_dollar_paths:
        errors.append(f"Odd '$' KaTeX parity ({len(odd_dollar_paths)}): {odd_dollar_paths[:3]}")
    if bare_bn_math_paths:
        msg = f"Bare Bangla Unicode inside $...$ ({len(bare_bn_math_paths)}): {bare_bn_math_paths[:3]}"
        (errors if strict_katex else warnings).append(msg)
    if md_bold_paths:
        errors.append(f"Raw Markdown '**' outside verification_suite ({len(md_bold_paths)}): {md_bold_paths[:3]}")
    if dup_word_hits:
        warnings.append(f"Duplicate consecutive Bangla words ({len(dup_word_hits)}): {dup_word_hits[:4]}")

    # 5, 6, 7: MCQs, SQs, CQs, mixed_challenge, QR hygiene
    all_mcqs = []
    missing_sources = []
    playlist_qrs = []
    bad_prereq_qrs = []
    invalid_visuals = []

    for t in data.get("types", []):
        tid = t.get("code", t.get("id", "?"))
        tqr = t.get("tutor_qr_url", "")
        if "playlist?list=" in tqr:
            playlist_qrs.append(f"{tid}: {tqr}")
        pb = t.get("prerequisite_bridge") or {}
        if pb.get("qr_url") and not str(pb["qr_url"]).startswith("https://"):
            bad_prereq_qrs.append(f"{tid}: {pb['qr_url']}")

        vbs = list(t.get("visual_blocks", []))
        if t.get("visual_block"):
            vbs.insert(0, t["visual_block"])
        for vb in vbs:
            kind = vb.get("kind")
            if kind not in ALLOWED_VISUAL_KINDS:
                invalid_visuals.append(f"{tid}: unknown visual_block.kind='{kind}'")

        # v2.0 find_mistake check
        fm = t.get("find_mistake")
        if fm is not None:
            for req in ("question_bn", "flawed_steps_bn", "mistake_step", "correction_bn"):
                if not fm.get(req):
                    errors.append(f"{tid}.find_mistake missing required field '{req}'")
            if isinstance(fm.get("flawed_steps_bn"), list) and isinstance(fm.get("mistake_step"), int):
                if not (1 <= fm["mistake_step"] <= len(fm["flawed_steps_bn"])):
                    errors.append(f"{tid}.find_mistake mistake_step={fm['mistake_step']} out of range")

        type_qs = list(t.get("mcqs", [])) + list(t.get("short_questions", [])) + list(t.get("cqs", []))
        if type_qs:
            starred = sum(1 for q in type_qs if str(q.get("priority_badge") or "").strip() in ("★", "★★"))
            if starred > 0 and (starred / len(type_qs)) > 0.50:
                errors.append(f"{tid}: Over-starred ({starred}/{len(type_qs)} > 50% of questions have ★/★★)")

        for q in t.get("mcqs", []):
            all_mcqs.append((tid, q))
            if not SOURCE_TAG_RE.search(q.get("stem_bn", "")):
                missing_sources.append(f"MCQ {q.get('id')}")
        for q in t.get("short_questions", []):
            if not SOURCE_TAG_RE.search(q.get("question_bn", "")):
                missing_sources.append(f"SQ {q.get('id')}")
        for q in t.get("cqs", []):
            if not SOURCE_TAG_RE.search(q.get("stem_bn", "")):
                missing_sources.append(f"CQ {q.get('id')}")

    mixed = data.get("mixed_challenge", {}) or {}
    for q in mixed.get("mcqs", []):
        all_mcqs.append(("MIXED", q))
        if q.get("hint_bn"):
            errors.append(f"Hint leaked in mixed_challenge MCQ {q.get('id')}")
    for q in mixed.get("cqs", []):
        if q.get("hint_bn"):
            errors.append(f"Hint leaked in mixed_challenge CQ {q.get('id')}")

    # Cumulative review schema check
    for q in (mixed.get("cumulative_review") or []):
        for req in ("id", "question_bn", "source_chapter_bn", "teacher_solution_bn"):
            if not q.get(req):
                errors.append(f"cumulative_review item {q.get('id','?')} missing '{req}'")
        if q.get("hint_bn"):
            errors.append(f"Hint leaked in cumulative_review {q.get('id','?')}")

    # MCQ integrity checks (incl. distractor_traps_bn & i, ii, iii quota)
    seq = []
    i3_count = 0
    for scope, q in all_mcqs:
        qid = q.get("id", "?")
        opts = q.get("options") or {}
        if set(opts.keys()) != VALID_KEYS:
            errors.append(f"MCQ {qid} invalid option keys: {list(opts.keys())}")
        else:
            vals = [str(opts[k]).strip() for k in ("ক", "খ", "গ", "ঘ")]
            if len(set(vals)) < 4:
                errors.append(f"MCQ {qid} has duplicate option text: {vals}")
        ans = q.get("correct_option")
        if ans not in VALID_KEYS:
            errors.append(f"MCQ {qid} invalid correct_option: {ans!r}")
        else:
            seq.append(ans)
        # Validate distractor_traps_bn when present as dict
        traps = q.get("distractor_traps_bn")
        if isinstance(traps, dict):
            bad_k = set(traps.keys()) - VALID_KEYS
            if bad_k:
                errors.append(f"MCQ {qid} distractor_traps_bn has invalid keys: {sorted(bad_k)}")
            if ans in traps:
                errors.append(f"MCQ {qid} distractor_traps_bn includes correct_option '{ans}'")
        # Count multiple-completion (i, ii, iii) MCQs
        stmts = q.get("statements_bn")
        stem = str(q.get("stem_bn", ""))
        if (isinstance(stmts, list) and len(stmts) >= 3) or (("i." in stem or "(i)" in stem) and ("ii." in stem or "(ii)" in stem)):
            i3_count += 1

    info["i3_count"] = i3_count
    if i3_count < 2:
        errors.append(f"Multiple-completion (i, ii, iii) MCQ quota not met: found {i3_count}, need >= 2")

    if seq:
        counts = collections.Counter(seq)
        spread = max(counts.values()) - min(counts.values())
        max_spread = max(4, math.ceil(len(seq) * 0.14))
        info["mcq_count"] = len(seq)
        info["mcq_dist"] = dict(counts)
        if spread > max_spread:
            warnings.append(f"MCQ key distribution imbalanced (spread={spread} > {max_spread}): {dict(counts)}")
        # Check 3 identical consecutive keys
        triples = [i for i in range(len(seq) - 2) if seq[i] == seq[i + 1] == seq[i + 2]]
        if triples:
            warnings.append(f"MCQ 3 identical consecutive keys at indices {triples[:5]}")
        # Check deterministic cycle ক,খ,গ,ঘ repeated twice
        seq_str = "".join(seq)
        if "কখগঘকখগঘ" in seq_str:
            warnings.append("MCQ deterministic ক→খ→গ→ঘ cycle detected!")

    if playlist_qrs:
        errors.append(f"Playlist URL in per-type tutor_qr_url: {playlist_qrs}")
    if bad_prereq_qrs:
        errors.append(f"Non-HTTPS prerequisite_bridge.qr_url: {bad_prereq_qrs}")
    if invalid_visuals:
        errors.append(f"Invalid visual_block: {invalid_visuals}")
    if missing_sources:
        warnings.append(f"Questions missing [...] source tag ({len(missing_sources)}): {missing_sources[:5]}")

    # 8. v2.0 top-level schema validation (optional blocks)
    rc = data.get("readiness_check")
    if rc is not None:
        items = rc.get("items") or []
        if not (1 <= len(items) <= 4):
            errors.append(f"readiness_check.items count should be 1-4 (got {len(items)})")
        for i, it in enumerate(items, 1):
            if not it.get("question_bn"):
                errors.append(f"readiness_check.items[{i}] missing question_bn")

    planner = data.get("teacher_class_planner")
    if planner is not None:
        if not isinstance(planner, list) or not planner:
            errors.append("teacher_class_planner must be a non-empty list")
        else:
            for i, row in enumerate(planner, 1):
                if not row.get("type_code"):
                    errors.append(f"teacher_class_planner[{i}] missing type_code")

    cs = data.get("cheat_sheet") or {}
    qv = cs.get("quick_values_bn")
    if qv is not None and not isinstance(qv, (str, list)):
        errors.append(f"cheat_sheet.quick_values_bn must be str or list, got {type(qv).__name__}")
    df = cs.get("decision_flowchart")
    if df is not None:
        if not df.get("branches") or not isinstance(df["branches"], list):
            errors.append("cheat_sheet.decision_flowchart must have non-empty branches list")

    # 10. Optional PDF verification (6 canonical PDFs)
    if check_pdfs:
        fnames = build_expected_pdf_names(data, ch_dir)
        out_dir = ch_dir / "output"
        dec_dir = out_dir / "dec"
        pdf_summary = []
        for label, path in [
            ("STU", out_dir / fnames["student_normal"]),
            ("TCH", out_dir / fnames["teacher_normal"]),
            ("SUG", out_dir / fnames["suggestion_normal"]),
            ("STU_DEC", dec_dir / fnames["student_dec"]),
            ("TCH_DEC", dec_dir / fnames["teacher_dec"]),
            ("SUG_DEC", dec_dir / fnames["suggestion_dec"]),
        ]:
            if not path.exists():
                errors.append(f"Missing PDF: {path.name}")
                continue
            pout = subprocess.check_output(["pdfinfo", str(path)], text=True)
            mp = re.search(r"^Pages:\s*(\d+)", pout, re.MULTILINE)
            ms = re.search(r"^Page size:\s*(.+)$", pout, re.MULTILINE)
            pages = int(mp.group(1)) if mp else 0
            psize = ms.group(1).strip() if ms else "?"
            if "594.96 x 841.92" not in psize:
                errors.append(f"Non-A4 PDF {path.name}: {psize}")
            pdf_summary.append(f"{label}={pages}p({'E' if pages%2==0 else 'O'})")
            is_student = label.startswith("STU")
            is_sug = label.startswith("SUG")
            if is_student and pages % 2 == 1:
                warnings.append(f"Odd Student PDF page count: {path.name} ({pages}p)")
            if is_sug and pages != 2:
                errors.append(f"SUG PDF must be exact 2 pages: {path.name} ({pages}p)")
            # Strict DEC privacy check: zero Answer-Key QR or answer_key.md text
            if label in ("STU_DEC", "SUG_DEC"):
                dec_txt = subprocess.check_output(["pdftotext", str(path), "-"], text=True)
                if "স্ব-যাচাই উত্তরপত্র" in dec_txt or "answer_key.md" in dec_txt:
                    errors.append(f"DEC Answer-Key leak detected in {path.name}!")
            # Fast sparse/mergeable page audit (skip SUG which uses fixed 2p grid)
            if not is_sug:
                try:
                    import tempfile
                    from PIL import Image
                    with tempfile.TemporaryDirectory() as tmp:
                        pfx = str(Path(tmp) / "p")
                        subprocess.run(["pdftoppm", "-png", "-r", "60", str(path), pfx], check=True)
                        imgs = sorted(Path(tmp).glob("p*.png"))
                        stats = []
                        for idx, img_p in enumerate(imgs, 1):
                            im = Image.open(img_p).convert("L")
                            w, h = im.size
                            crop = im.crop((0, int(h * 0.03), w, int(h * 0.93)))
                            cw, ch = crop.size
                            px = crop.load()
                            l_max = 0
                            r_max = 0
                            max_y = 0
                            for y in range(ch):
                                lc = sum(1 for x in range(0, cw // 2 - 6, 3) if px[x, y] < 140)
                                rc = sum(1 for x in range(cw // 2 + 6, cw, 3) if px[x, y] < 140)
                                if lc >= 3:
                                    l_max = y
                                if rc >= 3:
                                    r_max = y
                                if lc + rc >= 4:
                                    max_y = y
                            stats.append((idx, max_y / ch * 100.0, l_max / ch * 100.0, r_max / ch * 100.0))
                        # Non-final 1-column stubs
                        for pnum, _, lf, rf in stats[:-1]:
                            if lf < 55.0 and rf < 10.0:
                                warnings.append(f"Sparse 1-col stub in {path.name} p{pnum} (L={lf:.0f}%, R={rf:.0f}%)")
                        # Mergeable trailing pair (skip if last page is a Dot-Grid Rough Sheet)
                        if len(stats) >= 2:
                            last_txt = subprocess.check_output(["pdftotext", "-f", str(pages), "-l", str(pages), str(path), "-"], text=True)
                            if "Dot-Grid" not in last_txt:
                                p1, y1, _, _ = stats[-2]
                                p2, y2, _, _ = stats[-1]
                                if (y1 + y2) <= 90.0:
                                    warnings.append(f"Mergeable trailing pages in {path.name}: p{p1}({y1:.0f}%)+p{p2}({y2:.0f}%)")
                except Exception as exc:
                    warnings.append(f"Could not run sparsity check on {path.name}: {exc}")
        info["pdfs"] = " ".join(pdf_summary)

        # Ensure output/dec/ is gitignored if inside REPO
        try:
            rel_dec = dec_dir.resolve().relative_to(REPO.resolve()).as_posix()
            res = subprocess.run(["git", "check-ignore", "-q", rel_dec], cwd=REPO)
            if res.returncode != 0:
                errors.append(f"DEC directory is NOT gitignored: {rel_dec}")
        except ValueError:
            pass

    return errors, warnings, info


def check_source_quorum() -> tuple[bool, str]:
    reg_path = REPO / "sources/source_registry.json"
    if not reg_path.exists():
        return False, "Missing sources/source_registry.json"
    sr = json.loads(reg_path.read_text(encoding="utf-8"))
    srcs = sr.get("sources", [])
    nctb = sum(1 for s in srcs if s.get("category") == "nctb_anchor")
    tier2 = sum(1 for s in srcs if s.get("category") in ("board_exam", "top_school_or_cadet", "guide_or_online_note"))
    ok = (nctb >= 1 and tier2 >= 3)
    return ok, f"total={len(srcs)} | nctb_anchor={nctb} (>=1) | tier2_sources={tier2} (>=3)"


def main():
    parser = argparse.ArgumentParser(description="Automated QA gate for NCTB Math Mastery Notebooks")
    parser.add_argument("--chapter-dir", help="Single chapter directory to check")
    parser.add_argument("--all", action="store_true", help="Check all chapters under chapters/")
    parser.add_argument("--check-pdfs", action="store_true", help="Verify all 6 A4 PDFs, exact 2p SUG, DEC privacy, and DEC gitignore")
    parser.add_argument("--strict-katex", action="store_true", help="Treat bare Bangla in $...$ as errors")
    args = parser.parse_args()

    if not args.chapter_dir and not args.all:
        parser.error("Provide --chapter-dir <path> or --all")

    targets: list[Path] = []
    if args.all:
        for p in sorted(REPO.glob("chapters/class-*/ch-*")):
            if p.is_dir() and find_content_json(p):
                targets.append(p)
    else:
        p = Path(args.chapter_dir)
        if not p.is_absolute():
            p = REPO / p
        targets.append(p)

    total_errors = 0
    total_warnings = 0
    for t in targets:
        errs, warns, info = check_chapter(t, check_pdfs=args.check_pdfs, strict_katex=args.strict_katex)
        total_errors += len(errs)
        total_warnings += len(warns)
        status = "PASS" if not errs else "FAIL"
        label = t.relative_to(REPO) if t.resolve().is_relative_to(REPO.resolve()) else t
        pdf_str = f" | {info['pdfs']}" if info.get("pdfs") else ""
        mcq_str = f" | MCQs={info.get('mcq_count',0)}(i3={info.get('i3_count',0)})" if info.get("mcq_count") else ""
        print(f"[{status}] {label}{mcq_str}{pdf_str} (err={len(errs)}, warn={len(warns)})")
        for e in errs:
            print(f"  [ERROR] {e}")
        for w in warns:
            print(f"  [WARN]  {w}")

    q_ok, q_msg = check_source_quorum()
    print(f"\nSOURCE QUORUM: {'PASS' if q_ok else 'FAIL'} | {q_msg}")
    if not q_ok:
        total_errors += 1

    print(f"QA SUMMARY: {len(targets)} chapter(s) checked | {total_errors} error(s) | {total_warnings} warning(s)")
    sys.exit(1 if total_errors else 0)


if __name__ == "__main__":
    main()
