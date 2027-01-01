import json,sys
d=json.load(open(sys.argv[1]))
for k in sys.argv[2].split(','):
    v=d[k]; print('=====',k,'|',v['title_it']); print(v['text_it']); 
    if v.get('update_notes_it'): print('NOTES:',v['update_notes_it'][:400])
