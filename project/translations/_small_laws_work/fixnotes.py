import json,re,sys
p=sys.argv[1]; d=json.load(open(p)); n=0
for k,v in d.items():
    t=v['text_it']
    m=re.search(r'\n(Nota all\'art|Note all\'art|Note agli art|Nota agli art|Note alla |Note al |Note all. art|Nota all. art|-{5,})',t)
    if m:
        v['text_it']=t[:m.start()].rstrip()
        v['update_notes_it']=(v['update_notes_it']+'\n' if v['update_notes_it'] else '')+t[m.start():].strip().lstrip('-').strip()
        n+=1
json.dump(d,open(p,'w'),ensure_ascii=False,indent=1); print('moved notes',n)
