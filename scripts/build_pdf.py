#!/usr/bin/env python3
"""
build_pdf.py (v1.2)
Renders print-ready A4 duplex 2-column vertical-split B&W photocopy-friendly
HTML + KaTeX + Playwright PDFs for BOTH brand editions:
  1. Normal (Open MIT / GitHub):
       - Class09_Ch01_RealNumbers_Student_Practice.pdf
       - Class09_Ch01_RealNumbers_Teacher_Master.pdf
  2. Different Education Center (DEC / Private Google Drive):
       - dec/DEC_Class09_Ch01_RealNumbers_Student_Practice.pdf
       - dec/DEC_Class09_Ch01_RealNumbers_Teacher_Master.pdf

Strict v1.2 Rules:
- ALL numbers everywhere are English digits (0-9). Zero Bengali digits.
- Author: আব্দুল্লাহ আল মাহমুদ | মোবাইল: 01404-793202
- DEC Edition includes cover branding, subtle diagonal center watermark on EVERY page,
  and full Kushtia address on bottom footer of EVERY page & closing box.
- Removed prefix headings in tier legend, removed 'কোনো ধাপ বাদ নেই' pill,
  removed 'অনুশীলনের উত্তর এই শিটে নেই...' sentence.
"""
import base64
import html
import io
import json
import sys
from pathlib import Path
import qrcode
from playwright.sync_api import sync_playwright

REPO = Path("/home/antigravity/nctb-math-mastery-notebooks")
KATEX_DIST = REPO / "scripts/assets/katex/node_modules/katex/dist"
CONTENT_PATH = REPO / "chapters/class-09/ch-01-real-numbers/verified/ch01_content.json"
OUT_DIR = REPO / "chapters/class-09/ch-01-real-numbers/output"
DEC_OUT_DIR = OUT_DIR / "dec"
OUT_DIR.mkdir(parents=True, exist_ok=True)
DEC_OUT_DIR.mkdir(parents=True, exist_ok=True)

GITHUB_REPO_URL = "https://github.com/spacepirate00001/nctb-math-mastery-notebooks"
DEC_NAME_EN = "Different Education Center"
DEC_NAME_BN = "ডিফারেন্ট এডুকেশন সেন্টার"
DEC_ADDRESS_BN = "আরসিআরসি রোড, কোর্টপাড়া, কুষ্টিয়া (বারো শরীফ দরবারের বিপরীত পাশে)"

BN_TO_EN_TRANS = str.maketrans("০১২৩৪৫৬৭৮৯", "0123456789")

def bn_to_en_digits(text: str) -> str:
    return text.translate(BN_TO_EN_TRANS)

_QR_CACHE = {}

def qr_data_uri(url: str) -> str:
    if not url:
        return ""
    if url in _QR_CACHE:
        return _QR_CACHE[url]
    qr = qrcode.QRCode(version=1, error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=6, border=1)
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    uri = "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode("ascii")
    _QR_CACHE[url] = uri
    return uri

# Fun stroke-only study-themed SVG line-art doodles (ink-saving!)
DOODLE_PENCIL = """<svg class="doodle" width="38" height="14" viewBox="0 0 60 22" fill="none" stroke="#333" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 11L13 5H52C54 5 56 7 56 11C56 15 54 17 52 17H13L4 11Z"/><path d="M13 5V17M47 5V17M4 11L8 9V13L4 11Z"/><path d="M13 9H47M13 13H47" stroke-width="0.7" stroke-dasharray="2 2"/></svg>"""
DOODLE_COMPASS = """<svg class="doodle" width="22" height="22" viewBox="0 0 32 32" fill="none" stroke="#333" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"><circle cx="16" cy="7" r="2.5"/><path d="M16 2V4.5M14.5 9L7 29M17.5 9L25 29M9.5 21H22.5"/><path d="M16 14V18" stroke-dasharray="1.5 1.5"/></svg>"""
DOODLE_RULER = """<svg class="doodle" width="44" height="14" viewBox="0 0 70 20" fill="none" stroke="#333" stroke-width="1.3" stroke-linecap="round"><rect x="2" y="3" width="66" height="14" rx="2"/><path d="M10 3V8M18 3V6M26 3V8M34 3V6M42 3V8M50 3V6M58 3V8"/></svg>"""
DOODLE_BULB = """<svg class="doodle" width="16" height="18" viewBox="0 0 24 28" fill="none" stroke="#333" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3A7 7 0 0 0 7 15c1 1.2 1.5 2.4 1.5 4h7c0-1.6.5-2.8 1.5-4A7 7 0 0 0 12 3Z"/><path d="M9 22h6M10 25h4M12 0v1.5M3 10H1M23 10h-2M5 4L3.8 2.8M19 4l1.2-1.2"/></svg>"""
DOODLE_STAR = """<svg class="doodle" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="#333" stroke-width="1.5" stroke-linejoin="round"><polygon points="12,2 15,9 22,9.5 16.5,14 18.2,21 12,17.2 5.8,21 7.5,14 2,9.5 9,9"/></svg>"""
DOODLE_PEN = """<svg class="doodle" width="28" height="14" viewBox="0 0 48 20" fill="none" stroke="#333" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"><path d="M4 10L14 4L42 7L45 10L42 13L14 16L4 10Z"/><path d="M14 4V16M39 7V13M4 10H10"/></svg>"""

