#!/usr/bin/env python3
"""সব আইনের অনুবাদ এক মাস্টার ফাইলে জোড়া দেয়। চালান: python3 -I merge.py
পড়ে: translations/<আইন>/*.jsonl, json/*.json, _batches/*.json (শুধু jsonl-এ না থাকলে), law_info.json
লেখে: MASTER/all_laws_master.jsonl, MASTER/all_laws_master_BN.txt, MASTER/poribhasha_glossary.json, MASTER/manifest.json"""
import json, glob, os, re, shutil, datetime
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, 'MASTER')
SUF = ['', 'bis','ter','quater','quinquies','sexies','septies','octies','novies','decies','undecies','duodecies','terdecies','quaterdecies','quinquiesdecies','sexiesdecies']
def akey(a):
    m = re.match(r'(\d+)(?:[-.\s]?([a-z]+|\d+))?', str(a).lower())
    if not m: return (99999, 99, str(a))
    s = m.group(2) or ''
    return (int(m.group(1)), SUF.index(s) if s in SUF else (50 + int(s) if s.isdigit() else 98), str(a))
def lkey(l):
    m = re.search(r'(\d+)/(\d{4})', l or ''); return (int(m.group(2)), int(m.group(1))) if m else (9999, 0)
def norm(r, info):
    r = dict(r)
    if 'law' in r and 'law_urn' not in r: r['law_urn'] = r.pop('law')
    if 'example_bn' in r and 'examples_bn' not in r:
        v = r.pop('example_bn'); r['examples_bn'] = v if isinstance(v, list) else ([v] if v else [])
    if 'deadlines_penalties_bn' in r and 'deadlines' not in r:
        v = r.pop('deadlines_penalties_bn'); r['deadlines'] = v if isinstance(v, list) else ([v] if v else [])
    for k in ('law_urn','law_short','law_name_it','law_name_bn'):
        if not r.get(k) and info.get(k): r[k] = info[k]
    r['article'] = str(r.get('article', '')).strip()
    return r
def filled(r): return sum(1 for v in r.values() if v)

EXPL_LAW = {'EXPLANATIONS_civil_code': ('cc', 'Codice civile (R.D. 262/1942)', 'Codice civile', 'দেওয়ানি বিধি (সিভিল কোড)'),
            'EXPLANATIONS_procedure': ('cpc', 'Codice di procedura civile (R.D. 1443/1940)', 'Codice di procedura civile', 'দেওয়ানি কার্যবিধি')}
FMAP = {'T':'title_bn','S':'summary_bn','E':'explanation_bn','P':'problem_bn','A':'applies_to_bn','C':'consequences_bn','W':'what_to_do_bn',
        'K':'case_against_you_bn','B':'bring_case_bn','V':'evidence_witness_bn','X':'examples_bn','D':'deadlines','M':'amendments_bn',
        'KI':'keywords_it','KB':'keywords_bn','R':'related'}
LISTF = {'W','K','B','X','D'}; SEMI = {'KI','KB','R'}
_APP = None
def app_bn():
    global _APP
    if _APP is None:
        _APP = {}
        try:
            dd = json.load(open(os.path.join(os.path.dirname(BASE), 'encyclopedia_app', 'data.json'), encoding='utf-8'))
            for a in dd.get('articles', []):
                _APP[(a.get('law'), a.get('part'), str(a.get('num')))] = a
        except Exception: pass
    return _APP
