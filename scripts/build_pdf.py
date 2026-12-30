#!/usr/bin/env python3
"""
build_pdf.py
Renders ink-saving, page-saving A4 duplex 2-column vertical-split B&W photocopy-friendly
HTML + KaTeX + Playwright PDFs for BOTH:
  1. Student Practice Edition (NO independent practice answers!)
  2. Teacher Master Edition (Full step-by-step solutions + MCQ Option Elimination Tricks!)

Features:
- A4 duplex-safe margins (@page :left / :right mirror gutters)
- Crisp 2-column vertical layout with center divider line (column-rule)
- Pure white background, thin borders/dashed boxes (zero heavy toner fills)
- Fun study-themed stroke-only SVG doodles (pencil, pen, ruler, compass, bulb, star)
- Real embedded QR codes (Google Drive prerequisite mini-notes + YouTube tutor links)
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
OUT_DIR.mkdir(parents=True, exist_ok=True)

# Cache QR data URIs so identical URLs generate once
_QR_CACHE = {}

def qr_data_uri(url: str) -> str:
    if not url:
        return ""
    if url in _QR_CACHE:
        return _QR_CACHE[url]
    qr = qrcode.QRCode(version=1, error_correction=qrcode.constants.ERROR_CORRECT_L, box_size=4, border=1)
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

CSS = f"""
@page {{
  size: A4 portrait;
  margin: 10mm 9mm 10mm 9mm;
  @bottom-left {{
    content: "NCTB গণিত মাস্টারি • নবম শ্রেণি অধ্যায় ১ (বাস্তব সংখ্যা)";
    font-family: 'Noto Sans Bengali', sans-serif;
    font-size: 7pt;
    color: #555;
  }}
  @bottom-right {{
    content: "পৃষ্ঠা " counter(page) " / " counter(pages);
    font-family: 'Noto Sans Bengali', sans-serif;
    font-size: 7.2pt;
    color: #333;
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
  font-size: 7.8pt;
  line-height: 1.42;
  color: #111;
  background: #fff;
  margin: 0;
  padding: 0;
}}
.cover-banner {{
  border: 1.4pt solid #111;
  border-radius: 5px;
  padding: 7px 11px;
  margin-bottom: 7px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  page-break-inside: avoid;
}}
.cover-left {{ flex: 1; }}
.badge-row {{
  font-size: 6.8pt;
  font-weight: 700;
  letter-spacing: 0.25px;
  color: #222;
  margin-bottom: 2px;
  display: flex;
  align-items: center;
  gap: 5px;
  flex-wrap: wrap;
}}
.pill {{
  border: 0.8pt solid #222;
  border-radius: 3px;
  padding: 0.5px 4px;
  font-size: 6.5pt;
  font-weight: 700;
  background: #fff;
}}
.pill.dash {{ border-style: dashed; }}
h1.doc-title {{
  font-size: 13pt;
  margin: 1px 0 2px;
  line-height: 1.25;
}}
.doc-sub {{
  font-size: 7.4pt;
  color: #333;
  margin: 0;
}}
.cover-right {{
  display: flex;
  flex-direction: column;
  align-items: flex-end;
  gap: 3px;
  padding-left: 8px;
}}
.meta-strip {{
  display: flex;
  gap: 6px;
  flex-wrap: wrap;
  border: 0.8pt dashed #666;
  border-radius: 4px;
  padding: 4px 8px;
  margin-bottom: 7px;
  font-size: 7pt;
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
  padding: 4px 7px;
  margin: 7px 0 4px;
  break-inside: avoid;
  break-after: avoid;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 4px;
}}
.type-header h2 {{
  font-size: 8.9pt;
  margin: 0;
  line-height: 1.25;
}}
.type-meta {{
  font-size: 6.3pt;
  color: #333;
  display: flex;
  align-items: center;
  gap: 4px;
  margin-top: 1px;
}}
.qr-mini {{
  display: flex;
  align-items: center;
  gap: 3px;
  flex-shrink: 0;
  text-align: center;
}}
.qr-mini img {{
  width: 28px;
  height: 28px;
  border: 0.6pt solid #888;
  padding: 1px;
  background: #fff;
}}
.qr-label {{
  font-size: 5.5pt;
  line-height: 1.1;
  color: #222;
  max-width: 42px;
}}
.box {{
  border: 0.8pt solid #444;
  border-radius: 3.5px;
  padding: 4px 6px;
  margin-bottom: 4.5px;
  break-inside: avoid;
}}
.box.dashed {{ border-style: dashed; border-color: #555; }}
.box.trap {{ border: 0.9pt double #222; }}
.box-title {{
  font-size: 7.4pt;
  font-weight: 700;
  margin: 0 0 2px;
  padding-bottom: 1.5px;
  border-bottom: 0.5pt dotted #888;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 4px;
}}
.concept-line {{ margin: 1.5px 0; }}
.bridge-strip {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 4px;
  border: 0.7pt dashed #666;
  border-radius: 3px;
  padding: 2.5px 5px;
  margin-bottom: 4px;
  font-size: 6.7pt;
  break-inside: avoid;
}}
.bridge-strip img {{
  width: 24px;
  height: 24px;
  border: 0.5pt solid #888;
  padding: 0.5px;
  background: #fff;
  flex-shrink: 0;
}}
.model-step {{
  display: grid;
  grid-template-columns: 54% 46%;
  gap: 4px;
  padding: 2px 0;
  border-bottom: 0.4pt dotted #bbb;
  font-size: 7.1pt;
  align-items: start;
}}
.model-step:last-child {{ border-bottom: none; }}
.step-math {{ padding-right: 3px; border-right: 0.6pt solid #aaa; }}
.step-why {{ font-size: 6.5pt; color: #222; line-height: 1.3; }}
.step-why b {{ font-weight: 700; }}
.workspace {{
  margin-top: 3px;
  border-top: 0.5pt dashed #888;
}}
.wline {{
  height: 11px;
  border-bottom: 0.45pt dotted #aaa;
}}
.sec-label {{
  font-size: 7.2pt;
  font-weight: 700;
  border-left: 2.2pt solid #222;
  padding-left: 4px;
  margin: 4.5px 0 2.5px;
  break-after: avoid;
}}
.q-item {{
  margin-bottom: 3.5px;
  padding-bottom: 2.5px;
  border-bottom: 0.4pt dotted #ccc;
  break-inside: avoid;
  font-size: 7.3pt;
}}
.q-item:last-child {{ border-bottom: none; }}
.q-head {{
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 3px;
}}
.q-text {{ flex: 1; }}
.q-tags {{
  font-size: 5.9pt;
  color: #333;
  white-space: nowrap;
  display: flex;
  gap: 2px;
  align-items: center;
}}
.opts {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1px 6px;
  margin: 1.5px 0 0 11px;
  font-size: 7pt;
}}
.hint {{
  font-size: 6.4pt;
  color: #333;
  margin: 1px 0 0 11px;
  font-style: italic;
}}
.ans-box {{
  border-left: 1.6pt solid #333;
  padding: 2px 5px;
  margin: 2px 0 0 8px;
  font-size: 6.9pt;
  color: #111;
}}
.elim {{
  font-size: 6.4pt;
  color: #222;
  margin-top: 1px;
}}
.cq-box {{
  border: 0.75pt solid #555;
  border-radius: 3px;
  padding: 3.5px 5.5px;
  margin-bottom: 4px;
  break-inside: avoid;
  font-size: 7.1pt;
}}
.cq-part {{ margin: 1.5px 0 1.5px 6px; }}
.diag-table {{
  width: 100%;
  border-collapse: collapse;
  font-size: 6.6pt;
  margin: 3px 0;
}}
.diag-table th, .diag-table td {{
  border: 0.6pt solid #444;
  padding: 2.5px 3px;
  text-align: center;
}}
.diag-table td:first-child {{ text-align: left; }}
.span-all {{
  column-span: all;
}}
.motive {{
  font-size: 6.6pt;
  font-style: italic;
  color: #333;
  text-align: center;
  border-top: 0.6pt dashed #999;
  border-bottom: 0.6pt dashed #999;
  padding: 2px 6px;
  margin: 5px 0;
  break-inside: avoid;
}}
.katex {{ font-size: 0.96em; }}
.katex-display {{ margin: 0.2em 0; }}
.doodle {{ vertical-align: middle; opacity: 0.85; }}
.tutor-box {{
  font-size: 6.8pt;
  display: grid;
  grid-template-columns: 1fr 1fr 1fr;
  gap: 5px;
  margin-bottom: 6px;
}}
.tutor-card {{
  border: 0.7pt dashed #666;
  border-radius: 4px;
  padding: 3px 5px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 4px;
}}
.tutor-card img {{ width: 26px; height: 26px; border: 0.5pt solid #888; }}
.toc-grid {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 2px 10px;
  font-size: 6.8pt;
}}
.toc-row {{
  display: flex;
  justify-content: space-between;
  border-bottom: 0.4pt dotted #bbb;
  padding: 1px 0;
}}
"""

def esc(s: str) -> str:
    return html.escape(str(s), quote=True)

def safe_rich(s: str) -> str:
    """Escape raw < and > (e.g. inside LaTeX $2<x<3$) while preserving simple formatting tags."""
    out = str(s)
    # Protect allowed tags temporarily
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

def render_edition(data: dict, mode: str) -> str:
    is_teacher = (mode == "teacher")
    edition_label = "TEACHER MASTER EDITION (পূর্ণাঙ্গ উত্তর ও সমাধান)" if is_teacher else "STUDENT PRACTICE EDITION (স্বয়ংসম্পূর্ণ প্র্যাকটিস শিট)"
    subtitle = (
        "শিক্ষকের জন্য মাস্টার উত্তরমালা: প্রতিটি প্রশ্নের ধাপে ধাপে সমাধান, MCQ অপশন এলিমিনেশন ট্রিক ও নম্বর বণ্টন নোট"
        if is_teacher
        else "লেকচার ছাড়াই প্রথমবার দেখে শেখা + সরাসরি প্র্যাকটিস • কালি ও পৃষ্ঠা সাশ্রয়ী ২-কলাম ডুপ্লেক্স সংস্করণ"
    )

    parts = [f"""<!DOCTYPE html>
<html lang="bn">
<head>
<meta charset="utf-8">
<title>{esc(data['chapter_title_bn'])} - {edition_label}</title>
<link rel="stylesheet" href="file://{KATEX_DIST}/katex.min.css">
<script src="file://{KATEX_DIST}/katex.min.js"></script>
<script src="file://{KATEX_DIST}/contrib/auto-render.min.js"></script>
<style>{CSS}</style>
</head>
<body>
<div class="cover-banner">
  <div class="cover-left">
    <div class="badge-row">
      <span class="pill">NCTB MATH MASTERY</span>
      <span class="pill dash">{esc(data['class_label_bn'])}</span>
      <span class="pill">{'TEACHER' if is_teacher else 'STUDENT'}</span>
      {DOODLE_STAR} {DOODLE_PENCIL} {DOODLE_RULER}
    </div>
    <h1 class="doc-title">{esc(data['chapter_title_bn'])}</h1>
    <p class="doc-sub">{esc(subtitle)}</p>
  </div>
  <div class="cover-right">
    {DOODLE_COMPASS}
    <div style="font-size:6.2pt;color:#333;">{esc(data['edition_code'])}</div>
  </div>
</div>

<div class="meta-strip">
  <span>{DOODLE_PEN} <b>নাম:</b> _______________________</span>
  <span><b>রোল:</b> _______</span>
  <span><b>শুরু:</b> ___/___/___</span>
  <span><b>শেষ:</b> ___/___/___</span>
  <span><b>লক্ষ্য:</b> ৮০%+ {DOODLE_STAR}</span>
</div>
"""]

    # Tutor strip with real QR codes
    parts.append('<div class="tutor-box">')
    for tutor in data.get("selected_tutors", []):
        qr_img = qr_data_uri(tutor.get("qr_url", ""))
        parts.append(f"""
        <div class="tutor-card">
          <div>
            <b>{esc(tutor['name_bn'])}</b><br>
            <span style="font-size:6pt;color:#333;">{esc(tutor['role_bn'])}</span>
          </div>
          {'<img src="' + qr_img + '" alt="QR">' if qr_img else ''}
        </div>""")
    parts.append('</div>')

    # Compact Type & Tier Map
    parts.append('<div class="box" style="margin-bottom:6px;"><div class="box-title"><span>অধ্যায় রোডম্যাপ (Weighted Frequency Score ভিত্তিক ৮টি মূল টাইপ)</span>' + DOODLE_BULB + '</div><div class="toc-grid">')
    for t in data["types"]:
        parts.append(f'<div class="toc-row"><span><b>{esc(t["code"])}:</b> {esc(t["title_bn"])}</span><span><span class="pill">{esc(t["tier"])}</span> স্কোর {t["weighted_score"]}</span></div>')
    parts.append('</div></div>')

    if not is_teacher:
        parts.append('<div class="motive">“গণিত মুখস্থ করার বিষয় নয়—প্রতিটি লাইন কীভাবে আসলো বুঝলেই অর্ধেক ভয় শেষ!” • এই শিটে অনুশীলনের উত্তর নেই; শেষ করে শিক্ষকের মাস্টার শিট দিয়ে মিলিয়ে নাও।</div>')
    else:
        parts.append('<div class="motive">গোপনীয় — শুধুমাত্র শিক্ষক/অভিভাবকের যাচাইয়ের জন্য। প্রতিটি MCQ-এর সাথে দ্রুত অপশন বাদ দেওয়ার ট্রিক যুক্ত আছে।</div>')

    # Main 2-column vertical-split body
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
              <span>বোর্ড গুরুত্ব স্কোর: {t['weighted_score']}</span>
              <span>• {esc(t['tutor_credit_bn'])}</span>
            </div>
          </div>
          {'<div class="qr-mini"><div class="qr-label">টিউটর<br>ভিডিও</div><img src="' + tutor_qr + '" alt="Tutor QR"></div>' if tutor_qr else ''}
        </div>
        """)

        if not is_teacher:
            # Prerequisite bridge strip (Drive QR)
            if prereq:
                parts.append(f"""
                <div class="bridge-strip">
                  <div><b>বেসিক ভুলে গেলে (স্ক্যান করো):</b> {esc(prereq['label_bn'])}</div>
                  {'<img src="' + prereq_qr + '" alt="Prereq QR">' if prereq_qr else ''}
                </div>""")

            # Mini concept strip
            parts.append('<div class="box">')
            parts.append(f'<div class="box-title"><span>মিনি কনসেপ্ট ও চেনার উপায়</span>{DOODLE_BULB}</div>')
            parts.append(f'<div class="concept-line"><b>চেনার উপায়:</b> {safe_rich(t["trigger_clue_bn"])}</div>')
            for b in t["concept_bullets_bn"]:
                parts.append(f'<div class="concept-line">• {safe_rich(b)}</div>')
            parts.append('</div>')

            # Annotated Model Problem (zero skipped steps!)
            mp = t["model_problem"]
            parts.append('<div class="box">')
            parts.append(f'<div class="box-title"><span>দেখে শেখো (পূর্ণাঙ্গ ভেঙে দেখানো উদাহরণ)</span><span class="pill dash">কোনো ধাপ বাদ নেই</span></div>')
            parts.append(f'<div class="concept-line" style="margin-bottom:3px;"><b>প্রশ্ন:</b> {safe_rich(mp["question_bn"])}</div>')
            for idx, st in enumerate(mp["steps"], 1):
                parts.append(f"""
                <div class="model-step">
                  <div class="step-math"><b>{idx}.</b> {safe_rich(st['math_bn'])}</div>
                  <div class="step-why"><b>কীভাবে আসলো:</b> {clean_rule(st['rule_bn'])}</div>
                </div>""")
            parts.append(f'<div class="concept-line" style="margin-top:2px;"><b>উত্তর:</b> {safe_rich(mp["answer_bn"])}</div>')
            parts.append('</div>')

            # Half-Solved Bridge Problem
            hb = t["half_solved_bridge"]
            parts.append('<div class="box dashed">')
            parts.append('<div class="box-title"><span>হাত ধরে করো (অর্ধ-সমাধানকৃত ব্রিজ অংক)</span><span class="pill">নিজে শেষ করো</span></div>')
            parts.append(f'<div class="concept-line"><b>প্রশ্ন:</b> {safe_rich(hb["question_bn"])}</div>')
            parts.append(f'<div class="concept-line"><b>শুরুর ধাপ:</b> {safe_rich(hb["starter_bn"])}</div>')
            parts.append('<div class="workspace">' + '<div class="wline"></div>' * hb.get("workspace_lines", 3) + '</div>')
            parts.append('</div>')

            # Trap Alert
            parts.append(f'<div class="box trap"><div class="box-title"><span>সতর্কতা বক্স (যেখানে বেশি ভুল হয়)</span>{DOODLE_STAR}</div><div class="concept-line">{safe_rich(t["trap_alert_bn"])}</div></div>')
        else:
            # In Teacher Edition, show Half-Solved Bridge final solution right at top of Type
            hb = t["half_solved_bridge"]
            parts.append(f'<div class="box dashed"><div class="box-title"><span>হাত ধরে করো — সমাধান</span></div><div class="concept-line"><b>প্রশ্ন:</b> {safe_rich(hb["question_bn"])}</div><div class="ans-box"><b>সমাধান:</b> {safe_rich(hb["teacher_solution_bn"])}</div></div>')

        # MCQs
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
                    parts.append(f'<div class="ans-box"><b>সঠিক উত্তর: ({q["correct_option"]})</b> — {safe_rich(q["teacher_solution_bn"])}<div class="elim"><b>অপশন এলিমিনেশন ট্রিক:</b> {safe_rich(q["elimination_trick_bn"])}</div></div>')
                parts.append('</div>')

        # Short Questions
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

        # Creative Questions (CQ)
        cqs = t.get("cqs", [])
        if cqs:
            parts.append(f'<div class="sec-label">সৃজনশীল প্রশ্ন (CQ) — {len(cqs)}টি</div>')
            for q in cqs:
                diff_bn = DIFF_LABELS.get(q["difficulty"], q["difficulty"])
                parts.append('<div class="cq-box">')
                parts.append(f'<div class="q-head"><div class="q-text">{"" if is_teacher else "☐ "}<b>{esc(q["id"])}. উদ্দীপক:</b> {safe_rich(q["stem_bn"])}</div><div class="q-tags"><span class="pill">{diff_bn}</span><span>{esc(q.get("time_target","18m"))}</span></div></div>')
                for p_item in q["parts"]:
                    parts.append(f'<div class="cq-part"><b>({p_item["label"]})</b> {safe_rich(p_item["question_bn"])} <span style="font-size:6pt;color:#444;">[{p_item["marks"]}]</span></div>')
                    if is_teacher:
                        parts.append(f'<div class="ans-box">{safe_rich(p_item["teacher_solution_bn"])}</div>')
                if not is_teacher and q.get("hint_bn"):
                    parts.append(f'<div class="hint">হিন্ট: {safe_rich(q["hint_bn"])}</div>')
                parts.append('</div>')

        # Micro motivation after selected types
        if not is_teacher and t.get("motivation_bn"):
            parts.append(f'<div class="motive">{DOODLE_STAR} {esc(t["motivation_bn"])}</div>')

    # Chapter Mixed Challenge Set
    mixed = data.get("mixed_challenge", {})
    if mixed:
        parts.append(f'<div class="type-header"><div><h2>{esc(mixed["title_bn"])}</h2><div class="type-meta"><span class="pill">INTERLEAVED</span><span>একাধিক টাইপ মিশ্রিত পরীক্ষার প্রস্তুতি</span></div></div>{DOODLE_COMPASS}</div>')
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
                parts.append(f'<div class="ans-box"><b>সঠিক উত্তর: ({q["correct_option"]})</b> — {safe_rich(q["teacher_solution_bn"])}<div class="elim"><b>অপশন এলিমিনেশন ট্রিক:</b> {safe_rich(q["elimination_trick_bn"])}</div></div>')
            parts.append('</div>')
        for q in mixed.get("cqs", []):
            diff_bn = DIFF_LABELS.get(q["difficulty"], q["difficulty"])
            parts.append(f'<div class="cq-box"><div class="q-head"><div class="q-text">{"" if is_teacher else "☐ "}<b>{esc(q["id"])}. উদ্দীপক:</b> {safe_rich(q["stem_bn"])}</div><div class="q-tags"><span class="pill">{diff_bn}</span></div></div>')
            for p_item in q["parts"]:
                parts.append(f'<div class="cq-part"><b>({p_item["label"]})</b> {safe_rich(p_item["question_bn"])} <span style="font-size:6pt;color:#444;">[{p_item["marks"]}]</span></div>')
                if is_teacher:
                    parts.append(f'<div class="ans-box">{safe_rich(p_item["teacher_solution_bn"])}</div>')
            parts.append('</div>')

    # Self-Diagnostic & Mistake Decoder (Student Sheet only!)
    if not is_teacher:
        parts.append("""
        <div class="box" style="margin-top:6px;">
          <div class="box-title"><span>আমার দুর্বলতা ট্র্যাকার (Self-Diagnostic &amp; Mistake Decoder)</span>""" + DOODLE_BULB + """</div>
          <table class="diag-table">
            <thead>
              <tr>
                <th>টাইপ</th>
                <th>✓ নিজেই</th>
                <th>~ হিন্টে</th>
                <th>✗ আটকেছি</th>
                <th>ভুলের কারণ</th>
                <th>রিভিশন ১</th>
                <th>রিভিশন ২</th>
              </tr>
            </thead>
            <tbody>
        """)
        for t in data["types"]:
            parts.append(f'<tr><td><b>{esc(t["code"])}</b></td><td>☐</td><td>☐</td><td>☐</td><td style="font-size:5.7pt;">সূত্র / চিহ্ন / প্রশ্ন / সময়</td><td>___/___</td><td>___/___</td></tr>')
        parts.append("""
            </tbody>
          </table>
          <div style="font-size:6.4pt;margin-top:3px;"><b>ভুলের কোড:</b> (ক) সূত্র মনে ছিল না &nbsp; (খ) চিহ্ন/হিসাব ভুল &nbsp; (গ) প্রশ্ন বুঝতে ভুল &nbsp; (ঘ) সময় কম</div>
          <div style="font-size:6.7pt;margin-top:5px;border-top:0.6pt dashed #777;padding-top:3px;"><b>শিক্ষকের কুইক চেক নোট:</b> _________________________________________________ &nbsp; <b>স্বাক্ষর:</b> ___________</div>
        </div>
        """)

    # Footer attention summary strip (inside two-col to avoid orphan trailing page)
    parts.append("""
    <div class="box dashed" style="margin-top:5px;font-size:6.2pt;line-height:1.35;">
      <b>Cross-Chapter Attention সংযোগ:</b>
      অধ্যায় ২: সেট ও ফাংশন (0.85) • অধ্যায় ৩: বীজগণিতীয় রাশি (0.78) • অধ্যায় ৪: সূচক ও লগারিদম (0.81) • অধ্যায় ১৩: সসীম ধারা (0.62) • উচ্চতর গণিত অধ্যায় ১ (0.88)।
      <br><b>লাইসেন্স:</b> MIT Open Education Resource • GitHub: <code>spacepirate00001/nctb-math-mastery-notebooks</code>
    </div>
    """)

    # Close two-col
    parts.append('</div>')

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
    return "\n".join(parts)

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
    student_html = render_edition(data, "student")
    teacher_html = render_edition(data, "teacher")
    build_pdf(student_html, OUT_DIR / "Class09_Ch01_RealNumbers_Student_Practice.pdf")
    build_pdf(teacher_html, OUT_DIR / "Class09_Ch01_RealNumbers_Teacher_Master.pdf")

if __name__ == "__main__":
    main()