DIFF_LABELS = {
    "easy": "সহজ",
    "medium": "মধ্যম",
    "hard": "কঠিন"
}

def make_css(is_dec: bool, author_name: str, author_phone: str) -> str:
    if is_dec:
        bottom_left = f'{DEC_NAME_EN} • ঠিকানা: {DEC_ADDRESS_BN} • {author_phone}'
    else:
        bottom_left = f'{author_name} • {author_phone} • 9ম শ্রেণি, অধ্যায় 1 (বাস্তব সংখ্যা)'

    return f"""
@page {{
  size: A4 portrait;
  margin: 10mm 9mm 11mm 9mm;
  @bottom-left {{
    content: "{bottom_left}";
    font-family: 'Noto Sans Bengali', sans-serif;
    font-size: 6.4pt;
    color: #444;
  }}
  @bottom-right {{
    content: "পৃষ্ঠা " counter(page) " / " counter(pages);
    font-family: 'Noto Sans Bengali', sans-serif;
    font-size: 7pt;
    color: #222;
  }}
}}
@page :left {{
  margin-left: 9mm;
  margin-right: 12mm;
}}
@page :right {{
  margin-left: 12mm;
  margin-right: 9mm;
}}
* {{ box-sizing: border-box; }}
body {{
  font-family: 'Noto Sans Bengali', 'Hind Siliguri', sans-serif;
  font-size: 8.15pt;
  line-height: 1.54;
  color: #111;
  background: #fff;
  margin: 0;
  padding: 0;
}}
.dec-watermark {{
  position: fixed;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%) rotate(-38deg);
  font-family: 'Noto Sans Bengali', sans-serif;
  font-size: 38pt;
  font-weight: 700;
  letter-spacing: 2px;
  color: rgba(0, 0, 0, 0.065);
  white-space: nowrap;
  pointer-events: none;
  z-index: 0;
}}
.page-content {{
  position: relative;
  z-index: 1;
}}
.dec-brand-bar {{
  border-bottom: 1pt dashed #444;
  padding-bottom: 3px;
  margin-bottom: 4px;
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  gap: 8px;
}}
.dec-brand-title {{
  font-size: 11.5pt;
  font-weight: 700;
  color: #111;
  letter-spacing: 0.3px;
}}
.dec-brand-sub {{
  font-size: 7.4pt;
  color: #333;
}}
.cover-banner {{
  border: 1.4pt solid #111;
  border-radius: 5px;
  padding: 8px 12px;
  margin-bottom: 6px;
  page-break-inside: avoid;
}}
.cover-main {{
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 10px;
}}
.cover-left {{ flex: 1; }}
.badge-row {{
  font-size: 6.9pt;
  font-weight: 700;
  letter-spacing: 0.2px;
  color: #222;
  margin-bottom: 3px;
  display: flex;
  align-items: center;
  gap: 5px;
  flex-wrap: wrap;
}}
.pill {{
  border: 0.8pt solid #222;
  border-radius: 3px;
  padding: 0.5px 4.5px;
  font-size: 6.5pt;
  font-weight: 700;
  background: transparent;
}}
.pill.dash {{ border-style: dashed; }}
h1.doc-title {{
  font-size: 13.5pt;
  margin: 1px 0 3px;
  line-height: 1.25;
}}
.doc-sub {{
  font-size: 7.8pt;
  color: #222;
  margin: 0;
}}
.cover-right {{
  display: flex;
  flex-direction: column;
  align-items: flex-end;
  gap: 2px;
  padding-left: 10px;
  border-left: 0.8pt dashed #777;
  flex-shrink: 0;
  text-align: right;
}}
.author-name {{
  font-size: 8.4pt;
  font-weight: 700;
  color: #111;
  line-height: 1.25;
}}
.author-phone {{
  font-size: 7.5pt;
  color: #222;
  letter-spacing: 0.2px;
}}
.meta-strip {{
  display: flex;
  gap: 6px;
  flex-wrap: wrap;
  border: 0.8pt dashed #666;
  border-radius: 4px;
  padding: 4px 8px;
  margin-bottom: 6px;
  font-size: 7.3pt;
  justify-content: space-between;
  align-items: center;
}}
.two-col {{
  column-count: 2;
  column-gap: 7mm;
  column-rule: 0.75pt solid #777;
  column-fill: auto;
}}
.type-header {{
  border: 1.2pt solid #111;
  border-radius: 4px;
  padding: 5px 7px;
  margin: 8px 0 5px;
  break-inside: avoid;
  break-after: avoid;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 6px;
}}
.type-header h2 {{
  font-size: 9.2pt;
  margin: 0;
  line-height: 1.28;
}}
.type-meta {{
  font-size: 6.6pt;
  color: #333;
  display: flex;
  align-items: center;
  gap: 4px;
  flex-wrap: wrap;
  margin-top: 2px;
}}
.qr-mini {{
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 1px;
  flex-shrink: 0;
  text-align: center;
}}
.qr-mini img {{
  width: 40px;
  height: 40px;
  border: 0.6pt solid #666;
  padding: 1.5px;
  background: #fff;
}}
.qr-label {{
  font-size: 5.8pt;
  line-height: 1.1;
  color: #222;
}}
.box {{
  border: 0.8pt solid #444;
  border-radius: 3.5px;
  padding: 5px 7px;
  margin-bottom: 5.5px;
  break-inside: avoid;
}}
.box.model-box {{
  break-inside: auto;
}}
.box.dashed {{ border-style: dashed; border-color: #555; }}
.box.trap {{ border: 0.95pt double #222; }}
.box-title {{
  font-size: 7.8pt;
  font-weight: 700;
  margin: 0 0 3px;
  padding-bottom: 2px;
  border-bottom: 0.5pt dotted #888;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 4px;
  break-after: avoid;
}}
.concept-line {{
  margin: 2.5px 0;
  line-height: 1.62;
}}
.bridge-strip {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 6px;
  border: 0.8pt dashed #555;
  border-radius: 3.5px;
  padding: 3.5px 6px;
  margin-bottom: 5px;
  font-size: 7pt;
  line-height: 1.4;
  break-inside: avoid;
}}
.bridge-qr-wrap {{
  display: flex;
  flex-direction: column;
  align-items: center;
  flex-shrink: 0;
}}
.bridge-strip img {{
  width: 38px;
  height: 38px;
  border: 0.6pt solid #666;
  padding: 1px;
  background: #fff;
}}
.model-step {{
  display: grid;
  grid-template-columns: 52% 48%;
  gap: 5px;
  padding: 3.5px 0;
  border-bottom: 0.45pt dotted #bbb;
  font-size: 7.4pt;
  line-height: 1.52;
  align-items: start;
  break-inside: avoid;
}}
.model-step:last-child {{ border-bottom: none; }}
.step-math {{ padding-right: 4px; border-right: 0.6pt solid #aaa; }}
.step-why {{ font-size: 6.9pt; color: #222; line-height: 1.45; }}
.step-why b {{ font-weight: 700; }}
.workspace {{
  margin-top: 4px;
  border-top: 0.5pt dashed #888;
}}
.wline {{
  height: 13px;
  border-bottom: 0.45pt dotted #aaa;
}}
.sec-label {{
  font-size: 7.7pt;
  font-weight: 700;
  border-left: 2.4pt solid #222;
  padding-left: 5px;
  margin: 6px 0 3px;
  break-after: avoid;
}}
.q-item {{
  margin-bottom: 4.5px;
  padding-bottom: 3.5px;
  border-bottom: 0.4pt dotted #ccc;
  break-inside: avoid;
  font-size: 7.8pt;
  line-height: 1.56;
}}
.q-item:last-child {{ border-bottom: none; }}
.q-head {{
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 4px;
}}
.q-text {{ flex: 1; }}
.q-tags {{
  font-size: 6.1pt;
  color: #333;
  white-space: nowrap;
  display: flex;
  gap: 2.5px;
  align-items: center;
}}
.opts {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 3px 8px;
  margin: 3px 0 0 11px;
  font-size: 7.9pt;
  line-height: 1.68;
}}
.hint {{
  font-size: 6.8pt;
  color: #333;
  margin: 2.5px 0 0 11px;
  font-style: italic;
  line-height: 1.48;
}}
.ans-box {{
  border-left: 1.7pt solid #333;
  padding: 3px 6px;
  margin: 2.5px 0 0 8px;
  font-size: 7.3pt;
  line-height: 1.55;
  color: #111;
}}
.elim {{
  font-size: 6.8pt;
  color: #222;
  margin-top: 2px;
  line-height: 1.45;
}}
.cq-box {{
  border: 0.8pt solid #555;
  border-radius: 3.5px;
  padding: 4.5px 6px;
  margin-bottom: 5px;
  break-inside: auto;
  font-size: 7.5pt;
  line-height: 1.54;
}}
.cq-part {{
  margin: 2.5px 0 2px 5px;
  break-inside: avoid;
}}
.diag-table {{
  width: 100%;
  border-collapse: collapse;
  font-size: 6.8pt;
  margin: 3px 0;
}}
.diag-table th, .diag-table td {{
  border: 0.6pt solid #444;
  padding: 2.5px 3px;
  text-align: center;
}}
.diag-table td:first-child {{ text-align: left; }}
.motive {{
  font-size: 7.2pt;
  font-style: italic;
  color: #222;
  text-align: center;
  border-top: 0.6pt dashed #888;
  border-bottom: 0.6pt dashed #888;
  padding: 3px 8px;
  margin: 6px 0;
  break-inside: avoid;
}}
.katex {{ font-size: 1.07em; line-height: 1.3; }}
.katex-display {{ margin: 0.25em 0; }}
.doodle {{ vertical-align: middle; opacity: 0.85; }}
.tutor-box {{
  font-size: 7pt;
  display: grid;
  grid-template-columns: 1fr 1fr 1fr;
  gap: 6px;
  margin-bottom: 6px;
}}
.tutor-card {{
  border: 0.8pt dashed #555;
  border-radius: 4px;
  padding: 4px 6px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 5px;
}}
.tutor-card img {{
  width: 42px;
  height: 42px;
  border: 0.6pt solid #666;
  padding: 1px;
  flex-shrink: 0;
}}
.toc-grid {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 2.5px 12px;
  font-size: 7.1pt;
}}
.toc-row {{
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 4px;
  border-bottom: 0.4pt dotted #bbb;
  padding: 1.5px 0;
}}
.tier-legend {{
  margin-top: 4px;
  padding-top: 3px;
  border-top: 0.5pt dashed #888;
  font-size: 6.7pt;
  color: #222;
  line-height: 1.48;
}}
.gh-footer-box {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
  border: 0.8pt dashed #555;
  border-radius: 4px;
  padding: 5px 7px;
  margin-top: 6px;
  font-size: 6.6pt;
  line-height: 1.45;
  break-inside: avoid;
}}
.gh-footer-qr {{
  display: flex;
  flex-direction: column;
  align-items: center;
  flex-shrink: 0;
}}
.gh-footer-qr img {{
  width: 44px;
  height: 44px;
  border: 0.6pt solid #555;
  padding: 1.5px;
  background: #fff;
}}
"""

