# Instructions — explanations for already-translated articles (civil procedure, disp. att. c.p.c., military penal code, insurance 80–88)

You write Bengali EXPLANATIONS (and records) for an encyclopedia app for Bangladeshi immigrants in Italy. The Bengali translation already exists (`text_bn`) and must be kept EXACTLY as given (do not edit it). That old translation was made from the ORIGINAL old text (1940/1941/2005) and may be outdated. You explain the law as it is TODAY, using `text_it_current` (Normattiva "vigente", downloaded 15-12-2026).

Base folder: `/mnt/project-files/translations/EXPLANATIONS_procedure/` (network mount: write with full paths, never search the whole /mnt/project-files tree).

## Input
`_input/inNNN.json` = {"code": CODE, "records": [ {code, kind ("code" or "decree"), article, record_id, title_it, text_it_current, text_it_original, text_bn, update_notes_it, old_translation_status} ]}.
- `text_it_current`: in-force text. Text inside (( )) was inserted by later amendments; numbers like (171) are note markers (drop them). "((ARTICOLO ABROGATO ...))" or "ARTICOLO ABROGATO" = repealed.
- `text_it_original`: old text the Bengali was made from (may be empty for codes; then compare with text_bn).
- `update_notes_it`: Normattiva "AGGIORNAMENTO" notes (use only for amendments_bn / dates).
- kind "decree" = articles of the royal decree that approved the code (formal, 1940s). Short explanation.

## Output
For your assigned `inNNN.json` write `_batches/outNNN.jsonl` (same NNN): one JSON object per line, one per input record, in input order, UTF-8, ensure_ascii=False. Build it with a Python script (json.dumps per record). Write records progressively (append to a temp file in /tmp, then copy the final file into `_batches/`).
Also write `_batches/newterms_NNN.json`: JSON list of {"it","bn","note"} for legal terms you used that are not in the glossary or in the list below (may be []). Never edit the shared glossary.

