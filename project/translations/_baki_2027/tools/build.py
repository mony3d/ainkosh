"""python3 -I build.py [law]  : _batches/<law>_*.txt + src/<law>_all.json -> <law>_baki.jsonl
ফরম্যাট: @@ নম্বর, তারপর T N S E P A C W K B V X D KI KB R M (Codice_civile_baki-র মতোই)।  '@@ নম্বর REP আইন' = বাতিল ধারা।"""
import json,re,glob,os,sys
D=os.path.dirname(os.path.abspath(__file__))+'/..'
L={'cp':('urn:nir:stato:regio.decreto:1930-10-19;1398','Codice penale (R.D. 1398/1930)','Codice penale','দণ্ডবিধি (ইতালির ফৌজদারি আইন, কোদিচে পেনালে)','IT-CP-1930-ART-'),
'cc':('urn:nir:stato:regio.decreto:1942-03-16;262','Codice civile (R.D. 262/1942)','Codice civile','দেওয়ানি বিধি (ইতালির দেওয়ানি আইন, কোদিচে চিভিলে)','IT-CC-1942-ART-'),
'strada285':('urn:nir:stato:decreto.legislativo:1992-04-30;285','D.Lgs. 285/1992','Codice della strada','সড়ক ও যান চলাচল আইন','IT-DLGS-285-1992-ART-'),
'cpc':('urn:nir:stato:regio.decreto:1940-10-28;1443','Codice di procedura civile (R.D. 1443/1940)','Codice di procedura civile','দেওয়ানি কার্যবিধি','IT-CPC-1940-ART-'),
'dacpc':('urn:nir:stato:regio.decreto:1941-12-18;1368','Disp. att. c.p.c. (R.D. 1368/1941)','Disposizioni di attuazione del codice di procedura civile','দেওয়ানি কার্যবিধি বাস্তবায়নের বিধান','IT-DACPC-ART-'),
'ass209':('urn:nir:stato:decreto.legislativo:2005-09-07;209','D.Lgs. 209/2005','Codice delle assicurazioni private','বেসরকারি বীমা আইন','IT-DLGS-209-2005-ART-')}
LIST={'W':'what_to_do_bn','K':'case_against_you_bn','B':'bring_case_bn','X':'examples_bn','D':'deadlines'}
SEMI={'KI':'keywords_it','KB':'keywords_bn','R':'related'}
TXT={'T':'title_bn','N':'text_bn','S':'summary_bn','E':'explanation_bn','P':'problem_bn','A':'applies_to_bn','C':'consequences_bn','V':'evidence_witness_bn','M':'amendments_bn'}
NEED='T N S E P A C W K B V X D KI KB R M'.split()
NA='প্রযোজ্য নয়'
def parse(p):
    R={};c=None;f=None
    for l in open(p,encoding='utf-8'):
        l=l.rstrip('\n'); m=re.match(r'^@@\s*(\S+)(?:\s+REP\s+(.*))?$',l)
        if m:
            c={'_rep':m[2]} if m[2] else {}; R[m[1]]=c; f=None; continue
        if c is None: continue
        m=re.match(r'^(KI|KB|[TNSEPACVMWKBXDR]):\s?(.*)$',l)
        if m: f=m[1]; c[f]=[m[2]]; continue
        if f: c[f].append(l)
    return R
def lst(x):
    o=[]
    for l in x:
        l=l.strip()
        if l.startswith('- '): o.append(l[2:].strip())
        elif l:
            if o: o[-1]+=' '+l
            else: o.append(l)
    return o or [NA]
def rep(a,by,short):
    return {'T':['বাতিল ধারা'],'N':[f'[ধারাটি বাতিল — {by}]'],'S':[f'বাতিল ধারা। এটা এখন আর চালু নেই; {by} দিয়ে বাতিল হয়েছে।'],
     'E':[f'এটা কী: {short}-এর {a} ধারা এখন বাতিল। আগে যে নিয়ম ছিল, সেটা আজ আর কারও উপর খাটে না।\nপ্রবাসীর জন্য মানে: পুরোনো বই, চিঠি বা ইন্টারনেটে এই ধারার নাম দেখলে এর উপর ভরসা করবেন না। বাতিলের আগের ঘটনা হলে আইনজীবীকে জিজ্ঞেস করুন, কারণ কখনো পুরোনো নিয়ম খাটতে পারে।'],
     'P':[NA+' (ধারাটা বাতিল)।'],'A':['এখন কারও উপর না; শুধু বাতিলের আগের ঘটনায় লাগতে পারে।'],'C':['এখন এই ধারায় কোনো শাস্তি বা ফল নেই।'],
     'W':['- কোনো কাগজে এই ধারা দেখলে আইনজীবীকে জিজ্ঞেস করুন এখন কোন ধারা চলে।'],'K':['- '+NA],'B':['- '+NA],'V':[NA],
     'X':['- '+NA],'D':['- '+NA],'KI':['articolo abrogato'],'KB':['বাতিল ধারা'],'R':[''],'M':[f'{by} দিয়ে বাতিল।']}
