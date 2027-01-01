#!/usr/bin/env python3
"""
build_pdf.py (v2.0)
Renders print-ready A4 duplex 2-column vertical-split B&W photocopy-friendly
HTML + KaTeX + Playwright PDFs for BOTH brand editions (normal & dec), supporting:
  - --chapter-dir <path> (works for Class 6-10!)
  - --dry-run-html (validates HTML + visuals + zero Bengali digits in memory, writes NO PDFs!)
  - --no-even-pad (disables automatic odd-page Dot-Grid Rough Sheet padding)
  - Darker photocopy-grade #000 ink, compact margins & larger readable fonts (8.4pt body)
  - visual_block renderers:
      * tree_diagram, number_line, sqrt_division_grid, repeating_column_grid, magic_square_grid
      * venn_diagram, mapping_diagram, comparison_table
      * bar_model, algebra_area_model, geometry_diagram, decision_flowchart (v2.0)
  - v2.0 pedagogical modules (all optional / backward-compatible):
      * 2-minute Diagnostic Readiness Check (readiness_check)
      * English 'Find Mistake' erroneous-example box (find_mistake)
      * Professional Self-Explanation blank in half_solved_bridge
      * Spaced Cumulative Review in mixed_challenge (cumulative_review)
      * Board Marking Tips on CQs (board_marking_tip_bn)
      * Cheat-sheet Decision Flowchart (cheat_sheet.decision_flowchart)
      * Teacher 1-page compact Class Planner (teacher_class_planner)
      * Normal-only answer_key.md + self-check Answer QR (never on DEC)
      * Auto even-page duplex Dot-Grid Rough Sheet + 20-mark Mini Scorecard
"""
import argparse
import base64
import html
import io
import json
import re
import subprocess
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

DOODLE_PENCIL = """<svg class="doodle" width="38" height="14" viewBox="0 0 60 22" fill="none" stroke="#111" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 11L13 5H52C54 5 56 7 56 11C56 15 54 17 52 17H13L4 11Z"/><path d="M13 5V17M47 5V17M4 11L8 9V13L4 11Z"/><path d="M13 9H47M13 13H47" stroke-width="0.7" stroke-dasharray="2 2"/></svg>"""
DOODLE_COMPASS = """<svg class="doodle" width="22" height="22" viewBox="0 0 32 32" fill="none" stroke="#111" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"><circle cx="16" cy="7" r="2.5"/><path d="M16 2V4.5M14.5 9L7 29M17.5 9L25 29M9.5 21H22.5"/><path d="M16 14V18" stroke-dasharray="1.5 1.5"/></svg>"""
DOODLE_RULER = """<svg class="doodle" width="44" height="14" viewBox="0 0 70 20" fill="none" stroke="#111" stroke-width="1.3" stroke-linecap="round"><rect x="2" y="3" width="66" height="14" rx="2"/><path d="M10 3V8M18 3V6M26 3V8M34 3V6M42 3V8M50 3V6M58 3V8"/></svg>"""
DOODLE_BULB = """<svg class="doodle" width="16" height="18" viewBox="0 0 24 28" fill="none" stroke="#111" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3A7 7 0 0 0 7 15c1 1.2 1.5 2.4 1.5 4h7c0-1.6.5-2.8 1.5-4A7 7 0 0 0 12 3Z"/><path d="M9 22h6M10 25h4M12 0v1.5M3 10H1M23 10h-2M5 4L3.8 2.8M19 4l1.2-1.2"/></svg>"""
DOODLE_STAR = """<svg class="doodle" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="#111" stroke-width="1.5" stroke-linejoin="round"><polygon points="12,2 15,9 22,9.5 16.5,14 18.2,21 12,17.2 5.8,21 7.5,14 2,9.5 9,9"/></svg>"""
DOODLE_PEN = """<svg class="doodle" width="28" height="14" viewBox="0 0 48 20" fill="none" stroke="#111" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"><path d="M4 10L14 4L42 7L45 10L42 13L14 16L4 10Z"/><path d="M14 4V16M39 7V13M4 10H10"/></svg>"""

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

    elif kind == "bar_model":
        bars = vb.get("bars", [])
        rows_html = []
        for b in bars:
            lbl = safe_rich(b.get("label_bn", ""))
            total = f'<div class="bm-total">{safe_rich(b["total_bn"])}</div>' if b.get("total_bn") else ""
            segs_html = []
            for seg in b.get("segments", []):
                flex = seg.get("flex", 1)
                shade = " bm-shade" if seg.get("shade") else ""
                segs_html.append(f'<div class="bm-seg{shade}" style="flex:{flex};">{safe_rich(seg.get("text_bn",""))}</div>')
            rows_html.append(
                f'<div class="bm-row">'
                f'<div class="bm-label">{lbl}</div>'
                f'<div class="bm-track-wrap"><div class="bm-track">{"".join(segs_html)}</div>{total}</div>'
                f'</div>'
            )
        return f'<div class="box vis-box"><div class="box-title"><span>{title}</span>{DOODLE_RULER}</div><div class="bm-wrap">{"".join(rows_html)}</div>{caption}</div>'

    elif kind == "algebra_area_model":
        top_labels = vb.get("top_labels", ["a", "b"])
        left_labels = vb.get("left_labels", ["a", "b"])
        cells = vb.get("cells", [])
        t0 = safe_rich(top_labels[0]) if len(top_labels) > 0 else "a"
        t1 = safe_rich(top_labels[1]) if len(top_labels) > 1 else "b"
        l0 = safe_rich(left_labels[0]) if len(left_labels) > 0 else "a"
        l1 = safe_rich(left_labels[1]) if len(left_labels) > 1 else "b"
        def cell_html(r_idx, c_idx):
            cell = cells[r_idx][c_idx] if r_idx < len(cells) and c_idx < len(cells[r_idx]) else {}
            shade = " am-shade" if cell.get("shade") else ""
            sub = f'<div class="am-sub">{safe_rich(cell["sub_bn"])}</div>' if cell.get("sub_bn") else ""
            return f'<td class="am-cell{shade}"><div class="am-lbl">{safe_rich(cell.get("label_bn",""))}</div>{sub}</td>'
        grid_html = (
            f'<table class="am-table">'
            f'<thead><tr><th class="am-corner"></th><th class="am-top">{t0}</th><th class="am-top">{t1}</th></tr></thead>'
            f'<tbody>'
            f'<tr><th class="am-side">{l0}</th>{cell_html(0,0)}{cell_html(0,1)}</tr>'
            f'<tr><th class="am-side">{l1}</th>{cell_html(1,0)}{cell_html(1,1)}</tr>'
            f'</tbody></table>'
        )
        return f'<div class="box vis-box"><div class="box-title"><span>{title}</span>{DOODLE_COMPASS}</div><div class="am-wrap">{grid_html}</div>{caption}</div>'

    elif kind == "geometry_diagram":
        w = int(vb.get("width", 280))
        h = int(vb.get("height", 150))
        svg = [f'<svg class="geo-svg" viewBox="0 0 {w} {h}" width="100%" style="max-width:{w}px;" xmlns="http://www.w3.org/2000/svg">']
        for poly in vb.get("polygons", []):
            pts = " ".join(f"{float(p[0]):.1f},{float(p[1]):.1f}" for p in poly.get("points", []))
            fill = poly.get("fill", "none")
            sw = poly.get("stroke_width", 1.5)
            dash = ' stroke-dasharray="4 3"' if poly.get("dashed") else ""
            svg.append(f'<polygon points="{pts}" fill="{esc(fill)}" stroke="#000" stroke-width="{sw}" stroke-linejoin="round"{dash}/>')
        for c in vb.get("circles", []):
            fill = c.get("fill", "none")
            dash = ' stroke-dasharray="4 3"' if c.get("dashed") else ""
            svg.append(f'<circle cx="{float(c["cx"]):.1f}" cy="{float(c["cy"]):.1f}" r="{float(c["r"]):.1f}" fill="{esc(fill)}" stroke="#000" stroke-width="{c.get("stroke_width", 1.4)}"{dash}/>')
        for a in vb.get("arcs", []):
            # Draw arc path via SVG path d attribute directly if provided, else center/radius/angles
            if a.get("d"):
                svg.append(f'<path d="{esc(a["d"])}" fill="none" stroke="#000" stroke-width="1.15"/>')
            else:
                import math
                cx, cy, r = float(a["cx"]), float(a["cy"]), float(a["r"])
                s_deg, e_deg = float(a["start_deg"]), float(a["end_deg"])
                sr, er = math.radians(s_deg), math.radians(e_deg)
                x1, y1 = cx + r * math.cos(sr), cy - r * math.sin(sr)
                x2, y2 = cx + r * math.cos(er), cy - r * math.sin(er)
                diff = (e_deg - s_deg) % 360
                large = 1 if diff > 180 else 0
                sweep = 0 if a.get("ccw", True) else 1
                svg.append(f'<path d="M {x1:.1f} {y1:.1f} A {r:.1f} {r:.1f} 0 {large} {sweep} {x2:.1f} {y2:.1f}" fill="none" stroke="#000" stroke-width="1.15"/>')
        for ra in vb.get("right_angles", []):
            pts = " ".join(f"{float(p[0]):.1f},{float(p[1]):.1f}" for p in ra.get("points", []))
            svg.append(f'<polyline points="{pts}" fill="none" stroke="#000" stroke-width="1.1"/>')
        for ln in vb.get("lines", []):
            x1, y1, x2, y2 = float(ln["x1"]), float(ln["y1"]), float(ln["x2"]), float(ln["y2"])
            dash = ' stroke-dasharray="4 3"' if ln.get("dashed") else ""
            sw = ln.get("stroke_width", 1.4)
            svg.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#000" stroke-width="{sw}"{dash}/>')
            if ln.get("tick"):
                import math
                mx, my = (x1 + x2) / 2, (y1 + y2) / 2
                dx, dy = x2 - x1, y2 - y1
                L = max(math.hypot(dx, dy), 1e-6)
                nx, ny = -dy / L * 4.2, dx / L * 4.2
                svg.append(f'<line x1="{mx-nx:.1f}" y1="{my-ny:.1f}" x2="{mx+nx:.1f}" y2="{my+ny:.1f}" stroke="#000" stroke-width="1.2"/>')
        for pt in vb.get("points", []):
            px, py = float(pt["x"]), float(pt["y"])
            svg.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="2.3" fill="#000"/>')
            if pt.get("label_bn"):
                dx, dy = float(pt.get("dx", 0)), float(pt.get("dy", -7))
                svg.append(f'<text x="{px+dx:.1f}" y="{py+dy:.1f}" text-anchor="middle" font-size="9.2" font-weight="700" font-family="Noto Sans Bengali, sans-serif" fill="#000" style="paint-order:stroke;stroke:#fff;stroke-width:3px;">{esc(pt["label_bn"])}</text>')
        for lb in vb.get("labels", []):
            lx, ly = float(lb["x"]), float(lb["y"])
            anchor = lb.get("anchor", "middle")
            fsize = lb.get("font_size", 8.6)
            svg.append(f'<text x="{lx:.1f}" y="{ly:.1f}" text-anchor="{esc(anchor)}" font-size="{fsize}" font-weight="700" font-family="Noto Sans Bengali, sans-serif" fill="#000" style="paint-order:stroke;stroke:#fff;stroke-width:3px;">{esc(lb["text_bn"])}</text>')
        svg.append('</svg>')
        return f'<div class="box vis-box"><div class="box-title"><span>{title}</span>{DOODLE_COMPASS}</div>{"".join(svg)}{caption}</div>'

    elif kind == "decision_flowchart":
        inner = render_decision_flowchart_html(vb)
        return f'<div class="box vis-box"><div class="box-title"><span>{title}</span>{DOODLE_BULB}</div>{inner}{caption}</div>'

    return ""