## Fields (ALL required, this exact order)
```
id              CPC: "IT-CPC-ART-<article>"  (decree kind: "IT-CPC-DECRETO-ART-<article>")
                DACPC: "IT-DACPC-ART-<article>" (decree: "IT-DACPC-DECRETO-ART-<article>")
                CPMP: "IT-CPMP-ART-<article>"  (decree: "IT-CPMP-DECRETO-ART-<article>")
                CAP: "IT-DLGS-209-2005-ART-<article>"
law_urn         CPC  "urn:nir:stato:regio.decreto:1940-10-28;1443"
                DACPC "urn:nir:stato:regio.decreto:1941-12-18;1368"
                CPMP "urn:nir:stato:regio.decreto:1941-02-20;303"
                CAP  "urn:nir:stato:decreto.legislativo:2005-09-07;209"
law_short       CPC "Codice di procedura civile (R.D. 1443/1940)" | DACPC "Disp. att. c.p.c. (R.D. 1368/1941)" | CPMP "Codice penale militare di pace (R.D. 303/1941)" | CAP "D.Lgs. 209/2005"
law_name_it     CPC "Codice di procedura civile" | DACPC "Disposizioni per l'attuazione del codice di procedura civile e disposizioni transitorie" | CPMP "Codice penale militare di pace" | CAP "Codice delle assicurazioni private"
law_name_bn     CPC "দেওয়ানি কার্যবিধি (কোদিচে দি প্রোচেদুরা চিভিলে)" | DACPC "দেওয়ানি কার্যবিধি বাস্তবায়নের বিধান (দিস্পোজিৎসিওনি দি আত্তুয়াৎসিওনে)" | CPMP "শান্তিকালীন সামরিক দণ্ডবিধি" | CAP "বেসরকারি বীমা আইন (বীমা কোড)"
eId             "art_<article>"  (decree: "decreto_art_<article>")
article         "<article>" as in input
title_it        input title_it (never empty)
title_bn        Bengali title (take it from the first line of text_bn if present, e.g. "ধারা ১৬৩ — সমনপত্রের বিষয়বস্তু" -> "সমনপত্রের বিষয়বস্তু"; otherwise translate)
text_it         = text_it_current with note markers like (171) removed; keep (( )). If text_it_current is empty, use text_it_original.
text_it_original = input text_it_original (may be "প্রযোজ্য নয়" if empty)
text_bn         = input text_bn EXACTLY, unchanged
text_bn_basis   one of: "বর্তমান পাঠের সাথে মিলে যায়" | "পুরোনো মূল পাঠের অনুবাদ; বর্তমান পাঠ বদলেছে — বর্তমান আইন ব্যাখ্যায় দেখুন" | "ধারাটি এখন বাতিল; অনুবাদটি পুরোনো পাঠের"  (compare text_bn meaning with text_it_current)
current_law_bn  in simple Bengali: what TODAY's text says that differs from the old Bengali translation (new deadlines, new amounts, euro instead of lire, repealed parts, Cartabia reform changes). If identical: "বর্তমান পাঠ আর অনুবাদ একই; কোনো বড় পরিবর্তন নেই।" If repealed: say so, by which law if stated, and where the rule lives now ONLY if certain.
summary_bn      1–2 sentences, core point under CURRENT law
explanation_bn  long simple explanation (rule 3)
problem_bn      what problem it solves / why it exists
applies_to_bn   who / when
consequences_bn what happens if not followed (case dismissed, deadline lost = right lost, costs, fines, prison for CPMP)
what_to_do_bn   LIST of practical steps
case_against_you_bn LIST, step by step: "যদি আমার নামে এই মামলা/নোটিশ/আদেশ আসে বা অভিযোগ হয়, আমি কী করব" (read the paper, note the date of notifica, count the deadline, find a lawyer, free legal aid if income is low, what defence/objection this article allows, what NOT to do)
bring_case_bn   LIST, step by step: "আমি অন্যের বিরুদ্ধে মামলা/দাবি/অভিযোগ করতে চাইলে কী করব" (which court, which paper (atto di citazione / ricorso), lawyer needed or not, mandatory mediation/negotiation first if applicable, cost, deadline, how this article helps)
evidence_witness_bn TEXT: which witnesses and evidence are needed or useful, who must prove what (onere della prova, art. 2697 c.c.), how the judge checks/values them (documents, written contracts, receipts, bank transfers, WhatsApp/email/chat screenshots and how they are challenged, witnesses and their oath, expert (CTU), confession, oath), and practical tips to keep evidence.
examples_bn     LIST of 2–3 vivid realistic stories with Bangladeshi expats in Italy (names রহিম, সুমি, কামাল, নাসরিন, জাকির, রুবেল, শাহিন, মিতু; cities Roma, Milano, Napoli, Venezia/Mestre, Bologna, Palermo, Torino, Bari…; jobs: minimarket/alimentari, restaurant, construction, delivery rider, phone shop, cleaning, factory). Each 3–6 sentences, with concrete euro numbers and correct arithmetic/dates; show both sides (the one who sues and the one who is sued).
deadlines       LIST: every time limit / amount / percentage of the CURRENT text copied exactly; if none ["প্রযোজ্য নয়"]
keywords_it     LIST (words seen on court papers, lawyer letters, PEC, notifications)
keywords_bn     LIST
related         LIST like "Codice di procedura civile art. 325", "Codice civile art. 2697", "D.Lgs. 28/2010 art. 5"
amendments_bn   which laws changed it and when (from (( )) and notes); only if confident, else "মূল পাঠে (( )) চিহ্নিত অংশ পরে সংশোধিত; নির্দিষ্ট সংশোধনী আইন Normattiva-র টীকায় দেখুন।"; none: "প্রযোজ্য নয়"
source          {"name":"Normattiva","url":"https://www.normattiva.it/uri-res/N2Ls?<law_urn>~art<article without hyphen, e.g. 163bis>","text_version":"vigente al 15-12-2026 (Normattiva AKN, scaricato 15-12-2026)"}   (decree kind: url without ~art)
status          "draft_ai_translation_unverified"
```
No field may be empty: write "প্রযোজ্য নয়" (or ["প্রযোজ্য নয়"]). Lists must be JSON arrays.

