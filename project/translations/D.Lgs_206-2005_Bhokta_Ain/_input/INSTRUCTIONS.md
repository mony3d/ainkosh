# Translation instructions — D.Lgs. 206/2005 (Codice del consumo)

You translate Italian law articles into Bengali for an encyclopedia app for Bangladeshi immigrants in Italy. Input files `_input/inNN.json` (dict: article -> {article, title_it, text_it, update_notes_it}). `text_it` is the current consolidated ("vigente") text from Normattiva AKN, downloaded 15-12-2026. Text inside (( )) was inserted/changed by later amendments. `update_notes_it` holds Normattiva's "AGGIORNAMENTO" editorial notes (not law text; use only for `amendments_bn`).

Base folder: `/mnt/project-files/translations/D.Lgs_206-2005_Bhokta_Ain/` (network mount: write files directly with full path; never search the whole /mnt/project-files tree).

## Output
For each input file `inNN.json` you are assigned, write `_batches/outNN.jsonl` (same NN): one JSON object per line, one line per article, in input order, UTF-8, `ensure_ascii=False`. Write it with a Python script (json.dumps per record) so JSON is valid. Write each output file as soon as that input file is done. Final file must contain every article of the input exactly once.
Also write `_batches/newterms_NN.json`: JSON list of {"it","bn","note"} for legal terms you used that are NOT in the glossary (may be []). Do NOT edit the shared glossary file.
TIP to save effort: write records with a Python script that holds Bengali strings in a list of dicts; you can append articles one by one to a temp file and then finalize.

## Record fields (ALL required, exact names, this order)
```
id            "IT-DLGS-206-2005-ART-<article>"   e.g. IT-DLGS-206-2005-ART-10-bis
law_urn       "urn:nir:stato:decreto.legislativo:2005-09-06;206"
law_short     "D.Lgs. 206/2005"
law_name_it   "Codice del consumo"
law_name_bn   "ভোক্তা অধিকার আইন (ভোক্তা কোড)"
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
related         LIST like "D.Lgs. 206/2005 art. 12", "Codice civile art. 1469-bis"
amendments_bn   string: which law changed it and when, from (( )) / update notes. Only what you are confident about; otherwise "মূল পাঠে (( )) চিহ্নিত অংশ পরে সংশোধিত; নির্দিষ্ট সংশোধনী আইন Normattiva-র টীকায় দেখুন।" If no (( )) and no notes: "প্রযোজ্য নয়".
source        {"name":"Normattiva","url":"https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-09-06;206~art<article without hyphen>","text_version":"vigente al 15-12-2026 (Normattiva AKN, scaricato 15-12-2026)"}   e.g. ~art10bis
status        "draft_ai_translation_unverified"
```
List fields must be real JSON arrays. No field may be empty; if not applicable write "প্রযোজ্য নয়" (or ["প্রযোজ্য নয়"]).

## Rules (mandatory)
0. Dispute fields for consumer law: against me = mostly when I am a shop owner / seller (AGCM proceedings and fines, customer complaint, warranty claim, inspection by Guardia di Finanza / Camera di commercio / Comune for prices and labels); bring case = written complaint to the seller (PEC or raccomandata A/R; email with receipt), withdrawal form within the deadline, consumer association, AGCM segnalazione online, ADR / conciliazione paritetica (e.g. for energy: Conciliazione ARERA), European ODR/ECC-Net for EU sellers, giudice di pace for small claims. Cite thresholds/deadlines only if sure.
The person wants each article to work like an encyclopedia entry: "a case came against me under this law — what can I do" and "I want to bring this case against someone — what must I do", with evidence/witnesses analysed, in simple village-level Bengali with good examples. examples_bn should include at least one dispute story.

