# Translation instructions — D.P.R. 917/1986 (TUIR) (Testo unico delle imposte sui redditi)

You translate Italian law articles into Bengali for an encyclopedia app for Bangladeshi immigrants in Italy. Input files `_input/inNN.json` (dict: article -> {article, title_it, text_it, update_notes_it}). `text_it` is the current consolidated ("vigente") text from Normattiva AKN, downloaded 15-12-2026. Text inside (( )) was inserted/changed by later amendments. `update_notes_it` holds Normattiva's "AGGIORNAMENTO" editorial notes (not law text; use only for `amendments_bn`).

Base folder: `/mnt/project-files/translations/D.P.R.917-1986_Aykor_Ain_TUIR/` (network mount: write files directly with full path; never search the whole /mnt/project-files tree).

## Output
For each input file `inNN.json` you are assigned, write `_batches/outNN.jsonl` (same NN): one JSON object per line, one line per article, in input order, UTF-8, `ensure_ascii=False`. Write it with a Python script (json.dumps per record) so JSON is valid. Write each output file as soon as that input file is done. Final file must contain every article of the input exactly once.
Also write `_batches/newterms_NN.json`: JSON list of {"it","bn","note"} for legal terms you used that are NOT in the glossary (may be []). Do NOT edit the shared glossary file.
TIP to save effort: write records with a Python script that holds Bengali strings in a list of dicts; you can append articles one by one to a temp file and then finalize.

## Record fields (ALL required, exact names, this order)
```
id            "IT-DPR-917-1986-ART-<article>"   e.g. IT-DPR-917-1986-ART-10-bis
law_urn       "urn:nir:presidente.repubblica:decreto:1986-12-22;917"
law_short     "D.P.R. 917/1986"
law_name_it   "Testo unico delle imposte sui redditi"
law_name_bn   "আয়কর সমন্বিত আইন (TUIR)"
eId           "art_<article>"
article       "<article>"
title_it      Italian title as given in input (never empty; repealed: "Articolo abrogato")
title_bn      Bengali title
text_it       Italian text exactly as given in input (keep (( )) marks)
text_bn       full Bengali translation (see rules)
summary_bn    1–2 sentences: the core point
explanation_bn  long simple explanation (rule 5)
problem_bn    what problem this article solves / why it exists
applies_to_bn who it applies to and when
consequences_bn  what happens if not followed (fines, tax assessment, loss of rights, contract void…) or the effect of the rule
what_to_do_bn   LIST of strings: practical steps for an ordinary person
case_against_you_bn  LIST of steps: if a case, complaint, fine, tax notice or administrative measure under this article comes against ME — what can I do, step by step (read the letter, exact deadlines when sure, whom to go to, free legal aid / patrocinio a spese dello Stato where relevant, what NOT to do). If the article has no dispute side: ["প্রযোজ্য নয়"]
bring_case_bn   LIST of steps: if I want to complain, claim, report or sue someone under this article — what to do step by step. If no dispute side: ["প্রযোজ্য নয়"]
evidence_witness_bn  TEXT: which witnesses and evidence are needed and how they are weighed (written documents with dates > memory; independent witness > relative; receipts, contracts, screenshots, PEC/raccomandata, bank transfers, payslips, CU, 730…), tied to this article. If no dispute side: "প্রযোজ্য নয়"
examples_bn     LIST of 2–3 strings: realistic examples with Bangladeshi expats in Italy (names like রহিম, সুমি, কামাল, নাসরিন, জাকির; cities Roma, Milano, Napoli, Venezia/Mestre, Bologna, Palermo, Torino…). Each 2–5 sentences, with concrete euro numbers when the article is about money (do the arithmetic correctly).
deadlines       LIST of strings with every time limit / amount / percentage in the article copied exactly; if none: ["প্রযোজ্য নয়"]
keywords_it     LIST (words a person might see on a letter, payslip (busta paga), CU, 730, invoice, receipt, contract)
keywords_bn     LIST
related         LIST like "D.P.R. 917/1986 art. 12", "Codice civile art. 1469-bis"
amendments_bn   string: which law changed it and when, from (( )) / update notes. Only what you are confident about; otherwise "মূল পাঠে (( )) চিহ্নিত অংশ পরে সংশোধিত; নির্দিষ্ট সংশোধনী আইন Normattiva-র টীকায় দেখুন।" If no (( )) and no notes: "প্রযোজ্য নয়".
source        {"name":"Normattiva","url":"https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:1986-12-22;917~art<article without hyphen>","text_version":"vigente al 15-12-2026 (Normattiva AKN, scaricato 15-12-2026)"}   e.g. ~art10bis
status        "draft_ai_translation_unverified"
```
List fields must be real JSON arrays. No field may be empty; if not applicable write "প্রযোজ্য নয়" (or ["প্রযোজ্য নয়"]).

