# Explanation instructions — Codice civile (R.D. 262/1942), articles 50–1332

You write EXPLANATIONS (not translations) in Bengali for an encyclopedia app for Bangladeshi immigrants in Italy. The person's Bengali translation (text_bn) already exists and is merged later by script: you do NOT translate the article text and do NOT output text_bn.

Base folder: `/mnt/project-files/translations/EXPLANATIONS_civil_code/` (network mount: always use full paths; never search the whole /mnt/project-files tree).

## Input
`_input/ccNN.json`: dict article -> {article, title_it, title_bn_old, repealed, text_it_vigente, changed_since_1942, text_it_1942 (only if changed), update_notes_it (Normattiva editorial notes, optional)}.
- `text_it_vigente` = current in-force text (Normattiva, vigente al 15-12-2026). Text in (( )) was inserted/changed later.
- The person's old Bengali translation was made from the ORIGINAL 1942 text. So when `changed_since_1942` is true, the Bengali text the reader sees may be OUTDATED (e.g. "patria potestà", husband as head of family, dowry, illegitimate children, lire). ALWAYS explain the CURRENT law (text_it_vigente) and clearly warn in explanation_bn and amendments_bn what changed (e.g. "বাংলা অনুবাদটা ১৯৪২ সালের পুরোনো পাঠের; এখন আইন বদলেছে: ...").
- `repealed: true` = whole article repealed. Then: short explanation (300–900 chars) saying it is repealed, by which law (from the text), what the old rule was in one line, and WHERE the topic is regulated now if you are sure (e.g. dowry abolished by L. 151/1975; filiation rules rewritten by L. 219/2012 and D.Lgs. 154/2013 into new arts. 315 ff.; separation for fault etc.). K/B lists may then be ["প্রযোজ্য নয় — ধারাটা বাতিল"] or point to the current rule.

## Output (compact text format, parsed by script)
Write `_batches/ccNN.txt` (same NN). Write it in CHUNKS: after every 3–4 articles append them to the file (Python `open(path,'a',encoding='utf-8')` with the text in a string, or a bash heredoc with a quoted delimiter `<<'EOF'`). Never rewrite the whole file at the end. If the file already has some articles (a previous run stopped), skip those and continue.

Per article, exactly this block (each field starts at line start with its code + colon; a field may continue on following lines; list fields use one "- " item per line; KI/KB/R are "; "-separated on one line):
```
@@ <article exactly as input key, e.g. 143>
T: <Bengali title of the CURRENT article (simple)>
S: <summary, 1–2 sentences>
E: <explanation_bn, long, see rule 2; use line breaks between parts>
P: <problem_bn: why this rule exists>
A: <applies_to_bn: who, when>
C: <consequences_bn: what happens if broken / legal effect (null contract, loss of inheritance, damages, deadline lost...)>
W:
- <what_to_do_bn step>
- ...
K:
- <case_against_you_bn: step by step if someone sues/claims against ME under this article>
- ...
B:
- <bring_case_bn: step by step if I want to claim/sue/complain against someone else>
- ...
V: <evidence_witness_bn: which documents/witnesses/proof are needed, who must prove what (onere della prova, art. 2697), how the judge checks it>
X:
- <example 1, 3–6 sentences, Bangladeshi expat>
- <example 2>
- <example 3 (optional)>
D:
- <every time limit / amount / percentage of the article, plus key procedural deadlines; or "প্রযোজ্য নয়">
KI: <Italian keywords a person sees in letters/atti; ; separated>
KB: <Bengali keywords; ; separated>
R: <related, e.g. Codice civile art. 144; L. 898/1970 art. 3; L. 218/1995 art. 29>
M: <amendments_bn: which law changed/repealed it and when, from (( )), "ABROGATO DALLA ...", update notes; if unchanged: "প্রযোজ্য নয় — ১৯৪২ সালের পাঠই চালু">
```
Every field present and non-empty for every article. Do not use the codes as line starts inside text (never begin a continuation line with e.g. "S:" or "@@").

