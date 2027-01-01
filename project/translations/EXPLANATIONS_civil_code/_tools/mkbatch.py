import json,re
b=json.load(open('cc_base.json'))
def n(a): return int(re.match(r'\d+',a).group())
def norm(t): return re.sub(r'\W+','',re.sub(r'^\s*Art\.[^\n]*\n','',t)).lower()
groups=[('family_marriage',79,230),('family_children',231,342),('family_alimenti',433,455),('succession',456,809),('obligations',1173,1320),('contracts',1321,1332),('property',810,1172),('persons',50,78),('tutela',343,432)]
OUT='/mnt/project-files/translations/EXPLANATIONS_civil_code/_input/'
idx=0;plan=[]
for g,lo,hi in groups:
    arts=[x for x in b if lo<=n(x['article'])<=hi]
    cur=[];w=0
    def flush():
        global idx,cur,w
        if not cur: return
        idx+=1; d={}
        for x in cur:
            changed = norm(x['text_it'])[:4000]!=norm(x['text_it_1942'])[:4000] if not x['repealed'] else True
            e=dict(article=x['article'],title_it=x['title_it'],title_bn_old=x['title_bn'],repealed=x['repealed'],text_it_vigente=x['text_it'],changed_since_1942=changed)
            if changed: e['text_it_1942']=re.sub(r'^\s*Art\.[^\n]*\n','',x['text_it_1942'])[:2500]
            if x['notes_it'].strip(): e['update_notes_it']=x['notes_it'][:1500]
            d[x['article']]=e
        json.dump(d,open(OUT+f'cc{idx:02d}.json','w'),ensure_ascii=False,indent=1)
        plan.append((idx,g,cur[0]['article'],cur[-1]['article'],len(cur)))
        cur=[];w=0
    for x in arts:
        cur.append(x); w+= 0.25 if x['repealed'] else 1
        if w>=22: flush()
    flush()
for p in plan: print(p)
