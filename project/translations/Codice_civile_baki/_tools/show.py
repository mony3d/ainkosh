# python3 -I show.py <batch_index>  -> prints source articles of batch
import json,sys,os
D=os.path.dirname(os.path.abspath(__file__))+'/../_input/'
src={r['article']:r for r in json.load(open(D+'source_vigente.json'))}
plan=json.load(open(D+'plan.json'))
for a in plan[int(sys.argv[1])]:
    r=src[a]; print('=== art',a,'| REPEALED' if r['repealed'] else '','|',r['title_it']); print(r['text_it']);
    if r['notes_it']: print('--notes:',r['notes_it'][:1200])
