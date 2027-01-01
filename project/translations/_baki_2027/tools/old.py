"""পুরোনো অনুবাদের তালিকা: python3 -I old.py <cp|cc|cpc|dacpc> [শুরু] [সর্বোচ্চ বাইট] -> এখনো না-লেখা ধারার বর্তমান ইতালিয়ান পাঠ"""
import json,re,sys,glob,os
D=os.path.dirname(os.path.abspath(__file__))+'/..'; k=sys.argv[1]; mx=int(sys.argv[2]) if len(sys.argv)>2 else 29000
T=D+'/../'
F={'cp':'EXPLANATIONS_old_portion/Codice_penale_1930_Dondobidhi.jsonl','cc':'EXPLANATIONS_civil_code/Codice_civile_1942_Dewani_Bidhi.jsonl','cpc':'EXPLANATIONS_procedure/CPC_explained.jsonl','dacpc':'EXPLANATIONS_procedure/DACPC_explained.jsonl'}
R={r['article']:r for r in map(json.loads,open(T+F[k],encoding='utf-8'))}
C=[a for a,_ in json.load(open(D+'/src/old_changed.json'))[k]]
done={m for p in glob.glob(f'{D}/_batches/{k}_r[0-9]*.txt') for m in re.findall(r'(?m)^@@ (\S+)',open(p,encoding='utf-8').read())}
left=[a for a in C if a not in done]; print(k,'done',len(C)-len(left),'left',len(left)); n=0
for a in left:
    t=re.split(r'-{6,}|AGGIORNAMENTO',R[a]['text_it'])[0]; t=re.sub(r'\(\(|\)\)|\(\d*\)(?=\s|$)','',t); t=re.sub(r'[ \t]+',' ',t); t=re.sub(r'\n\s*','\n',t).strip()
    s=f"#{a} {R[a].get('title_it') or ''}\n{t}"; n+=len(s.encode())
    if n>mx: print('NEXT',a); break
    print(s)
