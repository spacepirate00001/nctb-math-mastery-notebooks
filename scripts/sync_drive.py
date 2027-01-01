#!/usr/bin/env python3
"""
sync_drive.py
Future-proof, idempotent Google Drive sync for NCTB Math Mastery Notebooks.

Enforces the 4-level hierarchy:
  NCTB Math Mastery Notebook / <Edition> / Class XX / <Subject> / Ch YY - <Title> / <PDFs>

Enforces role-first + subject-code filenames:
  Normal: <STU|TCH>_C<XX>_<SUBJ>_Ch<YY>_<ShortTitle>.pdf
  DEC:    <STU|TCH>_C<XX>_<SUBJ>_Ch<YY>_DEC_<ShortTitle>.pdf
  (Class 06-08: Subject="Math", SUBJ="MATH"; Class 09-10: Subject="General Math", SUBJ="GM")

Usage:
  python3 scripts/sync_drive.py --chapter-dir chapters/class-09/ch-01-real-numbers
  python3 scripts/sync_drive.py --chapter-dir chapters/class-09/ch-02-sets --subject-folder "General Math" --drive-chapter-name "Ch 02 - Sets & Functions"
"""
import argparse
import json
import re
import subprocess
import sys
import time
from pathlib import Path

REPO = Path("/home/antigravity/nctb-math-mastery-notebooks")
REG_PATH = REPO / "sources/drive_qr_links.json"


def gdrive_call(args: list[str], label: str) -> str:
    for attempt in range(1, 7):
        res = subprocess.run(["gdrive"] + args, capture_output=True, text=True)
        if res.returncode == 0:
            return res.stdout.strip()
        if "RATE_LIMIT_EXCEEDED" in res.stderr or "rateLimitExceeded" in res.stderr:
            wait = 10 * attempt
            print(f"[WAIT {wait}s] Drive rate limit on {label} (attempt {attempt})", flush=True)
            time.sleep(wait)
            continue
        print(f"[ERR] {label}: {res.stderr.strip()}", file=sys.stderr)
        sys.exit(1)
    print(f"[FAIL] Exceeded retry attempts for {label}", file=sys.stderr)
    sys.exit(1)


def extract_id(stdout: str, label: str) -> str:
    txt = stdout.strip()
    if txt.startswith("{"):
        data = json.loads(txt)
        fid = data.get("id") or data.get("file", {}).get("id")
        if fid:
            return fid
    m = re.search(r"\bID:\s*([A-Za-z0-9_-]+)", txt)
    if m:
        return m.group(1)
    raise RuntimeError(f"Could not parse Drive ID from {label} output: {txt}")


def list_folder(folder_id: str, label: str) -> list[dict]:
    raw = gdrive_call(["readonly", "ls", folder_id, "--json"], f"ls {label}")
    time.sleep(2.0)
    data = json.loads(raw) if raw else []
    return data if isinstance(data, list) else data.get("files", [])


def find_or_create_folder(name: str, parent_id: str, label: str) -> str:
    items = list_folder(parent_id, label)
    for it in items:
        if it.get("mimeType") == "application/vnd.google-apps.folder" and it.get("name") == name:
            print(f"[FOUND] {label}/{name} -> {it['id']}")
            return it["id"]
    stdout = gdrive_call(["mutate", "mkdir", name, "--parent", parent_id], f"mkdir {label}/{name}")
    time.sleep(2.0)
    fid = extract_id(stdout, f"mkdir {label}/{name}")
    print(f"[MKDIR] {label}/{name} -> {fid}")
    return fid


def infer_meta(ch_dir: Path, custom_subject: str | None, custom_chapter: str | None) -> tuple[str, str, str, str, str]:
    verified_files = [vf for vf in sorted((ch_dir / "verified").glob("ch*_content.json"))]
    if not verified_files:
        verified_files = [vf for vf in sorted((ch_dir / "verified").glob("*.json")) if vf.name != "sympy_report.json"]
    data = json.loads(verified_files[0].read_text(encoding="utf-8")) if verified_files else {}

    rel = str(ch_dir.resolve())
    m_cls = re.search(r"class-(\d{2})", rel)
    if not m_cls:
        raise ValueError(f"Could not infer Class XX from path: {ch_dir}")
    cls_num = int(m_cls.group(1))
    class_label = f"Class {cls_num:02d}"
    c_tag = f"C{cls_num:02d}"

    subj_code = data.get("subject_code") or ("MATH" if cls_num <= 8 else "GM")
    subj_folder = custom_subject or data.get("subject_folder") or ("Math" if cls_num <= 8 else "General Math")
    short_title = data.get("short_title") or data.get("output_prefix", ch_dir.name)

    m_ch = re.search(r"ch-(\d{2})-([a-z0-9-]+)", rel)
    ch_tag = f"Ch{m_ch.group(1)}" if m_ch else ("Ch99" if "mixed" in rel.lower() else "Ch00")
    if custom_chapter:
        ch_label = custom_chapter
    elif m_ch:
        ch_label = f"Ch {m_ch.group(1)} - {m_ch.group(2).replace('-', ' ').title()}"
    elif "mixed" in rel.lower():
        ch_label = "Ch 99 - Full Book Mixed"
    else:
        ch_label = ch_dir.name

    return class_label, subj_folder, subj_code, ch_label, f"{c_tag}_{subj_code}_{ch_tag}_{short_title}"


