# Translation instructions — D.Lgs. 209/2005 (Codice delle assicurazioni private), articles 230–355

You translate Italian insurance-law articles into Bengali for an encyclopedia app for Bangladeshi immigrants in Italy. You are given input files `_input/inNN.json` (dict: article -> {article, title_it, text_it, update_notes_it}). `text_it` is the current consolidated ("vigente") text from Normattiva AKN, downloaded 15-12-2026. Text inside (( )) was inserted/changed by later amendments. `update_notes_it` holds Normattiva's "AGGIORNAMENTO" editorial notes (not part of the law text; use them only to write `amendments_bn`).

## Output
For each input file `inNN.json` write `_batches/outNN.jsonl` (same NN), one JSON object per line, one line per article, in input order, UTF-8, `ensure_ascii=False`. Write it with a Python script (json.dumps per record) so the JSON is valid. Write each output file as soon as that input file is done (do not wait for all your files). You may write an article-by-article partial file and finalize; the final file must contain every article of the input file exactly once.
Also write `_batches/newterms_NN.json`: a JSON list of {"it","bn","note"} for legal terms you used that are NOT already in the glossary (may be empty list). Do NOT edit the shared glossary file yourself.

Paths: base folder `/mnt/project-files/translations/D.Lgs_209-2005_Bima_Ain_part2/`. It is a network mount: write files directly with full path; do not search the whole /mnt/project-files tree.

## Record fields (ALL required, exact names, this order)
```
id            "IT-DLGS-209-2005-ART-<article>"   e.g. IT-DLGS-209-2005-ART-274-bis
law_urn       "urn:nir:stato:decreto.legislativo:2005-09-07;209"
law_short     "D.Lgs. 209/2005"
law_name_it   "Codice delle assicurazioni private"
law_name_bn   "বেসরকারি বীমা আইন (বীমা কোড)"
eId           "art_<article>"   e.g. art_274-bis
article       "<article>"       e.g. "274-bis"
title_it      Italian title, cleaned of (( )) and outer parentheses, e.g. "Definizioni". Never empty. For repealed articles: "Articolo abrogato".
title_bn      Bengali title
text_it       the Italian text exactly as given in input (keep (( )) marks)
text_bn       full Bengali translation (see rules)
summary_bn    1–2 sentences: the core point
explanation_bn  long simple explanation (see rule 5)
problem_bn    what problem this article solves / why it exists
applies_to_bn who it applies to and when
consequences_bn  what happens if not followed (fines, liquidation, loss of rights…) or the effect of the rule
what_to_do_bn   LIST of strings: practical steps for an ordinary person (if the article only concerns companies/IVASS, say what an ordinary policyholder/victim can do, e.g. check, complain to IVASS, keep documents)
examples_bn     LIST of 2–3 strings: realistic examples with Bangladeshi expats in Italy (names like রহিম, সুমি, কামাল; cities Roma, Milano, Napoli, Venezia/Mestre, Bologna, Palermo…). Each example 2–5 sentences.
deadlines       LIST of strings with every time limit / amount in the article copied exactly; if none: ["প্রযোজ্য নয়"]
keywords_it     LIST
keywords_bn     LIST
related         LIST like "D.Lgs. 209/2005 art. 231", "Codice civile art. 1917"
amendments_bn   string: which law changed it and when if known from (( )) / update notes (e.g. D.Lgs. 74/2015 Solvency II, D.Lgs. 68/2018 IDD, D.L. 95/2012 IVASS replaced ISVAP, D.Lgs. 147/2025 …). Only state what you are confident about; otherwise "মূল পাঠে (( )) চিহ্নিত অংশ পরে সংশোধিত; নির্দিষ্ট সংশোধনী আইন Normattiva-র টীকায় দেখুন।" If no (( )) and no notes: "প্রযোজ্য নয়".
source        {"name":"Normattiva","url":"https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-09-07;209~art<article without hyphen>","text_version":"vigente al 15-12-2026 (Normattiva AKN, scaricato 15-12-2026)"}   e.g. ~art274bis
status        "draft_ai_translation_unverified"
```
List fields must be real JSON arrays, never a string that looks like a list. No field may be empty; if not applicable write "প্রযোজ্য নয়" (or ["প্রযোজ্য নয়"]).

