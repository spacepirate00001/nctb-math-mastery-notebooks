# JOURNAL — রিসার্চ, সোর্স এবং সিদ্ধান্ত জার্নাল

> প্রতিটি ধাপের সোর্স, স্কোরিং সিদ্ধান্ত, টিউটর ইনসাইট, SymPy যাচাই ও EGM Goldfish অডিটের বিস্তারিত লগ এখানে সংরক্ষিত থাকে।

---

## 2026-12-30 — Milestone 1 শুরু (রিপোজিটরি ও আর্কিটেকচার সেটআপ)
- **GitHub Repository:** `spacepirate00001/nctb-math-mastery-notebooks` (Public, MIT License, `CODEOWNERS` যুক্ত)।
- **লক্ষ্য:** নবম শ্রেণি সাধারণ গণিত — অধ্যায় ১ (বাস্তব সংখ্যা) দিয়ে পাইলট সম্পন্ন করা।
- **সিলেক্ট করা YouTube টিউটর:**
  1. রাকিব ভাই (`@rakibsclassroomschool`) — *অগ্রাধিকার: একদম শূন্য থেকে বোঝানো*
  2. ফাহাদ স্যার (`https://youtu.be/oWWJgqEidmU` এবং সম্পর্কিত চ্যানেল)
  3. চমক হাসান ভাই (`@chamokhasansongs` এবং সম্পর্কিত গণিত চ্যানেল)
- **টেলিগ্রাম ওয়েব প্রিভিউ সোর্স:** `https://t.me/s/abswerchat`, `https://t.me/s/educationblog24_official`
- **প্রিন্ট ডিজাইন নীতি:** A4 ডুপ্লেক্স, ২-কলাম ভার্টিক্যাল ডিভাইডার, কালি ও পৃষ্ঠা সাশ্রয়ী B&W ফটোকপি-ফ্রেন্ডলি থিম, হালকা SVG স্টাডি ডুডল।
- **নোট (ব্রাঞ্চ প্রোটেকশন):** রিপোজিটরি সেটআপ ও ইনিশিয়াল কমিটের পর `main` ব্রাঞ্চে PR-রিভিউ প্রোটেকশন চেক করা হবে।

---

## 2026-12-30 — Step 3A সম্পন্ন: Multi-Source Harvesting & Weighted Scoring
- **মোট যাচাইকৃত সোর্স:** ২১টি (`SRC-2026-001` থেকে `SRC-2026-021`, দেখুন `sources/source_registry.json`)।
- **NCTB ২০২৬ মূল বই:** অফিসিয়াল পাতা যাচাইকৃত (`nctb.gov.bd/pages/static-pages/695b99afc4774958d7b70612`)। সম্পূর্ণ অনুশীলনী ১ ইনভেন্টরি (প্রতিজ্ঞা `√2`, কাজ `√3`, উদাহরণ ১–২১, অনুশীলনী প্রশ্ন ১–৮ MCQ ও ৯–২৩ বর্ণনামূলক/CQ) যাচাই করা হয়েছে `teachers.gov.bd`, `enoteshare.com`, এবং `schoolmathbd.com` থেকে।
- **SSC বোর্ড প্রশ্ন ও অডিট:**
  - EboiPro (২০২০–২০২৬, ৯ সাধারণ বোর্ড + দাখিল, ২০২১ বাদে): অধ্যায় ১ থেকে গড়ে **০.৯৬টি MCQ** ও **০.৩৪টি CQ অংশ** প্রতি পেপারে।
  - সরাসরি যাচাইকৃত বোর্ড প্রশ্ন: দিনাজপুর ২০১৬ CQ, কুমিল্লা ২০২৩ MCQ (`√7`), যশোর ২০২৩ MCQ (ক্রমিক জোড় গুণফল `8`), ঢাকা ২০২৪ MCQ (`ℝ`), রাজশাহী ২০২৪ MCQ (`0.3̇ = 1/3`), দিনাজপুর ২০২৪ MCQ (আসন্ন মান `≥ 5`), কুমিল্লা ২০২৫ CQ (`a = 9 + 4√5`), সিলেট ২০২৫ MCQ।
- **শীর্ষ স্কুল ও ক্যাডেট কলেজ:** Courstika থেকে ২৫৮টি প্রশ্ন (২৩৮ MCQ + ২০ সংক্ষিপ্ত; ১৩টি শীর্ষ স্কুল ট্যাগযুক্ত — রাজউক উত্তরা, গভ. ল্যাবরেটরি, চট্টগ্রাম মুসলিম হাই, ময়মনসিংহ ক্যান্ট. পাবলিক, রাজশাহী কলেজিয়েট, কুমিল্লা মডার্ন, সিলেট পাইলট, খুলনা করোনেশন, পাবনা/রংপুর/দিনাজপুর জিলা স্কুল) ও ৩টি ক্যাডেট কলেজ YouTube CQ।
- **টেলিগ্রাম প্রিভিউ:**
  - `t.me/s/abswerchat` — পাবলিক প্রিভিউতে ০টি মেসেজ দৃশ্যমান।
  - `t.me/s/educationblog24_official` — ২০টি সাম্প্রতিক পোস্ট উন্মুক্ত (Bondi Pathshala SSC General Math Suggestion 2027–28 PDF লিংক পাওয়া গেছে)।
- **গাইড-ইনফ্লেশন পর্যবেক্ষণ (Weighted Score Note):** র‍্যাংকিংয়ে `T1_Classification` (135), `T7_SqrtApprox` (75), `T6_RepeatingOps` (69) শীর্ষে এসেছে। লক্ষ্যণীয় যে গাইড ওয়েবসাইটে MCQ-এর সংখ্যা বেশি থাকায় `guide_count` স্কোর বাড়িয়ে দিয়েছে; তাই CQ বরাদ্দের ক্ষেত্রে আমরা বোর্ড ও শীর্ষ স্কুলের প্রকৃত গুরুত্ব (`T2_IrrationalProof`, `T8_DivisibilityProof`, `T6_RepeatingOps`) বজায় রাখছি।
- **Google Drive প্রাক-প্রস্তুতি QR লিংক:** `NCTB-Math-Mastery-Prerequisites` ফোল্ডারে ২টি মোবাইল-ফ্রেন্ডলি PDF আপলোড ও পাবলিক রিড-অনলি শেয়ার সম্পন্ন (`sources/drive_qr_links.json`)।

---

