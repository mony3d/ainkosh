# ইতালিয়ান আইন বাংলায়: পুরো ব্যাকআপ (১ জানুয়ারি ২০২৭)

এখানে ২৩টা ইতালিয়ান আইনের ১০,১৭২টা ধারা আছে: মূল ইতালিয়ান, বাংলা অনুবাদ, ব্যাখ্যা, করণীয়, সাক্ষী-প্রমাণ, সময়সীমা আর উদাহরণ। সাথে অ্যাপ, কোড ও কাজের সব ফাইল।

> **সাবধান:** অনুবাদ ও ব্যাখ্যা AI (Claude) দিয়ে লেখা খসড়া। কোনো আইনজীবী যাচাই করেননি, এটা আইনি পরামর্শ নয়। নতুন অ্যাপেও এই কথাটা লিখে দেবেন। সরকারি পাঠ: https://www.normattiva.it

## নতুন অ্যাপ বানাতে শুধু `data/` ফোল্ডারটাই যথেষ্ট

| ফাইল | কী আছে |
|---|---|
| `data/all_articles.jsonl` | সব ধারা এক ফাইলে। **এই কপিতে নেই** (GitHub-এ ১০০ MB-র বড় ফাইল রাখা যায় না), একবার চালিয়ে বানিয়ে নিন: `cat data/laws/*.jsonl > data/all_articles.jsonl` |
| `data/laws/` | একই ধারা, প্রতিটা আইন আলাদা ফাইলে |
| `data/laws.json` | আইনগুলোর নাম, বিষয়, ইতিহাস, সাধারণ করণীয় |
| `data/glossary.json` | শব্দকোষ: ইতালিয়ান শব্দ ও তার স্থির বাংলা (১,৯৪৪টা) |
| `data/not_in_app/` | যা অ্যাপে নেই (নিচে দেখুন) |

## বাকি ফোল্ডার

