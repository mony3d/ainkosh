# usage: python3 -I mk.py <lawkey> <batchfile.py>   -> appends validated records to law folder _batches/<name>.jsonl
import sys,json,re,os,runpy
LAWS={
 'dlgs-2006-198':dict(folder='D.Lgs_198-2006_Somo_Sujog_Ain',urn='urn:nir:stato:decreto.legislativo:2006-04-11;198',short='D.Lgs. 198/2006',it="Codice delle pari opportunità tra uomo e donna",bn='নারী-পুরুষ সমান সুযোগ আইন'),
 'dlgs-2006-163':dict(folder='D.Lgs_163-2006_Sorkari_Kroy_Puraton',urn='urn:nir:stato:decreto.legislativo:2006-04-12;163',short='D.Lgs. 163/2006',it="Codice dei contratti pubblici relativi a lavori, servizi e forniture",bn='সরকারি ক্রয় চুক্তি আইন (পুরোনো, বাতিল)'),
 'dlgs-2010-104':dict(folder='D.Lgs_104-2010_Proshasonik_Mamla_Ain',urn='urn:nir:stato:decreto.legislativo:2010-07-02;104',short='D.Lgs. 104/2010',it="Codice del processo amministrativo",bn='প্রশাসনিক মামলা আইন'),
 'dlgs-2011-159':dict(folder='D.Lgs_159-2011_Mafia_Birodhi_Ain',urn='urn:nir:stato:decreto.legislativo:2011-09-06;159',short='D.Lgs. 159/2011',it="Codice antimafia",bn='মাফিয়া-বিরোধী আইন'),
 'dlgs-2019-14':dict(folder='D.Lgs_14-2019_Deuliya_Ain',urn='urn:nir:stato:decreto.legislativo:2019-01-12;14',short='D.Lgs. 14/2019',it="Codice della crisi d'impresa e dell'insolvenza",bn='ব্যবসার সংকট ও দেউলিয়াত্ব আইন'),
 'dlgs-2003-259':dict(folder='D.Lgs_259-2003_Telecom_Ain',urn='urn:nir:stato:decreto.legislativo:2003-08-01;259',short='D.Lgs. 259/2003',it="Codice delle comunicazioni elettroniche",bn='ইলেকট্রনিক যোগাযোগ আইন'),
 'dlgs-2005-30':dict(folder='D.Lgs_30-2005_Shilpo_Sompod_Ain',urn='urn:nir:stato:decreto.legislativo:2005-02-10;30',short='D.Lgs. 30/2005',it="Codice della proprietà industriale",bn='শিল্প সম্পত্তি আইন'),
 'dlgs-2004-42':dict(folder='D.Lgs_42-2004_Oitijjo_Ain',urn='urn:nir:stato:decreto.legislativo:2004-01-22;42',short='D.Lgs. 42/2004',it="Codice dei beni culturali e del paesaggio",bn='সাংস্কৃতিক ঐতিহ্য ও প্রাকৃতিক দৃশ্য আইন'),
 'dlgs-2016-174':dict(folder='D.Lgs_174-2016_Hisab_Bichar_Ain',urn='urn:nir:stato:decreto.legislativo:2016-08-26;174',short='D.Lgs. 174/2016',it="Codice di giustizia contabile",bn='সরকারি হিসাব বিচার আইন'),
 'dlgs-2023-36':dict(folder='D.Lgs_36-2023_Sorkari_Kroy_Notun',urn='urn:nir:stato:decreto.legislativo:2023-03-31;36',short='D.Lgs. 36/2023',it="Codice dei contratti pubblici",bn='সরকারি ক্রয় চুক্তি আইন (নতুন)'),
 'dlgs-2006-152':dict(folder='D.Lgs_152-2006_Poribesh_Ain',urn='urn:nir:stato:decreto.legislativo:2006-04-03;152',short='D.Lgs. 152/2006',it="Norme in materia ambientale",bn='পরিবেশ আইন'),
 'dlgs-2010-66':dict(folder='D.Lgs_66-2010_Samorik_Ain',urn='urn:nir:stato:decreto.legislativo:2010-03-15;66',short='D.Lgs. 66/2010',it="Codice dell'ordinamento militare",bn='সামরিক সংগঠন আইন'),
}
BASE='/mnt/project-files/translations/'
NA='প্রযোজ্য নয়'
FIELDS=['title_bn','text_bn','summary_bn','explanation_bn','problem_bn','applies_to_bn','consequences_bn','what_to_do_bn','case_against_you_bn','bring_case_bn','evidence_witness_bn','examples_bn','deadlines','keywords_it','keywords_bn','related','amendments_bn']
LISTF={'what_to_do_bn','case_against_you_bn','bring_case_bn','examples_bn','deadlines','keywords_it','keywords_bn','related'}
BD='০১২৩৪৫৬৭৮৯'
def it_commi(t):
    return len(re.findall(r'(?m)^\s*(?:\(\()?\s*\d+(?:-[a-z]+)?\s*\.(?:\)|\s|$)',t))