def render_decision_flowchart_html(df: dict) -> str:
    """Render a crisp B&W decision flowchart (question cue -> formula/type)."""
    if not df:
        return ""
    root = safe_rich(df.get("root_bn", "প্রশ্নটি ভালোভাবে পড়ে দেখো কী দেওয়া আছে"))
    branches = df.get("branches", [])
    cards = []
    for br in branches:
        tag = f'<span class="pill df-tag">{esc(br["type_tag"])}</span>' if br.get("type_tag") else ""
        cards.append(
            f'<div class="df-card">'
            f'<div class="df-stem"></div>'
            f'<div class="df-cue">যদি {safe_rich(br.get("cue_bn",""))}</div>'
            f'<div class="df-arrow">↓</div>'
            f'<div class="df-act">{tag} {safe_rich(br.get("action_bn",""))}</div>'
            f'</div>'
        )
    return (
        f'<div class="df-wrap">'
        f'<div class="df-root">{root}</div>'
        f'<div class="df-trunk"></div>'
        f'<div class="df-grid">{"".join(cards)}</div>'
        f'</div>'
    )

def make_css(is_dec: bool, author_name: str, author_phone: str, footer_chapter_label: str, compact: bool = False) -> str:
    if is_dec:
        bottom_left = f'{DEC_NAME_EN} • ঠিকানা: {DEC_ADDRESS_BN} • {author_phone}'
    else:
        bottom_left = f'{author_name} • {author_phone} • {footer_chapter_label}'

    m_top = "7.5mm" if compact else "8.5mm"
    m_bot = "8.5mm" if compact else "9.5mm"
    m_out = "7.5mm" if compact else "8mm"
    m_in = "9.5mm" if compact else "10.5mm"

    return f"""
@page {{
  size: A4 portrait;
  margin: {m_top} {m_out} {m_bot} {m_out};
  @bottom-left {{
    content: "{bottom_left}";
    font-family: 'Noto Sans Bengali', sans-serif;
    font-size: 7.2pt;
    font-weight: 600;
    color: #000;
  }}
  @bottom-right {{
    content: "পৃষ্ঠা " counter(page) " / " counter(pages);
    font-family: 'Noto Sans Bengali', sans-serif;
    font-size: 7.2pt;
    font-weight: 700;
    color: #000;
  }}
}}
@page :left {{ margin-left: {m_out}; margin-right: {m_in}; }}
@page :right {{ margin-left: {m_in}; margin-right: {m_out}; }}
* {{ box-sizing: border-box; }}
body {{
  font-family: 'Noto Sans Bengali', 'Hind Siliguri', sans-serif;
  font-size: 8.4pt; line-height: 1.48; color: #000; background: #fff; margin: 0; padding: 0;
}}
.dec-watermark {{
  position: fixed; top: 50%; left: 50%;
  transform: translate(-50%, -50%) rotate(-38deg);
  font-family: 'Noto Sans Bengali', sans-serif;
  font-size: 42pt; font-weight: 800; letter-spacing: 2px;
  color: rgba(0, 0, 0, 0.16); white-space: nowrap; pointer-events: none; z-index: 0;
}}
.page-content {{ position: relative; z-index: 1; }}
.dec-brand-bar {{
  border-bottom: 1.1pt dashed #000; padding-bottom: 2px; margin-bottom: 3px;
  display: flex; justify-content: space-between; align-items: center; gap: 6px; flex-wrap: nowrap;
}}
.dec-brand-title {{ font-size: 9.8pt; font-weight: 800; color: #000; white-space: nowrap; }}
.dec-brand-sub {{ font-size: 6.8pt; font-weight: 600; color: #111; text-align: right; }}
.cover-banner {{ border: 1.4pt solid #000; border-radius: 5px; padding: 7px 10px; margin-bottom: 5px; page-break-inside: avoid; }}
.cover-main {{ display: flex; justify-content: space-between; align-items: center; gap: 10px; }}
.cover-left {{ flex: 1; }}
.badge-row {{ font-size: 7.1pt; font-weight: 700; color: #000; margin-bottom: 2.5px; display: flex; align-items: center; gap: 5px; flex-wrap: wrap; }}
.pill {{ border: 0.9pt solid #000; border-radius: 3px; padding: 0.5px 4.5px; font-size: 7.0pt; font-weight: 700; background: transparent; color: #000; }}
.pill.dash {{ border-style: dashed; }}
h1.doc-title {{ font-size: 13.8pt; font-weight: 800; margin: 1px 0 2.5px; line-height: 1.24; color: #000; }}
.doc-sub {{ font-size: 8.0pt; color: #111; margin: 0; font-weight: 600; }}
.cover-right {{ display: flex; flex-direction: column; align-items: flex-end; gap: 2px; padding-left: 10px; border-left: 0.9pt dashed #111; flex-shrink: 0; text-align: right; }}
.author-name {{ font-size: 8.6pt; font-weight: 800; color: #000; }}
.author-phone {{ font-size: 7.8pt; font-weight: 700; color: #000; }}
.meta-strip {{ display: flex; gap: 6px; flex-wrap: wrap; border: 0.9pt dashed #000; border-radius: 4px; padding: 3.5px 8px; margin-bottom: 5px; font-size: 7.5pt; color: #000; justify-content: space-between; align-items: center; }}
.two-col {{ column-count: 2; column-gap: 5.5mm; column-rule: 0.85pt solid #222; column-fill: balance; }}
.type-header {{ border: 1.35pt solid #000; border-radius: 4px; padding: 4.5px 6.5px; margin: 7px 0 4.5px; break-inside: avoid; break-after: avoid; display: flex; justify-content: space-between; align-items: center; gap: 6px; background: #fff; }}
.type-header h2 {{ font-size: 9.4pt; font-weight: 800; margin: 0; line-height: 1.26; color: #000; }}
.type-meta {{ font-size: 7.0pt; font-weight: 600; color: #111; display: flex; align-items: center; gap: 4px; flex-wrap: wrap; margin-top: 2px; }}
.qr-mini {{ display: flex; flex-direction: column; align-items: center; gap: 1px; flex-shrink: 0; text-align: center; }}
.qr-mini img {{ width: 41px; height: 41px; border: 0.85pt solid #000; padding: 1.5px; background: #fff; }}
.qr-label {{ font-size: 6.8pt; font-weight: 700; line-height: 1.12; color: #000; }}
.box {{ border: 0.9pt solid #000; border-radius: 3.5px; padding: 4.5px 6.5px; margin-bottom: 4.8px; break-inside: avoid; color: #000; }}
.box.model-box {{ break-inside: auto; }}
.box.dashed {{ border-style: dashed; border-color: #000; }}
.box.trap {{ border: 1.3pt double #000; }}
.box-title {{ font-size: 8.2pt; font-weight: 800; margin: 0 0 2.5px; padding-bottom: 2px; border-bottom: 0.6pt dotted #333; display: flex; align-items: center; justify-content: space-between; gap: 4px; break-after: avoid; color: #000; }}
.concept-line {{ margin: 2px 0; line-height: 1.52; color: #000; }}
.bridge-strip {{ display: flex; align-items: center; justify-content: space-between; gap: 6px; border: 0.9pt dashed #000; border-radius: 3.5px; padding: 3.5px 6px; margin-bottom: 4.5px; font-size: 7.4pt; line-height: 1.38; color: #000; break-inside: avoid; }}
.bridge-qr-wrap {{ display: flex; flex-direction: column; align-items: center; flex-shrink: 0; }}
.bridge-strip img {{ width: 39px; height: 39px; border: 0.85pt solid #000; padding: 1px; background: #fff; }}
.model-step {{ display: grid; grid-template-columns: 52% 48%; gap: 5px; padding: 3px 0; border-bottom: 0.55pt dotted #333; font-size: 7.9pt; line-height: 1.48; align-items: start; break-inside: avoid; color: #000; }}
.model-step:last-child {{ border-bottom: none; }}
.step-math {{ padding-right: 4px; border-right: 0.75pt solid #222; }}
.step-why {{ font-size: 7.5pt; color: #111; line-height: 1.44; }}
.side-note {{ display: inline-block; margin-top: 2px; padding: 1px 4px; border: 0.75pt dashed #000; border-radius: 3px; font-size: 7.1pt; color: #000; background: #f5f5f5; line-height: 1.35; }}
.self-exp {{ margin-top: 3.5px; padding: 3px 5px; border: 0.75pt dashed #111; border-radius: 3px; font-size: 7.5pt; color: #000; background: #f7f7f7; line-height: 1.42; }}
.find-mistake-box {{ border: 1.4pt double #000; border-radius: 3.5px; padding: 4.5px 6.5px; margin-bottom: 4.8px; break-inside: avoid; font-size: 7.9pt; line-height: 1.48; color: #000; }}
.fm-step {{ padding: 1.5px 0 1.5px 6px; border-left: 1.4pt solid #000; margin: 2px 0; }}
.board-tip {{ margin-top: 3px; padding: 2px 5px; border-left: 2pt solid #000; background: #f5f5f5; font-size: 7.2pt; font-weight: 600; color: #000; line-height: 1.38; }}
.workspace {{ margin-top: 3.5px; border-top: 0.6pt dashed #222; }}
.wline {{ height: 13.5px; border-bottom: 0.6pt dotted #444; }}
.sec-label {{ font-size: 8.2pt; font-weight: 800; border-left: 2.6pt solid #000; padding-left: 5px; margin: 5.5px 0 3px; break-after: avoid; color: #000; }}
.q-item {{ margin-bottom: 4px; padding-bottom: 3px; border-bottom: 0.5pt dotted #333; break-inside: avoid; font-size: 8.2pt; line-height: 1.50; color: #000; }}
.q-item:last-child {{ border-bottom: none; }}
.q-head {{ display: flex; justify-content: space-between; align-items: flex-start; gap: 4px; }}
.q-text {{ flex: 1; }}
.q-tags {{ font-size: 6.8pt; font-weight: 700; color: #000; white-space: nowrap; display: flex; gap: 2.5px; align-items: center; }}
.opts {{ display: grid; grid-template-columns: 1fr 1fr; gap: 2.5px 8px; margin: 2.5px 0 0 10px; font-size: 8.2pt; line-height: 1.58; color: #000; }}
.hint {{ font-size: 7.4pt; color: #111; margin: 2px 0 0 10px; font-style: italic; line-height: 1.44; }}
.ans-box {{ border-left: 2pt solid #000; padding: 3px 6px; margin: 2.5px 0 0 7px; font-size: 7.8pt; line-height: 1.50; color: #000; }}
.elim {{ font-size: 7.4pt; color: #111; margin-top: 2px; line-height: 1.42; }}
.cq-box {{ border: 0.9pt solid #000; border-radius: 3.5px; padding: 4.5px 6px; margin-bottom: 4.5px; break-inside: auto; font-size: 8.0pt; line-height: 1.48; color: #000; }}
.cq-part {{ margin: 2px 0 1.8px 5px; break-inside: avoid; }}
.diag-table {{ width: 100%; border-collapse: collapse; font-size: 7.3pt; margin: 3px 0; color: #000; }}
.diag-table th, .diag-table td {{ border: 0.8pt solid #000; padding: 2.5px 3px; text-align: center; }}
.diag-table td:first-child {{ text-align: left; }}
.ct-table {{ width: 100%; border-collapse: collapse; font-size: 7.5pt; margin: 2.5px 0; color: #000; }}
.ct-table th, .ct-table td {{ border: 0.8pt solid #000; padding: 2.8px 4px; text-align: center; line-height: 1.38; }}
.ct-table th {{ font-weight: 800; border-bottom: 1.2pt solid #000; background: #efefef; }}
.planner-box {{ border: 1.2pt solid #000; border-radius: 4px; padding: 4.5px 6.5px; margin-bottom: 5.5px; page-break-inside: avoid; }}
.planner-table {{ width: 100%; border-collapse: collapse; font-size: 7.3pt; margin-top: 2px; color: #000; }}
.planner-table th, .planner-table td {{ border: 0.8pt solid #000; padding: 2.4px 4px; text-align: left; vertical-align: top; line-height: 1.35; }}
.planner-table th {{ background: #efefef; font-weight: 800; text-align: center; }}
.readiness-box {{ border: 1.1pt dashed #000; border-radius: 4px; padding: 4.5px 7px; margin-bottom: 5.5px; page-break-inside: avoid; }}
.readiness-body {{ display: flex; justify-content: space-between; align-items: center; gap: 8px; }}
.readiness-grid {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 6px; flex: 1; margin-top: 2.5px; }}
.readiness-item {{ border: 0.8pt solid #000; border-radius: 3px; padding: 3px 5px; font-size: 7.6pt; line-height: 1.40; color: #000; background: #fff; }}
.cum-rev-box {{ border: 1.1pt dashed #000; border-radius: 4px; padding: 4.5px 6px; margin-top: 5px; break-inside: avoid; }}
.venn-svg, .map-svg, .geo-svg {{ display: block; margin: 2px auto; max-width: 100%; }}
.motive {{ font-size: 7.6pt; font-style: italic; font-weight: 600; color: #000; text-align: center; border-top: 0.75pt dashed #111; border-bottom: 0.75pt dashed #111; padding: 2.8px 8px; margin: 5px 0; break-inside: avoid; }}
.katex {{ font-size: 1.07em; line-height: 1.3; color: #000; }}
.katex-display {{ margin: 0.22em 0; }}
.doodle {{ vertical-align: middle; opacity: 0.95; }}
.tutor-box {{ font-size: 7.4pt; display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 5px; margin-bottom: 5px; color: #000; }}
.tutor-card {{ border: 0.9pt dashed #000; border-radius: 4px; padding: 3.5px 5.5px; display: flex; align-items: center; justify-content: space-between; gap: 5px; }}
.tutor-card img {{ width: 42px; height: 42px; border: 0.8pt solid #000; padding: 1px; flex-shrink: 0; }}
.toc-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 2.2px 10px; font-size: 7.5pt; color: #000; }}
.toc-row {{ display: flex; justify-content: space-between; align-items: center; gap: 4px; border-bottom: 0.5pt dotted #333; padding: 1.5px 0; }}
.tier-legend {{ margin-top: 3.5px; padding-top: 2.5px; border-top: 0.6pt dashed #111; font-size: 7.0pt; font-weight: 600; color: #111; line-height: 1.42; }}
.gh-footer-box {{ display: flex; align-items: center; justify-content: space-between; gap: 8px; border: 0.9pt dashed #000; border-radius: 4px; padding: 4.5px 6.5px; margin-top: 5px; font-size: 7.1pt; line-height: 1.42; color: #000; break-inside: avoid; }}
.gh-footer-qr {{ display: flex; flex-direction: column; align-items: center; flex-shrink: 0; }}
.gh-footer-qr img {{ width: 44px; height: 44px; border: 0.85pt solid #000; padding: 1.5px; background: #fff; }}
.ans-qr-box {{ display: flex; align-items: center; justify-content: space-between; gap: 8px; border: 1.1pt solid #000; border-radius: 4px; padding: 4.5px 8px; margin-top: 6px; font-size: 7.4pt; line-height: 1.4; color: #000; break-inside: avoid; }}
.ans-qr-box img {{ width: 44px; height: 44px; border: 0.85pt solid #000; padding: 1.5px; background: #fff; flex-shrink: 0; }}
/* Visual Diagram & Grid Styles (v1.3 + v2.0) */
.vis-box {{ break-inside: avoid; }}
.vis-cap {{ font-size: 7.0pt; color: #111; margin-top: 2.5px; font-style: italic; line-height: 1.38; }}
.sub-vis-title {{ font-size: 7.2pt; font-weight: 700; margin: 2.5px 0 1.5px; color: #000; }}
.tree-root {{ text-align: center; padding: 2px 0; }}
.tn-wrap {{ display: flex; flex-direction: column; align-items: center; }}
.tn-box {{ border: 0.95pt solid #000; border-radius: 3px; padding: 2px 5px; font-size: 7.0pt; font-weight: 700; background: #fff; line-height: 1.25; color: #000; }}
.tn-parent {{ border-width: 1.2pt; }}
.tn-sub {{ font-size: 6.8pt; font-weight: 400; color: #111; }}
.tn-stem {{ width: 1.1pt; height: 6px; background: #000; }}
.tn-kids {{ display: flex; justify-content: center; gap: 4px; border-top: 1pt solid #000; padding-top: 5px; width: 100%; }}
.tn-leaf {{ flex: 1; display: flex; flex-direction: column; align-items: center; }}
.nl-svg {{ display: block; margin: 2px auto; }}
.sd-table {{ width: 100%; border-collapse: collapse; font-family: 'DejaVu Sans Mono', monospace; font-size: 7.4pt; margin: 2px 0; color: #000; }}
.sd-table td {{ padding: 1.5px 4px; vertical-align: top; }}
.sd-left {{ width: 22%; text-align: right; border-right: 1.2pt solid #000; font-weight: 700; }}
.sd-mid {{ width: 34%; text-align: left; padding-left: 5px; }}
.sd-right {{ width: 44%; text-align: left; font-family: 'Noto Sans Bengali', sans-serif; font-size: 7.0pt; color: #111; border-left: 0.75pt dashed #333; }}
.sd-sub .sd-mid {{ border-bottom: 1pt solid #000; }}
.sd-note {{ margin-left: 3px; color: #111; }}
.sd-res {{ font-size: 7.2pt; margin-top: 2px; border-top: 0.6pt dotted #333; padding-top: 2px; }}
.rc-table {{ width: 100%; border-collapse: collapse; font-size: 7.3pt; margin: 2px 0; color: #000; }}
.rc-table th {{ border: 0.8pt solid #000; background: #efefef; padding: 2px 3px; font-size: 6.8pt; }}
.rc-table td {{ border: 0.75pt solid #222; padding: 1.8px 4px; text-align: center; font-family: 'DejaVu Sans Mono', monospace; }}
.rc-op {{ width: 8%; font-weight: 700; border-right: none; }}
.rc-rep {{ border-left: 1.3pt solid #000; border-right: 1.3pt solid #000; }}
.rc-res td {{ border-top: 1.3pt solid #000; font-weight: 700; background: #f2f2f2; }}
.rc-arrow {{ font-size: 7.0pt; color: #000; margin: 2px 0 3.5px; padding: 2px 5px; border-left: 2pt solid #000; background: #f5f5f5; }}
.ms-wrap {{ display: flex; gap: 8px; flex-wrap: wrap; justify-content: center; }}
.ms-card {{ flex: 1; min-width: 105px; }}
.ms-table {{ width: 100%; border-collapse: collapse; margin: 2px auto; font-size: 7.6pt; color: #000; }}
.ms-table td {{ border: 0.95pt solid #000; text-align: center; padding: 3px; font-weight: 700; }}
/* Singapore Bar Model (v2.0) */
.bm-wrap {{ display: flex; flex-direction: column; gap: 5px; padding: 2px 0; }}
.bm-row {{ display: flex; align-items: center; gap: 6px; }}
.bm-label {{ width: 64px; font-size: 7.3pt; font-weight: 700; color: #000; text-align: right; flex-shrink: 0; line-height: 1.25; }}
.bm-track-wrap {{ flex: 1; display: flex; align-items: center; gap: 4px; }}
.bm-track {{ flex: 1; display: flex; border: 1.1pt solid #000; border-radius: 2px; overflow: hidden; min-height: 21px; }}
.bm-seg {{ display: flex; align-items: center; justify-content: center; padding: 2px 4px; font-size: 7.2pt; font-weight: 700; color: #000; border-right: 0.9pt solid #000; text-align: center; line-height: 1.2; background: #fff; }}
.bm-seg:last-child {{ border-right: none; }}
.bm-seg.bm-shade {{ background: #e8e8e8; }}
.bm-total {{ font-size: 7.1pt; font-weight: 700; color: #000; white-space: nowrap; border-left: 1.2pt solid #000; padding-left: 4px; }}
/* Algebra Area Model (v2.0) */
.am-wrap {{ display: flex; justify-content: center; padding: 2px 0; }}
.am-table {{ border-collapse: collapse; width: 92%; max-width: 245px; }}
.am-corner {{ border: none; width: 28px; }}
.am-top {{ border: none; font-size: 8.2pt; font-weight: 800; text-align: center; padding: 0 0 3px; color: #000; border-bottom: 1.3pt solid #000; }}
.am-side {{ border: none; font-size: 8.2pt; font-weight: 800; text-align: right; padding: 0 5px 0 0; color: #000; border-right: 1.3pt solid #000; }}
.am-cell {{ border: 1.1pt solid #000; text-align: center; padding: 10px 6px; vertical-align: middle; background: #fff; }}
.am-cell.am-shade {{ background: #ededed; }}
.am-lbl {{ font-size: 9.0pt; font-weight: 800; color: #000; }}
.am-sub {{ font-size: 6.9pt; font-weight: 600; color: #111; margin-top: 2px; }}
/* Decision Flowchart (v2.0) */
.df-wrap {{ display: flex; flex-direction: column; align-items: center; padding: 2px 0; }}
.df-root {{ border: 1.3pt solid #000; border-radius: 4px; padding: 3.5px 10px; font-size: 7.9pt; font-weight: 800; color: #000; background: #f2f2f2; text-align: center; }}
.df-trunk {{ width: 1.2pt; height: 8px; background: #000; }}
.df-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(125px, 1fr)); gap: 5px; width: 100%; border-top: 1.2pt solid #000; padding-top: 5px; }}
.df-card {{ display: flex; flex-direction: column; align-items: center; text-align: center; border: 0.9pt solid #000; border-radius: 3.5px; padding: 3.5px 4.5px; background: #fff; break-inside: avoid; }}
.df-stem {{ display: none; }}
.df-cue {{ font-size: 7.2pt; font-weight: 700; color: #000; line-height: 1.32; }}
.df-arrow {{ font-size: 8.5pt; font-weight: 800; line-height: 1.1; color: #000; margin: 1px 0; }}
.df-act {{ font-size: 7.2pt; font-weight: 600; color: #000; line-height: 1.32; }}
.df-tag {{ font-size: 6.8pt; padding: 0 3.5px; margin-right: 2px; }}
/* Smart Quick Revision Cheat Sheet (v2.1: auto-merges onto trailing page when it fits!) */
.cheat-page {{ break-inside: avoid; margin-top: 7px; padding-top: 6px; border-top: 1.5pt solid #000; }}
.cheat-page.force-break {{ page-break-before: always; break-before: page; border-top: none; padding-top: 0; margin-top: 0; }}
.cheat-banner {{ border: 1.4pt solid #000; border-radius: 5px; padding: 5px 9px; margin-bottom: 5px; display: flex; justify-content: space-between; align-items: center; }}
.cheat-banner h2 {{ font-size: 11.2pt; font-weight: 800; margin: 0; color: #000; }}
.cheat-grid {{ column-count: 2; column-gap: 5.5mm; column-rule: 0.8pt dashed #222; column-fill: balance; }}
.cheat-card {{ border: 0.9pt solid #000; border-radius: 4px; padding: 3.8px 6px; margin-bottom: 4px; break-inside: avoid; font-size: 7.6pt; line-height: 1.42; color: #000; }}
.cheat-card h3 {{ font-size: 8.0pt; font-weight: 800; margin: 0 0 1.8px; border-bottom: 0.7pt dotted #333; padding-bottom: 1.2px; color: #000; }}
.cheat-trap {{ font-size: 7.2pt; color: #111; margin-top: 1.8px; border-left: 1.8pt solid #000; padding-left: 4px; }}
/* Full-width compact end-strip outside .two-col (v2.1) */
.end-strip {{ display: grid; grid-template-columns: 61% 39%; gap: 6px; align-items: stretch; margin-top: 6px; break-inside: avoid; }}
.end-strip-right {{ display: flex; flex-direction: column; justify-content: space-between; gap: 4px; }}
.end-strip .gh-footer-box, .end-strip .ans-qr-box {{ margin-top: 0; }}
.end-strip .diag-table th, .end-strip .diag-table td {{ padding: 2px 2.5px; }}
/* Mini 20-Mark Class Test Scorecard & Duplex Rough Dot-Grid Page (v2.0) */
.mini-scorecard {{ border: 1.2pt solid #000; border-radius: 4px; padding: 4px 7px; margin-top: 5px; break-inside: avoid; }}
.mini-scorecard table {{ width: 100%; border-collapse: collapse; font-size: 7.6pt; margin-top: 2px; color: #000; }}
.mini-scorecard th, .mini-scorecard td {{ border: 0.85pt solid #000; padding: 3.5px 5px; text-align: center; }}
.mini-scorecard th {{ background: #efefef; font-weight: 800; }}
.rough-page {{ page-break-before: always; break-before: page; display: flex; flex-direction: column; height: 274mm; }}
.dot-grid {{ flex: 1; margin-top: 6px; border: 1.1pt solid #000; border-radius: 4px; display: flex; flex-direction: column; overflow: hidden; }}
.dot-grid-hdr {{ background: #fff; border-bottom: 0.85pt dashed #000; padding: 3px 8px; font-size: 7.8pt; font-weight: 700; color: #000; display: flex; justify-content: space-between; flex-shrink: 0; }}
.dot-grid-svg {{ flex: 1; width: 100%; height: 100%; display: block; }}
{"""
.two-col { column-gap: 5mm; }
.type-header { margin: 5px 0 3.5px; padding: 3.8px 6px; }
.box, .find-mistake-box { padding: 3.8px 5.5px; margin-bottom: 3.5px; }
.cq-box { padding: 3.8px 5.5px; margin-bottom: 3.5px; }
.q-item { margin-bottom: 2.8px; padding-bottom: 2px; }
.wline { height: 11.5px; }
.cheat-card { padding: 3.2px 5.5px; margin-bottom: 3.5px; }
.motive { margin: 3.5px 0; padding: 2px 6px; }
.readiness-box, .planner-box { padding: 3.5px 6px; margin-bottom: 4px; }
.cover-banner { padding: 5.5px 9px; margin-bottom: 4px; }
.meta-strip { padding: 2.5px 7px; margin-bottom: 4px; }
.tutor-box { margin-bottom: 4px; }
.rough-page { height: 278mm; }
""" if compact else ""}
"""