| ফোল্ডার | কী আছে |
|---|---|
| `github_ainkosh/` | GitHub-এ প্রকাশিত অ্যাপের হুবহু কপি (https://mony3d.github.io/ainkosh/) |
| `project/encyclopedia_app/` | অ্যাপের কোড: `build.py`, `template.html`, `laws_meta.json`, `data.json` (এই কপিতে নেই, `build.py` চালালে তৈরি হয়), ফন্ট, আইকন। `index.html` এক ফাইলেই পুরো অ্যাপ, নেট ছাড়া ব্রাউজারে খোলে |
| `project/encyclopedia_app/sources/` | আপনার দেওয়া শুরুর তিনটা ফাইল |
| `project/translations/` | প্রতিটা আইনের আসল JSONL, সরকারি ইতালিয়ান পাঠ (`source_normattiva_*.xml`), পুরো শব্দকোষ (`poribhasha_glossary.json`), কাজের টুকরো ও টুল |
| `project/encyclopedia/source_it/` | বীমা ও অভিবাসন আইনের মূল ইতালিয়ান |
| `MANIFEST.sha256` | সব ফাইলের তালিকা ও ছাপ, ফাইল ঠিক আছে কি না মেলাতে |

`project/translations/MASTER/` পুরোনো (১৬ ডিসেম্বর, মাত্র ১,০৮৯টা ধারা)। ওটা নয়, `data/` ব্যবহার করুন।

## একটা ধারায় কী কী ঘর আছে (`data/` ফোল্ডারের JSONL)

JSONL মানে প্রতি লাইনে একটা ধারা, প্রতিটা লাইন আলাদা JSON। লেখা UTF-8।

| ঘর | মানে | `project/translations/`-এর JSONL-এ নাম |
|---|---|---|
| `id` | ধারার আলাদা পরিচয়, যেমন `imm286-1` | `id` (ধাঁচ আলাদা) |
| `law` | কোন আইন; `laws.json`-এর `key`-র সাথে মেলে | `law_urn`, `law_short` |
| `part` | `code` = মূল আইন, `decree` = আইন চালুর ডিক্রি, `pre` = দেওয়ানি বিধির শুরুর বিধান, `all2`/`all3`/`all4` = পরিশিষ্ট, `tab` = ছক | `eId` থেকে |
| `num` | ধারার নম্বর, যেমন `5-bis` | `article` |
| `title_it`, `title_bn` | শিরোনাম, ইতালিয়ান ও বাংলা | একই |
| `it` | মূল ইতালিয়ান পাঠ | `text_it` |
| `bn` | বাংলা অনুবাদ | `text_bn` |
| `simple` | অল্প কথায় সহজ সারকথা | `summary_bn` |
| `detail` | বড় ব্যাখ্যা | `explanation_bn` |
| `purpose` | ধারাটা কেন আছে | `problem_bn` |
| `applies` | কার জন্য | `applies_to_bn` |
| `conseq` | শাস্তি বা ফল | `consequences_bn` |
| `todo` | কী করবেন | `what_to_do_bn` |
| `against` | আমার নামে মামলা বা অভিযোগ এলে | `case_against_you_bn` |
| `bring` | আমি অভিযোগ বা মামলা করতে চাইলে | `bring_case_bn` |
| `evidence` | সাক্ষী ও প্রমাণ | `evidence_witness_bn` |
| `example` | উদাহরণ | `examples_bn` |
| `deadl` | সময়সীমা | `deadlines` |
| `amend` | সংশোধনী | `amendments_bn` |
| `kw` | খোঁজার শব্দ | `keywords_bn`, `keywords_it` |
| `status` | `draft_current` = খসড়া, যাচাই হয়নি | `status` |
| `src` | কোন ফাইল থেকে এসেছে | |
| `related` | একই আইনের সম্পর্কিত ধারা (সব ধারায় নেই) | `related` |
| `check` | অনুবাদ কোন পাঠ ধরে করা (সব ধারায় নেই) | `text_bn_basis` |
| `village`, `verify`, `lhist` | গ্রামের ভাষায় ব্যাখ্যা, যাচাইয়ের টীকা, ইতিহাসের টীকা (অল্প কয়েকটা ধারায়) | |

`data/`-এর JSONL-এ তালিকাগুলো এক লেখায় জোড়া, প্রতি লাইনের শুরুতে `•`। আলাদা আলাদা তালিকা (array) চাইলে `project/translations/`-এর JSONL নিন। `title_it` বা `it` কয়েকটা ধারায় নেই, কোডে সেটা ধরে নেবেন।

## অন্য অ্যাপে কীভাবে ব্যবহার করবেন

Python:

```python
import json
dhara = [json.loads(l) for l in open("data/all_articles.jsonl", encoding="utf-8")]
d = next(x for x in dhara if x["law"] == "imm286" and x["num"] == "5")
print(d["title_bn"], d["simple"], d["todo"], sep="\n")
```

JavaScript (Node):

```js
const fs = require("fs");
const dhara = fs.readFileSync("data/all_articles.jsonl", "utf8").trim().split("\n").map(l => JSON.parse(l));
const pawa = dhara.filter(d => (d.kw || "").includes("নবায়ন"));
```

- **মোবাইল অ্যাপ:** ধারাগুলো একবার SQLite-এ ঢোকান (`id` প্রধান চাবি)। `title_bn`, `simple`, `kw`-এ সার্চ বসান। পুরো ফাইল একবারে মেমোরিতে তুলবেন না, ওটা প্রায় ৯০ MB।
- **AI চ্যাট বা চিঠি পড়ার অ্যাপ:** আগে `kw`, `title_it`, `simple` দিয়ে মিলে যাওয়া ধারা খুঁজুন, তারপর শুধু সেই ধারাগুলো AI-কে দিন।
- **নতুন অনুবাদ:** `glossary.json`-এর শব্দই ব্যবহার করুন, তাহলে সব জায়গায় একই থাকবে।

পুরোনো অ্যাপ আবার বানাতে: `project/encyclopedia_app/`-এ গিয়ে `python3 -I build.py` চালান (২-৩ মিনিট)। শুধু নকশা বদলালে `python3 -I build.py --pack`।

## আইনের তালিকা (`data/laws/`)

| ফাইল | আইন | নাম | ধারা |
|---|---|---|---|
| `imm286.jsonl` | D.Lgs. 286/1998 | অভিবাসন আইন (অভিবাসনের একীভূত আইন) | 79 |
| `cit91.jsonl` | L. 91/1992 | নাগরিকত্ব আইন | 34 |
| `lav300.jsonl` | L. 300/1970 | শ্রমিক অধিকার আইন | 41 |
| `strada285.jsonl` | D.Lgs. 285/1992 | সড়ক ও যান চলাচল আইন | 266 |
| `cc.jsonl` | R.D. 262/1942 | দেওয়ানি বিধি | 3283 |
| `cp.jsonl` | R.D. 1398/1930 | দণ্ডবিধি | 1004 |
| `cpc.jsonl` | R.D. 1443/1940 | দেওয়ানি কার্যবিধি | 1059 |
| `dacpc.jsonl` | R.D. 1368/1941 | দেওয়ানি কার্যবিধি বাস্তবায়নের বিধান | 308 |
| `cpmp.jsonl` | R.D. 303/1941 | শান্তিকালীন সামরিক দণ্ডবিধি | 229 |
| `ass209.jsonl` | D.Lgs. 209/2005 | বেসরকারি বীমা আইন | 614 |
| `dlgs-2003-259.jsonl` | D.Lgs. 259/2003 | ইলেকট্রনিক যোগাযোগ আইন | 267 |
| `dlgs-2004-42.jsonl` | D.Lgs. 42/2004 | সাংস্কৃতিক ঐতিহ্য ও প্রাকৃতিক দৃশ্য আইন | 195 |
| `dlgs-2005-30.jsonl` | D.Lgs. 30/2005 | শিল্প সম্পত্তি আইন | 291 |
| `dlgs-2005-206.jsonl` | D.Lgs. 206/2005 | ভোক্তা অধিকার আইন | 254 |
| `dlgs-2006-152.jsonl` | D.Lgs. 152/2006 | পরিবেশ আইন | 455 |
| `dlgs-2006-198.jsonl` | D.Lgs. 198/2006 | নারী-পুরুষ সমান সুযোগ আইন | 74 |
| `dlgs-2006-163.jsonl` | D.Lgs. 163/2006 | সরকারি ক্রয় চুক্তি আইন (পুরোনো) | 274 |
| `dlgs-2010-104.jsonl` | D.Lgs. 104/2010 | প্রশাসনিক মামলা আইন | 167 |
| `dlgs-2011-159.jsonl` | D.Lgs. 159/2011 | মাফিয়া-বিরোধী আইন | 141 |
| `dlgs-2016-174.jsonl` | D.Lgs. 174/2016 | সরকারি হিসাব বিচার আইন | 254 |
| `dlgs-2019-14.jsonl` | D.Lgs. 14/2019 | ব্যবসার সংকট ও দেউলিয়াত্ব আইন | 415 |
| `dlgs-2023-36.jsonl` | D.Lgs. 36/2023 | সরকারি ক্রয় চুক্তি আইন (নতুন) | 233 |
| `law-1986-917.jsonl` | D.P.R. 917/1986 | আয়কর সমন্বিত আইন (TUIR) | 235 |

## যা অ্যাপে নেই (`data/not_in_app/`)

এগুলোর ঘরের নাম `project/translations/`-এর JSONL-এর মতো (উপরের ছকের ডান দিকের নাম)।

- `samorik_ain_66-2010_bangla.jsonl`: সামরিক সংগঠন আইনের ২,৫১৭টা ধারা, বাংলাসহ। অ্যাপ থেকে বাদ রাখা হয়েছে।
- `samorik_ain_66-2010_italian_only.jsonl`: ওই আইনের শেষ ২৮টা ধারা, শুধু ইতালিয়ান।

শান্তিকালীন সামরিক দণ্ডবিধির (`cpmp`) ২০২টা চালু ধারা অ্যাপেও নেই, এখানেও নেই।

`project/translations/_baki_2027/`: ২০২৭-এ যোগ করা ও হালনাগাদ করা ধারা আর তার টুল। ছোট "মামলা এলে", "মামলা করতে" ও "প্রমাণ" অংশে বিষয়ভিত্তিক সাধারণ পথ বসে `project/encyclopedia_app/topic_guides.py` থেকে।

## লাইসেন্স

ফন্ট: SIL Open Font License, `project/encyclopedia_app/fonts/OFL.txt`।