## 2026-12-30 — Step 3B, 4, 6 & 7 সম্পন্ন: Tutor Insights, SymPy, EGM Dual-Goldfish & Print PDFs
- **YouTube টিউটর পেডাগজি এক্সট্র্যাকশন (`tutor_insights/class-09-ch-01/`):**
  - ৩৪টি যাচাইকৃত YouTube ভিডিও, ৫টি প্লেলিস্ট এবং ৪টি অফিসিয়াল Google Drive PDF/ফোল্ডার সংগ্রহ করা হয়েছে।
  - **রাকিব ভাই (Priority 1):** `ufCizoFpCZs` (৪:৫৮ মাস্টার ক্লাস), `92AoXvTET6w` (৩:০০ ওয়ান-শট + **১২০ স্লাইড PDF** অডিট), `4OlgX3-iMrQ` (Calculator Hacks), `YpX87BmgtC0` (ক্লাস ৭ ভার্টিক্যাল ব্রিজ)।
  - **ফাহাদ স্যার (Priority 2):** `oWWJgqEidmU` (স্টাইল রেফারেন্স), Fahad's Tutorial `QgxwYO7YNXQ` (**৩৫ স্লাইড PDF** অডিট), Amader School ১৬-পর্ব প্লেলিস্ট। (Slide 32-এর `p=2k` লজিক্যাল স্লিপ শনাক্ত করে আমাদের নোটবুকে `p(p+1)=2k` প্রমাণ রাখা হয়েছে।)
  - **চমক হাসান ভাই (Priority 3):** ৩-পর্বের "পৌনঃপুনিক, অমূলদ- শেষ হয় না কেন?" সিরিজ (`XYhBKa5Cegk`, `ddJlIng4Kts`, `p1A6iMvTetE`) ও `2zcuoEjuVCs` (`π`)।
  - *কারিগরি নোট:* ক্লাউড VM IP থেকে YouTube ক্যাপশন API (`429/RequestBlocked`) এবং Gemini REST Bearer হেডার (`401 API_KEY_SERVICE_BLOCKED`) সীমিত থাকায় সরাসরি টিউটরদের ১৫৫ পৃষ্ঠার স্মার্টবোর্ড স্লাইড ও পূর্ণ `yt-dlp` মেটাডাটা অডিট করা হয়েছে।
- **কনটেন্ট ও SymPy যাচাই (`chapters/class-09/ch-01-real-numbers/verified/`):**
  - ৮টি মূল টাইপ + মিক্সড চ্যালেঞ্জ সেট + ৬৮টি MCQ (সবগুলোর অপশন এলিমিনেশন ট্রিকসহ), সংক্ষিপ্ত প্রশ্ন ও সৃজনশীল প্রশ্ন।
  - `scripts/verify_math.py`: **66/66 PASSED, 0 FAILED, 0 schema errors**।
- **EGM Dual-Goldfish অডিট (`egm_reviews/`):**
  - **Goldfish #1 (First-Time Student):** ৫ Critical, ১৩ Major, ৯ Minor পয়েন্ট রিপোর্ট করেছে (`goldfish_01_student.md`)।
  - **Goldfish #2 (Board Examiner):** ২ Critical, ৬ Major, ১৩ Minor পয়েন্ট রিপোর্ট করেছে (`goldfish_02_examiner.md`)। ৭৪টি MCQ-এর সবগুলোর অপশন ও সঠিক উত্তর যাচাই করে নিখুঁত পেয়েছে; `T8`-এ কোনো ত্রুটিপূর্ণ `p=2k` পাওয়া যায়নি।
  - **সংশোধন:** `7.11` (`2.26500115...`), `5.C1(গ)` (`17.117\dot{9} = 17.118`), `1.C1(গ)` (`10` পূর্ণবর্গ নয়), `T1` লঘিষ্ঠ আকার শর্ত, `T2` প্রমাণ শর্তাবলি, `T7` ভাগ-প্রক্রিয়ার প্রতিটি ধাপ, স্পয়লার হিন্ট, কাঁচা ব্যাকটিক ও সব অভ্যন্তরীণ নোট সম্পূর্ণ পরিষ্কার করা হয়েছে। পুনরায় SymPy যাচাই: **66/66 PASSED**।
- **প্রিন্ট-রেডি ২-কলাম ডুপ্লেক্স B&W PDF ও ভিজ্যুয়াল অডিট:**
  - `Class09_Ch01_RealNumbers_Student_Practice.pdf` (**৮ পৃষ্ঠা = মাত্র ৪ পাতা ডুপ্লেক্স A4!** অনুশীলনের কোনো উত্তর নেই।)
  - `Class09_Ch01_RealNumbers_Teacher_Master.pdf` (**৭ পৃষ্ঠা = মাত্র ৪ পাতা ডুপ্লেক্স A4!** পূর্ণাঙ্গ সমাধান + অপশন এলিমিনেশন ট্রিকসহ।)
  - ভিজ্যুয়াল PNG অডিটে ২টি সূক্ষ্ম রেন্ডারিং বাগ ধরা পড়েছিল: `T4` Step 1-এ ডুপ্লিকেট `"কীভাবে আসলো:"` এবং `M.2` অপশন (খ)-এ HTML `<x<3` ট্যাগ সমস্যা। `scripts/build_pdf.py`-এ `safe_rich()` ও `clean_rule()` যুক্ত করে উভয় PDF পুনরায় তৈরি ও যাচাই করা হয়েছে।

---

## 2026-12-30 — v1.1 Revision: User PDF Review Feedback & Permanent Skill Updates
- **কাস্টম স্কিল আপডেট:** `practice-notebook-author` এবং `print-design-and-layout` দুটি স্কিলেই সব নতুন স্ট্যান্ডার্ড স্থায়ীভাবে যুক্ত করে `skills/` ফোল্ডারে মিরর করা হয়েছে।
- **কভার ও ব্র্যান্ডিং:**
  - `PILOT v1.0 • MIT` এবং `"কালি ও পৃষ্ঠা সাশ্রয়ী ২-কলাম ডুপ্লেক্স সংস্করণ"` বাদ দেওয়া হয়েছে।
  - লেখকের নাম ও মোবাইল নম্বর যুক্ত: **আব্দুল্লাহ আল মাহমুদ** | **মোবাইল: ০১৪০৪-৭৯৩২০২**।
  - রোডম্যাপে `Tier A / Tier B / Tier C` ও গুরুত্বমান স্কোরের পরিষ্কার বাংলা লিজেন্ড যুক্ত করা হয়েছে।