## Rules
1. Explain CURRENT law. Never present a repealed rule as valid. Old lire amounts: say they are now replaced/converted only if the current text shows the euro figure.
2. Language: very simple village-level spoken Bengali (চলিত, মুখের ভাষা), as if explaining to a relative who studied only to class 5. Explain every hard word in brackets the first time (e.g. "নোটিফিকা (আদালতের কাগজ আনুষ্ঠানিকভাবে হাতে পৌঁছানো)"). Short sentences.
3. explanation_bn length: normal article 1,800–4,000 Bengali characters; important articles for ordinary people (how to sue, defend, deadlines, appeal, decreto ingiuntivo, precetto, pignoramento of salary/bank account/house, eviction (sfratto), family/separation, small claims at giudice di pace, costs, legal aid, notification) 3,000–5,000; purely technical/court-internal articles 800–1,500; repealed articles 300–700; decree articles and CPMP articles 600–1,800. Order with "\n\n" breaks and short headings: এটা কী → কেন এল → কার জন্য, কখন খাটে → না মানলে কী হয় → প্রবাসীর জন্য এর মানে কী → কী করবেন ধাপে ধাপে. Honestly say when an article is only for judges/clerks, then say what an ordinary person can still take from it.
4. case_against_you_bn and bring_case_bn: 4–9 concrete steps each, in order. For purely technical/repealed articles 1–3 short steps are fine (e.g. "এই ধারা নিয়ে সরাসরি কিছু করার নেই; আপনার আইনজীবীকে জিজ্ঞেস করুন …"). For CPMP: case_against_you = if a (military) person is accused; bring_case = how to report (denuncia to military prosecutor / Carabinieri); note that ordinary civilians are generally not subject to this code.
5. Numbers, days, euro amounts, percentages copied exactly from the current Italian text (Bengali digits). Do NOT invent figures, court rulings or dates. Amounts that change yearly (contributo unificato, assegno sociale, legal-aid income limit) — say "প্রতি বছর বদলায়, এখনকার অঙ্ক আদালতের ওয়েবসাইট/আইনজীবীর কাছে দেখে নিন" instead of a number.
6. Useful verified background you may use (only where relevant):
   - Cartabia reform: D.Lgs. 149/2022, applies to cases started from 28-02-2023; corrected by D.Lgs. 164/2024. New simplified procedure (rito semplificato, art. 281-decies ff.); new single family procedure (art. 473-bis ff.).
   - Ordinary appeal deadline: 30 days from notification of the judgment (art. 325); if not notified, 6 months from publication (art. 327, for cases started after 4-7-2009).
   - Opposition to decreto ingiuntivo: 40 days from notification (art. 641).
   - Precetto: at least 10 days to pay (art. 480); it loses effect if enforcement does not start within 90 days (art. 481).
   - Mandatory mediation before suing (D.Lgs. 28/2010 art. 5) for e.g. condominium, real rights, division, inheritance, family agreements (patti di famiglia), lease (locazione), loan for use (comodato), business lease, medical liability, defamation by press, insurance/bank/financial contracts, and since 2023 also partnership-type contracts, consortium, franchising, contratto d'opera, network, supply (somministrazione), società di persone, subcontracting. Assisted negotiation (negoziazione assistita, D.L. 132/2014) is mandatory for road/boat accident damages and payment claims up to €50,000 (not consumer contracts). Name these only when relevant.
   - Lawyer: mandatory in tribunale; at giudice di pace a person can defend himself only in small cases (art. 82). Free legal aid: patrocinio a spese dello Stato (D.P.R. 115/2002) for low income, also for foreigners regularly residing; income limit updated periodically.
   - Salary/pension seizure limits: art. 545 (generally one fifth for salary).
   - Burden of proof: Codice civile art. 2697. Chats/emails/screenshots are documents that can be challenged (art. 2712 c.c.); keep originals, phone, backups.
   - For expats: notifications abroad/at old address, changing residence (keep residenza updated), translation of Bangladeshi documents (traduzione giurata) and legalisation by the Italian Embassy in Dhaka / the Bangladesh Embassy in Rome, interpreters in court (art. 122–123), PEC address.
