exec(open('/tmp/work/hdr50.py').read())
import json,re
BD=str.maketrans('0123456789','০১২৩৪৫৬৭৮৯')
def b(s): return s.translate(BD)
_t=json.load(open('/mnt/project-files/translations/D.Lgs_259-2003_Telecom_Ain/_input/in.json'))['218']['text_it']
_i=_t.find('s)\n')+3; _j=_t.find('410 e 413')
nums=b(_t[_i:_j].replace('sono o restano abrogati gli articoli ','').replace(' ,',',').strip().rstrip(','))
MON={'gennaio':'জানুয়ারি','febbraio':'ফেব্রুয়ারি','marzo':'মার্চ','aprile':'এপ্রিল','maggio':'মে','giugno':'জুন','luglio':'জুলাই','agosto':'আগস্ট','settembre':'সেপ্টেম্বর','ottobre':'অক্টোবর','novembre':'নভেম্বর','dicembre':'ডিসেম্বর'}
def dt(s):
    s=s.replace('1°','1')
    for k,v in MON.items(): s=s.replace(k,v)
    return b(s)
L3=[('a','৫ আগস্ট ১৯৬৬-এর রাষ্ট্রপতির ডিক্রি নং ১২১৪-এর ধারা ৭')]
k=_t.find('3.\nSono o restano abrogati:')
items=re.findall(r'\n([a-z]{1,2})\)\n(.+?);?(?=\n[a-z]{1,2}\)\n|\.\s*$|\.\n|$)',_t[k:],re.S)
out=[]
for lt,body in items:
    body=body.strip().rstrip(';').rstrip('.').replace('1°','1').replace(" dell'"," del ")
    m=re.match(r"il decreto ministeriale (.+?),? pubblicato nella Gazzetta Ufficiale della Repubblica italiana n\. (\d+) del (.+)$",body)
    if m: out.append(f"{lt}) {dt(m.group(3))}-এর ইতালি প্রজাতন্ত্রের সরকারি গেজেট নং {b(m.group(2))}-এ প্রকাশিত {dt(m.group(1))}-এর মন্ত্রণালয়ের ডিক্রি;"); continue
    m=re.match(r"il decreto legislativo (.+?), n\. (\d+)$",body)
    if m: out.append(f"{lt}) {dt(m.group(1))}-এর আইনসম্মত ডিক্রি নং {b(m.group(2))};"); continue
    m=re.match(r"il decreto del Presidente della Repubblica (.+?), n\. (\d+)$",body)
    if m: out.append(f"{lt}) {dt(m.group(1))}-এর রাষ্ট্রপতির ডিক্রি নং {b(m.group(2))};"); continue
    m=re.match(r"la legge (.+?), n\. (\d+)$",body)
    if m: out.append(f"{lt}) {dt(m.group(1))}-এর আইন নং {b(m.group(2))};"); continue
    m=re.match(r"la deliberazione del Autorita' (.+?), n\. (\S+), pubblicata nella Gazzetta Ufficiale della Repubblica italiana n\. (\d+) del (.+)$",body)
    if m: out.append(f"{lt}) {dt(m.group(4))}-এর ইতালি প্রজাতন্ত্রের সরকারি গেজেট নং {b(m.group(3))}-এ প্রকাশিত কর্তৃপক্ষের {dt(m.group(1))}-এর সিদ্ধান্ত নং {b(m.group(2))};"); continue
    out.append(f"{lt}) {body};")
