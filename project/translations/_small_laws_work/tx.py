import json,sys
d=json.load(open(sys.argv[1]))
for a in sys.argv[2].split(','):
    v=d[a]; print('=====',a,'|',v['title_it']); print(v['text_it'])
