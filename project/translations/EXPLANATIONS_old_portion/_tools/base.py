import json,re,sys
all_=json.load(open('/home/user/work/all.json'))
vig=json.load(open(sys.argv[2]))
law=sys.argv[1]; out=sys.argv[3]
recs=[r for r in all_ if r['LAW'].endswith(law)]
base=[]
miss=[]
for r in recs:
    a=r['ARTICOLO'].strip()
    v=vig.get(a)
    if v is None:
        # decree articles
        v=vig.get('__art_'+a)
    if v is None: miss.append(a); v=''
    parts=re.split(r'\n\s*-{5,}\s*\n',v,maxsplit=1)
    body=parts[0]; notes=parts[1] if len(parts)>1 else ''
    m=re.search(r'^\s*Art\.[^\n]*\n\s*\(([^\n]*)\)',body)
    title=m.group(1).strip().rstrip('.') if m else (r.get('TITLE_IT','').split('\n')[0].strip())
    body=re.sub(r'^\s*Art\.[^\n]*\n(\s*\([^\n]*\)\s*\n)?','',body).strip()
    bn=r['BANGLA_TRANSLATION'].strip()
    fl=bn.split('\n')[0]
    tb=re.sub(r'^ধারা\s*[\d০-৯\-a-z ]+\s*[—\-–।.:]*\s*','',fl).strip()
    num=a.replace('Codice Penale-art. ','').replace('Codice Civile-art. ','')
    ab = bool(re.search(r'(ABROGAT|abrogat|SOPPRESS)',body[:300])) and len(body)<400
    base.append(dict(key=a,article=num,record_id=r['RECORD_ID'],title_it=title,text_it=body,notes_it=notes,text_bn=bn,title_bn=tb,text_it_1930=r['IT'].strip(),repealed=ab))
json.dump(base,open(out,'w'),ensure_ascii=False)
print(len(base),'missing',miss[:20],len(miss),'repealed',sum(b['repealed'] for b in base))