def generate_answer_key_md(data: dict) -> str:
    """Generate Normal-only self-check answer key Markdown (final answers ONLY, zero steps)."""
    lines = [
        f"# উত্তরমালা (শুধু চূড়ান্ত উত্তর) — {data.get('class_label_bn', '')}",
        f"## {data.get('chapter_title_bn', '')}",
        "",
        "> এটি শুধুমাত্র স্ব-যাচাইয়ের জন্য চূড়ান্ত উত্তরমালা (কোনো ধাপে ধাপে সমাধান নেই)।",
        "",
    ]
    rc = data.get("readiness_check")
    if rc and rc.get("items"):
        lines.append("### প্রস্তুতি যাচাই (Readiness Check)")
        for i, item in enumerate(rc["items"], 1):
            ans = item.get("answer_bn", "")
            if ans:
                lines.append(f"- **{i}.** {ans}")
        lines.append("")

    for t in data.get("types", []):
        lines.append(f"### {t.get('code', '')}: {t.get('title_bn', '')}")
        mcqs = t.get("mcqs", [])
        if mcqs:
            keys = ", ".join(f"`{q['id']}` ({q['correct_option']})" for q in mcqs if q.get("correct_option"))
            lines.append(f"- **MCQ:** {keys}")
        fm = t.get("find_mistake")
        if fm and fm.get("mistake_step"):
            lines.append(f"- **Find Mistake:** ভুল ধাপ = ধাপ {fm['mistake_step']}")
        shorts = t.get("short_questions", [])
        if shorts:
            sq_ans = []
            for q in shorts:
                fa = q.get("final_answer_bn") or q.get("answer_bn")
                if fa:
                    sq_ans.append(f"`{q['id']}`: {fa}")
            if sq_ans:
                lines.append(f"- **সংক্ষিপ্ত প্রশ্ন:** " + " | ".join(sq_ans))
        lines.append("")

    mixed = data.get("mixed_challenge", {})
    if mixed:
        m_mcqs = mixed.get("mcqs", [])
        if m_mcqs:
            keys = ", ".join(f"`{q['id']}` ({q['correct_option']})" for q in m_mcqs if q.get("correct_option"))
            lines.append("### মিক্সড চ্যালেঞ্জ")
            lines.append(f"- **MCQ:** {keys}")
        cr = mixed.get("cumulative_review") or []
        if cr:
            cr_ans = []
            for q in cr:
                fa = q.get("final_answer_bn") or q.get("answer_bn")
                if fa:
                    cr_ans.append(f"`{q['id']}`: {fa}")
            if cr_ans:
                lines.append(f"- **স্মৃতি যাচাই (Cumulative Review):** " + " | ".join(cr_ans))
        lines.append("")

    lines.append("---")
    lines.append(f"*প্রস্তুতকারক: {data.get('author_name_bn', 'আব্দুল্লাহ আল মাহমুদ')} ({data.get('author_phone_bn', '01404-793202')}) • MIT Open Education Resource*")
    return bn_to_en_digits("\n".join(lines) + "\n")