- **ভাষা ও কন্টেন্ট মানোন্নয়ন (Zero AI Slop):**
  - স্বাভাবিক মানুষের বাংলায় `T1` চেনার উপায়, সসীম/আবৃত ১০-ভিত্তিক নিয়ম (লঘিষ্ঠ আকার উদাহরণসহ), মৌলিক বিধি/অসমতা, সতর্কতা বক্স (`"রুট থাকলেই অমূলদ হয় না..."`) ও মোটিভেশনাল লাইনগুলো নতুন করে লেখা হয়েছে।
  - `(i)`–`(v)` উদাহরণগুলো ফাঁকা ফাঁকা করে সাজানো হয়েছে।
  - **প্রতিটি MCQ, SQ এবং CQ প্রশ্নেই** যাচাইকৃত সোর্স ট্যাগ যুক্ত করা হয়েছে।
  - **মিক্সড চ্যালেঞ্জ (`mixed_challenge`)** অংশে কোনো হিন্ট না রাখার নিয়ম কোডে ও ডেটায় কঠোরভাবে কার্যকর করা হয়েছে।
- **Teacher Master CQ সম্প্রসারণ:**
  - রাকিব ভাই ও ফাহাদ'স টিউটোরিয়ালের বোর্ড-মান অনুযায়ী ১৭টি সৃজনশীল প্রশ্নের (`1.C1`–`M.C1`, মোট ৫১টি উপপ্রশ্ন) সবগুলোর উত্তর পূর্ণাঙ্গ ধাপে ধাপে (`দেওয়া আছে`, লাইন-বাই-লাইন হিসাব ও সম্পূর্ণ বৈপরীত্য প্রমাণসহ) সম্প্রসারণ করা হয়েছে।
- **প্রিন্ট ডিজাইন ও QR আপগ্রেড (`scripts/build_pdf.py` v1.1):**
  - নিশ্চিতভাবে **A4 (`594.96 × 841.92 pts`)**, বড় ফন্ট (`8.15pt` বডি, `7.9pt` অপশন, `1.07em` KaTeX) ও বাড়তি লাইন-হাইট (`1.54–1.68`) যাতে `\frac{\sqrt{12}}{\sqrt{3}}` ও **পৌনঃপুনিক বিন্দু** একদম স্পষ্ট থাকে।
  - বড় স্ক্যানেবল QR কোড: টিউটর কার্ড (`42px`), টাইপ ভিডিও (`40px`), প্রাক-প্রস্তুতি ড্রাইভ (`38px`), এবং নিচে **GitHub রিপোজিটরি QR (`44px`)** সহ *"নতুন উৎস বা নতুন নিয়ম সংযোজন করে সহযোগিতা করুন।"*।
  - `model-box`-এ `break-inside: auto` দেওয়ায় `Type 2`-এর নিচে কোনো ফাঁকা জায়গা নেই।
- **ফাইনাল যাচাই ও PDF মেট্রিক্স:**
  - SymPy যাচাই: **66/66 PASSED, 0 FAILED, 0 schema errors**।
  - `Class09_Ch01_RealNumbers_Student_Practice.pdf`: **১১ পৃষ্ঠা (A4, ৭৭৫ KB)**।
  - `Class09_Ch01_RealNumbers_Teacher_Master.pdf`: **১২ পৃষ্ঠা (A4, ৬১১ KB)**।

---

## 2026-12-30 — v1.2 Revision: Strict English Digits & Dual Editions (Normal + Different Education Center)
- **ইংরেজি অঙ্ক নীতি (`0–9`):** পুরো `ch01_content.json` ও `scripts/build_pdf.py`-তে গ্লোবাল `bn_to_en_digits()` যুক্ত করে মোবাইল নম্বর (`01404-793202`), পৃষ্ঠা নম্বর, অধ্যায়/টাইপ নম্বর, সাল ও সব সংখ্যা ১০০% ইংরেজি অঙ্কে রূপান্তর করা হয়েছে। (SymPy যাচাই: **66/66 PASSED, 0 FAILED**)।
- **কপি পরিমার্জন:**
  - রোডম্যাপ থেকে `"টিয়ার ও গুরুত্বমানের অর্থ:"` ও `"গুরুত্বমান স্কোর হিসাব:"` শিরোনাম বাদ দেওয়া হয়েছে (বিস্তারিত ও ফর্মুলা সরাসরি রাখা হয়েছে)।
  - `দেখে শেখো` থেকে `"কোনো ধাপ বাদ নেই"` ব্যাজ বাদ দেওয়া হয়েছে।
  - মোটিভেশনাল স্ট্রিপ থেকে `"অনুশীলনের উত্তর এই শিটে নেই..."` অংশ বাদ দেওয়া হয়েছে।
- **ডুয়াল ব্র্যান্ড সংস্করণ (`normal` + `dec`):**
  - **Normal Edition (Public MIT GitHub):** `Class09_Ch01_RealNumbers_Student_Practice.pdf` (11 পৃ.) ও `Class09_Ch01_RealNumbers_Teacher_Master.pdf` (12 পৃ.)।
  - **Different Education Center (`DEC`) Edition (Private Google Drive):** কাভারে `Different Education Center (ডিফারেন্ট এডুকেশন সেন্টার)`, লেখক `আব্দুল্লাহ আল মাহমুদ (01404-793202)`, প্রতিটি পেজের মাঝখানে ডায়াগোনাল ওয়াটারমার্ক, এবং প্রতিটি পেজের নিচে ও শেষ বক্সে ঠিকানা: *আরসিআরসি রোড, কোর্টপাড়া, কুষ্টিয়া (বারো শরীফ দরবারের বিপরীত পাশে)*।
  - Google Drive ফোল্ডার **`Different Education Center Notebook`** (`1hg8fwaMPJ7ZOG18Sb-C08CfQZMhGFrFV`)-এ প্রাইভেটভাবে আপলোড সম্পন্ন; `.gitignore`-এ `chapters/*/output/dec/` যুক্ত করা হয়েছে।
- **কাস্টম স্কিল আপডেট:** `practice-notebook-author` এবং `print-design-and-layout` দুটি স্কিলেই সব নিয়ম স্থায়ীভাবে সংরক্ষিত ও `skills/`-এ মিরর করা হয়েছে।

---

## 2026-12-30 — Unified Google Drive Folder Hierarchy
- প্রাইভেট রুট ফোল্ডার তৈরি: **`NCTB Math Mastery Notebook`** (`1WdY8J9XwgRl0gIz99j4rMAZjsQDdxwu6`)
  - **`Different Education Center`** (`1hg8fwaMPJ7ZOG18Sb-C08CfQZMhGFrFV`) — 2টি DEC ওয়াটারমার্কযুক্ত PDF (`DEC_Class09_Ch01_RealNumbers_Student_Practice.pdf`, `DEC_Class09_Ch01_RealNumbers_Teacher_Master.pdf`)
  - **`Normal Edition`** (`1ozye23hMzbPtAy9wLDBlbuz7us2iBrao`) — 2টি Normal PDF (`Class09_Ch01_RealNumbers_Student_Practice.pdf`, `Class09_Ch01_RealNumbers_Teacher_Master.pdf`)