7. Glossary: FIRST read `/mnt/project-files/translations/poribhasha_glossary.json` and use its terms. Do not use one Bengali word for two Italian terms. For procedure terms not in the glossary USE THESE (they match the existing text_bn):
   atto di citazione=সমনপত্র (চিতাৎসিওনে); attore=বাদী; convenuto=বিবাদী; parte=পক্ষ; domanda (giudiziale)=দাবি (মামলার দাবি); comparsa di risposta=জবাবপত্র; costituzione in giudizio=মামলায় আনুষ্ঠানিক হাজিরা (কোস্তিতুৎসিওনে); contumacia=অনুপস্থিতিতে বিচার (কনতুমাচা); udienza=শুনানি; giudice istruttore=মামলা প্রস্তুতির দায়িত্বপ্রাপ্ত বিচারক; cancelliere/cancelleria=রেজিস্ট্রার / রেজিস্ট্রারের দপ্তর (কানচেল্লেরিয়া); ufficiale giudiziario=জারি কর্মকর্তা (উফিচালে জুদিৎসিয়ারিও); notificazione/notifica=আনুষ্ঠানিকভাবে জানানো (নোটিফিকা) [glossary]; procura (alle liti)=ক্ষমতাপত্র (আইনজীবীকে দেওয়া); procuratore (in CPC = lawyer)=ক্ষমতাপ্রাপ্ত আইনজীবী; competenza=এখতিয়ার (কোন আদালত শুনবে); giurisdizione=বিচারক্ষমতা (জুরিসদিৎসিওনে); valore della causa=মামলার মূল্য (দাবির টাকার অঙ্ক); prova=প্রমাণ; mezzi di prova=প্রমাণের উপায়; testimone/prova testimoniale=সাক্ষী / সাক্ষ্যপ্রমাণ; consulente tecnico d'ufficio (CTU)=আদালত-নিযুক্ত বিশেষজ্ঞ (CTU); giuramento=শপথ [glossary]; confessione=স্বীকারোক্তি; onere della prova=প্রমাণের দায়; sentenza=রায় [glossary]; ordinanza=আদেশ (অর্দিনান্সা); decreto=ডিক্রি (আদেশনামা); impugnazione=রায় চ্যালেঞ্জ (ইমপুনিয়াৎসিওনে); appello=আপ্পেল্লো (উচ্চ আদালতে দ্বিতীয় বিচার); ricorso per cassazione=কাসাৎসিওনে আবেদন (সর্বোচ্চ আদালতে); ricorso (as an initiating petition)=আবেদনপত্র (রিকোর্সো) — note: glossary "ricorso"=আপিল (আবেদন-চ্যালেঞ্জ) when it is a challenge; revocazione=রায় পুনর্বিবেচনা (রেভোকাৎসিওনে); opposizione=আপত্তি (অপোজিৎসিওনে); passaggio in giudicato=রায় চূড়ান্ত হওয়া [glossary]; termine perentorio=চূড়ান্ত সময়সীমা (পার হলে অধিকার শেষ); decadenza=অধিকার হারানো (সময় পার হওয়ায়); prescrizione=তামাদি (সময়ের কারণে দাবি লোপ); spese processuali=মামলার খরচ; contributo unificato=মামলার সরকারি ফি (কন্ত্রিবুতো উনিফিকাতো); titolo esecutivo=কার্যকরযোগ্য দলিল (তিতোলো এজেকুতিভো); precetto=বাধ্যবাধকতা পালনের নোটিশ (প্রেচেত্তো); esecuzione forzata=বলপূর্বক কার্যকরকরণ; pignoramento=ক্রোক (পিনিওরামেন্তো); pignoramento presso terzi=তৃতীয় ব্যক্তির কাছে থাকা টাকা ক্রোক (বেতন/ব্যাংক); vendita forzata / asta=নিলামে বিক্রি (আস্তা); creditore/debitore=পাওনাদার / দেনাদার; decreto ingiuntivo=অর্থ পরিশোধের আদেশ (দেক্রেতো ইনজুন্তিভো); sfratto=উচ্ছেদ (স্ফ্রাত্তো); convalida di sfratto=উচ্ছেদের বৈধতা অনুমোদন; locatore/conduttore=বাড়িওয়ালা / ভাড়াটিয়া; provvedimento cautelare=অন্তর্বর্তী সুরক্ষা আদেশ; sequestro=জব্দ (সেকুয়েস্ত্রো); procedimento d'urgenza (art. 700)=জরুরি আদেশের মামলা (৭০০ ধারা); separazione/divorzio=[glossary]; mediazione=মধ্যস্থতা (মেদিয়াৎসিওনে); negoziazione assistita=আইনজীবীর সহায়তায় আলোচনা (নেগোৎসিয়াৎসিওনে আসিস্তিতা); arbitrato/arbitro=সালিশ / সালিশকারী; tribunale=[glossary]; giudice di pace=[glossary]; corte d'appello=আপিল আদালত (কোর্তে দাপ্পেল্লো); pubblico ministero=সরকারি অভিশংসক (পাবলিক প্রসিকিউটর); PEC=সরকারি স্বীকৃত ইমেইল (PEC); processo telematico=অনলাইন মামলা ব্যবস্থা.
   CPMP: reato militare=সামরিক অপরাধ; militare=সামরিক সদস্য; tribunale militare=সামরিক আদালত; procura militare=সামরিক প্রসিকিউটরের দপ্তর; reclusione militare=সামরিক কারাদণ্ড; diserzione=সেনাবাহিনী ছেড়ে পালানো (দিজেরৎসিওনে); insubordinazione=ঊর্ধ্বতনের অবাধ্যতা; degradazione=পদমর্যাদা হরণ; rimozione=পদ থেকে অপসারণ.
8. Status always "draft_ai_translation_unverified".

## Style reference
Read ONE line of `/mnt/project-files/translations/D.Lgs_286-1998_Obhibashon_Ain/D.Lgs_286-1998_all_articles.jsonl` (`sed -n 7p`) to see style. Do not read whole files.

## Before finishing
Run a Python check on outNNN.jsonl: valid JSON per line; all 31 fields present in order and non-empty; list fields are lists; record count and articles equal the input; text_bn identical to input; explanation_bn length within rule 3. Fix problems. Reply with only: file written, record count, problems (if any).