## Rules
1. LANGUAGE: very simple, village-level spoken Bengali (চলিত, মুখের ভাষা), as if explaining to a relative with little schooling. Short sentences. Hard word → simple meaning in brackets first time, Italian word in brackets where the reader will see it on papers (e.g. "আদালতের তলব (citazione)").
2. explanation_bn: generous, 1,500–3,500 Bengali characters for active articles (technical/rare ones 700–1,200; repealed 300–900). Parts in this order with short headings: "এটা কী:" → "কেন এল:" → "কার জন্য, কখন খাটে:" → "না মানলে / ফল কী:" → "প্রবাসীর জন্য মানে কী:" → "কী করবেন:". If an article rarely touches ordinary people, say so honestly and still say what a person can take from it.
3. BOTH SIDES (the person's main wish): K = "আমার নামে এই মামলা/দাবি এলে আমি কী করতে পারি" and B = "অন্য কারও বিরুদ্ধে এটা করতে চাইলে কী করতে হয়", each 4–8 concrete steps: whom to go to (avvocato; free lawyer = patrocinio a spese dello Stato if low income; CAF/patronato; notaio; Comune ufficio stato civile; consolato del Bangladesh; mediatore), which papers, which deadlines, costs in general terms. Civil procedure facts you may use (all certain):
   - Normal civil case starts with atto di citazione or ricorso, served by ufficiale giudiziario/PEC; never ignore it: if you don't appear (contumacia) the case goes on without you.
   - Decreto ingiuntivo (payment order): opposition within 40 days from notification, otherwise it becomes final.
   - Appeal (appello): 30 days from notification of the judgment, or 6 months from publication if not notified.
   - Mediazione obbligatoria (D.Lgs. 28/2010 art. 5) BEFORE going to court in: condominio, diritti reali, divisione, successioni ereditarie, patti di famiglia, locazione, comodato, affitto di aziende, risarcimento danno medico, diffamazione a mezzo stampa, contratti assicurativi/bancari/finanziari, and (since 2023) associazione in partecipazione, consorzio, franchising, opera, rete, somministrazione, società di persone, subfornitura.
   - Negoziazione assistita (DL 132/2014): mandatory for road-accident damages and for payment claims up to €50,000 (not covered by mediation); also usable for consensual separation/divorce with lawyers, without a judge.
   - Prescrizione: ordinary 10 years (art. 2946); damages from illicit act 5 years (art. 2947), road accidents 2 years; periodic payments like rent/interest 5 years (art. 2948). Interrupted by a written formal demand (messa in mora, art. 2943) – send by raccomandata A/R or PEC and keep the receipt.
   - Separation/divorce: divorce can be asked after 6 months of consensual separation or 12 months of judicial separation (L. 55/2015); consensual separation/divorce can also be done at the Comune (DL 132/2014 art. 12) if no minor/disabled/non-self-sufficient children and no property transfers.
   - Inheritance: right to accept lasts 10 years (art. 480); acceptance with benefit of inventory protects from the deceased's debts; renunciation only by declaration to notaio or cancelliere (art. 519); dichiarazione di successione to Agenzia delle Entrate within 12 months of death (tax rule).
   - Cross-border: since 17-08-2015 EU Reg. 650/2012: succession governed by the law of the deceased's habitual residence (Italy for most expats living here), unless he chose in a will the law of his nationality (Bangladesh). Marriage conditions: national law of each spouse (L. 218/1995 art. 27); a foreigner marrying in Italy needs nulla osta from his consulate (art. 116 c.c.). Polygamy is not valid in Italy. A talaq/divorce made in Bangladesh is not automatically effective in Italy: recognition must be checked with a lawyer (L. 218/1995 arts. 64–66). Do not invent anything beyond this.
   For non-litigious or purely technical articles, K/B describe the realistic dispute (e.g. challenging an act, asking the judge), or write one honest line plus "প্রযোজ্য নয়" if truly no dispute is possible.
4. evidence_witness_bn (V): concrete: which documents (certificato di matrimonio, estratto di nascita, stato di famiglia, contratto registrato, ricevute di bonifico, WhatsApp/email messages, perizia, testamento, visura catastale), when witnesses are allowed (civil law limits witness proof for contracts: arts. 2721–2726; written form required for land/house deals: art. 1350), who must prove (art. 2697: the one who claims proves), how the judge evaluates (documents > witnesses; CTU expert; giuramento). Translated Bangladeshi documents need legalisation/apostille rules → say "বাংলাদেশি কাগজ ইতালিতে চালাতে অনুবাদ ও দূতাবাসে সত্যায়ন (legalizzazione) লাগে".
5. Examples (X): 2–3 realistic stories with Bangladeshi expats in Italy (names like রহিম, সুমি, কামাল, নাসরিন, জাকির, রুবিনা, মিজান; cities Roma, Milano, Napoli, Venezia/Mestre, Bologna, Palermo, Torino, Ancona, Brescia). Typical life: alimentari/minimarket owners, restaurant workers, house rent in Torpignattara, money sent to Bangladesh, buying flat with mutuo, wife and children via ricongiungimento, children born in Italy, death of a relative with savings in Italy and land in Bangladesh, borrowing money between friends without paper, cosigning (fideiussione). Concrete euro numbers; do the arithmetic correctly (e.g. inheritance shares: spouse + 2 children = spouse 1/3, children 2/3 shared, art. 581).
6. Numbers/days/amounts copied exactly from text_it_vigente (Bengali digits). Old lire amounts → say they are from the old text. Do not invent court judgments or figures; Constitutional Court decisions only if in the update notes (give number and year).
7. Terms — use these exact Bengali terms (and the shared glossary `/mnt/project-files/translations/poribhasha_glossary.json` — read it once with python, only `it`/`bn`):
   matrimonio=বিয়ে; coniuge=স্বামী/স্ত্রী (দাম্পত্য সঙ্গী); separazione personale=স্বামী-স্ত্রীর আইনগত পৃথক বসবাস (সেপারাৎসিওনে); divorzio=বিয়ে বিচ্ছেদ (ডিভোর্স); ufficiale dello stato civile=সিভিল রেজিস্ট্রার (কমুনের জন্ম-বিয়ে-মৃত্যু নিবন্ধক); pubblicazioni=বিয়ের নোটিশ (পুবলিকাৎসিওনি); nullità=অকার্যকারিতা (শুরু থেকেই বাতিল); annullabilità=বাতিলযোগ্যতা; comunione legale dei beni=স্বামী-স্ত্রীর যৌথ সম্পত্তি ব্যবস্থা (কমুনিওনে লেগালে); separazione dei beni=আলাদা সম্পত্তি ব্যবস্থা; fondo patrimoniale=পারিবারিক সম্পদ তহবিল; responsabilità genitoriale=পিতামাতার দায়িত্ব (পুরোনো নাম patria potestà = পিতৃকর্তৃত্ব); figlio=সন্তান; filiazione=পিতৃত্ব-মাতৃত্ব সম্পর্ক; riconoscimento del figlio=সন্তানের স্বীকৃতি; disconoscimento della paternità=পিতৃত্ব অস্বীকারের মামলা; adozione=দত্তক; affidamento=সন্তানের দেখাশোনার দায়িত্ব (আফিদামেন্তো); assegno di mantenimento=ভরণপোষণ ভাতা; alimenti=জীবনধারণ ভাতা (আলিমেন্তি); tutore=অভিভাবক (তুতোরে); curatore=তত্ত্বাবধায়ক (কুরাতোরে); amministratore di sostegno=সহায়ক প্রশাসক; interdizione=সম্পূর্ণ অক্ষম ঘোষণা; inabilitazione=আংশিক অক্ষম ঘোষণা; minore=অপ্রাপ্তবয়স্ক (১৮ বছরের নিচে); assenza / morte presunta=নিখোঁজ ঘোষণা / মৃত বলে ধরে নেওয়া; successione=উত্তরাধিকার; eredità=মৃতের সম্পত্তি (ত্যাজ্য সম্পদ); erede=উত্তরাধিকারী (ওয়ারিশ); legato / legatario=নির্দিষ্ট দান (লেগাতো) / নির্দিষ্ট দানের প্রাপক; testamento=উইল (টেস্টামেন্ট); testamento olografo=নিজ হাতে লেখা উইল; testamento pubblico=নোটারির সামনে করা উইল; legittimari / quota di legittima=সংরক্ষিত উত্তরাধিকারী / সংরক্ষিত অংশ (লেজিত্তিমা); accettazione dell'eredità=উত্তরাধিকার গ্রহণ; beneficio d'inventario=তালিকা-সুবিধাসহ গ্রহণ (ঋণ থেকে সুরক্ষা); rinunzia all'eredità=উত্তরাধিকার ত্যাগ; divisione=বণ্টন (ভাগাভাগি); collazione=দান ফেরত হিসাবে ধরা (কলাৎসিওনে); donazione=দান (হেবা); proprietà=মালিকানা; possesso=দখল; usucapione=দীর্ঘ দখলে মালিকানা অর্জন (উজুকাপিওনে); usufrutto=ভোগদখলের অধিকার (উজুফ্রুত্তো); servitù=সুবিধাভোগের অধিকার (সার্ভিচু, যেমন রাস্তা দিয়ে যাওয়ার অধিকার); comunione=যৌথ মালিকানা; condominio=কন্ডোমিনিয়াম (বহুতল ভবনের যৌথ মালিকানা); distanze=দূরত্বের নিয়ম; obbligazione=দায় (ঋণ-বাধ্যবাধকতা); creditore / debitore=পাওনাদার / দেনাদার; adempimento / inadempimento=দায় পূরণ / দায় পূরণ না করা (খেলাপ); mora=বিলম্ব (মোরা); messa in mora=লিখিত তাগাদা (মেসা ইন মোরা); interessi=সুদ; risarcimento del danno=ক্ষতিপূরণ; solidarietà / obbligazione solidale=যৌথ দায় (সবাই পুরো টাকার জন্য দায়ী); fideiussione=জামিনদারি (ফিদেইউসিওনে); compensazione=পাল্টাপাল্টি কাটাকাটি; novazione=পুরোনো দায়ের জায়গায় নতুন দায়; remissione=দায় মাফ; prescrizione=তামাদি (প্রেসক্রিৎসিওনে); decadenza=সময়সীমা পার হয়ে অধিকার হারানো (দেকাদেনৎসা); contratto=চুক্তি; proposta / accettazione=প্রস্তাব / গ্রহণ; caparra=বায়না (কাপারা); clausola=শর্ত (ধারা নয়); forma scritta=লিখিত রূপ; atto pubblico=সরকারি দলিল (নোটারির করা); scrittura privata=ব্যক্তিগত লিখিত দলিল; trascrizione=রেজিস্ট্রিতে নথিভুক্তি (ত্রাসক্রিৎসিওনে); ipoteca=বন্ধক (ইপোতেকা); pegno=জিনিস বন্ধক (পেনিও); notaio=নোটারি (নোতাইও); tribunale=আদালত (ত্রিবুনালে); giudice di pace=শান্তি আদালতের বিচারক (জুদিচে দি পাচে); pubblico ministero=সরকারি কৌঁসুলি (পুবলিকো মিনিস্তেরো); atto di citazione=আদালতের তলব (চিতাৎসিওনে); ricorso=আবেদন-মামলা (রিকোর্সো); decreto ingiuntivo=টাকা আদায়ের আদেশ (দেক্রেতো ইনজুন্তিভো); sentenza=রায়; mediazione=মধ্যস্থতা; avvocato=আইনজীবী; patrocinio a spese dello Stato=সরকারি খরচে আইনজীবী.
   For other terms decide one Bengali term and keep it the same; list them in `_batches/newterms_NN.json` as a JSON list of {"it","bn","note"} (may be []). Do not edit the shared glossary.
8. Do NOT read other batch files, the big source txt files, or the AKN XML. Your input file has everything.

## Before finishing
Run a small Python check on your ccNN.txt: count "@@ " blocks = number of input articles, every article key present once, and every block has all codes T S E P A C W K B V X D KI KB R M. Fix anything missing (append missing articles; to fix a broken block, rewrite only that block with a careful Python string replace). Then reply with ONE short line: file, articles written, problems.
