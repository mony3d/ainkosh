import re,html,json,glob
T='/mnt/project-files/translations/'
def body(x,keep=False):
    x=re.sub(r'<authorialNote.*?</authorialNote>','',x,flags=re.S)
    if keep:
        x=re.sub(r'<br ?/?>|</p>','\n',x); x=html.unescape(re.sub(r'<[^>]+>','',x))
        return re.sub(r'\n{2,}','\n','\n'.join(re.sub(r'[ \t]+',' ',l).strip() for l in x.replace('\r','').split('\n'))).strip()
    x=re.sub(r'\s+',' ',x)
    x=re.sub(r'<(?:/?(?:p|paragraph|list|point|heading|num|intro|content|br|table|tr|li|ul|ol)\b[^>]*|br/)>',lambda m:'\n' if re.match(r'<(?:paragraph|point|p|br|tr|li|heading)\b',m[0]) else ' ',x)
    x=html.unescape(re.sub(r'<[^>]+>','',x)); out=[]
    for l in x.split('\n'):
        l=re.sub(r'\s+',' ',l).strip()
        if not l: continue
        if out and re.fullmatch(r'(?:\(\()?(?:\d+(?:-\w+)?(?:\.\d+)?\.|[a-z]+(?:-\w+)?\)|\d+(?:-\w+)?\))',out[-1]): out[-1]+=' '+l
        else: out.append(l)
    return '\n'.join(out)
S={}
for k,g in(('104','D.Lgs_104*/*.xml'),('174','D.Lgs_174*/*.xml'),('cc','Codice_civile_baki/_input/*.xml')):
    t=open(glob.glob(T+g)[0]).read()
    for n,b in re.findall(r'<article eId="art_([^"]+)">(.*?)</article>',t,re.S): S[f'{k}/decreto/{n}']=body(b)
    for n,b in re.findall(r'<doc name="([^"]+)">(.*?)</doc>',t,re.S):
        if 'CODICE CIVILE' in n or n.startswith('Indice'): continue
        m=re.match(r'(Allegato (\d)|Disp).*?-(?:art\. (.+)|(Tabella A))$',n)
        if m[2]=='1' and not m[4]: continue
        S[f"{k}/{'preleggi' if k=='cc' else 'all'+m[2]}/{(m[3] or 'tabella-a').strip().replace(' ','-')}"]=body(b[b.find('<mainBody'):],True)
json.dump(S,open('/tmp/w/src.json','w'),ensure_ascii=False,indent=0)
print(len(S))