def render_mini_scorecard_html() -> str:
    return """
    <div class="mini-scorecard">
      <div class="box-title" style="border-bottom:0.7pt dotted #333;margin-bottom:2px;"><span>মিনি ক্লাস-টেস্ট স্কোরকার্ড (মোট নম্বর: 20)</span><span class="pill">মূল্যায়ন ছক</span></div>
      <table>
        <thead>
          <tr><th>MCQ (10)</th><th>SQ (4)</th><th>CQ (6)</th><th>মোট (20)</th><th>তারিখ</th><th>শিক্ষকের স্বাক্ষর</th></tr>
        </thead>
        <tbody>
          <tr><td style="height:22px;">_____ / 10</td><td>_____ / 4</td><td>_____ / 6</td><td>_____ / 20</td><td>___/___/___</td><td>_________________</td></tr>
        </tbody>
      </table>
    </div>
    """

def render_edition(data: dict, mode: str, variant: str = "normal", ch_dir: Path | None = None, include_rough_page: bool = False, compact: bool = False) -> str:
    is_teacher = (mode == "teacher")
    is_dec = (variant == "dec")
    author_name = data.get("author_name_bn", "আব্দুল্লাহ আল মাহমুদ")
    author_phone = bn_to_en_digits(data.get("author_phone_bn", "01404-793202"))
    repo_url = data.get("github_repo_url", GITHUB_REPO_URL)
    gh_qr = qr_data_uri(repo_url)
    footer_ch = f"{data.get('class_label_bn', '')} • {data.get('chapter_title_bn', '')}"

    # Normal-only self-check answer key QR URL (NEVER rendered on DEC edition!)
    answer_key_qr = ""
    if not is_teacher and not is_dec:
        if data.get("normal_answer_qr_url"):
            ak_url = data["normal_answer_qr_url"]
        else:
            rel_ch = "chapters"
            if ch_dir is not None:
                try:
                    rel_ch = ch_dir.resolve().relative_to(REPO.resolve()).as_posix()
                except ValueError:
                    rel_ch = f"chapters/{ch_dir.parent.name}/{ch_dir.name}"
            ak_url = f"{repo_url}/blob/main/{rel_ch}/output/answer_key.md"
        answer_key_qr = qr_data_uri(ak_url)

    edition_label = "TEACHER MASTER EDITION" if is_teacher else "STUDENT PRACTICE EDITION"
    subtitle = (
        "শিক্ষকের পূর্ণাঙ্গ সমাধানপত্র: প্রতিটি প্রশ্নের ধাপে ধাপে বোর্ড-মানের উত্তর ও MCQ শর্টকাট"
        if is_teacher
        else "নিজে নিজে বুঝে নেওয়ার ও হাতে-কলমে চর্চার অনুশীলন খাতা"
    )

    css = make_css(is_dec, author_name, author_phone, footer_ch, compact=compact)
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

    # v2.0 Teacher 1-Page Compact Class Planner (Teacher Master Edition ONLY)
    planner = data.get("teacher_class_planner")
    if is_teacher and planner:
        p_rows = []
        for row in planner:
            p_rows.append(
                f"<tr>"
                f"<td><b>{esc(row.get('type_code',''))}</b></td>"
                f"<td>{safe_rich(row.get('board_examples_bn',''))}</td>"
                f"<td>{safe_rich(row.get('cw_bn',''))}</td>"
                f"<td>{safe_rich(row.get('hw_bn',''))}</td>"
                f"<td>{safe_rich(row.get('common_stick_bn',''))}</td>"
                f"</tr>"
            )
        parts.append(f"""
        <div class="planner-box">
          <div class="box-title"><span>শিক্ষকের ক্লাস প্ল্যানার (বোর্ড • CW • HW • দুর্বল জায়গা)</span>{DOODLE_PEN}</div>
          <table class="planner-table">
            <thead>
              <tr><th style="width:11%;">টাইপ</th><th style="width:20%;">বোর্ডে উদাহরণ</th><th style="width:20%;">ক্লাসওয়ার্ক (CW)</th><th style="width:20%;">হোমওয়ার্ক (HW)</th><th style="width:29%;">শিক্ষার্থীরা যেখানে আটকায়</th></tr>
            </thead>
            <tbody>{"".join(p_rows)}</tbody>
          </table>
        </div>""")

    # v2.0 Chapter-Start 2-Minute Diagnostic Readiness Check (readiness_check)
    rc = data.get("readiness_check")
    if rc and rc.get("items"):
        rc_title = esc(rc.get("title_bn", "2-মিনিটের প্রস্তুতি যাচাই (Readiness Check)"))
        rc_inst = safe_rich(rc.get("instruction_bn", "3টির মধ্যে 2টির কম পারলে ডানপাশের QR স্ক্যান করে আগে আগের শ্রেণির বেসিক ঝালাই করে নাও।"))
        rc_qr = qr_data_uri(rc.get("qr_url", ""))
        items_html = []
        for idx, it in enumerate(rc["items"], 1):
            ans_line = f'<div style="margin-top:2px;font-weight:700;border-top:0.6pt dotted #333;padding-top:1px;">উত্তর: {safe_rich(it["answer_bn"])}</div>' if (is_teacher and it.get("answer_bn")) else ""
            items_html.append(f'<div class="readiness-item"><b>{idx}.</b> {safe_rich(it.get("question_bn",""))}{ans_line}</div>')
        qr_html = f'<div class="bridge-qr-wrap"><img src="{rc_qr}" alt="Readiness QR" style="width:42px;height:42px;border:0.85pt solid #000;padding:1px;background:#fff;"><div class="qr-label">বেসিক ঝালাই</div></div>' if rc_qr else ""
        parts.append(f"""
        <div class="readiness-box">
          <div class="box-title"><span>{rc_title}</span><span class="pill">প্রাক-প্রস্তুতি</span></div>
          <div class="readiness-body">
            <div style="flex:1;">
              <div style="font-size:7.2pt;font-weight:600;color:#111;">{rc_inst}</div>
              <div class="readiness-grid">{"".join(items_html)}</div>
            </div>
            {qr_html}
          </div>
        </div>""")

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
            if hb.get("self_explanation_prompt_bn"):
                parts.append(f'<div class="self-exp"><b>যৌক্তিক ব্যাখ্যা:</b> {safe_rich(hb["self_explanation_prompt_bn"])}<div class="wline" style="height:14px;"></div></div>')
            parts.append('</div>')

            parts.append(f'<div class="box trap"><div class="box-title"><span>সতর্কতা বক্স (যেখানে বেশি ভুল হয়)</span>{DOODLE_STAR}</div><div class="concept-line">{safe_rich(t["trap_alert_bn"])}</div></div>')

            fm = t.get("find_mistake")
            if fm:
                fm_steps = "".join(f'<div class="fm-step"><b>ধাপ {i}:</b> {safe_rich(st)}</div>' for i, st in enumerate(fm.get("flawed_steps_bn", []), 1))
                fm_prompt = safe_rich(fm.get("prompt_bn", "উপরের সমাধানে কোন ধাপে ভুল রয়েছে এবং সঠিক যুক্তি কী? সংক্ষেপে লেখো।"))
                parts.append(
                    f'<div class="find-mistake-box">'
                    f'<div class="box-title"><span>Find Mistake</span><span class="pill">ত্রুটি শনাক্তকরণ</span></div>'
                    f'<div class="concept-line"><b>প্রশ্ন:</b> {safe_rich(fm.get("question_bn",""))}</div>'
                    f'{fm_steps}'
                    f'<div class="concept-line" style="margin-top:2.5px;"><b>নির্দেশনা:</b> {fm_prompt}</div>'
                    f'<div class="workspace"><div class="wline"></div><div class="wline"></div></div>'
                    f'</div>'
                )
        else:
            hb = t["half_solved_bridge"]
            se_ans = f'<div style="margin-top:2px;font-size:7.3pt;"><b>যৌক্তিক ব্যাখ্যার উত্তর:</b> {safe_rich(hb["self_explanation_answer_bn"])}</div>' if hb.get("self_explanation_answer_bn") else ""
            parts.append(f'<div class="box dashed"><div class="box-title"><span>হাত ধরে করো — সমাধান</span></div><div class="concept-line"><b>প্রশ্ন:</b> {safe_rich(hb["question_bn"])}</div><div class="ans-box"><b>সমাধান:</b> {safe_rich(hb["teacher_solution_bn"])}{se_ans}</div></div>')
            fm = t.get("find_mistake")
            if fm:
                parts.append(
                    f'<div class="find-mistake-box">'
                    f'<div class="box-title"><span>Find Mistake — সমাধান</span><span class="pill">ভুল ধাপ: ধাপ {esc(fm.get("mistake_step",""))}</span></div>'
                    f'<div class="concept-line"><b>প্রশ্ন:</b> {safe_rich(fm.get("question_bn",""))}</div>'
                    f'<div class="ans-box"><b>সংশোধন ও ব্যাখ্যা:</b> {safe_rich(fm.get("correction_bn",""))}</div>'
                    f'</div>'
                )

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
                if q.get("board_marking_tip_bn"):
                    tip_lbl = "বোর্ড পরীক্ষকের নম্বর বণ্টন:" if is_teacher else "নম্বর সংরক্ষণের টিপস:"
                    parts.append(f'<div class="board-tip"><b>{tip_lbl}</b> {safe_rich(q["board_marking_tip_bn"])}</div>')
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
                parts.append(f'<div class="cq-part"><b>({p_item["label"]})</b> {safe_rich(p_item["question_bn"])} <span style="font-size:6.8pt;color:#111;font-weight:600;">[{p_item["marks"]}]</span>')
                if is_teacher:
                    parts.append(f'<div class="ans-box">{safe_rich(p_item["teacher_solution_bn"])}</div>')
                parts.append('</div>')
            if q.get("board_marking_tip_bn"):
                tip_lbl = "বোর্ড পরীক্ষকের নম্বর বণ্টন:" if is_teacher else "নম্বর সংরক্ষণের টিপস:"
                parts.append(f'<div class="board-tip"><b>{tip_lbl}</b> {safe_rich(q["board_marking_tip_bn"])}</div>')
            parts.append('</div>')

        cum_rev = mixed.get("cumulative_review") or []
        if cum_rev:
            parts.append('<div class="cum-rev-box">')
            parts.append('<div class="box-title"><span>আগের অধ্যায় থেকে স্মৃতি যাচাই (Cumulative Review)</span><span class="pill">Spaced Review</span></div>')
            for q in cum_rev:
                src_tag = f' <span class="pill dash">{esc(q["source_chapter_bn"])}</span>' if q.get("source_chapter_bn") else ""
                parts.append(f'<div class="q-item"><div class="q-head"><div class="q-text">{"" if is_teacher else "☐ "}<b>{esc(q["id"])}.</b> {safe_rich(q.get("question_bn",""))}{src_tag}</div></div>')
                if not is_teacher:
                    wl = q.get("workspace_lines", 2)
                    if wl > 0:
                        parts.append('<div class="workspace">' + '<div class="wline"></div>' * wl + '</div>')
                else:
                    parts.append(f'<div class="ans-box"><b>সমাধান:</b> {safe_rich(q.get("teacher_solution_bn",""))}</div>')
                parts.append('</div>')
            parts.append('</div>')

    parts.append('</div>')  # close two-col

    dec_footer_line = f'<b>{DEC_NAME_EN}</b> • ঠিকানা: {DEC_ADDRESS_BN}<br>' if is_dec else ""
    gh_footer_html = f"""
    <div class="gh-footer-box">
      <div style="flex:1;">
        {dec_footer_line}
        <b>প্রস্তুতকারক:</b> {esc(author_name)} ({esc(author_phone)}) &nbsp;•&nbsp; <b>লাইসেন্স:</b> MIT Open Education Resource<br>
        <b>নতুন উৎস বা নতুন নিয়ম সংযোজন করে সহযোগিতা করুন।</b>
      </div>
      {'<div class="gh-footer-qr"><img src="' + gh_qr + '" alt="GitHub QR"><div class="qr-label">GitHub স্ক্যান</div></div>' if gh_qr else ''}
    </div>
    """

    if not is_teacher:
        diag_rows = "".join(
            f'<tr><td><b>{esc(t["code"])}</b></td><td>☐</td><td>☐</td><td>☐</td><td style="font-size:6.8pt;">সূত্র / চিহ্ন / প্রশ্ন / সময়</td><td>___/___</td><td>___/___</td></tr>'
            for t in data["types"]
        )
        ans_qr_html = ""
        if not is_dec and answer_key_qr:
            ans_qr_html = f"""
            <div class="ans-qr-box">
              <div>
                <b>স্ব-যাচাই উত্তরপত্র (শুধু উত্তর):</b> অনুশীলনী শেষে QR স্ক্যান করে চূড়ান্ত উত্তর মিলিয়ে নাও।<br>
                <span style="font-size:6.8pt;color:#111;">(শুধু চূড়ান্ত উত্তর — সমাধান নয়।)</span>
              </div>
              <div class="gh-footer-qr"><img src="{answer_key_qr}" alt="Answer Key QR"><div class="qr-label">উত্তরমালা</div></div>
            </div>"""
        parts.append(f"""
        <div class="end-strip">
          <div class="box" style="margin-bottom:0;">
            <div class="box-title"><span>আমার দুর্বলতা ট্র্যাকার (নিজেকে যাচাই করো)</span>{DOODLE_BULB}</div>
            <table class="diag-table">
              <thead>
                <tr><th>টাইপ</th><th>✓ নিজেই</th><th>~ হিন্টে</th><th>✗ আটকেছি</th><th>ভুলের কারণ</th><th>রিভিশন 1</th><th>রিভিশন 2</th></tr>
              </thead>
              <tbody>{diag_rows}</tbody>
            </table>
            <div style="font-size:6.9pt;margin-top:2px;color:#000;"><b>ভুলের কোড:</b> (ক) সূত্র মনে ছিল না &nbsp; (খ) চিহ্ন/হিসাব ভুল &nbsp; (গ) প্রশ্ন বুঝতে ভুল &nbsp; (ঘ) সময় কম</div>
            <div style="font-size:7.1pt;margin-top:3px;border-top:0.75pt dashed #111;padding-top:2px;color:#000;"><b>শিক্ষকের মন্তব্য:</b> __________________________ &nbsp; <b>স্বাক্ষর:</b> _________</div>
          </div>
          <div class="end-strip-right">
            {gh_footer_html}
            {ans_qr_html}
          </div>
        </div>
        """)
    else:
        parts.append(gh_footer_html)

    # Smart Quick-Revision Cheat Sheet at the end of Student Edition (auto-merges onto trailing page when it fits!)
    cs = data.get("cheat_sheet")
    if not is_teacher and cs:
        parts.append('<div class="cheat-page">')
        parts.append(f'<div class="cheat-banner"><div><h2>{esc(cs["title_bn"])}</h2><div style="font-size:7.5pt;color:#111;font-weight:600;">{esc(cs.get("subtitle_bn", "পরীক্ষার আগে 5 মিনিটে দ্রুত রিভিশন"))}</div></div>{DOODLE_STAR}</div>')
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
        parts.append('</div>')
        if cs.get("decision_flowchart"):
            df_title = esc(cs["decision_flowchart"].get("title_bn", "প্রশ্ন চেনার ডিসিশন ফ্লোচার্ট (কোন প্রশ্ন দেখলে কোন সূত্র?)"))
            parts.append(f'<div class="box" style="margin-top:4.5px;"><div class="box-title"><span>{df_title}</span>{DOODLE_COMPASS}</div>{render_decision_flowchart_html(cs["decision_flowchart"])}</div>')
        if not include_rough_page:
            parts.append(render_mini_scorecard_html())
        parts.append('</div>')

    # Optional Duplex Even-Page Dot-Grid Rough Sheet + 20-Mark Mini Scorecard (Student PDFs when naturally odd)
    if not is_teacher and include_rough_page:
        dot_svg = (
            '<svg class="dot-grid-svg" xmlns="http://www.w3.org/2000/svg" width="100%" height="100%">'
            '<defs><pattern id="dg5mm" width="14.2" height="14.2" patternUnits="userSpaceOnUse">'
            '<circle cx="7.1" cy="7.1" r="0.95" fill="#222"/></pattern></defs>'
            '<rect width="100%" height="100%" fill="url(#dg5mm)"/></svg>'
        )
        parts.append('<div class="rough-page">')
        parts.append(render_mini_scorecard_html())
        parts.append(
            '<div class="dot-grid">'
            '<div class="dot-grid-hdr"><span>রাফ খাতা ও নোট (Dot-Grid)</span><span>অধ্যায়ের কঠিন ধাপ, সূত্র বা বাড়তি হিসাব এখানে লিখে রাখো</span></div>'
            f'{dot_svg}'
            '</div>'
        )
        parts.append('</div>')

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

