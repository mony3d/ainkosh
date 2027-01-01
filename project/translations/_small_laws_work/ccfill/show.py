import json,sys
D='/mnt/project-files/translations/Codice_civile_baki/'
rs={json.loads(l)['article']:json.loads(l) for l in open(D+'Codice_civile_baki_dhara.jsonl')}
todo=open(D+'_fill/todo.txt').read().split()
i=todo.index(sys.argv[1]); n=int(sys.argv[2]); L=int(sys.argv[3]) if len(sys.argv)>3 else 1200
for a in todo[i:i+n]:
    r=rs[a]; print('=====',a,'|',r['title_it'],'|',r['title_bn']); print(r['text_it'][:L]); print('S:',r['summary_bn'])
print('NEXT', todo[i+n] if i+n<len(todo) else 'END')