def sync_edition(edition_node: dict, edition_key: str, class_label: str, subj_folder: str, subj_code: str, ch_label: str, pdfs: list[Path]):
    ed_id = edition_node["folder_id"]
    classes = edition_node.setdefault("classes", {})

    cls_node = classes.get(class_label)
    if cls_node and cls_node.get("folder_id"):
        cls_id = cls_node["folder_id"]
    else:
        cls_id = find_or_create_folder(class_label, ed_id, edition_key)
        cls_node = {"folder_id": cls_id, "url": f"https://drive.google.com/drive/folders/{cls_id}", "subjects": {}}
        classes[class_label] = cls_node

    subjects = cls_node.setdefault("subjects", {})
    subj_node = subjects.get(subj_folder)
    if subj_node and subj_node.get("folder_id"):
        subj_id = subj_node["folder_id"]
    else:
        subj_id = find_or_create_folder(subj_folder, cls_id, f"{edition_key}/{class_label}")
        subj_node = {
            "subject_code": subj_code,
            "folder_id": subj_id,
            "url": f"https://drive.google.com/drive/folders/{subj_id}",
            "chapters": {},
        }
        subjects[subj_folder] = subj_node

    chapters = subj_node.setdefault("chapters", {})
    ch_node = chapters.get(ch_label)
    if ch_node and ch_node.get("folder_id"):
        ch_id = ch_node["folder_id"]
    else:
        ch_id = find_or_create_folder(ch_label, subj_id, f"{edition_key}/{class_label}/{subj_folder}")
        ch_node = {"folder_id": ch_id, "url": f"https://drive.google.com/drive/folders/{ch_id}", "files": {}}
        chapters[ch_label] = ch_node

    existing_items = list_folder(ch_id, f"{edition_key}/{class_label}/{subj_folder}/{ch_label}")
    existing_map = {it["name"]: it["id"] for it in existing_items if it.get("mimeType") != "application/vnd.google-apps.folder"}
    files_reg = ch_node.setdefault("files", {})

    for pdf in pdfs:
        if not pdf.exists():
            print(f"[SKIP] Missing local file: {pdf}", file=sys.stderr)
            continue
        if pdf.name in existing_map:
            fid = existing_map[pdf.name]
            gdrive_call(["mutate", "update", fid, str(pdf)], f"update {pdf.name}")
            print(f"[UPDATED] {edition_key}/{class_label}/{subj_folder}/{ch_label}/{pdf.name} (ID: {fid})")
            files_reg[pdf.name] = fid
        else:
            stdout = gdrive_call(["mutate", "upload", str(pdf), "--parent", ch_id], f"upload {pdf.name}")
            fid = extract_id(stdout, f"upload {pdf.name}")
            print(f"[UPLOADED] {edition_key}/{class_label}/{subj_folder}/{ch_label}/{pdf.name} (ID: {fid})")
            files_reg[pdf.name] = fid
        time.sleep(2.0)


def main():
    parser = argparse.ArgumentParser(description="Sync chapter PDFs to Google Drive in Edition/Class/Subject/Chapter hierarchy.")
    parser.add_argument("--chapter-dir", required=True, help="Path to chapter directory")
    parser.add_argument("--subject-folder", default=None, help='Override Subject folder name (e.g., "Higher Math")')
    parser.add_argument("--drive-chapter-name", default=None, help='Override Chapter folder name (e.g., "Ch 02 - Sets & Functions")')
    parser.add_argument("--edition", choices=["both", "normal", "dec"], default="both")
    args = parser.parse_args()

    ch_dir = Path(args.chapter_dir)
    if not ch_dir.is_absolute():
        ch_dir = REPO / ch_dir
    if not ch_dir.exists():
        print(f"[ERR] Chapter dir does not exist: {ch_dir}", file=sys.stderr)
        sys.exit(1)

    class_label, subj_folder, subj_code, ch_label, base_stem = infer_meta(ch_dir, args.subject_folder, args.drive_chapter_name)
    m_split = re.match(r"^(C\d{2}_[A-Z]+_Ch\d{2})_(.+)$", base_stem)
    prefix_key, short_title = m_split.group(1), m_split.group(2)

    out_dir = ch_dir / "output"
    normal_pdfs = [
        out_dir / f"STU_{prefix_key}_{short_title}.pdf",
        out_dir / f"TCH_{prefix_key}_{short_title}.pdf",
        out_dir / f"SUG_{prefix_key}_{short_title}.pdf",
    ]
    dec_pdfs = [
        out_dir / "dec" / f"STU_{prefix_key}_DEC_{short_title}.pdf",
        out_dir / "dec" / f"TCH_{prefix_key}_DEC_{short_title}.pdf",
        out_dir / "dec" / f"SUG_{prefix_key}_DEC_{short_title}.pdf",
    ]

    reg = json.loads(REG_PATH.read_text(encoding="utf-8"))
    subfolders = reg["private_notebook_archive"]["subfolders"]
    if args.edition in ("both", "normal"):
        sync_edition(subfolders["normal_edition"], "normal_edition", class_label, subj_folder, subj_code, ch_label, normal_pdfs)
    if args.edition in ("both", "dec"):
        sync_edition(subfolders["different_education_center"], "different_education_center", class_label, subj_folder, subj_code, ch_label, dec_pdfs)

    REG_PATH.write_text(json.dumps(reg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"[SYNC DONE] {class_label} / {subj_folder} / {ch_label} -> updated {REG_PATH.name}")


if __name__ == "__main__":
    main()