def esc(s: str) -> str:
    return html.escape(str(s), quote=True)

def safe_rich(s: str) -> str:
    out = str(s)
    tokens = {
        "<b>": "\x00B\x00", "</b>": "\x00/B\x00",
        "<i>": "\x00I\x00", "</i>": "\x00/I\x00",
        "<br>": "\x00BR\x00", "<br/>": "\x00BR\x00",
    }
    for k, v in tokens.items():
        out = out.replace(k, v)
    out = out.replace("<", "&lt;").replace(">", "&gt;")
    for k, v in tokens.items():
        if k == "<br/>":
            continue
        out = out.replace(v, k)
    return out

def clean_rule(s: str) -> str:
    r = safe_rich(s).strip()
    for pfx in ("<b>কীভাবে আসলো:</b> ", "<b>কীভাবে আসলো:</b>", "কীভাবে আসলো: "):
        if r.startswith(pfx):
            r = r[len(pfx):].strip()
    return r

def render_edition(data: dict, mode: str, variant: str = "normal") -> str:
    is_teacher = (mode == "teacher")
    is_dec = (variant == "dec")
    author_name = data.get("author_name_bn", "আব্দুল্লাহ আল মাহমুদ")
    author_phone = bn_to_en_digits(data.get("author_phone_bn", "01404-793202"))
    repo_url = data.get("github_repo_url", GITHUB_REPO_URL)
    gh_qr = qr_data_uri(repo_url)

    edition_label = "TEACHER MASTER EDITION" if is_teacher else "STUDENT PRACTICE EDITION"
    subtitle = (
        "শিক্ষকের পূর্ণাঙ্গ সমাধানপত্র: প্রতিটি প্রশ্নের ধাপে ধাপে বোর্ড-মানের উত্তর ও MCQ শর্টকাট"
        if is_teacher
        else "নিজে নিজে বুঝে নেওয়ার ও হাতে-কলমে চর্চার অনুশীলন খাতা"
    )

    css = make_css(is_dec, author_name, author_phone)
    watermark_html = f'<div class="dec-watermark">{DEC_NAME_EN}</div>' if is_dec else ""
    dec_cover_bar = (
        f'<div class="dec-brand-bar">'
        f'<span class="dec-brand-title">{DEC_NAME_EN} ({DEC_NAME_BN})</span>'
        f'<span class="dec-brand-sub">{DEC_ADDRESS_BN}</span>'
        f'</div>'
        if is_dec
        else ""
    )

    parts = [f"""<!DOCTYPE html>
<html lang="bn">
<head>
<meta charset="utf-8">
<title>{esc(data['chapter_title_bn'])} - {edition_label}{' - DEC' if is_dec else ''}</title>
<link rel="stylesheet" href="file://{KATEX_DIST}/katex.min.css">
<script src="file://{KATEX_DIST}/katex.min.js"></script>
<script src="file://{KATEX_DIST}/contrib/auto-render.min.js"></script>
<style>{css}</style>
</head>
<body>
{watermark_html}
<div class="page-content">
<div class="cover-banner">
  {dec_cover_bar}
  <div class="cover-main">
    <div class="cover-left">
      <div class="badge-row">
        <span class="pill">NCTB গণিত চর্চা খাতা</span>
        <span class="pill dash">{esc(data['class_label_bn'])}</span>
        <span class="pill">{'শিক্ষক কপি' if is_teacher else 'শিক্ষার্থী কপি'}</span>
        {DOODLE_STAR} {DOODLE_PENCIL} {DOODLE_RULER}
      </div>
      <h1 class="doc-title">{esc(data['chapter_title_bn'])}</h1>
      <p class="doc-sub">{esc(subtitle)}</p>
    </div>
    <div class="cover-right">
      {DOODLE_COMPASS}
      <div class="author-name">{esc(author_name)}</div>
      <div class="author-phone">মোবাইল: {esc(author_phone)}</div>
    </div>
  </div>
</div>

<div class="meta-strip">
  <span>{DOODLE_PEN} <b>নাম:</b> _______________________</span>
  <span><b>রোল:</b> _______</span>
  <span><b>শুরু:</b> ___/___/___</span>
  <span><b>শেষ:</b> ___/___/___</span>
  <span><b>লক্ষ্য:</b> 80%+ {DOODLE_STAR}</span>
</div>
"""]

    # Tutor strip with larger scannable QR codes
    parts.append('<div class="tutor-box">')
    for tutor in data.get("selected_tutors", []):
        qr_img = qr_data_uri(tutor.get("qr_url", ""))
        parts.append(f"""
        <div class="tutor-card">
          <div>
            <b>{esc(tutor['name_bn'])}</b><br>
            <span style="font-size:6.2pt;color:#333;">{esc(tutor['role_bn'])}</span>
          </div>
          {'<img src="' + qr_img + '" alt="QR">' if qr_img else ''}
        </div>""")
    parts.append('</div>')

    # Compact Type & Tier Map — NO prefix headings ("টিয়ার ও গুরুত্বমানের অর্থ:" / "গুরুত্বমান স্কোর হিসাব:")
    parts.append('<div class="box" style="margin-bottom:6px;"><div class="box-title"><span>অধ্যায় রোডম্যাপ (পরীক্ষার গুরুত্ব অনুযায়ী 8টি মূল টাইপ)</span>' + DOODLE_BULB + '</div><div class="toc-grid">')
    for t in data["types"]:
        parts.append(f'<div class="toc-row"><span><b>{esc(t["code"])}:</b> {esc(t["title_bn"])}</span><span style="white-space:nowrap;"><span class="pill">{esc(t["tier"])}</span> মান {t["weighted_score"]}</span></div>')
    parts.append("""</div>
    <div class="tier-legend">
      <b>Tier A</b> = সর্বোচ্চ গুরুত্ব (পরীক্ষায় সবচেয়ে বেশি আসে) &nbsp;•&nbsp;
      <b>Tier B</b> = মাঝারি গুরুত্ব (বোর্ড ও ভালো স্কুলের পছন্দের টপিক) &nbsp;•&nbsp;
      <b>Tier C</b> = মৌলিক ভিত্তি (পরের টাইপ বোঝার জন্য দরকারি)।<br>
      বোর্ড প্রশ্ন (×3) + শীর্ষ স্কুল ও ক্যাডেট প্রশ্ন (×2) + মূল বইয়ের গুরুত্ব (×2) + গাইড ও অনলাইন প্রশ্নব্যাংক (×1)।
    </div>
    </div>""")

    # Motivational strip — clean, without "অনুশীলনের উত্তর এই শিটে নেই..."
    if not is_teacher:
        parts.append('<div class="motive">“অঙ্ক মুখস্থ করার দরকার নেই—প্রতিটি লাইন কীভাবে এলো একবার বুঝে নিলে পুরো অধ্যায়টাই সহজ হয়ে যাবে।”</div>')
    else:
        parts.append('<div class="motive">শিক্ষকের মূল সমাধানপত্র — প্রতিটি সৃজনশীল প্রশ্নের পূর্ণাঙ্গ ধাপে ধাপে সমাধান এবং MCQ দ্রুত সমাধানের কৌশল এখানে যুক্ত আছে।</div>')

    parts.append('<div class="two-col">')

    for t in data["types"]:
        tutor_qr = qr_data_uri(t.get("tutor_qr_url", ""))
        prereq = t.get("prerequisite_bridge", {})
        prereq_qr = qr_data_uri(prereq.get("qr_url", "")) if prereq else ""

        parts.append(f"""
        <div class="type-header">
          <div>
            <h2>{esc(t['code'])}: {esc(t['title_bn'])}</h2>
            <div class="type-meta">
              <span class="pill">{esc(t['tier'])}</span>
              <span>পরীক্ষায় গুরুত্ব: মান {t['weighted_score']}</span>
              <span>• {esc(t['tutor_credit_bn'])}</span>
            </div>
          </div>
          {'<div class="qr-mini"><img src="' + tutor_qr + '" alt="Tutor QR"><div class="qr-label">ভিডিও ক্লাস</div></div>' if tutor_qr else ''}
        </div>
        """)

        if not is_teacher:
            if prereq:
                parts.append(f"""
                <div class="bridge-strip">
                  <div><b>আগের শ্রেণির বেসিক ঝালাই করো:</b><br>{esc(prereq['label_bn'])}</div>
                  {'<div class="bridge-qr-wrap"><img src="' + prereq_qr + '" alt="Prereq QR"><div class="qr-label">স্ক্যান করো</div></div>' if prereq_qr else ''}
                </div>""")

            parts.append('<div class="box">')
            parts.append(f'<div class="box-title"><span>মিনি কনসেপ্ট ও চেনার উপায়</span>{DOODLE_BULB}</div>')
            parts.append(f'<div class="concept-line"><b>চেনার উপায়:</b> {safe_rich(t["trigger_clue_bn"])}</div>')
            for b in t["concept_bullets_bn"]:
                parts.append(f'<div class="concept-line">• {safe_rich(b)}</div>')
            parts.append('</div>')

            # Model Problem — NO "কোনো ধাপ বাদ নেই" pill!
            mp = t["model_problem"]
            parts.append('<div class="box model-box">')
            parts.append('<div class="box-title"><span>দেখে শেখো (পূর্ণাঙ্গ ভেঙে দেখানো উদাহরণ)</span></div>')
            parts.append(f'<div class="concept-line" style="margin-bottom:4px;"><b>প্রশ্ন:</b> {safe_rich(mp["question_bn"])}</div>')
            for idx, st in enumerate(mp["steps"], 1):
                parts.append(f"""
                <div class="model-step">
                  <div class="step-math"><b>{idx}.</b> {safe_rich(st['math_bn'])}</div>
                  <div class="step-why"><b>কীভাবে আসলো:</b> {clean_rule(st['rule_bn'])}</div>
                </div>""")
            parts.append(f'<div class="concept-line" style="margin-top:3px;"><b>উত্তর:</b> {safe_rich(mp["answer_bn"])}</div>')
            parts.append('</div>')

            hb = t["half_solved_bridge"]
            parts.append('<div class="box dashed">')
            parts.append('<div class="box-title"><span>হাত ধরে করো (অর্ধ-সমাধানকৃত ব্রিজ অংক)</span><span class="pill">নিজে শেষ করো</span></div>')
            parts.append(f'<div class="concept-line"><b>প্রশ্ন:</b> {safe_rich(hb["question_bn"])}</div>')
            parts.append(f'<div class="concept-line"><b>শুরুর ধাপ:</b> {safe_rich(hb["starter_bn"])}</div>')
            parts.append('<div class="workspace">' + '<div class="wline"></div>' * hb.get("workspace_lines", 3) + '</div>')
            parts.append('</div>')

            parts.append(f'<div class="box trap"><div class="box-title"><span>সতর্কতা বক্স (যেখানে বেশি ভুল হয়)</span>{DOODLE_STAR}</div><div class="concept-line">{safe_rich(t["trap_alert_bn"])}</div></div>')
        else:
            hb = t["half_solved_bridge"]
            parts.append(f'<div class="box dashed"><div class="box-title"><span>হাত ধরে করো — সমাধান</span></div><div class="concept-line"><b>প্রশ্ন:</b> {safe_rich(hb["question_bn"])}</div><div class="ans-box"><b>সমাধান:</b> {safe_rich(hb["teacher_solution_bn"])}</div></div>')

        mcqs = t.get("mcqs", [])
        if mcqs:
            parts.append(f'<div class="sec-label">বহুনির্বাচনি প্রশ্ন (MCQ) — {len(mcqs)}টি</div>')
            for q in mcqs:
                diff_bn = DIFF_LABELS.get(q["difficulty"], q["difficulty"])
                parts.append('<div class="q-item">')
                parts.append(f'<div class="q-head"><div class="q-text">{"" if is_teacher else "☐ "}<b>{esc(q["id"])}.</b> {safe_rich(q["stem_bn"])}</div><div class="q-tags"><span class="pill">{diff_bn}</span><span>{esc(q.get("time_target","45s"))}</span></div></div>')
                parts.append('<div class="opts">')
                for k in ("ক", "খ", "গ", "ঘ"):
                    mark = " ✓" if (is_teacher and q["correct_option"] == k) else ""
                    style = 'font-weight:700;text-decoration:underline;' if (is_teacher and q["correct_option"] == k) else ''
                    parts.append(f'<div style="{style}">({k}) {safe_rich(q["options"][k])}{mark}</div>')
                parts.append('</div>')
                if not is_teacher and q.get("hint_bn") and q["difficulty"] == "hard":
                    parts.append(f'<div class="hint">হিন্ট: {safe_rich(q["hint_bn"])}</div>')
                if is_teacher:
                    parts.append(f'<div class="ans-box"><b>সঠিক উত্তর: ({q["correct_option"]})</b> — {safe_rich(q["teacher_solution_bn"])}<div class="elim"><b>অপশন বাদ দেওয়ার কৌশল:</b> {safe_rich(q["elimination_trick_bn"])}</div></div>')
                parts.append('</div>')

        shorts = t.get("short_questions", [])
        if shorts:
            parts.append(f'<div class="sec-label">সংক্ষিপ্ত প্রশ্ন (SQ) — {len(shorts)}টি</div>')
            for q in shorts:
                diff_bn = DIFF_LABELS.get(q["difficulty"], q["difficulty"])
                parts.append('<div class="q-item">')
                parts.append(f'<div class="q-head"><div class="q-text">{"" if is_teacher else "☐ "}<b>{esc(q["id"])}.</b> {safe_rich(q["question_bn"])}</div><div class="q-tags"><span class="pill">{diff_bn}</span><span>{esc(q.get("time_target","3m"))}</span></div></div>')
                if not is_teacher:
                    if q.get("hint_bn") and q["difficulty"] == "hard":
                        parts.append(f'<div class="hint">হিন্ট: {safe_rich(q["hint_bn"])}</div>')
                    lines = q.get("workspace_lines", 2)
                    if lines > 0:
                        parts.append('<div class="workspace">' + '<div class="wline"></div>' * lines + '</div>')
                else:
                    parts.append(f'<div class="ans-box"><b>সমাধান:</b> {safe_rich(q["teacher_solution_bn"])}</div>')
                parts.append('</div>')

        cqs = t.get("cqs", [])
        if cqs:
            parts.append(f'<div class="sec-label">সৃজনশীল প্রশ্ন (CQ) — {len(cqs)}টি</div>')
            for q in cqs:
                diff_bn = DIFF_LABELS.get(q["difficulty"], q["difficulty"])
                parts.append('<div class="cq-box">')
                parts.append(f'<div class="q-head"><div class="q-text">{"" if is_teacher else "☐ "}<b>{esc(q["id"])}. উদ্দীপক:</b> {safe_rich(q["stem_bn"])}</div><div class="q-tags"><span class="pill">{diff_bn}</span><span>{esc(q.get("time_target","18m"))}</span></div></div>')
                for p_item in q["parts"]:
                    parts.append(f'<div class="cq-part"><b>({p_item["label"]})</b> {safe_rich(p_item["question_bn"])} <span style="font-size:6.2pt;color:#444;">[{p_item["marks"]}]</span>')
                    if is_teacher:
                        parts.append(f'<div class="ans-box">{safe_rich(p_item["teacher_solution_bn"])}</div>')
                    parts.append('</div>')
                if not is_teacher and q.get("hint_bn"):
                    parts.append(f'<div class="hint">হিন্ট: {safe_rich(q["hint_bn"])}</div>')
                parts.append('</div>')

        if not is_teacher and t.get("motivation_bn"):
            parts.append(f'<div class="motive">{DOODLE_STAR} {esc(t["motivation_bn"])}</div>')

    # Chapter Mixed Challenge Set — STRICTLY NO HINTS!
    mixed = data.get("mixed_challenge", {})
    if mixed:
        parts.append(f'<div class="type-header"><div><h2>{esc(mixed["title_bn"])}</h2><div class="type-meta"><span class="pill">মিক্সড টেস্ট</span><span>সব টাইপ মিশিয়ে পরীক্ষার প্রস্তুতি (কোনো হিন্ট নেই)</span></div></div>{DOODLE_COMPASS}</div>')
        for q in mixed.get("mcqs", []):
            diff_bn = DIFF_LABELS.get(q["difficulty"], q["difficulty"])
            parts.append(f'<div class="q-item"><div class="q-head"><div class="q-text">{"" if is_teacher else "☐ "}<b>{esc(q["id"])}.</b> {safe_rich(q["stem_bn"])}</div><div class="q-tags"><span class="pill">{diff_bn}</span></div></div>')
            parts.append('<div class="opts">')
            for k in ("ক", "খ", "গ", "ঘ"):
                mark = " ✓" if (is_teacher and q["correct_option"] == k) else ""
                style = 'font-weight:700;text-decoration:underline;' if (is_teacher and q["correct_option"] == k) else ''
                parts.append(f'<div style="{style}">({k}) {safe_rich(q["options"][k])}{mark}</div>')
            parts.append('</div>')
            if is_teacher:
                parts.append(f'<div class="ans-box"><b>সঠিক উত্তর: ({q["correct_option"]})</b> — {safe_rich(q["teacher_solution_bn"])}<div class="elim"><b>অপশন বাদ দেওয়ার কৌশল:</b> {safe_rich(q["elimination_trick_bn"])}</div></div>')
            parts.append('</div>')
        for q in mixed.get("cqs", []):
            diff_bn = DIFF_LABELS.get(q["difficulty"], q["difficulty"])
            parts.append(f'<div class="cq-box"><div class="q-head"><div class="q-text">{"" if is_teacher else "☐ "}<b>{esc(q["id"])}. উদ্দীপক:</b> {safe_rich(q["stem_bn"])}</div><div class="q-tags"><span class="pill">{diff_bn}</span></div></div>')
            for p_item in q["parts"]:
                parts.append(f'<div class="cq-part"><b>({p_item["label"]})</b> {safe_rich(p_item["question_bn"])} <span style="font-size:6.2pt;color:#444;">[{p_item["marks"]}]</span>')
                if is_teacher:
                    parts.append(f'<div class="ans-box">{safe_rich(p_item["teacher_solution_bn"])}</div>')
                parts.append('</div>')
            parts.append('</div>')

    # Self-Diagnostic & Mistake Decoder (Student Sheet only!)
    if not is_teacher:
        parts.append("""
        <div class="box" style="margin-top:6px;">
          <div class="box-title"><span>আমার দুর্বলতা ট্র্যাকার (নিজেকে যাচাই করো)</span>""" + DOODLE_BULB + """</div>
          <table class="diag-table">
            <thead>
              <tr>
                <th>টাইপ</th>
                <th>✓ নিজেই</th>
                <th>~ হিন্টে</th>
                <th>✗ আটকেছি</th>
                <th>ভুলের কারণ</th>
                <th>রিভিশন 1</th>
                <th>রিভিশন 2</th>
              </tr>
            </thead>
            <tbody>
        """)
        for t in data["types"]:
            parts.append(f'<tr><td><b>{esc(t["code"])}</b></td><td>☐</td><td>☐</td><td>☐</td><td style="font-size:5.9pt;">সূত্র / চিহ্ন / প্রশ্ন / সময়</td><td>___/___</td><td>___/___</td></tr>')
        parts.append("""
            </tbody>
          </table>
          <div style="font-size:6.5pt;margin-top:3px;"><b>ভুলের কোড:</b> (ক) সূত্র মনে ছিল না &nbsp; (খ) চিহ্ন/হিসাব ভুল &nbsp; (গ) প্রশ্ন বুঝতে ভুল &nbsp; (ঘ) সময় কম</div>
          <div style="font-size:6.8pt;margin-top:5px;border-top:0.6pt dashed #777;padding-top:3px;"><b>শিক্ষকের মন্তব্য:</b> _________________________________________________ &nbsp; <b>স্বাক্ষর:</b> ___________</div>
        </div>
        """)

    # Footer box (includes DEC full address in DEC edition!)
    dec_footer_line = (
        f'<b>{DEC_NAME_EN}</b> • ঠিকানা: {DEC_ADDRESS_BN}<br>'
        if is_dec
        else ""
    )
    parts.append(f"""
    <div class="gh-footer-box">
      <div>
        {dec_footer_line}
        <b>পরবর্তী যে অধ্যায়গুলোতে এই অধ্যায়টি কাজে লাগবে:</b>
        অধ্যায় 2: সেট ও ফাংশন • অধ্যায় 3: বীজগণিতীয় রাশি • অধ্যায় 4: সূচক ও লগারিদম • অধ্যায় 13: সসীম ধারা • উচ্চতর গণিত অধ্যায় 1।<br>
        <b>প্রস্তুতকারক:</b> {esc(author_name)} ({esc(author_phone)}) &nbsp;•&nbsp; <b>লাইসেন্স:</b> MIT Open Education Resource<br>
        <b>নতুন উৎস বা নতুন নিয়ম সংযোজন করে সহযোগিতা করুন।</b>
      </div>
      {'<div class="gh-footer-qr"><img src="' + gh_qr + '" alt="GitHub QR"><div class="qr-label">GitHub স্ক্যান</div></div>' if gh_qr else ''}
    </div>
    """)

    parts.append('</div>')  # close two-col
    parts.append('</div>')  # close page-content

    parts.append("""
<script>
document.addEventListener("DOMContentLoaded", function() {
  renderMathInElement(document.body, {
    delimiters: [
      {left: "$$", right: "$$", display: true},
      {left: "$", right: "$", display: false}
    ],
    throwOnError: false
  });
});
</script>
</body></html>
""")
    # Final global guarantee: ZERO Bengali digits anywhere in the entire HTML output!
    # (Skip CSS/data URIs? Data URIs are base64 ASCII, so translating Bengali digits ONLY affects Bengali text!)
    return bn_to_en_digits("\n".join(parts))

