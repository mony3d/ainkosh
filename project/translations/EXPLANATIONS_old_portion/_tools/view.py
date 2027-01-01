import json,sys
b=json.load(open(sys.argv[1])); i,j=int(sys.argv[2]),int(sys.argv[3]); n=int(sys.argv[4]) if len(sys.argv)>4 else 900
for r in b[i:j]:
    print('##',r['article'],'|',r['title_it'],'|',r['title_bn'],'| REP' if r['repealed'] else '')
    print(r['text_it'][:n].replace('\n ','\n'))
    if r['notes_it']: print('  NOTES:',r['notes_it'][:250].replace('\n',' '))