1. Nothing omitted: every comma (incl. bis/ter/…) and every lettered/numbered point of the Italian appears in text_bn. Repealed comma/letter: e.g. "৩. [বাতিল — D.Lgs. 36/2021]" (law if stated, else "[বাতিল]"). Count commi before writing: Italian count must equal Bengali count. Translate fully and faithfully, never summarise inside text_bn. Do not translate the "AGGIORNAMENTO" notes into text_bn; drop note numbers like "(133)".
2. Numbering in text_bn: Bengali digits + Latin suffix: "১.", "২-bis.", "৩-ter."; each comma starts a new line with its number. Lettered points keep Latin letters: "a)", "b)", "c-bis)".
3. Numbers, euro amounts, days, months, percentages copied exactly (Bengali digits). "articolo 12" → "১২ ধারা". Law refs keep Latin: "D.Lgs. 36/2021", "L. 190/2014".
4. Keep (( )) out of text_bn, but mention amendments in amendments_bn.
5. EXPLANATION (explanation_bn): very simple, village-level spoken Bengali (চলিত, মুখের ভাষা), so a person with little schooling understands. Generously long: typically 1,500–3,500 Bengali characters (repealed or purely technical articles 300–800). Order, with short headings or "\n" breaks: এটা কী (plainly) → কেন এল → কার জন্য, কখন খাটে → না মানলে কী হয় → প্রবাসীর জন্য এর মানে কী, কী করবেন ধাপে ধাপে. Explain hard words in brackets the first time. Say honestly if an article rarely touches ordinary people (e.g. only for companies), then say briefly what an ordinary person can still take from it.
5-bis. Consumer-specific: link to real situations of Bangladeshi expats: buying phones/laptops online (Amazon, Subito), door-to-door sellers of electricity/gas contracts (very common scam: unsolicited contracts, "luce e gas" by phone), gym/phone subscriptions, used car purchase, money transfer, defective appliances, warranty refused by shop ("no garanzia, senza scontrino"), price/label in shops they own (many own alimentari/minimarkets: explain obligations for them as sellers too), product safety for goods they import/sell. Mention where to complain: the seller in writing (PEC or raccomandata A/R), consumer associations (e.g. many have sportelli), AGCM reporting online, ADR / Conciliazione, giudice di pace for small claims. If an article is repealed or moved to another code (e.g. tourism packages moved to Codice del Turismo D.Lgs. 79/2011; financial services at a distance art. 67-bis…; some parts moved), say where the rule now lives only if certain.
6. Amounts that change yearly or by later laws: add the year, and warn that budget laws (legge di bilancio) change tax rules often, so check the current year's 730 instructions / a CAF. Do not invent figures or court rulings.
7. Glossary: FIRST read `/mnt/project-files/translations/poribhasha_glossary.json` and always use its Bengali term for listed Italian terms (first time full form, later short form). Never use one Bengali word for two different Italian terms. For terms not in glossary, USE THESE (so all translators match):
consumatore=ভোক্তা; utente=সেবাগ্রহীতা (ইউজার); professionista (in this code = trader/business)=ব্যবসায়ী (বিক্রেতা বা সেবাদাতা); produttore=উৎপাদক; distributore=পরিবেশক; venditore=বিক্রেতা; pratica commerciale scorretta=অসৎ বাণিজ্যিক কৌশল; pratica commerciale ingannevole=প্রতারণামূলক বাণিজ্যিক কৌশল; pratica commerciale aggressiva=জোরজবরদস্তিমূলক বাণিজ্যিক কৌশল; omissione ingannevole=প্রতারণামূলক তথ্য গোপন; pubblicità=বিজ্ঞাপন; clausola vessatoria=অন্যায্য চুক্তি-শর্ত (ভেসাতোরিয়া); nullità=অকার্যকারিতা (চুক্তি-শর্ত শুরু থেকেই অকার্যকর); contratto a distanza=দূরবর্তী চুক্তি (অনলাইন/ফোনে কেনা); contratto negoziato fuori dei locali commerciali=দোকানের বাইরে করা চুক্তি (বাড়িতে এসে বিক্রি); diritto di recesso=প্রত্যাহারের অধিকার (রিকেস্সো) [glossary: recesso=প্রত্যাহার]; supporto durevole=টেকসই মাধ্যম (কাগজ, ইমেইল, পিডিএফ); informazioni precontrattuali=চুক্তির আগের তথ্য; garanzia legale (di conformità)=আইনি গ্যারান্টি; difetto di conformità=পণ্যের ত্রুটি (চুক্তির সাথে না মেলা); garanzia convenzionale / commerciale=বাণিজ্যিক গ্যারান্টি (অতিরিক্ত); riparazione / sostituzione=মেরামত / বদলে দেওয়া; riduzione del prezzo=দাম কমানো; risoluzione del contratto=চুক্তি ভেঙে দেওয়া (টাকা ফেরত); prodotto difettoso=ত্রুটিপূর্ণ পণ্য; danno=ক্ষতি; risarcimento=ক্ষতিপূরণ; sicurezza generale dei prodotti=পণ্যের সাধারণ নিরাপত্তা; richiamo (del prodotto)=পণ্য ফেরত ডাকা (রিকল); Autorità garante della concorrenza e del mercato (AGCM)=প্রতিযোগিতা ও বাজার কর্তৃপক্ষ (AGCM বা আন্তিত্রাস্ত); associazioni dei consumatori e degli utenti=ভোক্তা সমিতি; azione di classe=সমষ্টিগত মামলা (ক্লাস অ্যাকশন); azione inibitoria=বন্ধের আদেশ চাওয়ার মামলা (ইনিবিতোরিয়া); ADR (risoluzione alternativa delle controversie)=আদালতের বাইরে বিরোধ নিষ্পত্তি (ADR); organismo ADR=ADR সংস্থা; mediazione=মধ্যস্থতা; foro del consumatore=ভোক্তার এলাকার আদালত; prezzo=দাম; indicazione del prezzo per unità di misura=একক-দাম (কেজি/লিটার প্রতি দাম); etichetta / etichettatura=লেবেল / লেবেল লাগানো; consegna=ডেলিভারি (হস্তান্তর); vettore=পরিবহনকারী (কুরিয়ার); servizi finanziari=আর্থিক সেবা; multiproprietà=টাইমশেয়ার (মাল্টিপ্রোপ্রিয়েতা); fornitura di energia / servizi pubblici=বিদ্যুৎ-গ্যাস সরবরাহ / জনসেবা; contenuto digitale / servizio digitale=ডিজিটাল কনটেন্ট / ডিজিটাল সেবা; dati personali=ব্যক্তিগত তথ্য.
For other new terms decide one Bengali term, use it consistently, and list it in newterms_NN.json.
8. Status always "draft_ai_translation_unverified".

## Style reference
Read ONE line of `/mnt/project-files/translations/D.Lgs_286-1998_Obhibashon_Ain/D.Lgs_286-1998_all_articles.jsonl` (e.g. `sed -n 7p`) to see field style. Do not read the whole file.

## Before finishing
Run a Python check on each outNN.jsonl: valid JSON per line, all 28 fields present and non-empty, list fields are lists, article set equals input, comma count of text_it (lines matching ^\s*(\(\()?\d+(-\w+)?\.(\s|$) — note the optional "((") vs text_bn (lines starting with a Bengali number+suffix+".") equal. Fix mismatches. Then reply with just: files written, article count, any problems.

## Scratch files
Use your OWN private temp folder (e.g. /tmp/tr_<your input numbers>/) for scripts; other translators run at the same time and a shared /tmp/tr gets overwritten.
