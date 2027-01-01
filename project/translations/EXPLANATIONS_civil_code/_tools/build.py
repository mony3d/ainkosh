# usage: python3 -I build.py   -> writes ../Codice_civile_1942_Dewani_Bidhi.jsonl from _batches/cc*.txt + cc_base.json
import json,re,glob,os
D=os.path.dirname(os.path.abspath(__file__))+'/..'
base=json.load(open(D+'/_tools/cc_base.json'))
URN='urn:nir:stato:regio.decreto:1942-03-16;262'
LIST={'W':'what_to_do_bn','K':'case_against_you_bn','B':'bring_case_bn','X':'examples_bn','D':'deadlines'}
SEMI={'KI':'keywords_it','KB':'keywords_bn','R':'related'}
TXT={'S':'summary_bn','E':'explanation_bn','P':'problem_bn','A':'applies_to_bn','C':'consequences_bn','V':'evidence_witness_bn','M':'amendments_bn'}
def parse(path):
    recs={};cur=None;f=None
    for line in open(path,encoding='utf-8'):
        line=line.rstrip('\n')
        m=re.match(r'^@@\s*(\S.*)$',line)
        if m: cur={};recs[m.group(1).strip()]=cur;f=None;continue
        if cur is None: continue
        m=re.match(r'^(KI|KB|[TSEPACVMWKBXDR]):\s?(.*)$',line)
        if m: f=m.group(1);cur.setdefault(f,[]).append(m.group(2));continue
        if f: cur[f].append(line)
    return recs
def tolist(lines):
    items=[]
    for l in lines:
        if l.lstrip().startswith('- '): items.append(l.lstrip()[2:].strip())
        elif l.strip():
            if items: items[-1]+=' '+l.strip()
            else: items.append(l.strip())
    return items or ['প্রযোজ্য নয়']
exp={}
for p in sorted(glob.glob(D+'/_batches/cc*.txt')): exp.update(parse(p))
order=['id','law_urn','law_short','law_name_it','law_name_bn','eId','article','title_it','title_bn','text_it','text_bn','text_bn_basis','text_it_original','summary_bn','explanation_bn','problem_bn','applies_to_bn','consequences_bn','what_to_do_bn','case_against_you_bn','bring_case_bn','evidence_witness_bn','examples_bn','deadlines','keywords_it','keywords_bn','related','amendments_bn','source','status']
rows=[];missing=[];incomplete=[]
for b in base:
    art=b['article']; e=exp.get(art)
    if e is None: missing.append(art); continue
    need=['T','S','E','P','A','C','W','K','B','V','X','D','KI','KB','R','M']
    if any(not ''.join(e.get(k,[])).strip() for k in need): incomplete.append(art)
    slug=art.replace(' ','-')
    r={'id':'IT-CC-1942-ART-'+slug.upper(),'law_urn':URN,'law_short':'Codice civile (R.D. 262/1942)','law_name_it':'Codice civile',
       'law_name_bn':'দেওয়ানি বিধি (ইতালির দেওয়ানি আইন, কোদিচে চিভিলে)','eId':'art_'+slug,'article':art,'title_it':b['title_it'] or 'Articolo abrogato',
       'title_bn':'\n'.join(e.get('T',[])).strip() or b['title_bn'] or 'প্রযোজ্য নয়','text_it':b['text_it'],'text_bn':b['text_bn'],
       'text_bn_basis':'বাংলা অনুবাদটা আগের অনুবাদ দলের করা, আর তা ১৯৪২ সালের মূল (প্রথম) পাঠের অনুবাদ। বর্তমানে চালু পাঠ text_it-এ; পার্থক্য amendments_bn আর explanation_bn-এ বলা আছে।',
       'text_it_original':re.sub(r'^\s*Art\.[^\n]*\n','',b['text_it_1942']).strip()}
    for t,f in TXT.items(): r[f]='\n'.join(e.get(t,[])).strip() or 'প্রযোজ্য নয়'
    for t,f in LIST.items(): r[f]=tolist(e.get(t,[]))
    for t,f in SEMI.items():
        s=' '.join(e.get(t,[])); r[f]=[x.strip() for x in s.split(';') if x.strip()] or ['প্রযোজ্য নয়']
    r['source']={'name':'Normattiva','url':f"https://www.normattiva.it/uri-res/N2Ls?{URN}~art{slug.replace('-','')}",
       'text_version':'text_it: vigente al 15-12-2026 (Normattiva AKN, scaricato 15-12-2026); text_bn: traduzione del testo originario 1942'}
    r['status']='draft_ai_translation_unverified'
    rows.append({x:r[x] for x in order})
with open(D+'/Codice_civile_1942_Dewani_Bidhi.jsonl','w',encoding='utf-8') as f:
    for r in rows: f.write(json.dumps(r,ensure_ascii=False)+'\n')
print('written',len(rows),'of',len(base),'missing',len(missing),'incomplete',incomplete)
