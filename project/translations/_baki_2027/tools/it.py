"""python3 -I it.py <law> n1,n2,..  -> বর্তমান ইতালিয়ান পাঠ (টীকা বাদে)"""
import json,re,sys,os
D=os.path.dirname(os.path.abspath(__file__))+'/../../'
F={'cp':'EXPLANATIONS_old_portion/Codice_penale_1930_Dondobidhi.jsonl','cc':'EXPLANATIONS_civil_code/Codice_civile_1942_Dewani_Bidhi.jsonl','cpc':'EXPLANATIONS_procedure/CPC_explained.jsonl','dacpc':'EXPLANATIONS_procedure/DACPC_explained.jsonl'}
R={r['article']:r for r in map(json.loads,open(D+F[sys.argv[1]],encoding='utf-8'))}
for a in sys.argv[2].split(','):
    t=re.split(r'-{6,}|AGGIORNAMENTO',R[a]['text_it'])[0]; t=re.sub(r'\(\(|\)\)|\(\d*[a-z]?\)(?=\s|$)','',t)
    print(f"#{a} {R[a].get('title_it') or ''}\n"+re.sub(r'\n\s*','\n',re.sub(r'[ \t]+',' ',t)).strip())