## Rules (mandatory)
0. Dispute fields for tax: against me = avviso bonario / comunicazione di irregolarità (36-bis/36-ter), avviso di accertamento, cartella di pagamento from Agenzia Entrate-Riscossione, refusal of a detrazione at a 730 check; options: check with CAF/commercialista, answer with documents, autotutela request, ravvedimento operoso to pay less penalty, rateizzazione, ricorso to Corte di giustizia tributaria di primo grado (60 days from notification is the general rule), keep documents (receipts are kept until the 31 Dec of the 5th year after filing for 730). Bring case = ask a refund (rimborso), complain about an employer who withheld tax but gave no CU / wrong CU, report tax evasion only where it fits. Cite figures only if sure.
The person wants each article to work like an encyclopedia entry: "a case came against me under this law — what can I do" and "I want to bring this case against someone — what must I do", with evidence/witnesses analysed, in simple village-level Bengali with good examples. examples_bn should include at least one dispute story.

1. Nothing omitted: every comma (incl. bis/ter/…) and every lettered/numbered point of the Italian appears in text_bn. Repealed comma/letter: e.g. "৩. [বাতিল — D.Lgs. 36/2021]" (law if stated, else "[বাতিল]"). Count commi before writing: Italian count must equal Bengali count. Translate fully and faithfully, never summarise inside text_bn. Do not translate the "AGGIORNAMENTO" notes into text_bn; drop note numbers like "(133)".
2. Numbering in text_bn: Bengali digits + Latin suffix: "১.", "২-bis.", "৩-ter."; each comma starts a new line with its number. Lettered points keep Latin letters: "a)", "b)", "c-bis)".
3. Numbers, euro amounts, days, months, percentages copied exactly (Bengali digits). "articolo 12" → "১২ ধারা". Law refs keep Latin: "D.Lgs. 36/2021", "L. 190/2014".
4. Keep (( )) out of text_bn, but mention amendments in amendments_bn.
5. EXPLANATION (explanation_bn): very simple, village-level spoken Bengali (চলিত, মুখের ভাষা), so a person with little schooling understands. Generously long: typically 1,500–3,500 Bengali characters (repealed or purely technical articles 300–800). Order, with short headings or "\n" breaks: এটা কী (plainly) → কেন এল → কার জন্য, কখন খাটে → না মানলে কী হয় → প্রবাসীর জন্য এর মানে কী, কী করবেন ধাপে ধাপে. Explain hard words in brackets the first time. Say honestly if an article rarely touches ordinary people (e.g. only for companies), then say briefly what an ordinary person can still take from it.
5-bis. Tax-specific: many Bangladeshi expats are employees (restaurants, factories, cleaning, delivery, construction, badanti/colf), shop owners (alimentari, phone shops: ditta individuale, often regime forfettario under L. 190/2014 — outside TUIR but mention when relevant), riders with partita IVA, or people sending money home / owning land in Bangladesh. Always connect the article to: busta paga, CU, 730/Redditi PF, CAF, residency for tax (183 days, anagrafe), family in Bangladesh as dependants (familiari a carico residenti all'estero need documents legalised by the Italian consulate/embassy; since 2022 assegno unico replaced child detrazioni for under-21 — say so where it fits art. 12), Italy–Bangladesh double tax treaty (Convenzione Italia-Bangladesh 1990, in force) where foreign income is involved. Figures in examples must use the law's actual brackets/amounts as given in text_it. If a rule says it applies for certain years only, say so.
6. Amounts that change yearly or by later laws: add the year, and warn that budget laws (legge di bilancio) change tax rules often, so check the current year's 730 instructions / a CAF. Do not invent figures or court rulings.
7. Glossary: FIRST read `/mnt/project-files/translations/poribhasha_glossary.json` and always use its Bengali term for listed Italian terms (first time full form, later short form). Never use one Bengali word for two different Italian terms. For terms not in glossary, USE THESE (so all translators match):
IRPEF (imposta sul reddito delle persone fisiche)=ব্যক্তিগত আয়কর (IRPEF); imposta=কর; contribuente=করদাতা; soggetto passivo=করদায়ী ব্যক্তি; periodo d'imposta=কর-বছর; reddito complessivo=মোট আয়; base imponibile / reddito imponibile=করযোগ্য আয়; imposta lorda=মোট কর (ছাড়ের আগে); imposta netta=নিট কর (ছাড়ের পরে); aliquota=করহার; scaglione=আয়ের ধাপ (স্ল্যাব); detrazione (d'imposta)=কর-ছাড় (কর থেকে সরাসরি বাদ); onere deducibile / deduzione=আয় থেকে বাদযোগ্য খরচ / আয় থেকে বাদ; familiare a carico=নির্ভরশীল পরিবার-সদস্য (glossary); residente / non residente (fiscale)=কর-বাসিন্দা / কর-অনিবাসী; redditi di lavoro dipendente=চাকরির আয়; redditi assimilati a quelli di lavoro dipendente=চাকরির সমতুল্য আয়; redditi di lavoro autonomo=স্বনিযুক্ত কাজের আয়; reddito d'impresa=ব্যবসার আয়; imprese minori=ছোট ব্যবসা (সরলীকৃত হিসাব); redditi fondiari=জমি-বাড়ির আয়; reddito dei fabbricati=বাড়ি/ফ্ল্যাটের আয়; redditi di capitale=মূলধনের আয়; redditi diversi=বিবিধ আয়; tassazione separata=পৃথক করারোপ; TFR / indennità di fine rapporto=চাকরি শেষের পাওনা (TFR); sostituto d'imposta=কর-কর্তনকারী (সস্তিতুতো দি ইম্পোস্তা, সাধারণত মালিক); ritenuta (alla fonte / d'acconto)=উৎসে কর কর্তন (রিতেনুতা); acconto=অগ্রিম কর; credito d'imposta=কর-ক্রেডিট; dichiarazione dei redditi=আয়কর রিটার্ন (৭৩০ বা মডেল রেদ্দিতি); Agenzia delle Entrate=রাজস্ব সংস্থা (আজেনৎসিয়া দেল্লে এন্ত্রাতে); CAF=কর সহায়তা কেন্দ্র (CAF); CU (Certificazione Unica)=বার্ষিক আয়-সনদ (CU); abitazione principale=প্রধান বাসস্থান; contratto di locazione=ভাড়ার চুক্তি; canone (di locazione)=ভাড়া; rendita catastale=কাতাস্তো মূল্য (রেন্দিতা কাতাস্তালে); partita IVA=ভ্যাট নম্বর (পার্তিতা ইভা); imposta sostitutiva=বিকল্প স্থির কর; addizionale regionale / comunale=আঞ্চলিক / পৌর অতিরিক্ত কর; trasferta=কাজের সফর (ত্রাসফের্তা); compensi in natura / fringe benefit=দ্রব্যে সুবিধা (ফ্রিঞ্জ বেনিফিট); rimborso=ফেরত (রিফান্ড); spese mediche / sanitarie=চিকিৎসা খরচ; plusvalenza=মূলধনী লাভ; perdita=লোকসান; coniuge=স্বামী/স্ত্রী (glossary); doppia imposizione=দ্বৈত কর; convenzione contro le doppie imposizioni=দ্বৈত কর পরিহার চুক্তি.
For other new terms decide one Bengali term, use it consistently, and list it in newterms_NN.json.
8. Status always "draft_ai_translation_unverified".

## Style reference
Read ONE line of `/mnt/project-files/translations/D.Lgs_286-1998_Obhibashon_Ain/D.Lgs_286-1998_all_articles.jsonl` (e.g. `sed -n 7p`) to see field style. Do not read the whole file.

## Before finishing
Run a Python check on each outNN.jsonl: valid JSON per line, all 28 fields present and non-empty, list fields are lists, article set equals input, comma count of text_it (lines matching ^\s*(\(\()?\d+(-\w+)?\.(\s|$) — note the optional "((") vs text_bn (lines starting with a Bengali number+suffix+".") equal. Fix mismatches. Then reply with just: files written, article count, any problems.

## Scratch files
Use your OWN private temp folder (e.g. /tmp/tr_<your input numbers>/) for scripts; other translators run at the same time and a shared /tmp/tr gets overwritten.
