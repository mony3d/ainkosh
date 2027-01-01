# usage: build.py <law_cfg_key>
import json,re,sys,glob,os
CFG={
 'cp':dict(base='/home/user/work/cp_base.json',idp='IT-CP-1930',law_urn='urn:nir:stato:regio.decreto:1930-10-19;1398',
   law_short='Codice penale (R.D. 1398/1930)',law_name_it='Codice penale',law_name_bn='দণ্ডবিধি (ইতালির ফৌজদারি আইন, কোদিচে পেনালে)',
   out='Codice_penale_1930_Dondobidhi'),
}
k=sys.argv[1]; c=CFG[k]
OUT='/mnt/project-files/translations/EXPLANATIONS_old_portion/'
base=json.load(open(c['base']))
LIST={'W':'what_to_do_bn','K':'case_against_you_bn','B':'bring_case_bn','X':'examples_bn','D':'deadlines'}
SEMI={'KI':'keywords_it','KB':'keywords_bn','R':'related'}
TXT={'T':'title_bn','S':'summary_bn','E':'explanation_bn','P':'problem_bn','A':'applies_to_bn','C':'consequences_bn','V':'evidence_witness_bn','M':'amendments_bn'}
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
exp={}
for p in sorted(glob.glob(OUT+'_batches/'+k+'_*.txt')):
    exp.update(parse(p))
def tolist(lines):
    items=[];
    for l in lines:
        if l.startswith('- '): items.append(l[2:].strip())
        elif l.strip():
            if items: items[-1]+=' '+l.strip()
            else: items.append(l.strip())
    return items or ['প্রযোজ্য নয়']
rows=[];missing=[]
for i,b in enumerate(base):
    key=b['article'] if i>=3 else 'RD'+b['article']
    e=exp.get(key)
    if e is None: missing.append(key); continue
    art=b['article']; slug=art.replace(' ','-')
    r={'id':f"{c['idp']}-ART-{slug}".upper() if i>=3 else f"{c['idp']}-DECRETO-ART-{art}",
       'law_urn':c['law_urn'],'law_short':c['law_short'],'law_name_it':c['law_name_it'],'law_name_bn':c['law_name_bn'],
       'eId':('art_'+slug) if i>=3 else 'decreto_art_'+art,'article':art,'title_it':b['title_it'] or 'Articolo abrogato'}
    tb='\n'.join(e.get('T',[])).strip() or b['title_bn'] or 'প্রযোজ্য নয়'
    r.update(title_bn=tb,text_it=re.sub(r'^\s*CODICE (PENALE|CIVILE)\s*\n','',b['text_it']).strip(),text_bn=b['text_bn'],
      text_bn_basis='বাংলা অনুবাদটা আগের অনুবাদ দলের করা, আর তা ১৯৩০/৪২ সালের মূল (প্রথম) পাঠের অনুবাদ। বর্তমানে চালু পাঠ text_it-এ; পার্থক্য amendments_bn আর explanation_bn-এ বলা আছে।',
      text_it_original=b['text_it_1930'])
    for t,f in TXT.items():
        if t=='T': continue
        r[f]='\n'.join(e.get(t,[])).strip() or 'প্রযোজ্য নয়'
    for t,f in LIST.items(): r[f]=tolist(e.get(t,[]))
    for t,f in SEMI.items():
        s=' '.join(e.get(t,[])); r[f]=[x.strip() for x in s.split(';') if x.strip()] or ['প্রযোজ্য নয়']
    r['source']={'name':'Normattiva','url':f"https://www.normattiva.it/uri-res/N2Ls?{c['law_urn']}~art{slug.replace('-','')}",
       'text_version':'text_it: vigente al 15-12-2026 (Normattiva AKN, scaricato 15-12-2026); text_bn: traduzione del testo originario'}
    r['status']='draft_ai_translation_unverified'
    order=['id','law_urn','law_short','law_name_it','law_name_bn','eId','article','title_it','title_bn','text_it','text_bn','text_bn_basis','text_it_original','summary_bn','explanation_bn','problem_bn','applies_to_bn','consequences_bn','what_to_do_bn','case_against_you_bn','bring_case_bn','evidence_witness_bn','examples_bn','deadlines','keywords_it','keywords_bn','related','amendments_bn','source','status']
    rows.append({x:r[x] for x in order})
with open(OUT+c['out']+'.jsonl','w',encoding='utf-8') as f:
    for r in rows: f.write(json.dumps(r,ensure_ascii=False)+'\n')
print('written',len(rows),'missing',len(missing),missing[:5])
