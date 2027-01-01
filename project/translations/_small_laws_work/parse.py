import sys,json,re
import xml.etree.ElementTree as ET
NS='{http://docs.oasis-open.org/legaldocml/ns/akn/3.0}'
def txt(e):
    t=''.join(e.itertext())
    return t
def clean(t):
    t=t.replace('\r','')
    t=re.sub(r'[ \t]+',' ',t)
    t=re.sub(r' *\n *','\n',t)
    t=re.sub(r'\n+','\n',t).strip()
    return t
def artnum(s):
    s=s.strip().rstrip('.').strip()
    s=re.sub(r'^Art(icolo)?\.?\s*','',s,flags=re.I).strip()
    s=re.sub(r'\s+','-',s)
    return s.lower()
def do_article(a):
    num=a.find(NS+'num'); h=a.find(NS+'heading')
    n=artnum(txt(num)) if num is not None else ''
    title=clean(txt(h)) if h is not None else ''
    body=[];notes=[]
    for ch in a:
        if ch.tag in (NS+'num',NS+'heading'): continue
        t=clean(txt(ch))
        if not t: continue
        if '---------------' in t or t.startswith('AGGIORNAMENTO'):
            notes.append(t.replace('---------------','').strip()); continue
        body.append(t)
    return n,title,'\n'.join(body),'\n'.join(notes)
def main(path,out):
    root=ET.parse(path).getroot()
    res={}
    docs=[d for d in root.iter(NS+'doc') if '-art.' in (d.get('name') or '') and (d.get('name') or '').startswith('Allegato 1 ')]
    if root.find('.//'+NS+'body') is not None and len(list(root.find('.//'+NS+'body').iter(NS+'article')))>3: docs=[]
    arts=[]
    if docs:
        for d in docs:
            mb=d.find(NS+'mainBody')
            t=clean(txt(mb))
            m=re.match(r'Art\.?\s*([0-9]+(?:[ -]?[a-z]+)?)\s*\n(.*?)\n(.*)$',t,re.S)
            nm=artnum(d.get('name').split('-art.')[1])
            if not m:
                res[nm]={'article':nm,'title_it':'Articolo','text_it':t,'update_notes_it':''}; continue
            rest=m.group(3); title=m.group(2).strip()
            notes=''
            if '---------------' in rest:
                rest,notes=rest.split('---------------',1)
            res[nm]={'article':nm,'title_it':title or 'Articolo','text_it':rest.strip(),'update_notes_it':notes.strip()}
        arts=[]
    else:
        body=root.find('.//'+NS+'body')
        arts=list(body.iter(NS+'article'))
    for a in arts:
        n,title,body,notes=do_article(a)
        if not n: continue
        if n in res:
            n2=n; k=2
            while n2 in res: n2=f'{n}_{k}'; k+=1
            n=n2
        res[n]={'article':n,'title_it':title or 'Articolo','text_it':body,'update_notes_it':notes}
    json.dump(res,open(out,'w'),ensure_ascii=False,indent=1)
    dup=[k for k in res if '_' in k]
    print(path,len(res),'dups',dup[:10])
main(sys.argv[1],sys.argv[2])