def parse_expl(d, name):
    if name not in EXPL_LAW: return []   # অন্য EXPLANATIONS ফোল্ডারের তৈরি jsonl উপরে পড়া হয়
    key, short, nit, nbn = EXPL_LAW[name]
    inp = {}
    for f in sorted(glob.glob(d + '_input/*.json')):
        try: j = json.load(open(f, encoding='utf-8'))
        except Exception: continue
        items = j.get('records') if isinstance(j, dict) and 'records' in j else (list(j.values()) if isinstance(j, dict) else j)
        for x in items or []:
            if isinstance(x, dict) and x.get('article'):
                inp[(x.get('kind') == 'decree', str(x['article']))] = x
    out = []
    for f in sorted(glob.glob(d + '_batches/*.txt')):
        for blk in open(f, encoding='utf-8').read().split('\n@@')[0:]:
            blk = blk.lstrip('@').strip()
            if not blk: continue
            lines = blk.split('\n'); art = lines[0].strip(); dec = False
            m = re.match(r'^(?:R?D)(\S+)$', art)
            if m and not art[0].isdigit(): dec, art = True, m.group(1)
            rec, cur = {}, None
            for ln in lines[1:]:
                mm = re.match(r'^(KI|KB|[A-Z]):\s?(.*)$', ln)
                if mm and mm.group(1) in FMAP: cur = mm.group(1); rec[cur] = [mm.group(2)] if mm.group(2) else []
                elif cur: rec[cur].append(ln)
            r = {'law_short': short, 'law_name_it': nit, 'law_name_bn': nbn, 'article': art, 'kind': 'decree' if dec else 'code',
                 'status': 'explanation_draft_unverified', 'source': 'Normattiva vigente 2026-12-15 + মূল বাংলা অনুবাদ সংগ্রহ'}
            for c, v in rec.items():
                if c in LISTF: r[FMAP[c]] = [x[2:].strip() if x.startswith('- ') else x.strip() for x in v if x.strip()]
                elif c in SEMI: r[FMAP[c]] = [x.strip() for x in ' '.join(v).split(';') if x.strip()]
                else: r[FMAP[c]] = '\n'.join(v).strip()
            src = inp.get((dec, art), {})
            r['title_it'] = src.get('title_it', '')
            r['text_it'] = src.get('text_it_vigente') or src.get('text_it_current') or src.get('text_it_original', '')
            a = app_bn().get((key, 'decree' if dec else 'code', art), {})
            r['text_bn'] = a.get('bn', '')
            if a.get('bn') and str(src.get('changed_since_1942')) == 'True':
                r['text_bn_note'] = 'বাংলা অনুবাদটা ১৯৪২ সালের পুরোনো পাঠ থেকে; বর্তমান আইন ব্যাখ্যায় দেখুন।'
            out.append(r)
    return out

recs, laws, patches = {}, {}, []
for d in sorted(glob.glob(os.path.join(BASE, '*/'))):
    name = os.path.basename(d.rstrip('/'))
    if name in ('MASTER', 'review') or name.startswith('_'): continue
    info = {}
    for p in sorted(glob.glob(d + '*law_info.json')):
        try: info = json.load(open(p, encoding='utf-8')); break
        except Exception: pass
    found = []
    for f in sorted(glob.glob(d + '*.jsonl')):
        for line in open(f, encoding='utf-8'):
            line = line.strip()
            if line:
                try: found.append(json.loads(line))
                except Exception: pass
    for f in sorted(glob.glob(d + 'json/*.json')):
        try: found.append(json.load(open(f, encoding='utf-8')))
        except Exception: pass
    have = {str(r.get('article')) for r in found}
    for f in sorted(glob.glob(d + '_batches/*.jsonl')):
        for line in open(f, encoding='utf-8'):
            line = line.strip()
            if line:
                try:
                    x = json.loads(line)
                    if str(x.get('article')) not in have or x.get('id'): found.append(x)
                except Exception: pass
    if name.startswith('EXPLANATIONS_'): found += parse_expl(d, name)
    for f in sorted(glob.glob(d + '_batches/*.json')):
        if 'newterms' in os.path.basename(f): continue
        try: b = json.load(open(f, encoding='utf-8'))
        except Exception: continue
        items = b.items() if isinstance(b, dict) else [(x.get('article'), x) for x in b if isinstance(x, dict)]
        for a, x in items:
            if isinstance(x, dict) and str(a) not in have and str(a)[:1].isdigit():
                x = dict(x); x.setdefault('article', a); x['_patch'] = True; found.append(x)
    for r in found:
        if not isinstance(r, dict) or not r.get('article'): continue
        r = norm(r, info)
        if r.pop('_patch', False):
            patches.append((name, r)); continue
        law = r.get('law_short') or name
        laws.setdefault(law, {'folder': name, 'info': info, 'name_bn': r.get('law_name_bn'), 'name_it': r.get('law_name_it')})
        k = (law, 'D' if 'DECRET' in str(r.get('id','')).upper() or r.get('kind') == 'decree' else '', r['article'])
        if k not in recs or filled(r) > filled(recs[k]): recs[k] = r
    if not any(l['folder'] == name for l in laws.values()) and info:
        laws.setdefault(info.get('law_short', name), {'folder': name, 'info': info, 'name_bn': info.get('law_name_bn'), 'name_it': info.get('law_name_it')})
