import re,json,sys
KEYS=('RECORD_ID','LAW','ARTICOLO','TITLE_IT','SOURCE_SHA256','TRANSLATION_STATUS','BANGLA_TRANSLATION','ORIGINAL_TEXT_IT')
def recs(path):
    t=open(path,encoding='utf-8').read()
    for m in re.finditer(r'RECORD START\n(.*?)\nRECORD END',t,re.S):
        d={};key=None
        for l in m.group(1).split('\n'):
            mm=re.match(r'^([A-Z0-9_]+):\s?(.*)$',l)
            if mm and mm.group(1) in KEYS: key=mm.group(1); d[key]=mm.group(2)
            elif key: d[key]+='\n'+l
        yield d
S='/mnt/project-files/encyclopedia_app/sources/'
it={d['RECORD_ID']:d for d in recs(S+'Italian_Laws_Original_Translated_Portion_IT.txt') if '1942-03-16;262' in d['LAW']}
bn={d['RECORD_ID']:d for d in recs(S+'Italian_Laws_Bangla_Translated_Portion_BN.txt') if '1942-03-16;262' in d['LAW']}
out=[]
for k,d in it.items():
    b=bn.get(k,{})
    out.append(dict(rid=k,art=d['ARTICOLO'],title_it=d.get('TITLE_IT','').strip(),text_it=d.get('ORIGINAL_TEXT_IT','').strip(),text_bn=b.get('BANGLA_TRANSLATION','').strip()))
json.dump(out,open('cc.json','w'),ensure_ascii=False)
print(len(out), sum(1 for o in out if not o['text_bn']))
import collections
print([o['art'] for o in out][:5],[o['art'] for o in out][-5:])
arts=[o['art'] for o in out]; print(collections.Counter(a.split('-art')[0] for a in arts))