def main(k):
    urn,short,nit,nbn,pre=L[k]; A=json.load(open(f'{D}/src/{k}_all.json')); miss=json.load(open(f'{D}/src/{k}_missing.json'))
    TIT={x['article']:x.get('title_it') for x in map(json.loads,open(D+'/../EXPLANATIONS_civil_code/Codice_civile_1942_Dewani_Bidhi.jsonl'))} if k=='cc' else {}
    R={}
    for p in sorted(glob.glob(f'{D}/_batches/{k}_*.txt')):
        for a,e in parse(p).items():
            if a not in A: print('!! নেই',a,p)
            R.setdefault(a,{}).update(e)
    rows=[];bad=[]
    for a,e in R.items():
        if a not in A: continue
        if e.get('_rep'): e={**rep(a,e['_rep'],short),**{x:y for x,y in e.items() if x!='_rep'}}
        elif a in miss:
            b=[x for x in NEED if not ''.join(e.get(x,[])).strip()]
            if b: bad.append((a,b))
        src=A[a]; m=re.match(r"(?:Art\.?\s*[\w.\-]+(?: (?:bis|ter|quater|quinquies))?\.?\s*)?(?:\(\(\s*)?\(([^()]{3,300})\)",src)
        ti=m[1].strip() if m else (src.split('\n')[1] if src.startswith('Art') and '\n' in src and len(src.split('\n')[1])<200 else '')
        if k=='cc': ti=TIT.get(a,ti)
        ti=re.sub(r'\s*\(\(|\)\)\s*|\(\(','',ti).strip()
        r={'id':pre+a.upper(),'law_urn':urn,'law_short':short,'law_name_it':nit,'law_name_bn':nbn,'eId':'art_'+a,'article':a,'title_it':ti,'text_it':src}
        if 'N' in e and 'T' not in e:  # auto title from the translated heading
            h=re.match(r'^ধারা .*?\((.+)\)।\s*$',e['N'][0].strip())
            if h: e={**e,'T':[h[1]]}
        for t,f in TXT.items():
            if t in e: r[f]='\n'.join(e[t]).strip()
        for t,f in LIST.items():
            if t in e: r[f]=lst(e[t])
        for t,f in SEMI.items():
            if t in e: r[f]=[x.strip() for x in ' '.join(e[t]).split(';') if x.strip()]
        r['text_bn_basis']='বাংলা অনুবাদ বর্তমানে চালু পাঠের (Normattiva)।'
        r['source']={'name':'Normattiva','url':f'https://www.normattiva.it/uri-res/N2Ls?{urn}~art{a.replace("-","")}','text_version':'vigente (Normattiva AKN)'}
        r['status']='draft_ai_translation_unverified'; rows.append(r)
    with open(f'{D}/{k}_baki.jsonl','w',encoding='utf-8') as f:
        for r in rows: f.write(json.dumps(r,ensure_ascii=False)+'\n')
    left=[a for a in miss if a not in R]
    # সংখ্যা যাচাই: ইতালিয়ান পাঠের উপধারা-সংখ্যা বাংলায় আছে কি না
    BD=str.maketrans('০১২৩৪৫৬৭৮৯','0123456789'); num=[]
    for r in rows:
        if 'text_bn' not in r or 'বাতিল —' in r['text_bn']: continue
        g=lambda t:set(re.findall(r'(?m)^(?:\(\()?\s*(\d+)(?:-[a-z]+)?\.\s',t.translate(BD)))
        x=g(r['text_it'])-g(r['text_bn'])
        if x: num.append((r['article'],sorted(x)))
    print(k,'লেখা',len(rows),'বাকি',len(left),left[:8],'| অসম্পূর্ণ',bad,'| উপধারা কম',num[:12])
for k in (sys.argv[1:] or L): main(k)