def bn_commi(t):
    return len(re.findall(r'(?m)^\s*['+BD+r']+(?:-[a-z]+)?\.(?:\s|$)',t))
def rep(r,L):
    by=r['rep']; a=r['article']; extra=r.get('note','')
    d=dict(r)
    d.setdefault('title_bn','বাতিল ধারা')
    d.setdefault('text_bn',f'[ধারাটি বাতিল — {by}]')
    d.setdefault('summary_bn',f'এই ধারাটি এখন আর চালু নেই; {by} দিয়ে বাতিল হয়েছে।')
    d.setdefault('explanation_bn',f"এটা কী:\n{L['short']}-এর {a} ধারাটি এখন বাতিল (আবরোগাতো)। মানে, এই ধারায় আগে যে নিয়ম ছিল, সেটা আজ আর কারও উপর খাটে না। Normattiva-তে শুধু লেখা আছে যে ধারাটি {by} দিয়ে বাতিল করা হয়েছে।\n\nকেন বাতিল হলো:\n{extra or 'সাধারণত পুরোনো নিয়ম অন্য নতুন আইনে সরিয়ে নেওয়া হয়, অথবা যে সংস্থা বা ব্যবস্থার কথা ছিল সেটা আর নেই।'}\n\nআপনার জন্য মানে কী:\nকোনো চিঠি, চুক্তি বা পুরোনো বইয়ে এই ধারার নাম দেখলে মনে রাখবেন, এটা এখন আর বলবৎ নয়। পুরোনো তারিখের ঘটনায় (বাতিলের আগে ঘটা) কখনো কখনো পুরোনো নিয়ম খাটতে পারে, তাই এমন হলে আইনজীবী বা CAF/প্যাট্রোনাতোকে জিজ্ঞেস করুন।")
    d.setdefault('problem_bn','প্রযোজ্য নয় (ধারাটি বাতিল)।')
    d.setdefault('applies_to_bn','এখন কারও উপর প্রযোজ্য নয়; শুধু বাতিলের আগের পুরোনো ঘটনায় প্রাসঙ্গিক হতে পারে।')
    d.setdefault('consequences_bn','বাতিল ধারা না মানলে কোনো শাস্তি নেই।')
    d.setdefault('what_to_do_bn',['কোনো কাগজে এই ধারার উল্লেখ দেখলে খেয়াল করুন, এটা বাতিল; নতুন নিয়ম কোথায় আছে তা আইনজীবীর কাছে জেনে নিন।'])
    d.setdefault('deadlines',['প্রযোজ্য নয়'])
    d.setdefault('keywords_it',['articolo abrogato'])
    d.setdefault('keywords_bn',['বাতিল ধারা'])
    d.setdefault('related',[])
    d.setdefault('amendments_bn',f'{by} দিয়ে বাতিল।')
    d.setdefault('examples_bn',[f"রহিম Milano-তে একটা পুরোনো ছাপা বইয়ে {L['short']}-এর {a} ধারা পড়ে ভাবল নিয়মটা এখনো চালু। Normattiva-তে দেখে বুঝল ধারাটি বাতিল, তাই এর উপর ভরসা করে কোনো আবেদন করল না।"])
    return d
def main(key,bf):
    L=LAWS[key]; folder=BASE+L['folder']+'/'
    inp=json.load(open(folder+'_input/in.json'))
    recs=runpy.run_path(bf)['R']
    out=[];probs=[]
    for r in recs:
        a=r['article']; src=inp[a]
        if r.get('rep'): r=rep(r,L)
        rec={'id':'IT-'+L['short'].replace('.','').replace(' ','-').replace('/','-').upper().replace('DLGS','DLGS')+'-ART-'+a,
             'law_urn':L['urn'],'law_short':L['short'],'law_name_it':L['it'],'law_name_bn':L['bn'],
             'eId':'art_'+a,'article':a,'title_it':src['title_it'],'title_bn':None,'text_it':src['text_it']}
        for f in FIELDS:
            v=r.get(f)
            if v in (None,'',[]): v=[NA] if f in LISTF else NA
            if f in LISTF and isinstance(v,str): v=[v]
            rec[f]=v
        rec['source']={'name':'Normattiva','url':f"https://www.normattiva.it/uri-res/N2Ls?{L['urn']}~art{a.replace('-','')}",'text_version':'vigente al 18-12-2026 (Normattiva AKN, scaricato 18-12-2026)'}
        rec['status']='draft_ai_translation_unverified'
        ic,bc=it_commi(src['text_it']),bn_commi(rec['text_bn'])
        if ic!=bc: probs.append(f'{a}: it {ic} bn {bc}')
        out.append(rec)
    name=os.path.basename(bf).replace('.py','')
    os.makedirs(folder+'_batches',exist_ok=True)
    with open(folder+'_batches/'+name+'.jsonl','w') as f:
        for rec in out: f.write(json.dumps(rec,ensure_ascii=False)+'\n')
    print('wrote',len(out),'probs',probs)
if __name__=='__main__': main(sys.argv[1],sys.argv[2])
