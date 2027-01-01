exec(open('/tmp/work/bh.py').read())
import json as _j
_d=_j.load(open('/mnt/project-files/translations/D.Lgs_66-2010_Samorik_Ain/_input/in.json'))
_k=list(_d)
def _rep(a):
    t=' '.join(_d[a]['text_it'].split()).upper()
    if 'D.P.R. 15 MARZO 2010, N. 90' in t: return REP(a)
    if '28 GENNAIO 2014, N. 8' in t: return dict(article=a,rep='D.Lgs. 8/2014 (২৮ জানুয়ারি ২০১৪)',note='এই ধারাটি ২০১৪ সালের সংশোধনী ডিক্রি (D.Lgs. 8/2014, সামরিক কর্মজীবন পুনর্বিন্যাস) দিয়ে পুরো বাতিল; এখন এর কোনো কার্যকর পাঠ নেই।')
    if '24 FEBBRAIO 2012, N. 20' in t: return dict(article=a,rep='D.Lgs. 20/2012 (২৪ ফেব্রুয়ারি ২০১২)',note='এই ধারাটি ২০১২ সালের সংশোধনী ডিক্রি (D.Lgs. 20/2012) দিয়ে পুরো বাতিল; এখন এর কোনো কার্যকর পাঠ নেই।')
    raise Exception('unknown '+a+t)
R=[]
for a in _k[_k.index('1101'):_k.index('1136')+1]: R.append(_rep(a))