def build_pdf(html_str: str, pdf_path: Path):
    html_file = pdf_path.with_suffix(".html")
    html_file.write_text(html_str, encoding="utf-8")
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        page = browser.new_page()
        page.goto(f"file://{html_file.resolve()}", wait_until="networkidle")
        page.wait_for_timeout(800)
        page.pdf(path=str(pdf_path), format="A4", print_background=True, prefer_css_page_size=True)
        browser.close()
    html_file.unlink(missing_ok=True)
    print(f"Built {pdf_path} ({pdf_path.stat().st_size:,} bytes)")

def main():
    if not CONTENT_PATH.exists():
        print(f"Missing {CONTENT_PATH}", file=sys.stderr)
        sys.exit(1)
    data = json.loads(CONTENT_PATH.read_text(encoding="utf-8"))

    # 1. Normal (Open MIT / GitHub) Editions
    build_pdf(render_edition(data, "student", "normal"), OUT_DIR / "Class09_Ch01_RealNumbers_Student_Practice.pdf")
    build_pdf(render_edition(data, "teacher", "normal"), OUT_DIR / "Class09_Ch01_RealNumbers_Teacher_Master.pdf")

    # 2. Different Education Center (DEC / Private Drive) Watermarked Editions
    build_pdf(render_edition(data, "student", "dec"), DEC_OUT_DIR / "DEC_Class09_Ch01_RealNumbers_Student_Practice.pdf")
    build_pdf(render_edition(data, "teacher", "dec"), DEC_OUT_DIR / "DEC_Class09_Ch01_RealNumbers_Teacher_Master.pdf")

if __name__ == "__main__":
    main()