- `sources/drive_qr_links.json` এবং `print-design-and-layout` স্কিলে এই ফোল্ডার কাঠামো সংরক্ষিত, যাতে ভবিষ্যতের সব অধ্যায় স্বয়ংক্রিয়ভাবে দুই সাবফোল্ডারেই আপলোড হয়।

---

## 2026-12-30 — Phase 2 সম্পন্ন (ক্লাস 6–10 অধ্যায় 1), v1.3 ভিজ্যুয়াল আপগ্রেড ও টাইমস্ট্যাম্প QR ফিক্স *(কোনো নতুন PDF তৈরি হয়নি)*
- **জেনারেলাইজড v1.3 পাইপলাইন:** `scripts/score_questions.py`, `scripts/verify_math.py`, এবং `scripts/build_pdf.py` (নতুন `--chapter-dir` ও `--dry-run-html` ফ্ল্যাগসহ) ক্লাস 6–10-এর সব অধ্যায়ের জন্য উপযোগী করা হয়েছে।
- **সোর্স রেজিস্ট্রি ও Attention Matrix:**
  - `sources/source_registry.json`-এ মোট **89টি যাচাইকৃত সোর্স** (Class 6: 14, Class 7: 16, Class 8: 23, Class 9: 21, Class 10: 15)।
  - `attention_matrix/ch01_vertical_attention.json` — ক্লাস 6→7→8→9→10 অধ্যায় 1 ভার্টিক্যাল অ্যাটেনশন ম্যাট্রিক্স তৈরি।
- **6টি ভিজ্যুয়াল ও পেডাগজিক্যাল আপগ্রেড (`build_pdf.py` v1.3 + সব 5 অধ্যায়ের JSON):**
  1. `tree_diagram` — শ্রেণিবিন্যাস ও প্যাটার্ন ট্রি-ডায়াগ্রাম (C6, C7, C8, C9)।
  2. `sqrt_division_grid` — পরীক্ষার খাতার মতো ভাগ প্রক্রিয়ায় বর্গমূলের ছক (C7, C9, C10)।
  3. `repeating_column_grid` — লেবেলযুক্ত 3-কলাম (`পূর্ণ ও অনাবৃত | আবৃত | অতিরিক্ত 2 ঘর`) যোগ/বিয়োগ ও ক্যারি/ধার ছক (C9, C10)।
  4. `number_line` — সীমানা ও মধ্যবর্তী অঞ্চল চিহ্নিত সংখ্যারেখা (C6, C7, C8, C9, C10)।
  5. `magic_square_grid` — 3×3 ও 4×4 ম্যাজিক বর্গ গ্রিড (C8)।
  6. `side_note_bn` (`টীকা:`) ও **1 পাতার `"এক নজরে পুরো অধ্যায়"` `cheat_sheet`** (সব 5টি অধ্যায়ে যুক্ত)।
- **EGM Dual-Goldfish অডিট ও সংশোধন (Class 6, 7, 8, 10 — প্রতিটিতে Student + Board Examiner):**
  - **Class 6:** `M.C1(খ)` ধাপ, `T2` প্রশ্ন/উত্তর ও মৌলিক/যৌগিক সংজ্ঞা, `2.C1` stem, `7.7` হিন্ট, `7.C2(খ)` লঘিষ্ঠ আকার, `4.5` চিহ্ন ও ব্যাকটিক সংশোধিত (`36/36 PASSED`)।
  - **Class 7:** `7.8` অফ-টপিক প্রশ্ন পরিবর্তন, `1.S1` ভাষা, `2.3`/`2.S2` পরিভাষা, `7.6` হিন্ট, `T3`/`T4`/`4.C1`/`6.C1`/`M.C1`-এর পূর্ণাঙ্গ ভাগ প্রক্রিয়া ও সূত্র, `T5` শিরোনাম সংশোধিত (`39/39 PASSED`)।
  - **Class 8:** `4.C1(ক)` `"ব্যতীত"` সংশোধন, `3.1`/`3.9`/`5.4` এলিমিনেশন ট্রিক, `3.C2(গ)` বিভাজ্যতা যাচাই, `T06` স্ব-সংশোধন লেখা বাদ, `T07`-এ `(a+b)(a-b)=130` প্রমাণ ও `"ভাগফল/বাকিটি"` সংশোধন, 3-পদ ভাঙন ও সমষ্টি সূত্র (`38/38 PASSED`)।
  - **Class 9:** v1.3 ভিজ্যুয়াল/চিট-শিট আপগ্রেড ও টাইমস্ট্যাম্প QR যাচাই (`66/66 PASSED`)।
  - **Class 10 (SSC Pack):** `T3` গ্রিড `1.1778` ও ধার ব্যাখ্যা, `2.C1`/`2.S2` ডোমেইন `x > 1` ও `u` সংজ্ঞা, `1.C1(গ)`/`2.C1(গ)`/`2.C2`/`4.C1(গ)`/`M.C1(খ)`-এ পূর্ণ `gcd(p,q)=1, p,q∈ℕ, q>1` প্রমাণ, `5.C1`/`5.C2`-এ পূর্ণ জোড়-বিজোড় ও mod-3 প্রমাণ, `T6` গ্রিডের শেষ বিয়োগ ধাপ ও 4 জোড়া (`42/42 PASSED`)।
  - **মোট যাচাই:** **221/221 SymPy checks PASSED, 0 FAILED, 0 schema errors, 0 বাংলা অঙ্ক, 0 ব্যাকটিক, 0 নতুন PDF।**
- **টাইমস্ট্যাম্পযুক্ত টপিক-জাম্প QR আপগ্রেড (`?t=SECONDS`):**
  - ক্লাস 9 পাইলট PDF স্ক্যানে ধরা পড়া সমস্যার সমাধান: পিনড কমেন্ট ও `yt-dlp` `bn-orig` অটো-ক্যাপশন থেকে প্রতিটি লং One-Shot/ম্যারাথন ভিডিওর সঠিক টপিক শুরুর সেকেন্ড বের করে সব **5টি অধ্যায়ের 35টি টাইপ QR** আপডেট করা হয়েছে।
  - `build_pdf.py` এখন প্রতিটি QR-এর নিচে `▶ HH:MM:SS থেকে` (বা `▶ সরাসরি টপিক`) দেখাবে এবং `verify_math.py` স্বয়ংক্রিয়ভাবে playlist URL ও `?t=` বিহীন লং ভিডিও ব্লক করবে।
  - `tutor-pedagogy-extractor` ও `print-design-and-layout` স্কিলে এই নিয়ম স্থায়ীভাবে যুক্ত করা হয়েছে।

