# PASS 2 — add three dispute fields to already translated articles

Base folder: `/mnt/project-files/translations/D.P.R.917-1986_Aykor_Ain_TUIR/` (network mount: full paths, never search the whole /mnt/project-files tree). Use your own private temp folder for scripts.

For each assigned `_batches/outNN.jsonl`, read every record (its text_bn, explanation_bn, applies_to_bn, consequences_bn, deadlines) and write `_batches/addNN.json`: a JSON object article -> {"case_against_you_bn": [...], "bring_case_bn": [...], "evidence_witness_bn": "...", "extra_example_bn": "..."}. One entry for EVERY article in outNN.jsonl. Write with Python json.dump(ensure_ascii=False). Do NOT modify outNN.jsonl.

Fields:
case_against_you_bn  LIST of steps: if a case, complaint, fine, tax notice or administrative measure under this article comes against ME — what can I do, step by step (read the letter, exact deadlines when sure, whom to go to, free legal aid / patrocinio a spese dello Stato where relevant, what NOT to do). If the article has no dispute side: ["প্রযোজ্য নয়"]
bring_case_bn   LIST of steps: if I want to complain, claim, report or sue someone under this article — what to do step by step. If no dispute side: ["প্রযোজ্য নয়"]
evidence_witness_bn  TEXT: which witnesses and evidence are needed and how they are weighed (written documents with dates > memory; independent witness > relative; receipts, contracts, screenshots, PEC/raccomandata, bank transfers, payslips, CU, 730…), tied to this article. If no dispute side: "প্রযোজ্য নয়"
extra_example_bn  TEXT: one good concrete dispute story (4–8 sentences) of a Bangladeshi expat in Italy using this article in a dispute (against them or brought by them), showing steps and evidence. For repealed/purely technical articles: "প্রযোজ্য নয়".

Dispute fields for tax: against me = avviso bonario / comunicazione di irregolarità (36-bis/36-ter), avviso di accertamento, cartella di pagamento from Agenzia Entrate-Riscossione, refusal of a detrazione at a 730 check; options: check with CAF/commercialista, answer with documents, autotutela request, ravvedimento operoso to pay less penalty, rateizzazione, ricorso to Corte di giustizia tributaria di primo grado (60 days from notification is the general rule), keep documents (receipts are kept until the 31 Dec of the 5th year after filing for 730). Bring case = ask a refund (rimborso), complain about an employer who withheld tax but gave no CU / wrong CU, report tax evasion only where it fits. Cite figures only if sure.

Language: very simple village-level spoken Bengali (চলিত), like the existing explanation_bn. Use the glossary `/mnt/project-files/translations/poribhasha_glossary.json` terms. Each list 4–8 steps; evidence text 400–1,200 characters. Don't invent figures, deadlines or court rulings; if unsure say "চিঠিতে লেখা সময়সীমা দেখুন" / ask CAF, avvocato, consumer association.
Repealed articles: all four fields "প্রযোজ্য নয়" (lists as ["প্রযোজ্য নয়"]).

Check before finishing: valid JSON, keys = articles of outNN.jsonl, lists are lists, nothing empty. Reply only: files written, article count, problems.
