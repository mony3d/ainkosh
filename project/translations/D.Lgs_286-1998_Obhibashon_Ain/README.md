# অভিবাসন সমন্বিত আইন (D.Lgs. 286/1998) — বাংলা বিশ্বকোষ ডেটা

- `D.Lgs_286-1998_Obhibashon_Ain_BN.txt` — পড়ার/ডাউনলোডের জন্য সম্পূর্ণ বাংলা ফাইল (UTF-8), ইতিহাস + প্রতিটা ধারা।
- `D.Lgs_286-1998_all_articles.jsonl` — অ্যাপের জন্য: প্রতি লাইনে একটা ধারা (JSON)।
- `json/art_*.json` — প্রতিটা ধারা আলাদা ফাইলে।
- `source_normattiva_AKN_vigente_2026-12-15.xml` — Normattiva থেকে নেওয়া মূল ইতালিয়ান পাঠ (Akoma Ntoso XML)।
- পরিভাষা: `../poribhasha_glossary.json`

## প্রতিটা ধারার JSON ফিল্ড
| ফিল্ড | অর্থ |
|---|---|
| id, law_urn, law_short, law_name_it, law_name_bn | আইনের পরিচয় |
| eId, article, title_it, title_bn | ধারা নম্বর ও শিরোনাম |
| text_it / text_bn | মূল ইতালিয়ান / পূর্ণ বাংলা অনুবাদ |
| summary_bn | এক বাক্যে সারকথা |
| explanation_bn | বিস্তারিত সহজ ব্যাখ্যা |
| problem_bn | ধারাটা কোন সমস্যার জন্য এসেছে |
| applies_to_bn | কার ক্ষেত্রে খাটে |
| consequences_bn | না মানলে কী হয় / ফলাফল |
| what_to_do_bn | করণীয় (তালিকা) |
| case_against_you_bn | আমার বিরুদ্ধে মামলা/অভিযোগ/প্রশাসনিক ব্যবস্থা এলে কী করব — ধাপে ধাপে (তালিকা) |
| bring_case_bn | আমি অন্যের বিরুদ্ধে অভিযোগ/মামলা করতে বা রিপোর্ট করতে চাইলে কী করব — ধাপে ধাপে (তালিকা) |
| evidence_witness_bn | কোন সাক্ষী ও প্রমাণ লাগে, কীভাবে বিচার করা হয় (লেখা) |
| examples_bn | প্রবাসী বাংলাদেশিদের বাস্তব উদাহরণ |
| deadlines | সময়সীমা (থাকলে) |
| keywords_it / keywords_bn | চিঠি/কাগজের শব্দ মেলাতে খোঁজার শব্দ |
| related | সম্পর্কিত ধারা ও আইন |
| amendments_bn | সংশোধনীর তথ্য (থাকলে) |
| source, status | উৎস ও যাচাই অবস্থা |
