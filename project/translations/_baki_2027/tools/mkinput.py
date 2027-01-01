"""বাদ পড়া ধারার মূল ইতালিয়ান বের করে: src/<law>.json"""
import re,html,json,glob,collections,sys
T='/mnt/project-files/translations/'; O=T+'_baki_2027/src/'
d=json.load(open('/tmp/data.json'))
have=collections.defaultdict(set)
for a in d['articles']:
    if a['part']=='code': have[a['law']].add(a['num'].lower())
def body(x,keep=False):
    if keep:
        x=re.sub(r'<br ?/?>|</p>','\n',x); x=html.unescape(re.sub(r'<[^>]+>','',x))
        return re.sub(r'\n{2,}','\n','\n'.join(re.sub(r'[ \t]+',' ',l).strip() for l in x.replace('\r','').split('\n'))).strip()
    x=re.sub(r'<authorialNote.*?</authorialNote>','',x,flags=re.S)
    x=re.sub(r'\s+',' ',x)
    x=re.sub(r'<(?:/?(?:p|paragraph|list|point|heading|num|intro|content|br|table|tr|li|ul|ol)\b[^>]*|br/)>',lambda m:'\n' if re.match(r'<(?:paragraph|point|p|br|tr|li|heading)\b',m[0]) else ' ',x)
    x=html.unescape(re.sub(r'<[^>]+>','',x)); L=[re.sub(r'\s+',' ',l).strip() for l in x.split('\n')]
    out=[]
    for l in L:
        if not l: continue
        if out and re.fullmatch(r'(?:\(\()?(?:\d+(?:-\w+)?(?:\.\d+)?\.|[a-z]+(?:-\w+)?\)|\d+(?:-\w+)?\))',out[-1]): out[-1]+=' '+l
        else: out.append(l)
    return '\n'.join(out)
J=[('strada285',T+'D.Lgs.285*/*.xml',None),('ass209',T+'D.Lgs_209*part2/*.xml',None),('cp',T+'EXPLANATIONS_old*/*.xml','Codice Penale'),('cpc','/tmp/w/cpc.xml','CODICE DI PROCEDURA CIVILE'),('dacpc','/tmp/w/dacpc.xml','DISPOSIZIONI DI ATTUAZIONE DEL CODICE DI PROCEDURA CIVILE')]
for k,p,main in J:
    s=open(glob.glob(p)[0],encoding='utf-8').read(); S={}
    if main:
        for m in re.finditer(r'<doc name="([^"]*)">(.*?)</doc>',s,re.S):
            n=html.unescape(m[1]); x=re.match(re.escape(main)+r'-?art\.? *(.*)$',n,re.I)
            if x: S[x[1].strip().lower().replace(' ','-')]=body(m[2][m[2].find('<mainBody'):],True)
    else:
        for m in re.finditer(r'<article [^>]*?eId="art_([^"]*)"[^>]*>(.*?)</article>',s,re.S): S[m[1].lower()]=body(m[2])
    json.dump(S,open(O+k+'_all.json','w'),ensure_ascii=False,indent=0)
    M={n:t for n,t in S.items() if n not in have[k]}
    json.dump(M,open(O+k+'_missing.json','w'),ensure_ascii=False,indent=0)
    print(k,len(S),len(M),sum(len(re.split('AGGIORNAMENTO',t)[0]) for t in M.values()))
