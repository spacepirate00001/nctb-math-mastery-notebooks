#!/usr/bin/env python3
"""
build_pdf.py (v1.3)
Renders print-ready A4 duplex 2-column vertical-split B&W photocopy-friendly
HTML + KaTeX + Playwright PDFs for BOTH brand editions (normal & dec), now supporting:
  - --chapter-dir <path> (works for Class 6-10!)
  - --dry-run-html (validates HTML + visuals + zero Bengali digits in memory, writes NO PDFs!)
  - visual_block renderers:
      * tree_diagram (stroke-only B&W SVG hierarchy tree)
      * number_line (stroke-only B&W SVG number line with interval bounds & markers)
      * sqrt_division_grid (authentic Bangladeshi exam-notebook long-division sqrt grid)
      * repeating_column_grid (labeled 3-zone column table with carry/borrow arrows)
      * magic_square_grid (crisp n×n magic square grid for Class 8)
  - side_note_bn (টীকা) pills on hard proof steps
  - 1-page 'এক নজরে পুরো অধ্যায়' cheat_sheet at end of Student Edition
"""
import argparse
import base64
import html
import io
import json
import re
import sys
from pathlib import Path
import qrcode

REPO = Path("/home/antigravity/nctb-math-mastery-notebooks")
KATEX_DIST = REPO / "scripts/assets/katex/node_modules/katex/dist"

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

def qr_topic_label(url: str) -> str:
    m = re.search(r"[?&]t=(\d+)", str(url or ""))
    if m:
        sec = int(m.group(1))
        if sec > 0:
            h, rem = divmod(sec, 3600)
            mins, s = divmod(rem, 60)
            ts = f"{h}:{mins:02d}:{s:02d}" if h else f"{mins:02d}:{s:02d}"
            return f"▶ {ts} থেকে"
    return "▶ সরাসরি টপিক"

DOODLE_PENCIL = """<svg class="doodle" width="38" height="14" viewBox="0 0 60 22" fill="none" stroke="#333" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 11L13 5H52C54 5 56 7 56 11C56 15 54 17 52 17H13L4 11Z"/><path d="M13 5V17M47 5V17M4 11L8 9V13L4 11Z"/><path d="M13 9H47M13 13H47" stroke-width="0.7" stroke-dasharray="2 2"/></svg>"""
DOODLE_COMPASS = """<svg class="doodle" width="22" height="22" viewBox="0 0 32 32" fill="none" stroke="#333" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"><circle cx="16" cy="7" r="2.5"/><path d="M16 2V4.5M14.5 9L7 29M17.5 9L25 29M9.5 21H22.5"/><path d="M16 14V18" stroke-dasharray="1.5 1.5"/></svg>"""
DOODLE_RULER = """<svg class="doodle" width="44" height="14" viewBox="0 0 70 20" fill="none" stroke="#333" stroke-width="1.3" stroke-linecap="round"><rect x="2" y="3" width="66" height="14" rx="2"/><path d="M10 3V8M18 3V6M26 3V8M34 3V6M42 3V8M50 3V6M58 3V8"/></svg>"""
DOODLE_BULB = """<svg class="doodle" width="16" height="18" viewBox="0 0 24 28" fill="none" stroke="#333" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3A7 7 0 0 0 7 15c1 1.2 1.5 2.4 1.5 4h7c0-1.6.5-2.8 1.5-4A7 7 0 0 0 12 3Z"/><path d="M9 22h6M10 25h4M12 0v1.5M3 10H1M23 10h-2M5 4L3.8 2.8M19 4l1.2-1.2"/></svg>"""
DOODLE_STAR = """<svg class="doodle" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="#333" stroke-width="1.5" stroke-linejoin="round"><polygon points="12,2 15,9 22,9.5 16.5,14 18.2,21 12,17.2 5.8,21 7.5,14 2,9.5 9,9"/></svg>"""
DOODLE_PEN = """<svg class="doodle" width="28" height="14" viewBox="0 0 48 20" fill="none" stroke="#333" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"><path d="M4 10L14 4L42 7L45 10L42 13L14 16L4 10Z"/><path d="M14 4V16M39 7V13M4 10H10"/></svg>"""

DIFF_LABELS = {"easy": "সহজ", "medium": "মধ্যম", "hard": "কঠিন"}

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

