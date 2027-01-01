"""python3 -I tools/annex.py : পরিশিষ্ট ও শুরুর বিধান (_batches/annex104_*, annex174_*, preleggi_*) + src/annex_all.json -> annex104.jsonl, annex174.jsonl, preleggi.jsonl
ফরম্যাট build.py-র মতোই; '@@ অংশ/নম্বর' (decreto, all1, all2, all3, all4, preleggi)।"""
import json,re,glob,os
D=os.path.dirname(os.path.abspath(__file__))+'/..'
g={'__file__':os.path.abspath(__file__),'__name__':'x'}
s=open(D+'/tools/build.py',encoding='utf-8').read().split('def rep(')[0]; exec(s,g)
parse,lst,LIST,SEMI,TXT,NEED=[g[x] for x in 'parse lst LIST SEMI TXT NEED'.split()]
L={'annex104':('104','urn:nir:stato:decreto.legislativo:2010-07-02;104','D.Lgs. 104/2010','Codice del processo amministrativo','প্রশাসনিক মামলা আইন','IT-DLGS-104-2010-'),
'annex174':('174','urn:nir:stato:decreto.legislativo:2016-08-26;174','D.Lgs. 174/2016','Codice della giustizia contabile','সরকারি হিসাব বিচার আইন','IT-DLGS-174-2016-'),
'preleggi':('cc',)+g['L']['cc']}
S=json.load(open(D+'/src/annex_all.json')); BD=str.maketrans('০১২৩৪৫৬৭৮৯','0123456789')
for k,(sk,urn,short,nit,nbn,pre) in L.items():
    R={}
    for p in sorted(glob.glob(f'{D}/_batches/{k}_*.txt')):
        q=parse(p); assert not set(q)&set(R); R.update(q)
    want={x.split('/',1)[1] for x in S if x.startswith(sk+'/')}
    print(k,len(R),'নেই',want-set(R),'বাড়তি',set(R)-want)
    rows=[]
    for a in [x.split('/',1)[1] for x in S if x.startswith(sk+'/')]:
        e=R[a]; part,n=a.split('/')
        b=[x for x in NEED if not ''.join(e.get(x,[])).strip()]
        if b: print('অসম্পূর্ণ',a,b)
        src=S[f'{sk}/{a}']; src=src if isinstance(src,str) else src['it']
        m=re.search(r'(?m)^\s*(?:\(\(\s*)?\(([^()]{3,300})\)\.?',src)
        ti=m[1].strip(' .') if m and 'ABROGATO' not in src else ('Articolo abrogato' if 'ABROGATO' in src else {'decreto/1':'Approvazione del codice','decreto/2':'Originale del codice' if sk=='cc' else 'Entrata in vigore','all1/tabella-a':'Tabella A (art. 18, comma 3)'}.get(a,''))
        if part=='all1': ti='Tabella A (art. 18, comma 3)'
        if not ti and sk=='104':
            h=re.search(r'(?m)^Art\.?\s*[\w-]+\.?\s*\n\s*(?:\(\()?\s*(.+?)\s*(?:\)\))?\s*$',src); ti=h[1] if h else ''
        if not ti: print('শিরোনাম নেই',a,src[:80])
        eid={'decreto':'decreto_art_','preleggi':'preleggi_art_'}.get(part,part+'_art_')+n
        if n=='tabella-a': eid='tab_art_A'; n='A'
        r={'id':pre+eid.upper().replace('_','-'),'law_urn':urn,'law_short':short,'law_name_it':nit,'law_name_bn':nbn,'eId':eid,'article':n,'title_it':ti,'text_it':src}
        for t,f in TXT.items(): r[f]='\n'.join(e[t]).strip()
        for t,f in LIST.items(): r[f]=lst(e[t])
        for t,f in SEMI.items(): r[f]=[x.strip() for x in ' '.join(e[t]).split(';') if x.strip()]
        r['text_bn_basis']='বাংলা অনুবাদ বর্তমানে চালু পাঠের (Normattiva)।'
        r['source']={'name':'Normattiva','url':f'https://www.normattiva.it/uri-res/N2Ls?{urn}','text_version':'vigente (Normattiva AKN)'}
        r['status']='draft_ai_translation_unverified'; rows.append(r)
        h=lambda t:set(re.findall(r'(?m)^(?:\(\()?\s*(\d+)(?:-[a-z]+)?\.\s',t.translate(BD)))
        x=h(src)-h(r['text_bn'])
        if x: print('উপধারা কম',a,sorted(x))
    with open(f'{D}/{k}.jsonl','w',encoding='utf-8') as f:
        for r in rows: f.write(json.dumps(r,ensure_ascii=False)+'\n')