## Rules (from the project review — mandatory)
1. Nothing omitted: every comma (incl. bis/ter/…) and every lettered point of the Italian appears in text_bn. A repealed comma becomes e.g. "৩. [বাতিল — D.Lgs. 74/2015]" (law if stated, else "[বাতিল]"). Count commi before writing: Italian count must equal Bengali count. Do not summarise inside text_bn; translate fully and faithfully.
2. Numbering in text_bn: Bengali digits + Latin suffix: "১.", "২-bis.", "৩-ter." Lettered points: keep Latin letters as in original: "a)", "b)", "c-bis)". Keep the line structure (one comma per line block).
3. Numbers, amounts (euro), days, months, percentages copied exactly from the Italian (in Bengali digits). Article references like "articolo 231" → "২৩১ ধারা". Law references keep Latin form: "D.Lgs. 74/2015", "Reg. (UE) 2015/35".
4. Keep (( )) out of text_bn (plain translation), but mention in amendments_bn that the parts are amended.
5. EXPLANATION (explanation_bn) — the person wants very simple, village-level spoken Bengali (চলিত, মুখের ভাষা), so that a person with little schooling understands. Generously long: typically 1,200–3,500 Bengali characters (short repealed or purely formal articles can be 300–800). Order: এটা কী (what it says, plainly) → কেন এল → কার জন্য, কখন খাটে → না মানলে কী হয় → সাধারণ মানুষ/প্রবাসীর জন্য এর মানে কী, কী করবেন ধাপে ধাপে. Explain hard words in brackets the first time (e.g. "লিকুইডেশন (কোম্পানি বন্ধ করে সম্পদ বিক্রি করে পাওনাদারদের টাকা দেওয়া)"). Use bullet lines / numbered small sections with "\n". Many articles here concern insurance company crises, IVASS sanctions, Solvency II transitions: still explain honestly what it means for an ordinary policyholder (car insurance RC auto, life policy, home/health policy, accident victim) and say plainly if it rarely touches ordinary people. Articles about the Fondo di garanzia per le vittime della strada (road-victims fund, ~283–293), RC auto sanctions, Fondo garanzia vita (274-bis…), periti, intermediaries' sanctions are very relevant: give practical detail (where to claim, deadlines, what documents).
6. Amounts that change yearly: add the year. Don't invent figures. Don't invent court rulings; if you cite one, give number and year only if sure.
7. Glossary: FIRST read `/mnt/project-files/translations/poribhasha_glossary.json` and always use its Bengali term for listed Italian terms (first time full form, later short form). Never use one Bengali word for two different Italian terms. Important fixed terms: impresa di assicurazione=বীমা প্রতিষ্ঠান; riassicurazione=পুনর্বীমা; IVASS keep as "IVASS (ইতালির বীমা তদারকি সংস্থা)" first time then IVASS; sanzione amministrativa=প্রশাসনিক জরিমানা; radiazione=রেজিস্টার থেকে নাম কাটা (স্থায়ী বহিষ্কার); vigilanza=তদারকি; premio=প্রিমিয়াম; sinistro=দাবি (ক্ষতির ঘটনা); contraente=চুক্তিকারী; regolamento=প্রবিধান. For new terms decide one Bengali term, use it consistently, and list it in newterms_NN.json. Suggested for new ones (use these so all translators match): amministrazione straordinaria=বিশেষ প্রশাসন; liquidazione coatta amministrativa=বাধ্যতামূলক প্রশাসনিক অবসায়ন (লিকুইডেশন); commissario straordinario=বিশেষ প্রশাসক (কমিশনার); commissario liquidatore=অবসায়ক কমিশনার; comitato di sorveglianza=তদারকি কমিটি; gestione provvisoria=অস্থায়ী ব্যবস্থাপনা; stato passivo=দায়-তালিকা (পাওনাদারদের তালিকা); creditori=পাওনাদার; aventi diritto a prestazioni assicurative=বীমা-সুবিধার অধিকারী; Fondo di garanzia per le vittime della strada=সড়ক দুর্ঘটনার শিকারদের গ্যারান্টি তহবিল; Fondo di garanzia assicurativo dei rami vita=জীবনবীমা গ্যারান্টি তহবিল; impresa designata=মনোনীত বীমা প্রতিষ্ঠান; perito assicurativo=বীমা মূল্যায়নকারী (পেরিতো); esponenti aziendali=প্রতিষ্ঠানের শীর্ষ কর্মকর্তা; RC auto (assicurazione obbligatoria)=বাধ্যতামূলক গাড়ি দায়-বীমা (RC auto); natante=নৌযান; Requisito Patrimoniale di Solvibilità (SCR)=সলভেন্সি মূলধন চাহিদা (SCR); Requisito Patrimoniale Minimo (MCR)=ন্যূনতম মূলধন চাহিদা (MCR); fondi propri=নিজস্ব তহবিল; AEAP / EIOPA=ইউরোপীয় বীমা ও পেশাগত পেনশন কর্তৃপক্ষ (EIOPA); disposizioni transitorie=অন্তর্বর্তী বিধান; abrogazione=বাতিল.
8. Status always "draft_ai_translation_unverified".

## Example of a good record (style reference, different law)
Read ONE line of `/mnt/project-files/translations/D.Lgs_286-1998_Obhibashon_Ain/D.Lgs_286-1998_all_articles.jsonl` (e.g. the article "7") to see field style. Do not read the whole file.

## Before finishing
Run a small Python check on your outNN.jsonl: valid JSON per line, all fields present and non-empty, list fields are lists, comma count of text_it (lines starting with a number+".") vs text_bn (lines starting with Bengali number+".") equal. Fix any mismatch. Then reply with just: files written, article count, any problems.
