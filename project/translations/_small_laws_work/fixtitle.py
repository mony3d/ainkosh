import json,re,sys
p=sys.argv[1]; d=json.load(open(p)); n=0
for k,v in d.items():
    if v['title_it']=='Articolo' and 'ABROGATO' not in v['text_it'][:120].upper():
        lines=v['text_it'].split('\n'); t=[]
        while lines and not re.match(r'^\s*(\(\()?\s*\d+(-[a-z]+)?\s*\.',lines[0]) and len(t)<4:
            t.append(lines.pop(0))
        if t and lines:
            v['title_it']=' '.join(t).strip(); v['text_it']='\n'.join(lines); n+=1
json.dump(d,open(p,'w'),ensure_ascii=False,indent=1); print('fixed',n)