def get_pdf_pages(pdf_path: Path) -> int:
    out = subprocess.check_output(["pdfinfo", str(pdf_path)], text=True)
    m = re.search(r"^Pages:\s*(\d+)", out, re.MULTILINE)
    return int(m.group(1)) if m else 0

def inspect_pdf_layout(pdf_path: Path) -> tuple[int, list[tuple[int, float, float, float]]]:
    """Return (page_count, [(page_num, max_y_pct, left_pct, right_pct), ...]) ignoring watermark & footer."""
    import tempfile
    from PIL import Image
    with tempfile.TemporaryDirectory() as tmp:
        pfx = str(Path(tmp) / "p")
        subprocess.run(["pdftoppm", "-png", "-r", "60", str(pdf_path), pfx], check=True)
        imgs = sorted(Path(tmp).glob("p*.png"))
        stats = []
        for idx, img_p in enumerate(imgs, 1):
            im = Image.open(img_p).convert("L")
            w, h = im.size
            crop = im.crop((0, int(h * 0.03), w, int(h * 0.93)))
            cw, ch = crop.size
            px = crop.load()
            max_y = 0
            l_rows = 0
            r_rows = 0
            for y in range(ch):
                l_cnt = sum(1 for x in range(0, cw // 2 - 6, 3) if px[x, y] < 140)
                r_cnt = sum(1 for x in range(cw // 2 + 6, cw, 3) if px[x, y] < 140)
                if l_cnt >= 3:
                    l_rows += 1
                if r_cnt >= 3:
                    r_rows += 1
                if (l_cnt + r_cnt) >= 4:
                    max_y = y
            stats.append((idx, round(max_y / ch * 100.0, 1), round(l_rows / ch * 100.0, 1), round(r_rows / ch * 100.0, 1)))
        return len(imgs), stats

def build_pdf(html_str: str, pdf_path: Path, quiet: bool = False):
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
    pages = get_pdf_pages(pdf_path)
    if not quiet:
        parity = "even" if pages % 2 == 0 else "odd"
        print(f"Built {pdf_path} ({pdf_path.stat().st_size:,} bytes, {pages}p, {parity})")
    return pages

def _tail_str(stats: list[tuple[int, float, float, float]]) -> str:
    return " | ".join(f"p{p}:y={y}%/L{int(l)}/R{int(r)}" for p, y, l, r in stats[-2:])

def build_pdf_student_smart(data: dict, variant: str, ch_dir: Path, pdf_path: Path, allow_even_pad: bool = True):
    import shutil, tempfile
    with tempfile.TemporaryDirectory() as tmp:
        cand_norm = Path(tmp) / "norm.pdf"
        html_norm = render_edition(data, "student", variant, ch_dir=ch_dir, include_rough_page=False, compact=False)
        assert not any(c in "০১২৩৪৫৬৭৮৯" for c in html_norm), f"Bengali digit leaked in student_{variant}!"
        build_pdf(html_norm, cand_norm, quiet=True)
        p_norm, st_norm = inspect_pdf_layout(cand_norm)

        chosen_compact = False
        chosen_pdf = cand_norm
        p_win, st_win = p_norm, st_norm

        need_try_compact = (
            (p_norm % 2 == 1)
            or (st_norm and st_norm[-1][1] < 55.0)
            or (len(st_norm) >= 2 and st_norm[-2][1] < 58.0)
        )
        if need_try_compact:
            cand_comp = Path(tmp) / "comp.pdf"
            html_comp = render_edition(data, "student", variant, ch_dir=ch_dir, include_rough_page=False, compact=True)
            assert not any(c in "০১২৩৪৫৬৭৮৯" for c in html_comp), f"Bengali digit leaked in student_{variant}_compact!"
            build_pdf(html_comp, cand_comp, quiet=True)
            p_comp, st_comp = inspect_pdf_layout(cand_comp)
            if (p_comp < p_norm) or (p_comp == p_norm and p_comp % 2 == 0 and p_norm % 2 == 1):
                chosen_compact = True
                chosen_pdf = cand_comp
                p_win, st_win = p_comp, st_comp

        padded = False
        if allow_even_pad and p_win % 2 == 1:
            cand_even = Path(tmp) / "even.pdf"
            html_even = render_edition(data, "student", variant, ch_dir=ch_dir, include_rough_page=True, compact=chosen_compact)
            assert not any(c in "০১২৩৪৫৬৭৮৯" for c in html_even), f"Bengali digit leaked in student_{variant}_rough!"
            build_pdf(html_even, cand_even, quiet=True)
            p_even, st_even = inspect_pdf_layout(cand_even)
            if p_even % 2 == 0:
                chosen_pdf = cand_even
                p_win, st_win = p_even, st_even
                padded = True
            else:
                # Edge case: removing .mini-scorecard from .cheat-page let it pull onto the previous page!
                # First try compact=True without rough page (often yields clean EVEN with zero extra page).
                cand_nr = Path(tmp) / "nr_comp.pdf"
                html_nr = render_edition(data, "student", variant, ch_dir=ch_dir, include_rough_page=False, compact=True)
                build_pdf(html_nr, cand_nr, quiet=True)
                p_nr, st_nr = inspect_pdf_layout(cand_nr)
                if p_nr % 2 == 0:
                    chosen_compact = True
                    chosen_pdf = cand_nr
                    p_win, st_win = p_nr, st_nr
                else:
                    # Fallback: force .cheat-page onto fresh page? No, keep original odd + rough -> guaranteed even
                    html_fb = render_edition(data, "student", variant, ch_dir=ch_dir, include_rough_page=True, compact=True)
                    html_fb = html_fb.replace('<div class="cheat-page">', '<div class="cheat-page force-break">', 1)
                    build_pdf(html_fb, cand_even, quiet=True)
                    p_fb, st_fb = inspect_pdf_layout(cand_even)
                    chosen_compact = True
                    chosen_pdf = cand_even
                    p_win, st_win = p_fb, st_fb
                    padded = True

        shutil.copy2(chosen_pdf, pdf_path)
    tag = "compact" if chosen_compact else "normal"
    if padded:
        tag += "+EVEN-PAD"
    print(f"Built {pdf_path} ({pdf_path.stat().st_size:,} bytes, {p_win}p, {'even' if p_win%2==0 else 'odd'}, {tag}) [{_tail_str(st_win)}]")
    return p_win

def build_pdf_teacher_smart(data: dict, variant: str, ch_dir: Path, pdf_path: Path):
    import shutil, tempfile
    with tempfile.TemporaryDirectory() as tmp:
        cand_norm = Path(tmp) / "norm.pdf"
        html_norm = render_edition(data, "teacher", variant, ch_dir=ch_dir, compact=False)
        assert not any(c in "০১২৩৪৫৬৭৮৯" for c in html_norm), f"Bengali digit leaked in teacher_{variant}!"
        build_pdf(html_norm, cand_norm, quiet=True)
        p_norm, st_norm = inspect_pdf_layout(cand_norm)

        chosen_compact = False
        chosen_pdf = cand_norm
        p_win, st_win = p_norm, st_norm

        last = st_norm[-1] if st_norm else (1, 100.0, 50.0, 50.0)
        if last[1] < 50.0 or (last[3] < 10.0 and last[2] < 48.0):
            cand_comp = Path(tmp) / "comp.pdf"
            html_comp = render_edition(data, "teacher", variant, ch_dir=ch_dir, compact=True)
            assert not any(c in "০১২৩৪৫৬৭৮৯" for c in html_comp), f"Bengali digit leaked in teacher_{variant}_compact!"
            build_pdf(html_comp, cand_comp, quiet=True)
            p_comp, st_comp = inspect_pdf_layout(cand_comp)
            if p_comp < p_norm:
                chosen_compact = True
                chosen_pdf = cand_comp
                p_win, st_win = p_comp, st_comp

        shutil.copy2(chosen_pdf, pdf_path)
    tag = "compact" if chosen_compact else "normal"
    print(f"Built {pdf_path} ({pdf_path.stat().st_size:,} bytes, {p_win}p, {'even' if p_win%2==0 else 'odd'}, {tag}) [{_tail_str(st_win)}]")
    return p_win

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
    parser.add_argument("--no-even-pad", action="store_true", help="Disable auto even-page Dot-Grid Rough Sheet padding")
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

    s_norm = render_edition(data, "student", "normal", ch_dir=ch_dir, include_rough_page=False)
    t_norm = render_edition(data, "teacher", "normal", ch_dir=ch_dir)
    s_dec = render_edition(data, "student", "dec", ch_dir=ch_dir, include_rough_page=False)
    t_dec = render_edition(data, "teacher", "dec", ch_dir=ch_dir)
    ak_md = generate_answer_key_md(data)

    for name, txt_out in [("student_normal", s_norm), ("teacher_normal", t_norm), ("student_dec", s_dec), ("teacher_dec", t_dec), ("answer_key_md", ak_md)]:
        assert not any(c in "০১২৩৪৫৬৭৮৯" for c in txt_out), f"Bengali digit leaked in {name}!"

    if args.dry_run_html:
        print(
            f"[DRY-RUN OK] {data['chapter_id']} | "
            f"student={len(s_norm):,}B, teacher={len(t_norm):,}B, "
            f"dec_s={len(s_dec):,}B, dec_t={len(t_dec):,}B, ak_md={len(ak_md):,}B | "
            f"names={fnames['student_normal']}, {fnames['student_dec']} | 0 Bengali digits | 0 PDFs written"
        )
        return

    out_dir.mkdir(parents=True, exist_ok=True)
    dec_dir.mkdir(parents=True, exist_ok=True)
    ak_path = out_dir / "answer_key.md"
    ak_path.write_text(ak_md, encoding="utf-8")
    print(f"Wrote {ak_path} ({ak_path.stat().st_size:,} bytes)")

    allow_pad = not args.no_even_pad
    build_pdf_student_smart(data, "normal", ch_dir, out_dir / fnames["student_normal"], allow_even_pad=allow_pad)
    build_pdf_teacher_smart(data, "normal", ch_dir, out_dir / fnames["teacher_normal"])
    build_pdf_student_smart(data, "dec", ch_dir, dec_dir / fnames["student_dec"], allow_even_pad=allow_pad)
    build_pdf_teacher_smart(data, "dec", ch_dir, dec_dir / fnames["teacher_dec"])

if __name__ == "__main__":
    main()