def render_visual_block(vb: dict) -> str:
    """Render B&W photocopy-friendly visual diagrams / structured grids."""
    if not vb:
        return ""
    kind = vb.get("kind")
    title = esc(vb.get("title_bn", ""))
    caption = f'<div class="vis-cap">{safe_rich(vb["caption_bn"])}</div>' if vb.get("caption_bn") else ""

    if kind == "tree_diagram":
        # Generic crisp SVG or nested HTML flex tree (handles Bangla conjuncts natively & crisply!)
        root = vb.get("root", {})
        def render_node(node):
            lbl = safe_rich(node.get("label_bn", ""))
            sub = f'<div class="tn-sub">{safe_rich(node["sub_bn"])}</div>' if node.get("sub_bn") else ""
            children = node.get("children", [])
            if not children:
                return f'<div class="tn-leaf"><div class="tn-box">{lbl}{sub}</div></div>'
            kids_html = "".join(render_node(c) for c in children)
            return f'<div class="tn-wrap"><div class="tn-box tn-parent">{lbl}{sub}</div><div class="tn-stem"></div><div class="tn-kids">{kids_html}</div></div>'
        inner = render_node(root)
        return f'<div class="box vis-box"><div class="box-title"><span>{title}</span>{DOODLE_BULB}</div><div class="tree-root">{inner}</div>{caption}</div>'

    elif kind == "number_line":
        w, h = 340, 68
        pad = 26
        min_v = float(vb.get("min", 0))
        max_v = float(vb.get("max", 4))
        span = max(max_v - min_v, 1e-9)
        def x_of(val):
            return pad + ((float(val) - min_v) / span) * (w - 2 * pad)
        svg = [f'<svg class="nl-svg" viewBox="0 0 {w} {h}" width="100%" xmlns="http://www.w3.org/2000/svg">']
        # Highlight interval if provided
        if "highlight" in vb:
            x1 = x_of(vb["highlight"]["from"])
            x2 = x_of(vb["highlight"]["to"])
            svg.append(f'<line x1="{x1:.1f}" y1="34" x2="{x2:.1f}" y2="34" stroke="#222" stroke-width="4" stroke-opacity="0.22"/>')
            svg.append(f'<line x1="{x1:.1f}" y1="34" x2="{x2:.1f}" y2="34" stroke="#111" stroke-width="1.6" stroke-dasharray="3 2"/>')
        # Main axis + arrows
        svg.append(f'<line x1="10" y1="34" x2="{w-10}" y2="34" stroke="#111" stroke-width="1.3"/>')
        svg.append(f'<polygon points="{w-10},34 {w-17},30 {w-17},38" fill="#111"/>')
        svg.append(f'<polygon points="10,34 17,30 17,38" fill="#111"/>')
        for tk in vb.get("ticks", []):
            tx = x_of(tk["value"])
            svg.append(f'<line x1="{tx:.1f}" y1="29" x2="{tx:.1f}" y2="39" stroke="#111" stroke-width="1.1"/>')
            svg.append(f'<text x="{tx:.1f}" y="53" text-anchor="middle" font-size="9" font-family="Noto Sans Bengali, sans-serif" fill="#222">{esc(tk["label"])}</text>')
        for mk in vb.get("markers", []):
            mx = x_of(mk["value"])
            above = mk.get("pos", "above") == "above"
            ty = 15 if above else 63
            style = mk.get("style", "solid")
            fill = "#111" if style == "solid" else "#fff"
            svg.append(f'<circle cx="{mx:.1f}" cy="34" r="3.4" fill="{fill}" stroke="#111" stroke-width="1.3"/>')
            if above:
                svg.append(f'<line x1="{mx:.1f}" y1="20" x2="{mx:.1f}" y2="30" stroke="#444" stroke-width="0.8" stroke-dasharray="1.5 1.5"/>')
            svg.append(f'<text x="{mx:.1f}" y="{ty}" text-anchor="middle" font-size="8.6" font-weight="700" font-family="Noto Sans Bengali, sans-serif" fill="#111">{esc(mk["label"])}</text>')
        svg.append('</svg>')
        return f'<div class="box vis-box"><div class="box-title"><span>{title}</span>{DOODLE_RULER}</div>{"".join(svg)}{caption}</div>'

    elif kind == "sqrt_division_grid":
        grids = vb.get("grids", [vb] if "rows" in vb else [])
        cards = []
        for g in grids:
            gt = f'<div class="sub-vis-title">{safe_rich(g["label_bn"])}</div>' if g.get("label_bn") else ""
            rows_html = []
            for r in g.get("rows", []):
                left = esc(r.get("left", ""))
                mid = esc(r.get("mid", ""))
                right = esc(r.get("right", ""))
                note = f'<span class="sd-note">{safe_rich(r["note_bn"])}</span>' if r.get("note_bn") else ""
                cls = "sd-row sd-sub" if r.get("underline") else "sd-row"
                rows_html.append(f'<tr class="{cls}"><td class="sd-left">{left}</td><td class="sd-mid">{mid}</td><td class="sd-right">{right}{note}</td></tr>')
            res_line = f'<div class="sd-res"><b>ফলাফল:</b> {safe_rich(g["result_bn"])}</div>' if g.get("result_bn") else ""
            cards.append(f'{gt}<table class="sd-table">{"".join(rows_html)}</table>{res_line}')
        return f'<div class="box vis-box"><div class="box-title"><span>{title}</span>{DOODLE_PEN}</div>{"".join(cards)}{caption}</div>'

    elif kind == "repeating_column_grid":
        examples = vb.get("examples", [vb] if "rows" in vb else [])
        cards = []
        for ex in examples:
            et = f'<div class="sub-vis-title">{safe_rich(ex["label_bn"])}</div>' if ex.get("label_bn") else ""
            rows_html = []
            for r in ex.get("rows", []):
                tr_cls = "rc-res" if r.get("is_result") else ""
                rows_html.append(
                    f'<tr class="{tr_cls}">'
                    f'<td class="rc-op">{esc(r.get("op",""))}</td>'
                    f'<td class="rc-non">{esc(r.get("non_rep",""))}</td>'
                    f'<td class="rc-rep">{esc(r.get("rep",""))}</td>'
                    f'<td class="rc-ext">{esc(r.get("extra",""))}</td>'
                    f'</tr>'
                )
            arrow = f'<div class="rc-arrow">{safe_rich(ex["arrow_note_bn"])}</div>' if ex.get("arrow_note_bn") else ""
            cards.append(
                f'{et}<table class="rc-table">'
                f'<thead><tr><th></th><th>পূর্ণ ও অনাবৃত</th><th>আবৃত</th><th>অতিরিক্ত 2 ঘর</th></tr></thead>'
                f'<tbody>{"".join(rows_html)}</tbody></table>{arrow}'
            )
        return f'<div class="box vis-box"><div class="box-title"><span>{title}</span>{DOODLE_STAR}</div>{"".join(cards)}{caption}</div>'

    elif kind == "magic_square_grid":
        squares = vb.get("squares", [vb] if "matrix" in vb else [])
        cards = []
        for sq in squares:
            st = f'<div class="sub-vis-title">{safe_rich(sq["label_bn"])}</div>' if sq.get("label_bn") else ""
            rows_html = "".join(
                "<tr>" + "".join(f"<td>{esc(cell)}</td>" for cell in row) + "</tr>"
                for row in sq.get("matrix", [])
            )
            mc = f'<div class="sd-res"><b>ম্যাজিক সংখ্যা:</b> {safe_rich(sq["magic_note_bn"])}</div>' if sq.get("magic_note_bn") else ""
            cards.append(f'<div class="ms-card">{st}<table class="ms-table">{rows_html}</table>{mc}</div>')
        return f'<div class="box vis-box"><div class="box-title"><span>{title}</span>{DOODLE_COMPASS}</div><div class="ms-wrap">{"".join(cards)}</div>{caption}</div>'

    elif kind == "venn_diagram":
        w, h = 320, 140
        shade = vb.get("shade", "")
        pid = f"hatch_{abs(hash(title + shade)) % 100000}"
        cx1, cx2, cy, r = 128, 192, 74, 46
        la = esc(vb.get("label_a", "A"))
        lb = esc(vb.get("label_b", "B"))
        lu = esc(vb.get("label_u", "U"))
        only_a = esc(vb.get("only_a", ""))
        both = esc(vb.get("both", ""))
        only_b = esc(vb.get("only_b", ""))
        outside = esc(vb.get("outside", ""))
        svg = [
            f'<svg class="venn-svg" viewBox="0 0 {w} {h}" width="100%" xmlns="http://www.w3.org/2000/svg">',
            f'<defs><pattern id="{pid}" width="6" height="6" patternTransform="rotate(45 0 0)" patternUnits="userSpaceOnUse"><line x1="0" y1="0" x2="0" y2="6" stroke="#333" stroke-width="1.0" stroke-opacity="0.35"/></pattern>',
            f'<clipPath id="{pid}_ca"><circle cx="{cx1}" cy="{cy}" r="{r}"/></clipPath></defs>',
            f'<rect x="14" y="10" width="{w-28}" height="{h-20}" rx="4" fill="{"url(#"+pid+")" if shade=="complement" else "#fff"}" stroke="#111" stroke-width="1.3"/>',
            f'<text x="24" y="25" font-size="10" font-weight="700" font-family="Noto Sans Bengali, sans-serif" fill="#111">{lu}</text>',
        ]
        if shade == "union":
            svg.append(f'<circle cx="{cx1}" cy="{cy}" r="{r}" fill="url(#{pid})"/>')
            svg.append(f'<circle cx="{cx2}" cy="{cy}" r="{r}" fill="url(#{pid})"/>')
        elif shade == "intersection":
            svg.append(f'<circle cx="{cx2}" cy="{cy}" r="{r}" fill="url(#{pid})" clip-path="url(#{pid}_ca)"/>')
        elif shade == "diff_ab":
            svg.append(f'<circle cx="{cx1}" cy="{cy}" r="{r}" fill="url(#{pid})"/>')
            svg.append(f'<circle cx="{cx2}" cy="{cy}" r="{r}" fill="#fff"/>')
        elif shade == "complement":
            svg.append(f'<circle cx="{cx1}" cy="{cy}" r="{r}" fill="#fff"/>')
            svg.append(f'<circle cx="{cx2}" cy="{cy}" r="{r}" fill="#fff"/>')
        svg.extend([
            f'<circle cx="{cx1}" cy="{cy}" r="{r}" fill="none" stroke="#111" stroke-width="1.4"/>',
            f'<circle cx="{cx2}" cy="{cy}" r="{r}" fill="none" stroke="#111" stroke-width="1.4"/>',
            f'<text x="{cx1-24}" y="25" text-anchor="middle" font-size="10" font-weight="700" font-family="Noto Sans Bengali, sans-serif" fill="#111">{la}</text>',
            f'<text x="{cx2+24}" y="25" text-anchor="middle" font-size="10" font-weight="700" font-family="Noto Sans Bengali, sans-serif" fill="#111">{lb}</text>',
            f'<text x="{cx1-18}" y="{cy+4}" text-anchor="middle" font-size="9.5" font-weight="700" font-family="Noto Sans Bengali, sans-serif" fill="#111">{only_a}</text>',
            f'<text x="{(cx1+cx2)//2}" y="{cy+4}" text-anchor="middle" font-size="9.5" font-weight="700" font-family="Noto Sans Bengali, sans-serif" fill="#111">{both}</text>',
            f'<text x="{cx2+18}" y="{cy+4}" text-anchor="middle" font-size="9.5" font-weight="700" font-family="Noto Sans Bengali, sans-serif" fill="#111">{only_b}</text>',
            f'<text x="{w-30}" y="{h-18}" text-anchor="end" font-size="9" font-family="Noto Sans Bengali, sans-serif" fill="#222">{outside}</text>',
            '</svg>',
        ])
        return f'<div class="box vis-box"><div class="box-title"><span>{title}</span>{DOODLE_COMPASS}</div>{"".join(svg)}{caption}</div>'

    elif kind == "mapping_diagram":
        left_nodes = vb.get("left_nodes", [])
        right_nodes = vb.get("right_nodes", [])
        arrows = vb.get("arrows", [])
        nmax = max(len(left_nodes), len(right_nodes), 2)
        h = max(112, 34 + nmax * 24)
        w = 320
        lx, rx = 86, 234
        top_y = 38
        step_l = (h - 54) / max(len(left_nodes) - 1, 1) if len(left_nodes) > 1 else 0
        step_r = (h - 54) / max(len(right_nodes) - 1, 1) if len(right_nodes) > 1 else 0
        aid = f"arr_{abs(hash(title)) % 100000}"
        svg = [
            f'<svg class="map-svg" viewBox="0 0 {w} {h}" width="100%" xmlns="http://www.w3.org/2000/svg">',
            f'<defs><marker id="{aid}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#111"/></marker></defs>',
            f'<text x="{lx}" y="15" text-anchor="middle" font-size="9.5" font-weight="700" font-family="Noto Sans Bengali, sans-serif" fill="#111">{esc(vb.get("left_title","ডোমেন"))}</text>',
            f'<text x="{rx}" y="15" text-anchor="middle" font-size="9.5" font-weight="700" font-family="Noto Sans Bengali, sans-serif" fill="#111">{esc(vb.get("right_title","কোডোমেন"))}</text>',
            f'<ellipse cx="{lx}" cy="{(h+16)//2}" rx="38" ry="{(h-30)//2}" fill="#fff" stroke="#111" stroke-width="1.3"/>',
            f'<ellipse cx="{rx}" cy="{(h+16)//2}" rx="38" ry="{(h-30)//2}" fill="#fff" stroke="#111" stroke-width="1.3"/>',
        ]
        ly_pts = [top_y + i * step_l if len(left_nodes) > 1 else (h + 16) / 2 for i in range(len(left_nodes))]
        ry_pts = [top_y + j * step_r if len(right_nodes) > 1 else (h + 16) / 2 for j in range(len(right_nodes))]
        for i, lbl in enumerate(left_nodes):
            svg.append(f'<circle cx="{lx+12}" cy="{ly_pts[i]:.1f}" r="2.2" fill="#111"/>')
            svg.append(f'<text x="{lx+4}" y="{ly_pts[i]+3.5:.1f}" text-anchor="end" font-size="9.2" font-weight="700" font-family="Noto Sans Bengali, sans-serif" fill="#111">{esc(lbl)}</text>')
        for j, lbl in enumerate(right_nodes):
            svg.append(f'<circle cx="{rx-12}" cy="{ry_pts[j]:.1f}" r="2.2" fill="#111"/>')
            svg.append(f'<text x="{rx-4}" y="{ry_pts[j]+3.5:.1f}" text-anchor="start" font-size="9.2" font-weight="700" font-family="Noto Sans Bengali, sans-serif" fill="#111">{esc(lbl)}</text>')
        for pair in arrows:
            i, j = int(pair[0]), int(pair[1])
            if 0 <= i < len(ly_pts) and 0 <= j < len(ry_pts):
                svg.append(f'<line x1="{lx+15}" y1="{ly_pts[i]:.1f}" x2="{rx-16}" y2="{ry_pts[j]:.1f}" stroke="#111" stroke-width="1.15" marker-end="url(#{aid})"/>')
        svg.append('</svg>')
        return f'<div class="box vis-box"><div class="box-title"><span>{title}</span>{DOODLE_BULB}</div>{"".join(svg)}{caption}</div>'

    elif kind == "comparison_table":
        headers = vb.get("headers", [])
        rows = vb.get("rows", [])
        th = "".join(f"<th>{safe_rich(h)}</th>" for h in headers)
        tb = "".join("<tr>" + "".join(f"<td>{safe_rich(c)}</td>" for c in r) + "</tr>" for r in rows)
        return (
            f'<div class="box vis-box"><div class="box-title"><span>{title}</span>{DOODLE_STAR}</div>'
            f'<table class="ct-table"><thead><tr>{th}</tr></thead><tbody>{tb}</tbody></table>{caption}</div>'
        )

    return ""