FIX={'a':"a) ৫ আগস্ট ১৯৬৬-এর রাষ্ট্রপতির ডিক্রি নং ১২১৪-এর ধারা ৭;",'t':"t) ৩১ জুলাই ১৯৯৭-এর আইন নং ২৪৯-এর ধারা ১ উপধারা ১৬, ধারা ৪ ও ৫;",'ee':"ee) ২৪ এপ্রিল ১৯৯৮-এর আইন নং ১২৮-এর ধারা ২৫;"}
out=[FIX.get(o.split(')')[0],o) for o in out]
out[-1]=out[-1].rstrip(';')+'।'
TX="""১. ২৯ মার্চ ১৯৭৩-এর রাষ্ট্রপতির ডিক্রি নং ১৫৬-এ নিম্নলিখিত পরিবর্তন আনা হয়:
a) ধারা ১ প্রথম অনুচ্ছেদে "i servizi di telecomunicazioni" থেকে "diffusione sonora e televisiva via cavo" পর্যন্ত শব্দগুলো বাদ; শিরোনামে "e delle comunicazioni" শব্দগুলো বাদ;
b) ধারা ২-এ "e di telecomunicazioni" শব্দগুলো বাদ;
c) ধারা ৭-এ "e di telecomunicazioni" শব্দগুলো বাদ;
d) ধারা ৮-এর শিরোনামে "e di telecomunicazioni" শব্দগুলো বাদ; উপধারা ২ বাদ;
e) ধারা ৯ প্রথম অনুচ্ছেদে "della convenzione internazionale delle telecomunicazioni" শব্দগুলো বাদ; দ্বিতীয়, তৃতীয়, চতুর্থ, পঞ্চম, ষষ্ঠ ও সপ্তম অনুচ্ছেদ বাদ;
f) ধারা ১০ তৃতীয় অনুচ্ছেদে "e di telecomunicazioni" শব্দগুলো বাদ; শিরোনামে "e delle telecomunicazioni" শব্দগুলো বাদ;
g) ধারা ১১-এর শিরোনামে "e di telecomunicazioni" শব্দগুলো বাদ;
h) ধারা ১২ প্রথম অনুচ্ছেদে "e di telecomunicazioni" শব্দগুলো বাদ; শিরোনামে "e delle telecomunicazioni" শব্দগুলো বাদ;
i) ধারা ১৩ দ্বিতীয় অনুচ্ছেদে "telegrafici e radioelettrici" থেকে "servizi telefonici" পর্যন্ত শব্দগুলো বাদ; শিরোনামে "e delle telecomunicazioni" শব্দগুলো বাদ;
l) শিরোনাম II-এর নামে "e delle telecomunicazioni" শব্দগুলো বাদ;
m) ধারা ১৭ প্রথম অনুচ্ছেদে "e di telecomunicazioni" শব্দগুলো বাদ;
n) ধারা ২০ দ্বিতীয় অনুচ্ছেদে "e delle telecomunicazioni" শব্দগুলো বাদ;
o) ধারা ২১ ও ২২ প্রথম অনুচ্ছেদে "e delle telecomunicazioni" শব্দগুলো বাদ;
p) ধারা ২৩ প্রথম অনুচ্ছেদে "e di telecomunicazioni" শব্দগুলো বাদ;
q) ধারা ২৫ প্রথম ও দ্বিতীয় অনুচ্ছেদে "e delle telecomunicazioni" শব্দগুলো বাদ;
r) ধারা ২৬ প্রথম অনুচ্ছেদে "e delle telecomunicazioni e dell'Azienda di Stato per i servizi telefonici" শব্দগুলো বাদ; শিরোনামে "e delle telecomunicazioni" শব্দগুলো বাদ;
s) ধারা """+nums+""", ৪১০ ও ৪১৩ বাতিল হয় বা বাতিল থাকে।
২. ধারা ১৬৩ উপধারা ১-এর বিধিমালা কার্যকর হওয়া থেকে উক্ত ২৯ মার্চ ১৯৭৩-এর রাষ্ট্রপতির ডিক্রি নং ১৫৬-এর ধারা ৩৪১, ৩৪২, ৩৪৩, ৩৪৪, ৩৪৫, ৩৪৬, ৩৪৭, ৩৪৮, ৩৪৯ ও ৩৫১, এবং ২০ ফেব্রুয়ারি ১৯৯৬-এর ইতালি প্রজাতন্ত্রের সরকারি গেজেট নং ৪২-এ প্রকাশিত ২৮ ডিসেম্বর ১৯৯৫-এর মন্ত্রণালয়ের ডিক্রি নং ৫৮৪ এবং ২৭ সেপ্টেম্বর ২০০২-এর ইতালি প্রজাতন্ত্রের সরকারি গেজেট নং ২২৭-এ প্রকাশিত ২৫ জুলাই ২০০২-এর মন্ত্রণালয়ের ডিক্রি নং ২১৪ বাতিল হয়।
৩. বাতিল হয় বা বাতিল থাকে:
"""+"\n".join(out)
SM='২০০৩ সালের কোড আসার সাথে পুরোনো ডাক ও টেলিযোগাযোগের একক পাঠ (D.P.R. 156/1973) থেকে টেলিযোগাযোগ-সংক্রান্ত শব্দ ও প্রায় সব টেলিযোগাযোগ-ধারা বাদ দেওয়া হয়, এবং ১৯৬৬ থেকে ২০০৩ সালের মধ্যের অনেক পুরোনো টেলিকম-আইন, ডিক্রি ও AGCOM-এর সিদ্ধান্ত বাতিল হয়। ফলে টেলিকমের নিয়ম এক জায়গায়, এই কোডে, আসে; ডাক-সেবার নিয়ম পুরোনো একক পাঠেই থাকে।'
R=[
S('218','বাতিলকরণ',TX,SM,"""এটা কী:
১. D.P.R. 156/1973 থেকে টেলিযোগাযোগের শব্দ ও ধারা বাদ।
২. বেতার-চালকের সনদ-বিধিমালা এলে আরও কিছু ধারা ও ডিক্রি বাতিল।
৩. পুরোনো টেলিকম-আইনের দীর্ঘ তালিকা বাতিল।

প্রবাসীর জন্য এর মানে কী:
• এটা আইন-পরিষ্কারের প্রযুক্তিগত ধারা; সাধারণ মানুষের সরাসরি কিছু করার নেই।
• কোনো পুরোনো দলিল বা চুক্তিতে এই বাতিল আইনগুলোর উল্লেখ দেখলে বুঝবেন এখন এই কোডের সংশ্লিষ্ট ধারা প্রযোজ্য।""",'আইন একত্রীকরণ ও পুরোনো নিয়ম বাতিল।','আইনজীবী, প্রশাসন, অপারেটর।','প্রযোজ্য নয়',NA,NA,NA,'প্রযোজ্য নয়',
['উদাহরণ: ১৯৯৭ সালের এক টেলিকম-ডিক্রির কথা বলা একটা পুরোনো চুক্তি এখন এই কোড অনুযায়ী পড়তে হয়।','বিরোধের উদাহরণ: প্রযোজ্য নয় (বাতিলকরণের বিধান)।'],NA,['abrogazioni','testo unico postale','D.P.R. 156/1973'],['বাতিলকরণ','ডাকের একক পাঠ','D.P.R. 156/1973'],['D.P.R. 156/1973','L. 249/1997'],'উৎসের সাথে D.P.R. 156/1973-এর সংশোধিত ধারাগুলোর পূর্ণ পাঠের একটা দীর্ঘ নোট আছে; সেটি অনুবাদে রাখা হয়নি।'),
]
