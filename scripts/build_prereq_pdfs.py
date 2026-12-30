#!/usr/bin/env python3
"""
Builds two clean, mobile-readable Bangla prerequisite mini-note PDFs for Class 9 Ch 1
so students can scan a QR code and immediately refresh Class 6-7 basics.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright

REPO = Path("/home/antigravity/nctb-math-mastery-notebooks")
KATEX_DIST = REPO / "scripts/assets/katex/node_modules/katex/dist"
OUT_DIR = REPO / "chapters/class-09/ch-01-real-numbers/output/prereqs"
OUT_DIR.mkdir(parents=True, exist_ok=True)

COMMON_HEAD = f"""<!DOCTYPE html>
<html lang="bn">
<head>
<meta charset="utf-8">
<link rel="stylesheet" href="file://{KATEX_DIST}/katex.min.css">
<script src="file://{KATEX_DIST}/katex.min.js"></script>
<script src="file://{KATEX_DIST}/contrib/auto-render.min.js"></script>
<style>
  @page {{ size: A5; margin: 10mm 9mm; }}
  * {{ box-sizing: border-box; }}
  body {{
    font-family: 'Noto Sans Bengali', 'Hind Siliguri', sans-serif;
    font-size: 10.5pt; line-height: 1.55; color: #111; background: #fff; margin: 0;
  }}
  .header {{
    border: 1.4pt solid #111; border-radius: 6px; padding: 8px 12px; margin-bottom: 10px;
  }}
  .tag {{ font-size: 8.5pt; font-weight: 700; letter-spacing: 0.3px; text-transform: uppercase; border-bottom: 1pt dashed #555; padding-bottom: 3px; margin-bottom: 4px; }}
  h1 {{ font-size: 14pt; margin: 4px 0 2px; }}
  .sub {{ font-size: 9pt; color: #333; margin: 0; }}
  .box {{ border: 1pt solid #333; border-radius: 5px; padding: 7px 10px; margin-bottom: 9px; page-break-inside: avoid; }}
  .box.dashed {{ border-style: dashed; }}
  h2 {{ font-size: 11pt; margin: 0 0 5px; border-bottom: 0.8pt solid #999; padding-bottom: 2px; }}
  ul {{ margin: 4px 0 4px 18px; padding: 0; }}
  li {{ margin-bottom: 3px; }}
  .step {{ margin: 4px 0; padding-left: 8px; border-left: 2pt solid #555; }}
  .why {{ font-size: 8.8pt; color: #333; font-style: italic; }}
  table {{ width: 100%; border-collapse: collapse; margin: 6px 0; font-size: 9.5pt; }}
  th, td {{ border: 0.8pt solid #444; padding: 4px 6px; text-align: left; }}
  th {{ background: #f2f2f2; }}
  .foot {{ font-size: 8pt; color: #444; text-align: center; border-top: 0.8pt dashed #888; padding-top: 5px; margin-top: 10px; }}
</style>
</head>
<body>
"""

COMMON_TAIL = """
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
"""

DOC1 = COMMON_HEAD + """
<div class="header">
  <div class="tag">Vertical Knowledge Bridge • Class 7 → Class 9 Ch 1</div>
  <h1>মূলদ-অমূলদ ও বর্গমূলের প্রাথমিক ধারণা</h1>
  <p class="sub">নবম শ্রেণির অধ্যায় ১ (বাস্তব সংখ্যা) শুরুর আগে মাত্র ৫ মিনিটে পুরাতন বেসিক রিভিশন</p>
</div>

<div class="box">
  <h2>১. পূর্ণবর্গ সংখ্যা (Perfect Square) চেনার সহজ উপায়</h2>
  <ul>
    <li>কোনো পূর্ণসংখ্যাকে সেই সংখ্যা দিয়ে গুণ করলে যে গুণফল পাওয়া যায়, তা <b>পূর্ণবর্গ</b>। যেমন: $1^2=1, 2^2=4, 3^2=9, 4^2=16, 5^2=25$।</li>
    <li><b>দ্রুত ট্রিক:</b> কোনো সংখ্যার একক স্থানে <b>$2, 3, 7$ বা $8$</b> থাকলে সেটি <b>কখনোই</b> পূর্ণবর্গ হবে না!</li>
    <li>একইভাবে, সংখ্যার শেষে <b>বিজোড় সংখ্যক শূন্য</b> (যেমন: $10, 1000$) থাকলেও তা পূর্ণবর্গ নয়।</li>
  </ul>
</div>

<div class="box">
  <h2>২. মূলদ বনাম অমূলদ সংখ্যা (এক নজরে)</h2>
  <table>
    <tr><th>বৈশিষ্ট্য</th><th>মূলদ সংখ্যা ($\\mathbb{Q}$)</th><th>অমূলদ সংখ্যা ($\\mathbb{Q}'$)</th></tr>
    <tr><td>ভগ্নাংশের আকার</td><td>$\\frac{p}{q}$ আকারে লেখা যায় ($q \\neq 0$)</td><td>$\\frac{p}{q}$ আকারে লেখা যায় <b>না</b></td></tr>
    <tr><td>বর্গমূল উদাহরণ</td><td>$\\sqrt{4}=2,\\; \\sqrt{9}=3,\\; \\sqrt{1.44}=1.2$</td><td>$\\sqrt{2},\\; \\sqrt{3},\\; \\sqrt{5},\\; \\sqrt{7}$</td></tr>
    <tr><td>দশমিক রূপ</td><td>সসীম বা আবৃত (পৌনঃপুনিক)</td><td>অসীম ও অনাবৃত (প্যাটার্ন নেই)</td></tr>
  </table>
</div>

<div class="box">
  <h2>৩. ভাগ প্রক্রিয়ায় বর্গমূল নির্ণয় (ধাপে ধাপে $\\sqrt{2}$)</h2>
  <p style="margin:2px 0;"><b>ধাপ ১:</b> দশমিকের আগে ও পরে <b>জোড়া</b> বানাও → $2.00\\,00\\,00$</p>
  <div class="step">$1^2 = 1 \\le 2$ (কিন্তু $2^2 = 4 > 2$) → প্রথম অঙ্ক <b>$1$</b>, ভাগশেষ $2-1 = 1$।<br><span class="why">কীভাবে আসলো: ২ এর ঠিক আগের পূর্ণবর্গ সংখ্যা ১।</span></div>
  <div class="step">দশমিক বসিয়ে পরের জোড়া ($00$) নামাও → ভাজ্য <b>$100$</b>। ভাগফলের দ্বিগুণ $1\\times 2 = 2$ বসাও।<br><span class="why">নিয়ম: প্রতি ধাপে ভাগফলকে ২ দিয়ে গুণ করে বাম পাশে বসাতে হয়।</span></div>
  <div class="step">$24 \\times 4 = 96 \\le 100$ (কিন্তু $25 \\times 5 = 125 > 100$) → পরের অঙ্ক <b>$4$</b>, ভাগশেষ $4$।<br><span class="why">নিয়ম: ২-এর পাশে এমন অঙ্ক বসাব যেন একই অঙ্ক দিয়ে গুণ করলে ১০০ না ছাড়ায়।</span></div>
  <div class="step">পরের জোড়া $00$ নামিয়ে ভাজ্য $400$। ভাগফল $14$ এর দ্বিগুণ $28$। $281 \\times 1 = 281$ → পরের অঙ্ক <b>$1$</b>।</div>
  <p style="margin:4px 0 0;"><b>ফলাফল:</b> $\\sqrt{2} \\approx 1.414213...$ (তিন দশমিক স্থান পর্যন্ত $1.414$, আসন্ন মান $1.41$)।</p>
</div>

<div class="box dashed">
  <h2>৪. আসন্ন মান ও রাউন্ডিং (Rounding) নিয়ম</h2>
  <ul>
    <li>৩ দশমিক স্থান পর্যন্ত চাইলে <b>৪র্থ ঘর</b> দেখো।</li>
    <li>৪র্থ ঘর <b>$5$ বা তার বড়</b> হলে ৩য় ঘরের সাথে $+1$ যোগ করো। (যেমন: $1.73205 \\approx 1.732$, কিন্তু $2.23606 \\approx 2.236$, $1.4149 \\approx 1.415$)।</li>
    <li><b>কমন ভুল:</b> অনেকেই $2.64575$ কে ৩ দশমিক স্থানে $2.645$ লিখে ফেলে—সঠিক উত্তর হবে <b>$2.646$</b> (কারণ ৪র্থ অঙ্ক $7 \\ge 5$)!</li>
  </ul>
</div>

<div class="box">
  <h2>৫. সহমৌলিক সংখ্যা (Co-prime) — প্রমাণের চাবিকাঠি!</h2>
  <p style="margin:2px 0;">যে দুটি স্বাভাবিক সংখ্যার <b>১ ছাড়া আর কোনো সাধারণ উৎপাদক নেই</b> (অর্থাৎ গ.সা.গু. $= 1$), তাদের সহমৌলিক বলে।</p>
  <ul>
    <li>যেমন: $(3, 5)$, $(8, 15)$, $(4, 9)$ সহমৌলিক।</li>
    <li>যেমন: $(6, 9)$ সহমৌলিক <b>নয়</b> (কারণ দুটোই $3$ দিয়ে বিভাজ্য)।</li>
    <li><i>মনে রাখো:</i> $\\sqrt{2}$ অমূলদ প্রমাণে আমরা ধরে নিই $\\sqrt{2} = \\frac{p}{q}$ যেখানে $p, q$ সহমৌলিক ও $q > 1$!</li>
  </ul>
</div>
<div class="foot">NCTB Math Mastery Notebooks • MIT Open Education Resource • মোবাইল রিড-অনলি ফ্রেন্ডলি সংস্করণ</div>
""" + COMMON_TAIL

DOC2 = COMMON_HEAD + """
<div class="header">
  <div class="tag">Vertical Knowledge Bridge • Class 6–7 → Class 9 Ch 1</div>
  <h1>সাধারণ ও দশমিক ভগ্নাংশের মৌলিক নিয়ম</h1>
  <p class="sub">আবৃত দশমিক (পৌনঃপুনিক) করার আগে সাধারণ ভগ্নাংশের ঝটপট রিভিশন</p>
</div>

<div class="box">
  <h2>১. সাধারণ ভগ্নাংশের প্রকারভেদ</h2>
  <ul>
    <li><b>প্রকৃত ভগ্নাংশ:</b> লব $&lt;$ হর (যেমন: $\\frac{2}{5},\\; \\frac{7}{9}$) — মান সবসময় $1$-এর কম।</li>
    <li><b>অপ্রকৃত ভগ্নাংশ:</b> লব $\\ge$ হর (যেমন: $\\frac{7}{4},\\; \\frac{11}{3}$) — মান $1$ বা তার বেশি।</li>
    <li><b>মিশ্র ভগ্নাংশ:</b> পূর্ণসংখ্যা + প্রকৃত ভগ্নাংশ (যেমন: $2\\frac{1}{3} = \\frac{2\\times 3 + 1}{3} = \\frac{7}{3}$)।</li>
  </ul>
</div>

<div class="box">
  <h2>২. লঘিষ্ঠ আকার (Lowest Form)</h2>
  <p style="margin:2px 0;">লব ও হরকে তাদের <b>গ.সা.গু.</b> দিয়ে ভাগ করলে লঘিষ্ঠ আকার পাওয়া যায়।</p>
  <div class="step">উদাহরণ: $\\frac{18}{27}$ → উভয়কে $9$ দিয়ে ভাগ করো → <b>$\\frac{2}{3}$</b>।<br><span class="why">কেন জরুরি: বোর্ড পরীক্ষায় আবৃত দশমিক থেকে সাধারণ ভগ্নাংশে নেওয়ার পর লঘিষ্ঠ আকার না করলে নম্বর কাটা যায়!</span></div>
</div>

<div class="box">
  <h2>৩. দশমিক → সাধারণ ভগ্নাংশ (সসীম দশমিক)</h2>
  <ul>
    <li>দশমিকের পর যতটি অঙ্ক, হরে $1$-এর পর ততটি $0$ দাও।</li>
    <li>যেমন: $0.25 = \\frac{25}{100} = \\frac{1}{4}$ এবং $1.6 = \\frac{16}{10} = \\frac{8}{5}$।</li>
    <li><b>বিপরীত নিয়ম:</b> সাধারণ ভগ্নাংশের হরের মৌলিক উৎপাদক শুধু <b>$2$ ও/অথবা $5$</b> হলে সেটি <b>সসীম দশমিক</b> হয়; অন্য কোনো মৌলিক উৎপাদক (যেমন $3, 7, 11$) থাকলে সেটি <b>আবৃত দশমিক</b> হয়!</li>
  </ul>
</div>

<div class="box dashed">
  <h2>৪. ল.সা.গু. ও সমহর (সদৃশ ভগ্নাংশের চাবিকাঠি)</h2>
  <p style="margin:2px 0;">ভগ্নাংশ যোগ-বিয়োগ করতে হলে হর সমান করতে হয়—ঠিক একইভাবে আবৃত দশমিক যোগ-বিয়োগের আগে <b>অনাবৃত ও আবৃত অঙ্কসংখ্যা সমান</b> (সদৃশ) করতে হয়!</p>
  <ul>
    <li>অনাবৃত অঙ্কসংখ্যা = সবগুলোর মধ্যে <b>সর্বোচ্চ</b> অনাবৃত অঙ্কসংখ্যা।</li>
    <li>আবৃত অঙ্কসংখ্যা = সবগুলোর আবৃত অঙ্কসংখ্যার <b>ল.সা.গু. (LCM)</b>।</li>
  </ul>
  <div class="step">যেমন: $2$ ও $3$ এর ল.সা.গু. $= 6$, কিন্তু $2$ ও $4$ এর ল.সা.গু. $= 4$।<br><span class="why">সাবধান: ল.সা.গু. বের না করে শুধু গুণ করলে হিসাব অকারণে বড় হয়ে ভুল হওয়ার ঝুঁকি বাড়ে!</span></div>
</div>

<div class="box">
  <h2>৫. মৌলিক সংখ্যার দ্রুত তালিকা (১–৫০)</h2>
  <p style="margin:2px 0;">$2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47$</p>
  <ul>
    <li>মনে রাখো: <b>$1$ মৌলিকও নয়, যৌগিকও নয়</b>।</li>
    <li><b>$2$</b> একমাত্র জোড় মৌলিক সংখ্যা।</li>
    <li>যেকোনো মৌলিক সংখ্যার বর্গমূল ($\\sqrt{2}, \\sqrt{3}, \\sqrt{5}, \\sqrt{7}, \\sqrt{11}...$) একটি <b>অমূলদ সংখ্যা</b>।</li>
  </ul>
</div>
<div class="foot">NCTB Math Mastery Notebooks • MIT Open Education Resource • মোবাইল রিড-অনলি ফ্রেন্ডলি সংস্করণ</div>
""" + COMMON_TAIL

def render(html_str: str, pdf_path: Path):
    html_file = pdf_path.with_suffix(".html")
    html_file.write_text(html_str, encoding="utf-8")
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        page = browser.new_page()
        page.goto(f"file://{html_file.resolve()}", wait_until="networkidle")
        page.wait_for_timeout(500)
        page.pdf(path=str(pdf_path), format="A5", print_background=True, prefer_css_page_size=True)
        browser.close()
    html_file.unlink(missing_ok=True)
    print(f"Generated {pdf_path} ({pdf_path.stat().st_size} bytes)")

if __name__ == "__main__":
    render(DOC1, OUT_DIR / "Prereq_Class07_Ch01_SquareRoot_Rational_Basics.pdf")
    render(DOC2, OUT_DIR / "Prereq_Class06_07_Fractions_Decimals_Basics.pdf")
