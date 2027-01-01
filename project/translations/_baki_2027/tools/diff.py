"""python3 -I diff.py <law> n1,n2,.. -> পুরোনো ও বর্তমান ইতালিয়ানের শব্দভিত্তিক তফাত + এখনকার বাংলা অনুবাদ"""
import json,re,sys,os,difflib
D=os.path.dirname(os.path.abspath(__file__))+'/../../'
F={'cp':'EXPLANATIONS_old_portion/Codice_penale_1930_Dondobidhi.jsonl','cc':'EXPLANATIONS_civil_code/Codice_civile_1942_Dewani_Bidhi.jsonl','cpc':'EXPLANATIONS_procedure/CPC_explained.jsonl','dacpc':'EXPLANATIONS_procedure/DACPC_explained.jsonl'}
R={r['article']:r for r in map(json.loads,open(D+F[sys.argv[1]],encoding='utf-8'))}
def cl(t):
    t=re.split(r'-{6,}|AGGIORNAMENTO',t or '')[0]; t=re.sub(r'\(\(|\)\)|\((\d+[a-z]?|[IVX]+)\)(?=\s|$)|\.\.\.','',t)
    return re.sub(r'\s+',' ',t.replace('’',"'")).split()
for a in sys.argv[2].split(','):
    r=R[a]; x,y=cl(r.get('text_it_original')),cl(r['text_it']); o=[]
    for op,i,j,k,l in difflib.SequenceMatcher(None,x,y,autojunk=False).get_opcodes():
        if op!='equal': o.append(f"[{' '.join(x[max(0,i-3):i])}] -{' '.join(x[i:j])}- +{' '.join(y[k:l])}+")
    print(f"#{a} {r.get('title_it') or ''}\n  "+'\n  '.join(o)+('\nBN: '+re.sub(r'\n\s*',' / ',r['text_bn']) if len(sys.argv)<4 else ''))
