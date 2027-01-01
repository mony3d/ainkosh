import json,glob,sys,os
folder=sys.argv[1]; name=sys.argv[2]
os.chdir(folder)
d=json.load(open('_input/in.json'))
recs={}
for f in sorted(glob.glob('_batches/*.jsonl')):
    for l in open(f):
        r=json.loads(l); recs[r['article']]=r
miss=[a for a in d if a not in recs]
print(len(d),len(recs),'miss',len(miss),miss[:30])
if not miss:
    with open(name+'_all_articles.jsonl','w') as o:
        for a in d: o.write(json.dumps(recs[a],ensure_ascii=False)+'\n')
    print('written')