for folder, r in patches:   # _batches/*.json = আগের রেকর্ডে বাড়তি ঘর যোগ
    tgt = [k for k in recs if k[2] == r['article'] and k[1] == '' and (laws.get(k[0], {}).get('folder') == folder or folder.startswith(laws.get(k[0], {}).get('folder', '#')))]
    if not tgt:
        lk = [l for l, m in laws.items() if folder.startswith(m['folder'].split('_part')[0])]
        tgt = [k for k in recs if k[0] in lk and k[1] == '' and k[2] == r['article']]
    if tgt:
        for f, v in r.items():
            if v and not recs[tgt[0]].get(f): recs[tgt[0]][f] = v
    elif r.get('text_bn') and r.get('title_bn'):
        recs[(name, '', r['article'])] = r
laws = {l: m for l, m in laws.items() if any(k[0] == l for k in recs) or m.get('info')}
keys = sorted(recs, key=lambda k: (lkey(k[0]), k[1] != 'D', akey(k[2])))
os.makedirs(OUT, exist_ok=True)
def atomic(path, text):
    tmp = path + '.tmp'; open(tmp, 'w', encoding='utf-8').write(text); os.replace(tmp, path)
atomic(os.path.join(OUT, 'all_laws_master.jsonl'), ''.join(json.dumps(recs[k], ensure_ascii=False) + '\n' for k in keys))
def lst(v): return '\n'.join('  • ' + str(x) for x in v) if isinstance(v, list) else str(v)
now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
L = ['ইতালি প্রবাসীদের জন্য আইনি বিশ্বকোষ — মাস্টার ফাইল', f'শেষ হালনাগাদ: {now}', 'অবস্থা: খসড়া অনুবাদ; আইনজীবী দিয়ে যাচাই বাকি।', '']
for law in sorted(laws, key=lkey):
    meta = laws[law]; info = meta['info']; arts = [k for k in keys if k[0] == law]
    L += ['=' * 70, f"{law} — {meta.get('name_bn') or ''}", f"{meta.get('name_it') or ''}", f'অনূদিত ধারা: {len(arts)}', '=' * 70]
    if info.get('passed'): L.append('পাস: ' + info['passed'])
    if info.get('history_bn'): L += ['আইনের সংক্ষিপ্ত ইতিহাস:', lst(info['history_bn'])]
    if not info.get('history_bn'):
        for f in sorted(glob.glob(os.path.join(BASE, meta['folder'], '*_BN.txt'))):
            head, seps = [], 0
            for line in open(f, encoding='utf-8'):
                if line.startswith('====='):
                    seps += 1
                    if seps >= 3: break
                    continue
                head.append(line.rstrip('\n'))
            L += ['আইনের পরিচয় ও ইতিহাস:'] + head[1:]
            break
    if info.get('relevance_bn'): L += ['প্রবাসীদের জন্য কেন জরুরি: ' + info['relevance_bn']]
    L.append('')
    for k in arts:
        r = recs[k]
        L += ['-' * 70, ('অনুমোদনের ডিক্রি, ' if k[1] == 'D' else '') + f"ধারা {r['article']} — {r.get('title_bn') or ''} ({r.get('title_it') or ''})", '-' * 70]
        for lab, f in [('মূল ইতালিয়ান', 'text_it'), ('বাংলা অনুবাদ', 'text_bn'), ('সারকথা', 'summary_bn'), ('সহজ ব্যাখ্যা', 'explanation_bn'),
                       ('কোন সমস্যার জন্য', 'problem_bn'), ('কার ক্ষেত্রে খাটে', 'applies_to_bn'), ('না মানলে কী হয়', 'consequences_bn'),
                       ('করণীয়', 'what_to_do_bn'), ('উদাহরণ', 'examples_bn'), ('সময়সীমা/শাস্তি', 'deadlines'), ('আপনার বিরুদ্ধে মামলা হলে', 'case_against_you_bn'), ('আপনি মামলা করতে চাইলে', 'bring_case_bn'), ('প্রমাণ ও সাক্ষী', 'evidence_witness_bn'), ('সংশোধনী', 'amendments_bn')]:
            v = r.get(f)
            if v: L += [f'[{lab}]', lst(v), '']
atomic(os.path.join(OUT, 'all_laws_master_BN.txt'), '\n'.join(L) + '\n')
g = os.path.join(BASE, 'poribhasha_glossary.json')
if os.path.exists(g): shutil.copyfile(g, os.path.join(OUT, 'poribhasha_glossary.json'))
man = {'updated': now, 'laws': {l: sum(1 for k in keys if k[0] == l) for l in sorted(laws, key=lkey)}, 'total_articles': len(keys)}
atomic(os.path.join(OUT, 'manifest.json'), json.dumps(man, ensure_ascii=False, indent=1))
print(json.dumps(man, ensure_ascii=False))