---

## 2026-12-30 — Phase 2 v1.3 PDF ব্যাচ বিল্ড, ভিজ্যুয়াল অডিট ও Google Drive পাবলিশ সম্পন্ন ✅
- **মোট 20টি A4 (`594.96 × 841.92 pts`) ডুপ্লেক্স B&W PDF রেন্ডার সম্পন্ন:**
  - **Class 6 Ch 1:** Student `8p` (567 KB) • Teacher `6p` (405 KB) *(Normal + DEC)*
  - **Class 7 Ch 1:** Student `8p` (579 KB) • Teacher `6p` (405 KB) *(Normal + DEC)*
  - **Class 8 Ch 1:** Student `10p` (642 KB) • Teacher `8p` (434 KB) *(Normal + DEC)*
  - **Class 9 Ch 1:** Student `13p` (833 KB) • Teacher `12p` (619 KB) *(Normal + DEC — Drive-এ ইন-প্লেস আপডেট)*
  - **Class 10 Ch 1 SSC Pack:** Student `8p` (601 KB) • Teacher `6p` (415 KB) *(Normal + DEC)*
- **ভিজ্যুয়াল PNG অডিট (`115 DPI`):** সব 5 অধ্যায়ের প্রতিনিধিত্বমূলক পেজ (`c6`, `c7`, `c8`, `c9`, `c9 DEC`, `c10`) যাচাইকৃত — `tree_diagram`, `sqrt_division_grid`, `repeating_column_grid`, `number_line`, `side_note_bn`, 1 পাতার `cheat_sheet`, `▶ HH:MM:SS থেকে` QR লেবেল, এবং `DEC` ওয়াটারমার্ক (`42pt`, `rgba(0,0,0,0.15)`) ও কুষ্টিয়া ঠিকানা ফুটার একদম নিখুঁত।
- **Google Drive আর্কাইভ (`NCTB Math Mastery Notebook`):**
  - `Normal Edition` (`1ozye23hMzbPtAy9wLDBlbuz7us2iBrao`): ঠিক **10টি PDF** (কোনো ডুপ্লিকেট নেই)।
  - `Different Education Center` (`1hg8fwaMPJ7ZOG18Sb-C08CfQZMhGFrFV`): ঠিক **10টি DEC PDF** (কোনো ডুপ্লিকেট নেই; `.gitignore`-এ প্রাইভেট রাখা হয়েছে)।
- **GitHub:** কেবল 10টি `Normal` PDF ও ডকুমেন্টেশন `origin main`-এ পুশ করা হয়েছে।

---

## 2026-12-30 — ফিউচার-প্রুফ Drive কাঠামো (`Edition → Class → Subject → Chapter`) ও `STU`/`TCH` ফাইল রিনেমিং ✅
- **4-স্তর Google Drive ফোল্ডার কাঠামো:** `NCTB Math Mastery Notebook / <Edition> / Class XX / <Subject> / Ch YY - <Title> /`
  - **Class 06–08:** `Math` (`MATH`)
  - **Class 09–10:** `General Math` (`GM`) — ভবিষ্যতে `Higher Math` (`HM`), `Physics` (`PHY`), ইত্যাদি সরাসরি একই স্তরে যোগ হবে।
  - সব 10টি `Class XX` ফোল্ডারে যাচাইকৃত: প্রতিটি ক্লাসে কেবল তার নির্ধারিত `Subject` ফোল্ডার এবং তার ভেতর `Ch 01` ফোল্ডার (0 লুজ ফাইল)।
