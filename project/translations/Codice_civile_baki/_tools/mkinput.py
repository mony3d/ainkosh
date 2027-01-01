# input: /tmp/cc_src/missing.json (from Normattiva AKN, vigente 18-12-2026) -> _input/source.json + batch plan
import json,re,sys
m=json.load(open(sys.argv[1]))
for r in m:
    t=r['text_it']; tt=r['title_it']
    r['repealed']= ('ABROGAT' in tt.upper()) or bool(re.match(r'\W*\(\(\s*ARTICOLO ABROGAT',t)) or (len(t)<160 and 'ABROGAT' in t.upper() and t.strip().startswith('(('))
    if 'ABROGAT' in tt.upper(): r['text_it']=tt+('\n'+t if t else ''); r['title_it']=''
    r.pop('have',None)
D='/mnt/project-files/translations/Codice_civile_baki/_input/'
json.dump(m,open(D+'source_vigente.json','w'),ensure_ascii=False,indent=0)
# batches ~ weight 14
b=[];cur=[];w=0
for r in m:
    cur.append(r['article']); w+=0.2 if r['repealed'] else (1+len(r['text_it'])/2500)
    if w>=14: b.append(cur);cur=[];w=0
if cur: b.append(cur)
json.dump(b,open(D+'plan.json','w'))
print(len(m),'repealed',sum(r['repealed'] for r in m),'batches',len(b))