def make_css(is_dec: bool, author_name: str, author_phone: str, footer_chapter_label: str) -> str:
    if is_dec:
        bottom_left = f'{DEC_NAME_EN} • ঠিকানা: {DEC_ADDRESS_BN} • {author_phone}'
    else:
        bottom_left = f'{author_name} • {author_phone} • {footer_chapter_label}'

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
@page :left {{ margin-left: 9mm; margin-right: 12mm; }}
@page :right {{ margin-left: 12mm; margin-right: 9mm; }}
* {{ box-sizing: border-box; }}
body {{
  font-family: 'Noto Sans Bengali', 'Hind Siliguri', sans-serif;
  font-size: 8.15pt; line-height: 1.54; color: #111; background: #fff; margin: 0; padding: 0;
}}
.dec-watermark {{
  position: fixed; top: 50%; left: 50%;
  transform: translate(-50%, -50%) rotate(-38deg);
  font-family: 'Noto Sans Bengali', sans-serif;
  font-size: 42pt; font-weight: 800; letter-spacing: 2px;
  color: rgba(0, 0, 0, 0.15); white-space: nowrap; pointer-events: none; z-index: 0;
}}
.page-content {{ position: relative; z-index: 1; }}
.dec-brand-bar {{
  border-bottom: 1pt dashed #444; padding-bottom: 3px; margin-bottom: 4px;
  display: flex; justify-content: space-between; align-items: baseline; gap: 8px;
}}
.dec-brand-title {{ font-size: 11.2pt; font-weight: 700; color: #111; }}
.dec-brand-sub {{ font-size: 7.2pt; color: #333; }}
.cover-banner {{ border: 1.4pt solid #111; border-radius: 5px; padding: 8px 12px; margin-bottom: 6px; page-break-inside: avoid; }}
.cover-main {{ display: flex; justify-content: space-between; align-items: center; gap: 10px; }}
.cover-left {{ flex: 1; }}
.badge-row {{ font-size: 6.9pt; font-weight: 700; color: #222; margin-bottom: 3px; display: flex; align-items: center; gap: 5px; flex-wrap: wrap; }}
.pill {{ border: 0.8pt solid #222; border-radius: 3px; padding: 0.5px 4.5px; font-size: 6.5pt; font-weight: 700; background: transparent; }}
.pill.dash {{ border-style: dashed; }}
h1.doc-title {{ font-size: 13.5pt; margin: 1px 0 3px; line-height: 1.25; }}
.doc-sub {{ font-size: 7.8pt; color: #222; margin: 0; }}
.cover-right {{ display: flex; flex-direction: column; align-items: flex-end; gap: 2px; padding-left: 10px; border-left: 0.8pt dashed #777; flex-shrink: 0; text-align: right; }}
.author-name {{ font-size: 8.4pt; font-weight: 700; color: #111; }}
.author-phone {{ font-size: 7.5pt; color: #222; }}
.meta-strip {{ display: flex; gap: 6px; flex-wrap: wrap; border: 0.8pt dashed #666; border-radius: 4px; padding: 4px 8px; margin-bottom: 6px; font-size: 7.3pt; justify-content: space-between; align-items: center; }}
.two-col {{ column-count: 2; column-gap: 7mm; column-rule: 0.75pt solid #777; column-fill: auto; }}
.type-header {{ border: 1.2pt solid #111; border-radius: 4px; padding: 5px 7px; margin: 8px 0 5px; break-inside: avoid; break-after: avoid; display: flex; justify-content: space-between; align-items: center; gap: 6px; }}
.type-header h2 {{ font-size: 9.2pt; margin: 0; line-height: 1.28; }}
.type-meta {{ font-size: 6.6pt; color: #333; display: flex; align-items: center; gap: 4px; flex-wrap: wrap; margin-top: 2px; }}
.qr-mini {{ display: flex; flex-direction: column; align-items: center; gap: 1px; flex-shrink: 0; text-align: center; }}
.qr-mini img {{ width: 40px; height: 40px; border: 0.6pt solid #666; padding: 1.5px; background: #fff; }}
.qr-label {{ font-size: 5.8pt; line-height: 1.1; color: #222; }}
.box {{ border: 0.8pt solid #444; border-radius: 3.5px; padding: 5px 7px; margin-bottom: 5.5px; break-inside: avoid; }}
.box.model-box {{ break-inside: auto; }}
.box.dashed {{ border-style: dashed; border-color: #555; }}
.box.trap {{ border: 0.95pt double #222; }}
.box-title {{ font-size: 7.8pt; font-weight: 700; margin: 0 0 3px; padding-bottom: 2px; border-bottom: 0.5pt dotted #888; display: flex; align-items: center; justify-content: space-between; gap: 4px; break-after: avoid; }}
.concept-line {{ margin: 2.5px 0; line-height: 1.62; }}
.bridge-strip {{ display: flex; align-items: center; justify-content: space-between; gap: 6px; border: 0.8pt dashed #555; border-radius: 3.5px; padding: 3.5px 6px; margin-bottom: 5px; font-size: 7pt; line-height: 1.4; break-inside: avoid; }}
.bridge-qr-wrap {{ display: flex; flex-direction: column; align-items: center; flex-shrink: 0; }}
.bridge-strip img {{ width: 38px; height: 38px; border: 0.6pt solid #666; padding: 1px; background: #fff; }}
.model-step {{ display: grid; grid-template-columns: 52% 48%; gap: 5px; padding: 3.5px 0; border-bottom: 0.45pt dotted #bbb; font-size: 7.4pt; line-height: 1.52; align-items: start; break-inside: avoid; }}
.model-step:last-child {{ border-bottom: none; }}
.step-math {{ padding-right: 4px; border-right: 0.6pt solid #aaa; }}
.step-why {{ font-size: 6.9pt; color: #222; line-height: 1.45; }}
.side-note {{ display: inline-block; margin-top: 2px; padding: 1px 4px; border: 0.6pt dashed #444; border-radius: 3px; font-size: 6.3pt; color: #222; background: #fafafa; line-height: 1.35; }}
.workspace {{ margin-top: 4px; border-top: 0.5pt dashed #888; }}
.wline {{ height: 13px; border-bottom: 0.45pt dotted #aaa; }}
.sec-label {{ font-size: 7.7pt; font-weight: 700; border-left: 2.4pt solid #222; padding-left: 5px; margin: 6px 0 3px; break-after: avoid; }}
.q-item {{ margin-bottom: 4.5px; padding-bottom: 3.5px; border-bottom: 0.4pt dotted #ccc; break-inside: avoid; font-size: 7.8pt; line-height: 1.56; }}
.q-item:last-child {{ border-bottom: none; }}
.q-head {{ display: flex; justify-content: space-between; align-items: flex-start; gap: 4px; }}
.q-text {{ flex: 1; }}
.q-tags {{ font-size: 6.1pt; color: #333; white-space: nowrap; display: flex; gap: 2.5px; align-items: center; }}
.opts {{ display: grid; grid-template-columns: 1fr 1fr; gap: 3px 8px; margin: 3px 0 0 11px; font-size: 7.9pt; line-height: 1.68; }}
.hint {{ font-size: 6.8pt; color: #333; margin: 2.5px 0 0 11px; font-style: italic; line-height: 1.48; }}
.ans-box {{ border-left: 1.7pt solid #333; padding: 3px 6px; margin: 2.5px 0 0 8px; font-size: 7.3pt; line-height: 1.55; color: #111; }}
.elim {{ font-size: 6.8pt; color: #222; margin-top: 2px; line-height: 1.45; }}
.cq-box {{ border: 0.8pt solid #555; border-radius: 3.5px; padding: 4.5px 6px; margin-bottom: 5px; break-inside: auto; font-size: 7.5pt; line-height: 1.54; }}
.cq-part {{ margin: 2.5px 0 2px 5px; break-inside: avoid; }}
.diag-table {{ width: 100%; border-collapse: collapse; font-size: 6.8pt; margin: 3px 0; }}
.diag-table th, .diag-table td {{ border: 0.6pt solid #444; padding: 2.5px 3px; text-align: center; }}
.diag-table td:first-child {{ text-align: left; }}
.ct-table {{ width: 100%; border-collapse: collapse; font-size: 7.0pt; margin: 3px 0; }}
.ct-table th, .ct-table td {{ border: 0.65pt solid #444; padding: 2.8px 4px; text-align: center; line-height: 1.4; }}
.ct-table th {{ font-weight: 700; border-bottom: 1pt solid #111; background: #f6f6f6; }}
.venn-svg, .map-svg {{ display: block; margin: 2px auto; max-width: 100%; }}
.motive {{ font-size: 7.2pt; font-style: italic; color: #222; text-align: center; border-top: 0.6pt dashed #888; border-bottom: 0.6pt dashed #888; padding: 3px 8px; margin: 6px 0; break-inside: avoid; }}
.katex {{ font-size: 1.07em; line-height: 1.3; }}
.katex-display {{ margin: 0.25em 0; }}
.doodle {{ vertical-align: middle; opacity: 0.85; }}
.tutor-box {{ font-size: 7pt; display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 6px; margin-bottom: 6px; }}
.tutor-card {{ border: 0.8pt dashed #555; border-radius: 4px; padding: 4px 6px; display: flex; align-items: center; justify-content: space-between; gap: 5px; }}
.tutor-card img {{ width: 42px; height: 42px; border: 0.6pt solid #666; padding: 1px; flex-shrink: 0; }}
.toc-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 2.5px 12px; font-size: 7.1pt; }}
.toc-row {{ display: flex; justify-content: space-between; align-items: center; gap: 4px; border-bottom: 0.4pt dotted #bbb; padding: 1.5px 0; }}
.tier-legend {{ margin-top: 4px; padding-top: 3px; border-top: 0.5pt dashed #888; font-size: 6.7pt; color: #222; line-height: 1.48; }}
.gh-footer-box {{ display: flex; align-items: center; justify-content: space-between; gap: 8px; border: 0.8pt dashed #555; border-radius: 4px; padding: 5px 7px; margin-top: 6px; font-size: 6.6pt; line-height: 1.45; break-inside: avoid; }}
.gh-footer-qr {{ display: flex; flex-direction: column; align-items: center; flex-shrink: 0; }}
.gh-footer-qr img {{ width: 44px; height: 44px; border: 0.6pt solid #555; padding: 1.5px; background: #fff; }}
/* Visual Diagram & Grid Styles (v1.3) */
.vis-box {{ break-inside: avoid; }}
.vis-cap {{ font-size: 6.4pt; color: #333; margin-top: 3px; font-style: italic; line-height: 1.38; }}
.sub-vis-title {{ font-size: 6.8pt; font-weight: 700; margin: 3px 0 2px; color: #111; }}
.tree-root {{ text-align: center; padding: 2px 0; }}
.tn-wrap {{ display: flex; flex-direction: column; align-items: center; }}
.tn-box {{ border: 0.8pt solid #222; border-radius: 3px; padding: 2px 5px; font-size: 6.4pt; font-weight: 700; background: #fff; line-height: 1.25; }}
.tn-parent {{ border-width: 1pt; }}
.tn-sub {{ font-size: 5.7pt; font-weight: 400; color: #333; }}
.tn-stem {{ width: 1pt; height: 6px; background: #333; }}
.tn-kids {{ display: flex; justify-content: center; gap: 4px; border-top: 0.8pt solid #333; padding-top: 5px; width: 100%; }}
.tn-leaf {{ flex: 1; display: flex; flex-direction: column; align-items: center; }}
.nl-svg {{ display: block; margin: 2px auto; }}
.sd-table {{ width: 100%; border-collapse: collapse; font-family: 'DejaVu Sans Mono', monospace; font-size: 7pt; margin: 2px 0; }}
.sd-table td {{ padding: 1.5px 4px; vertical-align: top; }}
.sd-left {{ width: 22%; text-align: right; border-right: 1pt solid #111; font-weight: 700; }}
.sd-mid {{ width: 34%; text-align: left; padding-left: 5px; }}
.sd-right {{ width: 44%; text-align: left; font-family: 'Noto Sans Bengali', sans-serif; font-size: 6.3pt; color: #222; border-left: 0.6pt dashed #999; }}
.sd-sub .sd-mid {{ border-bottom: 0.9pt solid #111; }}
.sd-note {{ margin-left: 3px; color: #333; }}
.sd-res {{ font-size: 6.8pt; margin-top: 2px; border-top: 0.5pt dotted #888; padding-top: 2px; }}
.rc-table {{ width: 100%; border-collapse: collapse; font-size: 6.9pt; margin: 2px 0; }}
.rc-table th {{ border: 0.6pt solid #444; background: #f4f4f4; padding: 2px 3px; font-size: 6.2pt; }}
.rc-table td {{ border: 0.6pt solid #777; padding: 1.8px 4px; text-align: center; font-family: 'DejaVu Sans Mono', monospace; }}
.rc-op {{ width: 8%; font-weight: 700; border-right: none; }}
.rc-rep {{ border-left: 1.1pt solid #222; border-right: 1.1pt solid #222; }}
.rc-res td {{ border-top: 1.2pt solid #111; font-weight: 700; background: #fafafa; }}
.rc-arrow {{ font-size: 6.4pt; color: #111; margin: 2px 0 4px; padding: 2px 5px; border-left: 1.8pt solid #333; background: #fafafa; }}
.ms-wrap {{ display: flex; gap: 8px; flex-wrap: wrap; justify-content: center; }}
.ms-card {{ flex: 1; min-width: 105px; }}
.ms-table {{ width: 100%; border-collapse: collapse; margin: 2px auto; font-size: 7.4pt; }}
.ms-table td {{ border: 0.8pt solid #222; text-align: center; padding: 3px; font-weight: 700; }}
/* 1-Page Quick Revision Cheat Sheet */
.cheat-page {{ page-break-before: always; break-before: page; }}
.cheat-banner {{ border: 1.4pt solid #111; border-radius: 5px; padding: 6px 10px; margin-bottom: 6px; display: flex; justify-content: space-between; align-items: center; }}
.cheat-banner h2 {{ font-size: 11.5pt; margin: 0; }}
.cheat-grid {{ column-count: 2; column-gap: 6mm; column-rule: 0.7pt dashed #666; }}
.cheat-card {{ border: 0.8pt solid #333; border-radius: 4px; padding: 4px 6px; margin-bottom: 5px; break-inside: avoid; font-size: 7.2pt; line-height: 1.48; }}
.cheat-card h3 {{ font-size: 7.7pt; margin: 0 0 2px; border-bottom: 0.6pt dotted #888; padding-bottom: 1.5px; }}
.cheat-trap {{ font-size: 6.6pt; color: #222; margin-top: 2px; border-left: 1.5pt solid #444; padding-left: 4px; }}
"""

def render_edition(data: dict, mode: str, variant: str = "normal") -> str:
    is_teacher = (mode == "teacher")
    is_dec = (variant == "dec")
    author_name = data.get("author_name_bn", "আব্দুল্লাহ আল মাহমুদ")
    author_phone = bn_to_en_digits(data.get("author_phone_bn", "01404-793202"))
    repo_url = data.get("github_repo_url", GITHUB_REPO_URL)
    gh_qr = qr_data_uri(repo_url)
    footer_ch = f"{data.get('class_label_bn', '')} • {data.get('chapter_title_bn', '')}"

    edition_label = "TEACHER MASTER EDITION" if is_teacher else "STUDENT PRACTICE EDITION"
    subtitle = (
        "শিক্ষকের পূর্ণাঙ্গ সমাধানপত্র: প্রতিটি প্রশ্নের ধাপে ধাপে বোর্ড-মানের উত্তর ও MCQ শর্টকাট"
        if is_teacher
        else "নিজে নিজে বুঝে নেওয়ার ও হাতে-কলমে চর্চার অনুশীলন খাতা"
    )

    css = make_css(is_dec, author_name, author_phone, footer_ch)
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

    type_count = len(data["types"])
    parts.append(f'<div class="box" style="margin-bottom:6px;"><div class="box-title"><span>অধ্যায় রোডম্যাপ (পরীক্ষার গুরুত্ব অনুযায়ী {type_count}টি মূল টাইপ)</span>' + DOODLE_BULB + '</div><div class="toc-grid">')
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
          {'<div class="qr-mini"><img src="' + tutor_qr + '" alt="Tutor QR"><div class="qr-label">' + esc(qr_topic_label(t.get("tutor_qr_url", ""))) + '</div></div>' if tutor_qr else ''}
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

            # Visual block(s) (tree_diagram, number_line, sqrt_division_grid, repeating_column_grid, magic_square_grid)
            vblocks = t.get("visual_blocks", [])
            if t.get("visual_block"):
                vblocks = [t["visual_block"]] + list(vblocks)
            for vb in vblocks:
                parts.append(render_visual_block(vb))

            # Annotated Model Problem (with optional side_note_bn / টীকা)
            mp = t["model_problem"]
            parts.append('<div class="box model-box">')
            parts.append('<div class="box-title"><span>দেখে শেখো (পূর্ণাঙ্গ ভেঙে দেখানো উদাহরণ)</span></div>')
            parts.append(f'<div class="concept-line" style="margin-bottom:4px;"><b>প্রশ্ন:</b> {safe_rich(mp["question_bn"])}</div>')
            for idx, st in enumerate(mp["steps"], 1):
                sn = f'<br><span class="side-note"><b>টীকা:</b> {safe_rich(st["side_note_bn"])}</span>' if st.get("side_note_bn") else ""
                parts.append(f"""
                <div class="model-step">
                  <div class="step-math"><b>{idx}.</b> {safe_rich(st['math_bn'])}</div>
                  <div class="step-why"><b>কীভাবে আসলো:</b> {clean_rule(st['rule_bn'])}{sn}</div>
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
                        sn = f'<br><span class="side-note"><b>টীকা:</b> {safe_rich(p_item["side_note_bn"])}</span>' if p_item.get("side_note_bn") else ""
                        parts.append(f'<div class="ans-box">{safe_rich(p_item["teacher_solution_bn"])}{sn}</div>')
                    parts.append('</div>')
                if not is_teacher and q.get("hint_bn"):
                    parts.append(f'<div class="hint">হিন্ট: {safe_rich(q["hint_bn"])}</div>')
                parts.append('</div>')

        if not is_teacher and t.get("motivation_bn"):
            parts.append(f'<div class="motive">{DOODLE_STAR} {esc(t["motivation_bn"])}</div>')

    # Mixed Challenge — STRICTLY NO HINTS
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

    if not is_teacher:
        parts.append("""
        <div class="box" style="margin-top:6px;">
          <div class="box-title"><span>আমার দুর্বলতা ট্র্যাকার (নিজেকে যাচাই করো)</span>""" + DOODLE_BULB + """</div>
          <table class="diag-table">
            <thead>
              <tr><th>টাইপ</th><th>✓ নিজেই</th><th>~ হিন্টে</th><th>✗ আটকেছি</th><th>ভুলের কারণ</th><th>রিভিশন 1</th><th>রিভিশন 2</th></tr>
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

    dec_footer_line = f'<b>{DEC_NAME_EN}</b> • ঠিকানা: {DEC_ADDRESS_BN}<br>' if is_dec else ""
    parts.append(f"""
    <div class="gh-footer-box">
      <div>
        {dec_footer_line}
        <b>প্রস্তুতকারক:</b> {esc(author_name)} ({esc(author_phone)}) &nbsp;•&nbsp; <b>লাইসেন্স:</b> MIT Open Education Resource<br>
        <b>নতুন উৎস বা নতুন নিয়ম সংযোজন করে সহযোগিতা করুন।</b>
      </div>
      {'<div class="gh-footer-qr"><img src="' + gh_qr + '" alt="GitHub QR"><div class="qr-label">GitHub স্ক্যান</div></div>' if gh_qr else ''}
    </div>
    """)

    parts.append('</div>')  # close two-col

    # 1-Page Quick-Revision Cheat Sheet at the end of Student Edition
    cs = data.get("cheat_sheet")
    if not is_teacher and cs:
        parts.append('<div class="cheat-page">')
        parts.append(f'<div class="cheat-banner"><div><h2>{esc(cs["title_bn"])}</h2><div style="font-size:7.2pt;color:#333;">{esc(cs.get("subtitle_bn", "পরীক্ষার আগে 5 মিনিটে দ্রুত রিভিশন"))}</div></div>{DOODLE_STAR}</div>')
        parts.append('<div class="cheat-grid">')
        for item in cs.get("items", []):
            trap = f'<div class="cheat-trap"><b>সতর্কতা:</b> {safe_rich(item["trap_bn"])}</div>' if item.get("trap_bn") else ""
            parts.append(f'<div class="cheat-card"><h3>{esc(item["heading_bn"])}</h3><div>{safe_rich(item["formula_bn"])}</div>{trap}</div>')
        if cs.get("quick_values_bn"):
            qv = cs["quick_values_bn"]
            if isinstance(qv, list):
                qv_html = "<br>".join((f"• {safe_rich(x)}" if len(qv) > 1 else safe_rich(x)) for x in qv)
            else:
                qv_html = safe_rich(qv)
            parts.append(f'<div class="cheat-card"><h3>মুখস্থ / দ্রুত মান তালিকা</h3><div>{qv_html}</div></div>')
        parts.append('</div></div>')

    parts.append('</div>')  # close page-content
    parts.append("""
<script>
document.addEventListener("DOMContentLoaded", function() {
  renderMathInElement(document.body, {
    delimiters: [{left: "$$", right: "$$", display: true}, {left: "$", right: "$", display: false}],
    throwOnError: false
  });
});
</script>
</body></html>
""")
    return bn_to_en_digits("\n".join(parts))

def build_pdf(html_str: str, pdf_path: Path):
    from playwright.sync_api import sync_playwright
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

def build_pdf_filenames(data: dict, ch_dir: Path) -> dict[str, str]:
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
        "student_dec": f"STU_{c_tag}_{subj_code}_{ch_tag}_DEC_{short_title}.pdf",
        "teacher_dec": f"TCH_{c_tag}_{subj_code}_{ch_tag}_DEC_{short_title}.pdf",
    }

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--chapter-dir", default="chapters/class-09/ch-01-real-numbers")
    parser.add_argument("--dry-run-html", action="store_true", help="Render HTML in memory only (write NO PDFs)")
    args = parser.parse_args()

    ch_dir = Path(args.chapter_dir)
    if not ch_dir.is_absolute():
        ch_dir = REPO / ch_dir

    m_ch = re.search(r"ch-(\d{2})", ch_dir.name)
    ch_tag = f"ch{m_ch.group(1)}" if m_ch else "ch01"
    content_path = ch_dir / f"verified/{ch_tag}_content.json"
    if not content_path.exists():
        content_path = ch_dir / "verified/ch01_content.json"
    if not content_path.exists():
        print(f"Missing {content_path}", file=sys.stderr)
        sys.exit(1)

    data = json.loads(content_path.read_text(encoding="utf-8"))
    fnames = build_pdf_filenames(data, ch_dir)
    out_dir = ch_dir / "output"
    dec_dir = out_dir / "dec"

    s_norm = render_edition(data, "student", "normal")
    t_norm = render_edition(data, "teacher", "normal")
    s_dec = render_edition(data, "student", "dec")
    t_dec = render_edition(data, "teacher", "dec")

    for name, html_out in [("student_normal", s_norm), ("teacher_normal", t_norm), ("student_dec", s_dec), ("teacher_dec", t_dec)]:
        assert not any(c in "০১২৩৪৫৬৭৮৯" for c in html_out), f"Bengali digit leaked in {name}!"

    if args.dry_run_html:
        print(
            f"[DRY-RUN OK] {data['chapter_id']} | "
            f"student={len(s_norm):,}B, teacher={len(t_norm):,}B, "
            f"dec_s={len(s_dec):,}B, dec_t={len(t_dec):,}B | "
            f"names={fnames['student_normal']}, {fnames['student_dec']} | 0 Bengali digits | 0 PDFs written"
        )
        return

    out_dir.mkdir(parents=True, exist_ok=True)
    dec_dir.mkdir(parents=True, exist_ok=True)
    build_pdf(s_norm, out_dir / fnames["student_normal"])
    build_pdf(t_norm, out_dir / fnames["teacher_normal"])
    build_pdf(s_dec, dec_dir / fnames["student_dec"])
    build_pdf(t_dec, dec_dir / fnames["teacher_dec"])

if __name__ == "__main__":
    main()