- **রোল-ফার্স্ট + সাবজেক্ট-কোড ফাইল নামকরণ (`<STU|TCH>_C<XX>_<SUBJ>_Ch<YY>[_DEC]_<ShortTitle>.pdf`):**
  - Drive-এর সব **20টি PDF** ইন-প্লেস রিনেম (`gdrive mutate rename`, কোনো ID/লিংক নষ্ট হয়নি) এবং GitHub-এর 10টি Normal PDF `git mv` করা হয়েছে।
  - সব ID [sources/drive_qr_links.json](file:///home/antigravity/nctb-math-mastery-notebooks/sources/drive_qr_links.json)-এ সংরক্ষিত।
- **অটোমেশন ও স্কিল আপডেট:**
  - `scripts/build_pdf.py` (`build_pdf_filenames()`) এবং নতুন `scripts/sync_drive.py` স্থায়ীভাবে এই 4-স্তর ট্রি ও `STU`/`TCH` নামকরণ ব্যবহার করে।
  - সব 5টি `ch01_content.json`-এ `subject_code`, `subject_folder`, ও `short_title` যুক্ত করা হয়েছে (`221/221 SymPy PASS`)।
  - `print-design-and-layout` স্কিলে এই নিয়ম স্থায়ীভাবে সংরক্ষিত।

## Phase 3: অধ্যায় 2 সিরিজ সম্পন্ন (ক্লাস 6–10) — 2026-12-30
- **মোট অগ্রগতি:** 5টি অধ্যায় (`32`টি মূল টাইপ), `143`টি যাচাইকৃত সোর্স (`+54`টি নতুন Ch 2 সোর্স [sources/source_registry.json](file:///home/antigravity/nctb-math-mastery-notebooks/sources/source_registry.json)-এ যুক্ত), এবং [attention_matrix/ch02_vertical_attention.json](file:///home/antigravity/nctb-math-mastery-notebooks/attention_matrix/ch02_vertical_attention.json) তৈরি।
- **নতুন প্রাক-প্রস্তুতি মিনি-নোট (Google Drive পাবলিক রিড-অনলি):**
  - `Prereq_Class06_07_Ratio_Percent_Profit_Basics.pdf` (ID: `1oAIIHeq5yUmWPR6wjKCTQpxqIAJxSPvy`) → C6–C8 Ch 2 QR-এ যুক্ত।
  - `Prereq_Class08_09_Sets_Factors_Functions_Basics.pdf` (ID: `1UP0eJFIuQ07sg2nYiE9eLekBbcOm8gxf`) → C9–C10 Ch 2 QR-এ যুক্ত।
- **অধ্যায়ভিত্তিক ফলাফল (`229/229 SymPy PASS`, `0 FAILED`, `0` বাংলা অঙ্ক):**
  - **Class 06 (`MATH` / Ratio & Percentage):** 6 টাইপ, `48/48` SymPy PASS | `STU` 9p (DEC 10p), `TCH` 8p (DEC 8p)
  - **Class 07 (`MATH` / Proportion & Profit-Loss):** 7 টাইপ, `48/48` SymPy PASS | `STU` 10p (DEC 10p), `TCH` 8p (DEC 8p)
  - **Class 08 (`MATH` / Profit & Interest):** 6 টাইপ, `48/48` SymPy PASS | `STU` 9p (DEC 9p), `TCH` 7p (DEC 7p)
  - **Class 09 (`GM` / Sets & Functions):** 7 টাইপ, `45/45` SymPy PASS | `STU` 10p (DEC 10p), `TCH` 8p (DEC 8p)
  - **Class 10 (`GM` / Sets & Functions SSC Pack):** 6 টাইপ, `40/40` SymPy PASS | `STU` 8p (DEC 8p), `TCH` 5p (DEC 5p)
- **স্ক্রিপ্ট ও টেমপ্লেট আপগ্রেড:**
  - `scripts/verify_math.py`: `ratio_simplify`, `interest_calc`, `set_op`, `relation_check` সাপোর্ট যুক্ত।
  - `scripts/build_pdf.py`: `venn_diagram`, `mapping_diagram`, `comparison_table` SVG/টেবিল ব্লক এবং `cheat_sheet.quick_values_bn` লিস্ট রেন্ডারিং বাগ ফিক্স।
- **10টি EGM Dual-Goldfish অডিট (Student + Board Examiner) ও ভিজ্যুয়াল PNG অডিট:**
  - সব 5টি অধ্যায়ে 10টি স্বতন্ত্র অডিট সম্পন্ন করে সব Critical ও প্রধান Major ইস্যু সংশোধন করা হয়েছে (সার্বিক সেট সীমাবদ্ধতা, MCQ কী সিডেড র্যান্ডম ব্যালেন্সিং, Casio MS/ES Plus/CW শর্টকাট টেবিল, ডোমেন শর্ত, `P(...)` পূর্ণ তালিকা, এবং C8 `পার্থক্য` ডুপ্লিকেট টাইপো ফিক্স)।
  - ভিজ্যুয়াল PNG অডিটে `cheat_sheet.quick_values_bn` এর `['...']` লিস্ট প্রদর্শন সমস্যা ধরা পড়ে এবং `scripts/build_pdf.py`-এ ঠিক করে সব 20টি PDF রিবিল্ড ও পুনঃযাচাই করা হয়েছে।
- **Google Drive 4-স্তর আর্কাইভ সিঙ্ক সম্পন্ন:** `scripts/sync_drive.py` দিয়ে `Normal Edition` (10 PDF) ও `Different Education Center` (10 ওয়াটারমার্কড PDF) — মোট 20টি A4 PDF আপলোড ও `sources/drive_qr_links.json`-এ ID সংরক্ষিত।

## System Upgrade v2.0 (Student-Friendly ও Print-Quality আপগ্রেড) — 2027-01-01
- **`scripts/build_pdf.py` (v2.0):**
  - **গাঢ় `#000` ফটোকপি কালি, কমপ্যাক্ট মার্জিন ও বড় ফন্ট:** `8.5mm/9.5mm/8mm/10.5mm` A4 ডুপ্লেক্স মার্জিন, বডি `8.4pt`, MCQ `8.2pt`, ক্ষুদ্র লেবেল ফ্লোর `6.8pt` bold `#000`, এবং DEC কভার ব্র্যান্ড বার এক লাইনে (`9.8pt`)।
  - **নতুন পেডাগজিক্যাল ব্লক (সব 100% backward-compatible):** `Readiness Check` (2-মিনিটের প্রস্তুতি যাচাই + QR), ইংরেজি **`Find Mistake`** বক্স, `হাত ধরে করো`-তে প্রফেশনাল **`যৌক্তিক ব্যাখ্যা`** শূন্যস্থান, `mixed_challenge`-এ **`Cumulative Review`** (কোনো হিন্ট ছাড়া), CQ-তে **`board_marking_tip_bn`**, চিট-শিটের নিচে **`Decision Flowchart`**, এবং Teacher কপির 1ম পাতায় **`শিক্ষকের ক্লাস প্ল্যানার`** (`বোর্ড • CW • HW • দুর্বল জায়গা`)।
  - **নতুন Split-Attention-মুক্ত SVG ভিজ্যুয়াল রেন্ডারার:** `bar_model` (Singapore Bar Model), `algebra_area_model` (2×2 ক্ষেত্রফল প্রমাণ), `geometry_diagram` (সরাসরি ছবির ভেতরে বাংলা লেবেল), `decision_flowchart`।
  - **Normal-only স্ব-যাচাই উত্তরমালা QR:** `output/answer_key.md` (শুধু চূড়ান্ত উত্তর, সমাধান নয়) তৈরি ও কেবল `Normal Edition`-এ QR যুক্ত (`DEC Edition`-এ কখনো নয়)।
  - **অটো জোড়-পৃষ্ঠা ডুপ্লেক্স + 20-নম্বর স্কোরকার্ড:** বিজোড় পৃষ্ঠা হলেই স্বয়ংক্রিয়ভাবে `5mm` গাঢ় Dot-Grid রাফ শিট ও `20-নম্বরের মিনি ক্লাস-টেস্ট স্কোরকার্ড` যুক্ত হয় (`--no-even-pad` অপশনসহ)।
- **`scripts/qa_check.py` (নতুন 1-কমান্ড কোয়ালিটি গেট):** বাংলা অঙ্ক লিক, KaTeX `$` প্যারিটি, রা-মার্কডাউন `**`, ডুপ্লিকেট বাংলা শব্দ, MCQ অপশন-কী ব্যালেন্স, মিক্সড হিন্ট লিক, সোর্স/QR হাইজিন, v2.0 স্কিমা এবং A4/gitignore যাচাই।
  - সব 10টি পুরনো অধ্যায়ে (Ch 1–2) চালিয়ে **`0` error** পাওয়া গেছে (Ch 1-এ 5টি অধ্যায়ে MCQ অপশন-কী অসমতা warning হিসেবে চিহ্নিত: `খ`/`গ` বেশি)।
- **স্কিল আপডেট ও ভিজ্যুয়াল ডেমো অডিট:** `practice-notebook-author` ও `print-design-and-layout` স্কিল v2.0-এ আপডেটেড; `/tmp/v2_showcase`-এ সব 11টি ফিচার রেন্ডার ও PNG ভিজ্যুয়াল অডিটে 100% উত্তীর্ণ (DEC কভার 1-লাইন ফিক্স ও Dot-Grid ডট গাঢ়করণসহ)।

## Retroactive v2.0 Upgrade (সব 10টি অধ্যায়: Ch 1 ও Ch 2, Class 6–10) — 2027-01-01
- **সব 10টি পুরনো অধ্যায়ে v2.0 যুক্ত:** `Readiness Check` (QR সহ), Teacher `ক্লাস প্ল্যানার`, `Tier A` টাইপগুলোতে ইংরেজি **`Find Mistake`**, সব `হাত ধরে করো`-তে প্রফেশনাল **`যৌক্তিক ব্যাখ্যা`**, `Class 6–7`-এ `bar_model`, `Class 9–10` CQ-তে `board_marking_tip_bn`, `Ch 2` মিক্সড চ্যালেঞ্জে 3টি করে **`Cumulative Review`** (হিন্ট ছাড়া), চিট-শিটে **`Decision Flowchart`**, 10টি **`output/answer_key.md`** (শুধু Normal QR; DEC-এ নেই), এবং সব 20টি Student PDF-এ অটো জোড়-পৃষ্ঠা (`E`)।
- **MCQ ব্যালেন্সিং ও ত্রুটি সংশোধন:** `Ch 1`-এর 5টি অধ্যায়ে MCQ কী সিডেড র্যান্ডম ব্যালেন্সিং (স্ব-রেফারেন্সিং অপশন সুরক্ষিত ও `teacher_solution_bn`/`elimination_trick_bn` অটো-রিম্যাপড), `C7 Ch 2` KaTeX `\text{...}` ফিক্স, `C9/C10 Ch 2` ব্যাকটিক পরিষ্কার।
- **ভিজ্যুয়াল অডিট ফিক্স:** `build_pdf.py`-এ `.dot-grid` এর CSS `radial-gradient` বাদ দিয়ে **vector SVG `<pattern>` (`5mm` ডট)** বসানো হয়েছে, যাতে প্রতিটি প্রিন্টার ও পেজে ডট-গ্রিড 100% গাঢ় ও নিখুঁতভাবে ছাপা হয়।
- **যাচাইয়ের ফলাফল:**
  - `SymPy`: **`450/450 PASSED, 0 FAILED`** (Ch 1: `221/221`, Ch 2: `229/229`)।
  - `scripts/qa_check.py --all --strict-katex --check-pdfs`: **`10/10 PASS | 0 error(s) | 0 warning(s)`**; সব 40টি PDF A4 (`594.96 x 841.92 pts`); সব 20টি Student PDF জোড় পৃষ্ঠা (`E`)।
- **Google Drive ইন-প্লেস সিঙ্ক:** `scripts/sync_drive.py` দিয়ে 10টি অধ্যায়ের 40টি PDF বিদ্যমান 4-স্তর ফোল্ডারে ইন-প্লেস আপডেট।

## System Upgrade v2.1 (Smart Page-Packing ও Zero-Waste Duplex Layout) — 2027-01-01
- **সমস্যা শনাক্তকরণ (সব 40টি v2.0 PDF অডিট):**
  - `pdftoppm` + Pillow এবং `pdftotext` অডিটে দেখা গেছে, বাধ্যতামূলক `.cheat-page { page-break-before: always; }`, `.two-col { column-fill: auto; }` এবং শেষ পাতায় একা থাকা `দুর্বলতা ট্র্যাকার` স্টাবের কারণে একাধিক Student PDF-এ ডান কলাম ফাঁকা (`R=0%`) থাকছিল এবং 2 পৃষ্ঠার কন্টেন্ট অনায়াসে 1 পৃষ্ঠায় আঁটানো যেত।
- **`scripts/build_pdf.py` (v2.1 — কোনো ফন্ট ছোট বা কালি হালকা করা হয়নি; `8.4pt` বডি / `#000` অক্ষুণ্ণ):**
  - `.two-col` পরিবর্তন করে `column-fill: balance;` করা হয়েছে।
  - `.cheat-page`-এর বাধ্যতামূলক `page-break-before: always` তুলে দিয়ে `break-inside: avoid` সহ অটো-মার্জ লেআউট চালু করা হয়েছে (প্রয়োজনে `.cheat-page.force-break` ফলব্যাক)।
  - `আমার দুর্বলতা ট্র্যাকার` + `GitHub QR` (+ কেবল Normal-এ `উত্তরমালা QR`; DEC-এ নিষিদ্ধ) `.two-col`-এর বাইরে একটি কমপ্যাক্ট ফুল-উইডথ 2-কলাম `.end-strip` (61% / 39%)-এ স্থানান্তর করা হয়েছে।
  - `make_css()` ও `render_edition()`-এ অ্যাডাপটিভ `compact=True` মোড (`7.5/8.5/7.5/9.5mm` মার্জিন ও সামান্য কম গ্যাপ — কেবল তখনই সক্রিয় হয় যখন পুরো 1টি পৃষ্ঠা সাশ্রয় বা বিজোড়→জোড় হয়)।
  - `inspect_pdf_layout()`, `build_pdf_student_smart()` ও `build_pdf_teacher_smart()` যুক্ত করা হয়েছে (EVEN-PAD রিমুভাল এজ-কেস গার্ডসহ)।
- **`scripts/qa_check.py` (স্পার্স-পেজ অডিট সংযোজন):**
  - `--check-pdfs`-এ `pdftoppm` + Pillow ভিত্তিক অটো-অডিট যুক্ত: বিজোড় Student PDF, 1-কলাম স্টাব (`L<55%/R<10%`), এবং একত্রযোগ্য শেষ 2 পৃষ্ঠা (`y1+y2 <= 90%`) শনাক্ত করে।
- **ফলাফল (সব 40টি PDF রিবিল্ড ও যাচাই):**
  - **Student PDF পৃষ্ঠা সাশ্রয়:** `210p → 190p` (**মোট 20টি পূর্ণ পৃষ্ঠা সাশ্রয়**: Normal `106p → 94p` [-12p], DEC `104p → 96p` [-8p])।
    - Normal-এ `-2p`: C06 Ch 01 (`10→8`), C07 Ch 01 (`10→8`), C07 Ch 02 (`12→10`), C09 Ch 01 (`14→12`), C09 Ch 02 (`12→10`), C10 Ch 02 (`10→8`)।
    - DEC-এ `-2p`: C06 Ch 01 (`10→8`), C07 Ch 01 (`10→8`), C07 Ch 02 (`12→10`), C09 Ch 02 (`12→10`)।
    - Teacher PDF অপরিবর্তিত (`82p` Normal + `82p` DEC = `164p`); সব 40টি PDF মোট `374p → 354p`।
  - `scripts/qa_check.py --all --strict-katex --check-pdfs`: **`10/10 PASS | 0 error(s) | 0 warning(s)`**।
  - **ভিজ্যুয়াল PNG অডিট:** `C06 Ch 01`, `C07 Ch 01`, `C07 Ch 02`, `C09 Ch 02` (Normal+DEC), `C10 Ch 02` (Normal+DEC+TCH) রেন্ডারড PNG-তে গাঢ় `#000` কালি, পরিষ্কার মার্জ, এবং DEC-এ ওয়াটারমার্ক ও Answer-Key QR অনুপস্থিতি যাচাই সম্পন্ন।
  - **Google Drive ইন-প্লেস সিঙ্ক:** `scripts/sync_drive.py` দিয়ে সব 10টি অধ্যায়ের 40টি PDF বিদ্যমান 4-স্তর ফোল্ডারে ইন-প্লেস আপডেট।

## System Upgrade v2.2 (`study-builder` ইন্টিগ্রেশন, কোচিং ফোন, 25 SVG ও 2-পৃষ্ঠা `SUG_`) — 2027-01-01
- **নতুন রিসার্চ অ্যাসেট ও টুলস:**
  - `docs/marks_distribution_2027/`: Class 6, 7, 8 ও 9–10 SSC-এর 2027 মানবণ্টন (সব অঙ্ক ইংরেজি `0–9`, কোনো লোকাল `file:///F:/` পাথ নেই)।
  - `sources/study_builder_archive_index.json`: পূর্বের `study-builder` Google Drive ফোল্ডার ID ইনডেক্স (Phase 4+ দ্রুত হারভেস্টিং; কোনো `.telegram` বা ক্রেডেনশিয়াল নেই)।
  - `scripts/telegram_fetch.py`: `canDownload=true` + `%PDF` + `>100KB` যাচাইসহ নিরাপদ Telegram ফেচার (`.telegram/` gitignored)।
- **`scripts/build_pdf.py` (v2.2):**
  - **DEC কোচিং ফোন নম্বর যুক্ত:** হেডার ব্র্যান্ড বার ও ফুটারে `Different Education Center • আরসিআরসি রোড, কোর্টপাড়া, কুষ্টিয়া (বারো শরীফ দরবারের বিপরীত পাশে) • 01711-678818, 01716-057167`; কভারের ডানে ব্যক্তিগত লেখক `আব্দুল্লাহ আল মাহমুদ • 01404-793202` অক্ষুণ্ণ।
  - **নতুন পেডাগজিক্যাল ফিচার:** Roadmap ও `SUG_` কভারে `2027 মানবণ্টন` বার, প্রশ্ন-ভিত্তিক `★★ / ★ / ⚡` ব্যাজ (`<=50%` প্রতি টাইপ ক্যাপ), `দেখে শেখো`-তে 1-লাইন **`যাচাই ✓`** (`back_check_bn`), Teacher MCQ-তে **`কেন বাকিগুলো নয়`** (`distractor_traps_bn`), এবং **`i, ii, iii` বহুপদী সমাপ্তিসূচক MCQ** ব্লক (`statements_bn`)।
  - **13টি নতুন B&W Vector SVG (মোট 25টি ভিজ্যুয়াল রেন্ডারার):** `rect_with_border`, `cross_roads`, `nested_border`, `tile_grid`, `rect_with_diagonal`, `square_and_rect`, `triangle_height`, `cuboid_3d`, `power_chain`, `venn_three`, `histogram_svg`, `pie_chart_svg`, `linear_graph_svg` (`role="student"`-এ ছেদবিন্দু `(?, ?)` লুকানো, `role="teacher"`-এ দৃশ্যমান)।
  - **অটো 2-পৃষ্ঠার `SUG_` চূড়ান্ত সাজেশন PDF (1 A4 পাতা ডুপ্লেক্স):** 2027 মানবণ্টন, টাইপ তালিকা, শীর্ষ 3 CQ + 6 MCQ (`i, ii, iii` নিশ্চিত) + 4 SQ, ফাঁদ, চেকলিস্ট, Decision Flowchart, দ্রুত মান তালিকা, 20-নম্বর স্কোরকার্ড, `5mm` vector SVG Dot-Grid ও QR স্ট্রিপ (Normal-এ `উত্তরমালা QR`, DEC-এ **নিষিদ্ধ**)।
- **`scripts/qa_check.py` (v2.2) ও `scripts/sync_drive.py`:**
  - `13` নতুন SVG, ফুল-উইডথ ডিজিট চেক, `<=50%` ওভার-স্টারিং ক্যাপ, `distractor_traps_bn` যাচাই, `>=2` `i, ii, iii` MCQ কোটা, সোর্স কোয়োরাম চেক (`nctb_anchor>=1, tier2>=3`), 6-PDF যাচাই (exact `2p` `SUG_`, DEC-এ `answer_key.md` লিক নিষিদ্ধ)।
- **সব 10টি অধ্যায়ের রোলআউট ও যাচাই (60টি A4 PDF):**
  - `SymPy`: **`512/512 PASSED, 0 FAILED`** (আগের 450 → +62 নতুন চেক)।
  - মোট `573`টি MCQ (প্রতিটি অধ্যায়ে `3টি` করে মোট `30টি` `i, ii, iii` MCQ; প্রতিটি MCQ-তে 3-কী `distractor_traps_bn`) এবং কয়েকটি পুরনো টাইপো সংশোধন (`C08 Ch 02` `1900→9900`, `C09 Ch 01` `1.1/7.4/M.2` অপশন-লেটার, `C10 Ch 01` `1.3` অপশন-লেটার)।
  - `qa_check.py --all --strict-katex --check-pdfs`: **`10/10 PASS | 0 error(s) | 0 warning(s)`**, `SOURCE QUORUM: PASS (143 total | nctb_anchor=19 | tier2=95)`, সব 20 `STU` জোড় পৃষ্ঠা (`E`), সব 20 `SUG` একদম `2p(E)`, DEC-এ 0 Answer-Key লিক।
  - **ভিজ্যুয়াল PNG অডিট:** 13টি নতুন SVG শোকেস + `C06 Ch 01` `SUG` (p1–p2) + `C09 Ch 02` `STU_DEC` (p1), `SUG` Normal/DEC (p1–p2), `TCH` (p2), `STU` (p9) — সব `#000` গাঢ় কালি, এক-লাইন DEC হেডার/ফুটার, কোনো ওভারল্যাপ নেই।
  - **স্কিল আপডেট:** `practice-notebook-author`, `print-design-and-layout`, `math-source-harvester` → v2.2।
  - **Google Drive সিঙ্ক:** সব 10টি অধ্যায়ের **60টি PDF** (`40 [UPDATED]` + `20 [UPLOADED]`)।
