import json,re
cc=json.load(open('cc.json')); vig=json.load(open('vig.json'))
base=[];miss=[]
for r in cc:
    a=r['art']; v=vig.get(a)
    if v is None: miss.append(a); v=''
    parts=re.split(r'\n\s*-{5,}\s*\n',v,maxsplit=1)
    body=parts[0]; notes=parts[1] if len(parts)>1 else ''
    lines=body.split('\n')
    title=r['title_it'].strip().rstrip('.')
    if lines and lines[0].strip().startswith('Art.'): lines=lines[1:]
    if len(lines)>1:
        l=lines[0].strip()
        if (l.startswith('(') and l.endswith(')')) or (len(l)<100 and l.endswith('.') and l.count('.')==1 and not re.search(r'\b(e|il|la|di)\b.*\b(e|il|la)\b.*,',l)):
            t=l.strip('()').strip().rstrip('.').strip('()').strip()
            if t: title=t; lines=lines[1:]
    body='\n'.join(lines).strip()
    bn=r['text_bn']; fl=bn.split('\n')[0]
    tb=re.sub(r'^ধারা\s*[\d০-৯\-a-z ]+\s*[—\-–।.:]*\s*','',fl).strip().strip('()।')
    num=a.replace('CODICE CIVILE-art. ','')
    ab=bool(re.fullmatch(r'\W*(\(\()?\s*(ARTICOLO|Articolo)?[^\n]{0,40}(ABROGAT|abrogat)[^\n]*',body.strip()))
    base.append(dict(key=a,article=num,record_id=r['rid'],title_it=title,text_it=body,notes_it=notes[:3000],text_bn=bn,title_bn=tb,text_it_1942=r['text_it'],repealed=ab))
json.dump(base,open('cc_base.json','w'),ensure_ascii=False)
print(len(base),'missing',miss[:20],len(miss),'repealed',sum(b['repealed'] for b in base))
