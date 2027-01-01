#!/usr/bin/env python3
"""
আইনের বিশ্বকোষ: ডেটা তৈরির স্ক্রিপ্ট।

চালান:  python3 -I build.py          (সব উৎস পড়ে)
        python3 -I build.py --pack   (শুধু নকশা বদলালে, দ্রুত)
ফল:     data.json  (একমাত্র ডেটা ফাইল)
        index.html (সব এক ফাইলে: নকশা, ফন্ট ও ডেটা; অফলাইনে চলে)
        web/       (আর্টিফ্যাক্টে প্রকাশের জন্য: হালকা index.html + data/<n>.txt টুকরো)
        github/    (GitHub Pages-এ প্রকাশের জন্য, অফলাইন সাপোর্টসহ)

কোথা থেকে পড়ে (যা পায় সব; কোনোটা না থাকলেও চলে):
  1. sources/Italian_Laws_Original_Translated_Portion_IT.txt   মূল ইতালিয়ান (RECORD START/END)
  2. sources/Italian_Laws_Bangla_Translated_Portion_BN.txt     বাংলা অনুবাদ (একই RECORD_ID)
  3. sources/TEAM_*.txt                                         ব্যাখ্যাসহ রেকর্ড (TEAM E/F)
  4. ../translations/*.txt                                      "ধারা N — শিরোনাম" ধাঁচের অনুবাদ ফাইল
  5. ../translations/**/json/*.json, ../encyclopedia/laws/*.json  কাঠামোবদ্ধ JSON (নিচে ফরম্যাট)
  6. ../encyclopedia/source_it/it_<num>.json                    মূল ইতালিয়ান পাঠ (ঘাটতি পূরণে)
  7. ../translations/poribhasha_glossary.json                   পরিভাষা তালিকা
  8. laws_meta.json                                             আইনের নাম, ইতিহাস, করণীয়

JSON ফরম্যাট (৫ নম্বর), সব ঘর ঐচ্ছিক, যেকোনো একটা নাম চলবে:
  { "law": {"urn" | "law_urn": "...", "short_it": "D.Lgs. 286/1998", "name_bn": "..."},
    "articles": [ {"num" | "article": "5-bis", "title_it", "title_bn",
                   "it" | "original_it", "bn" | "bangla" | "translation_bn",
                   "explanation" | "simple_bn" | "explanation_bn", "example" | "example_bn",
                   "todo" | "action_bn" | "what_to_do", "village" | "grameen_bn",
                   "purpose" | "purpose_bn", "status"} ] }
  একটা ফাইলে একটা ধারার অবজেক্ট বা ধারার তালিকাও চলবে (তখন প্রতিটায় "law_urn" দিন)।
পরের উৎস আগেরটার খালি ঘর পূরণ করে; অনুবাদ থ্রেডের ফাইল (৪, ৫) আগের লেখা বদলে দেয়।
"""
import base64, glob, gzip, hashlib, json, multiprocessing, os, re, shutil, sys, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BN_DIG = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')

meta = json.load(open(os.path.join(HERE, 'laws_meta.json'), encoding='utf-8'))
LAWS = {l['urn']: dict(l) for l in meta['laws']}


def law_for(urn, label=''):
    urn = (urn or '').strip()
    m = re.search(r'urn:nir:[^\s|#]+', urn)
    urn = m.group(0) if m else urn
    if urn not in LAWS:
        if 'Codice Civile' in (label or urn) or 'Codice civile' in (label or urn):
            urn = 'urn:nir:stato:regio.decreto:1942-03-16;262'
        else:
            mm = re.search(r'(\w+(?:\.\w+)?):(\d{4})-\d\d-\d\d;(\d+)', urn)
            key = 'law-' + (f'{mm.group(2)}-{mm.group(3)}' if mm else str(len(LAWS)))
            LAWS[urn] = {'key': key, 'urn': urn, 'order': 99, 'short_it': urn,
                         'name_it': label or urn, 'name_bn': label or urn,
                         'topic': '', 'history': [], 'todo': []}
    return LAWS[urn]


def clean(t):
    if not t:
        return ''
    lines = [l.strip() for l in t.replace('\r', '').split('\n')]
    out, blank = [], False
    for l in lines:
        if not l:
            if out and not blank:
                out.append('')
            blank = True
        else:
            out.append(l)
            blank = False
    return '\n'.join(out).strip()


ANNEX_LAWS = set()

# ধারার অংশ: সূচিতে এই ক্রমের নম্বরই যায় (template.html-এর PARTS-এর সাথে মিল রাখুন)
PARTS = ['code', 'decree', 'pre', 'all2', 'all3', 'all4', 'tab']
PART_ORDER = ['decree', 'pre', 'code', 'tab', 'all2', 'all3', 'all4']


def part_of(eid):
    """'decreto_art_1' -> decree, 'preleggi_art_16' -> pre, 'all2_art_3' -> all2, 'tab_art_A' -> tab, বাকি সব code"""
    if eid.startswith('decreto'):
        return 'decree'
    m = re.match(r'(preleggi|all[234]|tab)_art_', eid)
    return {'preleggi': 'pre'}.get(m.group(1), m.group(1)) if m else 'code'


def split_article(raw, law=None):
    """'CODICE CIVILE-art. 51' -> ('code','51'); '3' -> ('decree','3')"""
    raw = (raw or '').strip()
    m = re.search(r'art\.?\s*([\w\-]+)\s*$', raw, re.I)
    if m:
        if law and re.search(r'[A-Za-z]{3,}.*\bart', raw):
            ANNEX_LAWS.add(law['key'])
        return 'code', m.group(1)
    if raw in ('', 'NULL'):
        return 'code', ''
    return 'decree', raw.translate(BN_DIG)


def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')


ARTS = {}


def art(law, part, num):
    k = (law['key'], part, num)
    if k not in ARTS:
        ARTS[k] = {'law': law['key'], 'part': part, 'num': num,
                   'id': law['key'] + {'code': '', 'decree': '-decreto'}.get(part, '-' + part) + '-' + slug(num)}
    return ARTS[k]


def put(a, field, val, override=False):
    val = clean(val) if isinstance(val, str) else val
    if not val or val == 'NULL':
        return
    if override or not a.get(field):
        a[field] = val


def add_src(a, s):
    a.setdefault('src', [])
    if s not in a['src']:
        a['src'].append(s)


# ---------- RECORD START/END parser ----------
TEXT_KEYS = {'ORIGINAL_TEXT_IT', 'BANGLA_TRANSLATION', 'ORIGINAL_BANGLA_TRANSLATION'}


def records(path):
    txt = open(path, encoding='utf-8').read()
    for block in re.findall(r'RECORD START(?: =+)?\n(.*?)\n(?:=+ )?RECORD END', txt, re.S):
        rec, cur = {}, None
        for line in block.split('\n'):
            m = re.match(r'^([A-Z][A-Z0-9_]+):\s?(.*)$', line)
            if m and m.group(1) in KNOWN_KEYS:
                cur = m.group(1)
                rec[cur] = m.group(2)
            elif cur:
                rec[cur] = rec.get(cur, '') + '\n' + line
        yield rec


KNOWN_KEYS = {'TEAM_MARK', 'RECOVERED_FROM', 'TEAM', 'RECORD_ID', 'LAW', 'LAW_ID', 'ARTICOLO', 'COMMA', 'LETTERA',
              'SOURCE_SHA256', 'SOURCE', 'STATUS', 'TITLE_IT', 'TRANSLATION_STATUS', 'EXPLANATION_STATUS',
              'VERIFICATION_STATUS', 'ORIGINAL_TEXT_IT', 'BANGLA_TRANSLATION', 'ORIGINAL_BANGLA_TRANSLATION',
              'SIMPLE_BANGLA', 'GRAMEEN_BANGLA', 'LEGAL_PURPOSE', 'LEGAL_HISTORY', 'PREVIOUS_ARTICLE',
              'NEXT_ARTICLE', 'RELATED_ARTICLES', 'PRACTICAL_EXAMPLE', 'SOURCE_REFERENCE', 'SIMPLE_BN',
              'GRAMEEN_BN', 'PURPOSE_BN', 'EXAMPLE_BN', 'SOURCE_HASH_COMPARISON', 'RECORD_COUNT', 'TODO_BN',
              'ACTION_BN', 'WHAT_TO_DO'}

INLINE = [('সহজ বাংলা', 'simple'), ('গ্রাম্য বাংলা', 'village'), ('উদ্দেশ্য', 'purpose'),
          ('কাল্পনিক উদাহরণ', 'example'), ('বাস্তব উদাহরণ', 'example'), ('উদাহরণ', 'example'),
          ('করণীয়', 'todo'), ('আপনার করণীয়', 'todo'),
          ('বর্তমান আইন ও অনুবাদের অর্থগত নিরীক্ষা', 'check'), ('বর্তমান আইন ও সংশোধন ইতিহাস', 'check'),
          ('আগের ব্যাখ্যা', 'check'), ('উৎস ব্যাচ', None)]


def split_bn(bn):
    """Pull 'ধারা N। শিরোনাম' and inline labelled lines out of a Bangla translation."""
    bn = clean(bn)
    extra, body = {}, []
    for line in bn.split('\n'):
        hit = False
        for lab, f in INLINE:
            if line.startswith(lab + ':'):
                if f:
                    extra[f] = line[len(lab) + 1:].strip()
                hit = True
                break
        if not hit:
            body.append(line)
    body = '\n'.join(body).strip()
    title = ''
    lines = body.split('\n') if body else ['']
    m = re.match(r'^ধারা\s*[\w০-৯\-]+\s*(?:[।:.]|—|–|-)\s*(.*?)\s*$', lines[0])
    if m:
        rest, body = m.group(1), '\n'.join(lines[1:]).strip()
        if rest.startswith('('):
            j = rest.find(')')
            title, tail = (rest[1:j], rest[j + 1:]) if j > 0 else (rest[1:], '')
            tail = tail.lstrip('।. ').strip()
            body = (tail + '\n' + body).strip() if tail else body
        elif not body and '। ' in rest:
            title, body = rest.split('। ', 1)
        elif not body:
            body = rest
        else:
            title = rest
        title = title.strip().strip('।').strip()
    return title, body, extra


def load_record_files():
    src = os.path.join(HERE, 'sources')
    it_f = glob.glob(os.path.join(src, '*Original*IT*.txt'))
    bn_f = glob.glob(os.path.join(src, '*Bangla*Translated*BN*.txt'))
    for f in it_f:
        for r in records(f):
            if 'RECORD_ID' not in r:
                continue
            law = law_for(r.get('LAW', ''))
            part, num = split_article(r.get('ARTICOLO'), law)
            a = art(law, part, num)
            a['rid'] = r['RECORD_ID'].strip()
            put(a, 'title_it', r.get('TITLE_IT'))
            put(a, 'it', r.get('ORIGINAL_TEXT_IT'))
            put(a, 'status', (r.get('TRANSLATION_STATUS') or '').strip())
    for f in bn_f:
        for r in records(f):
            if 'RECORD_ID' not in r:
                continue
            law = law_for(r.get('LAW', ''))
            part, num = split_article(r.get('ARTICOLO'), law)
            a = art(law, part, num)
            title, body, extra = split_bn(r.get('BANGLA_TRANSLATION', ''))
            put(a, 'title_bn', title)
            put(a, 'bn', body)
            for k, v in extra.items():
                put(a, k, v)
            put(a, 'status', (r.get('TRANSLATION_STATUS') or '').strip())
            add_src(a, 'মূল অনুবাদ সংগ্রহ (CP159)')
    for f in sorted(glob.glob(os.path.join(src, 'TEAM*.txt'))):
        for r in records(f):
            if 'RECORD_ID' not in r:
                continue
            urn = r.get('LAW_ID') or r.get('LAW') or r['RECORD_ID'].split('#')[0]
            if 'urn:' not in urn:
                urn = r['RECORD_ID'].split('#')[0]
            law = law_for(urn, r.get('LAW', ''))
            part, num = split_article(r.get('ARTICOLO'), law)
            if part == 'decree' and law['key'] == 'cc' and '#annessi' in r['RECORD_ID']:
                part = 'code'
            a = art(law, part, num)
            a.setdefault('rid', r['RECORD_ID'].strip())
            title, body, extra = split_bn(r.get('BANGLA_TRANSLATION') or r.get('ORIGINAL_BANGLA_TRANSLATION') or '')
            put(a, 'title_bn', title)
            put(a, 'bn', body)
            for k, v in extra.items():
                put(a, k, v)
            put(a, 'simple', r.get('SIMPLE_BANGLA') or r.get('SIMPLE_BN'))
            put(a, 'village', r.get('GRAMEEN_BANGLA') or r.get('GRAMEEN_BN'))
            put(a, 'purpose', r.get('LEGAL_PURPOSE') or r.get('PURPOSE_BN'))
            put(a, 'example', r.get('PRACTICAL_EXAMPLE') or r.get('EXAMPLE_BN'))
            put(a, 'todo', r.get('TODO_BN') or r.get('ACTION_BN') or r.get('WHAT_TO_DO'))
            put(a, 'lhist', r.get('LEGAL_HISTORY'))
            rel = r.get('RELATED_ARTICLES') or ''
            put(a, 'related', re.findall(r'\b\d+(?:-\w+)?\b', rel.split('(')[0]))
            put(a, 'status', (r.get('TRANSLATION_STATUS') or r.get('EXPLANATION_STATUS') or r.get('STATUS') or '').strip())
            put(a, 'verify', (r.get('VERIFICATION_STATUS') or '').strip())
            add_src(a, 'TEAM ' + (r.get('TEAM_MARK') or '').strip() + ' ব্যাখ্যা')


# ---------- "ধারা N — শিরোনাম" translation txt files ----------
SEC = {'মূল ইতালিয়ান': 'it', 'বাংলা অনুবাদ': 'bn', 'সহজ ব্যাখ্যা': 'simple', 'ব্যাখ্যা': 'simple',
       'প্রবাসীদের জন্য উদাহরণ': 'example', 'বাস্তব উদাহরণ': 'example', 'উদাহরণ': 'example',
       'আপনার করণীয়': 'todo', 'করণীয়': 'todo', 'কী করবেন': 'todo', 'গ্রাম্য বাংলা': 'village', 'উদ্দেশ্য': 'purpose'}


def guess_urn(text):
    m = re.search(r'(D\.?\s?Lgs\.?|Decreto legislativo|R\.?D\.?|Legge|L\.)\s*(\d{1,2})\s+(\w+)\s+(\d{4}),?\s*n\.\s*(\d+)', text, re.I)
    months = 'gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre'.split()
    if m and m.group(3).lower() in months:
        kind = {'d': 'decreto.legislativo', 'r': 'regio.decreto', 'l': 'legge'}[m.group(1)[0].lower()]
        return f'urn:nir:stato:{kind}:{m.group(4)}-{months.index(m.group(3).lower()) + 1:02d}-{int(m.group(2)):02d};{m.group(5)}'
    m = re.search(r'D\.?Lgs[._\s]*(\d+)[-/](\d{4})', text)
    if m:
        for u in LAWS:
            if u.startswith('urn:nir:stato:decreto.legislativo:' + m.group(2)) and u.endswith(';' + m.group(1)):
                return u
    return None


def load_article_txt(path):
    txt = open(path, encoding='utf-8').read()
    head = txt[:1500]
    urn = guess_urn(head) or guess_urn(os.path.basename(path))
    if not urn:
        print('  skip (law not recognised):', path)
        return 0
    law = law_for(urn)
    hist = re.search(r'আইনের সংক্ষিপ্ত ইতিহাস\s*\n=+\n(.*?)\n=+', txt, re.S)
    if hist:
        items = [l.lstrip('-• ').strip() for l in hist.group(1).split('\n') if l.strip()]
        if items:
            law['history'] = items
    n = 0
    parts = re.split(r'\n=+\n(ধারা\s+[^\n]+)\n=+\n', txt)
    for i in range(1, len(parts), 2):
        h, body = parts[i], parts[i + 1]
        m = re.match(r'ধারা\s+([\w০-৯\-]+)\s*(?:—|–|-|।|:)?\s*(.*)$', h)
        if not m:
            continue
        num = m.group(1).translate(BN_DIG)
        title = m.group(2).strip()
        tit_it = ''
        mm = re.match(r'^(.*?)\s*\(([^()]*)\)\s*$', title)
        if mm and re.search(r'[a-zA-Z]', mm.group(2)):
            title, tit_it = mm.group(1).strip(), mm.group(2).strip()
        a = art(law, 'code', num)
        a['title_bn'] = title
        put(a, 'title_it', tit_it, True)
        cur, buf = None, {}
        for line in body.split('\n'):
            s = line.strip().rstrip(':').strip()
            if line.strip().endswith(':') and s in SEC:
                cur = SEC[s]
                buf.setdefault(cur, [])
                continue
            if cur:
                buf[cur].append(line)
        for k, v in buf.items():
            put(a, k, '\n'.join(v), True)
        a['status'] = 'draft_current'
        add_src(a, 'অনুবাদ থ্রেড: ' + os.path.basename(path))
        n += 1
    return n


# ---------- structured JSON from translation threads ----------
ALIAS = {'num': ['num', 'article', 'articolo', 'art', 'number'], 'title_it': ['title_it', 'rubrica', 'titolo'],
         'title_bn': ['title_bn', 'shironam'], 'it': ['it', 'original_it', 'text_it', 'testo'],
         'bn': ['bn', 'text_bn', 'bangla', 'translation_bn', 'bangla_translation', 'translation'],
         'simple': ['summary_bn', 'simple_bn', 'simple', 'shohoj_byakkha', 'explanation'],
         'detail': ['explanation_bn', 'detail_bn'],
         'example': ['examples_bn', 'example', 'example_bn', 'udahoron', 'practical_example'],
         'todo': ['what_to_do_bn', 'todo', 'action_bn', 'what_to_do', 'koroniyo', 'todo_bn', 'actions'],
         'applies': ['applies_to_bn'], 'against': ['case_against_you_bn'], 'bring': ['bring_case_bn'],
         'evidence': ['evidence_witness_bn'], 'amend': ['amendments_bn'], 'deadl': ['deadlines', 'deadlines_bn'],
         'check': ['text_bn_basis'], 'conseq': ['consequences_bn', 'deadlines_penalties_bn'],
         'village': ['village', 'grameen_bn'], 'purpose': ['problem_bn', 'purpose', 'purpose_bn'], 'status': ['status']}


def pick(d, field):
    for k in ALIAS[field]:
        v = d.get(k)
        if v:
            if isinstance(v, list):
                v = '\n'.join('• ' + str(x) for x in v) if field in ('todo', 'example', 'against', 'bring', 'evidence', 'deadl') else '\n'.join(map(str, v))
            return str(v)
    return ''


def load_json_file(path):
    try:
        if path.endswith('.jsonl'):
            d = [json.loads(l) for l in open(path, encoding='utf-8') if l.strip()]
        else:
            d = json.load(open(path, encoding='utf-8'))
    except Exception as e:
        print('  skip (bad json):', path, e)
        return 0
    law_info = d.get('law', {}) if isinstance(d, dict) else {}
    if isinstance(d, dict) and isinstance(law_info, str):
        law_info = {'urn': law_info}
    if isinstance(d, dict) and 'law_urn' in d and 'articles' not in d:
        law_info = {'urn': d['law_urn'], 'short_it': d.get('law_short', ''), 'name_bn': d.get('law_name_bn', '')}
    arts = d.get('articles') if isinstance(d, dict) and 'articles' in d else (d if isinstance(d, list) else [d])
    n = 0
    for x in arts:
        if not isinstance(x, dict):
            continue
        if isinstance(x.get('law'), str) and x['law'].startswith('urn:'):
            law_info = {'urn': x['law'], 'short_it': x.get('law_short', ''), 'name_bn': x.get('law_name_bn', '')}
        urn = x.get('law_urn') or law_info.get('urn') or law_info.get('law_urn') or guess_urn(
            (law_info.get('short_it') or '') + ' ' + os.path.basename(path)) or guess_urn(os.path.dirname(path))
        if not urn:
            continue
        law = law_for(urn, law_info.get('name_bn', ''))
        for k in ('name_bn', 'short_it', 'name_it'):
            if law_info.get(k) and law.get('order', 99) == 99:
                law[k] = law_info[k]
        if law_info.get('history'):
            law['history'] = law_info['history']
        num = pick(x, 'num').replace('Art.', '').replace('art.', '').strip().translate(BN_DIG)
        if not num or not (pick(x, 'bn')):
            continue
        part = part_of(str(x.get('eId', '')))
        a = art(law, part, num)
        if part == 'decree':
            ANNEX_LAWS.add(law['key'])
        for f in ('title_it', 'title_bn', 'it', 'bn', 'simple', 'detail', 'example', 'todo', 'village', 'purpose',
                  'applies', 'conseq', 'against', 'bring', 'evidence', 'amend', 'deadl', 'check'):
            put(a, f, pick(x, f), True)
        rel = [re.search(r'art\.?\s*([\w\-]+)', r).group(1) for r in x.get('related', [])
               if isinstance(r, str) and re.search(r'art\.?\s*[\w\-]+', r) and (law['short_it'] in r or 'art' == r[:3].lower())]
        rel += [r for r in x.get('related', []) if isinstance(r, str) and re.fullmatch(r'(?:(?:pre|all[234])-)?\d+(?:-\w+)?', r)]
        if rel:
            a['related'] = rel
        if isinstance(x.get('keywords_bn'), list):
            a['kw'] = ' '.join(str(y) for z in (x['keywords_bn'] + (x.get('keywords_it') or [])) for y in (z if isinstance(z, list) else [z]))
        a['status'] = 'draft_current'
        add_src(a, 'অনুবাদ থ্রেড: ' + os.path.relpath(path, ROOT))
        n += 1
    return n


def fill_from_source_it():
    for f in glob.glob(os.path.join(ROOT, 'encyclopedia', 'source_it', 'it_*.json')):
        num = re.search(r'it_(\d+)', f).group(1)
        urn = next((u for u in LAWS if u.endswith(';' + num) and 'decreto.legislativo' in u), None)
        if not urn:
            continue
        key = LAWS[urn]['key']
        src = json.load(open(f, encoding='utf-8'))
        LAWS[urn]['n_source'] = len(src)
        for k, v in src.items():
            a = ARTS.get((key, 'code', k))
            if a and not a.get('it'):
                t = v.get('text', '')
                put(a, 'it', t)
                put(a, 'title_it', v.get('title'))


SUFFIX = 'bis ter quater quinquies sexies septies octies novies nonies decies undecies duodecies terdecies quaterdecies quinquiesdecies'.split()


def nkey(n):
    m = re.match(r'(\d+)(.*)', n or '')
    if not m:
        return (10 ** 9, 0, n or '')
    w = re.search(r'[a-z]+', m.group(2).lower())
    return (int(m.group(1)), SUFFIX.index(w[0]) + 1 if w and w[0] in SUFFIX else 99 if w else 0, m.group(2))


CHUNK = 70  # এক টুকরোয় কয়টা ধারা


def pack(obj):
    raw = unicodedata.normalize('NFC', json.dumps(obj, ensure_ascii=False, separators=(',', ':')))
    return base64.b64encode(gzip.compress(raw.encode('utf-8'), 9, mtime=0)).decode()


def flag(a):
    """2 = ধারা এখন বাতিল, 1 = বাংলা অনুবাদ পুরোনো পাঠের, 0 = চলতি"""
    chk, it, simple = a.get('check') or '', (a.get('it') or '').strip(), a.get('simple') or ''
    if (re.search(r'ধারাটি এখন বাতিল|অবৈধ ঘোষণা|বাস্তবে আর খাটে না', chk) or re.match(r'(এখন )?বাতিল ধারা', simple)
            or (len(it) < 400 and re.match(r'[\s(]*(ARTICOLO|PROVVEDIMENTO)\s+(ABROGATO|SOPPRESSO)', it))):
        return 2
    if a['status'] != 'draft_current' or re.search(r'মূল \(প্রথম\) পাঠের|পুরোনো মূল পাঠের', chk):
        return 1
    return 0


def fonts_css():
    rng = {'bengali': 'U+0951-0952,U+0964-0965,U+0980-09FE,U+1CD0-1CFA,U+200C-200D,U+20B9,U+25CC,U+A8F1',
           'latin': 'U+0000-00FF,U+0131,U+0152-0153,U+02BB-02DC,U+2000-200B,U+200E-206F,U+20AC,U+2122,U+2191-2193,U+2212'}
    fam = {'hind-siliguri': 'Hind Siliguri', 'anek-bangla': 'Anek Bangla', 'noto-serif': 'Noto Serif'}
    out = []
    for f in sorted(glob.glob(os.path.join(HERE, 'fonts', '*.woff2'))):
        n, sub, w = re.match(r'(.+)-(bengali|latin)-(\d+)-normal', os.path.basename(f)).groups()
        b = base64.b64encode(open(f, 'rb').read()).decode()
        out.append(f'@font-face{{font-family:"{fam[n]}";font-weight:{w};font-display:swap;'
                   f'src:url(data:font/woff2;base64,{b}) format("woff2");unicode-range:{rng[sub]}}}')
    return '\n'.join(out)


PUB_URL = 'https://mony3d.github.io/ainkosh/'
PUB_DESC = 'ইতালির আইন সহজ বাংলায়: ধারার অনুবাদ, ব্যাখ্যা, কী করবেন, সময়সীমা ও উদাহরণ। প্রবাসী বাংলাদেশিদের জন্য। তৈরি করেছেন ফয়সাল জামান মনি।'


def write_github(tpl, packed):
    """github/ : GitHub Pages-এর সংস্করণ (github_static/ + index.html + data/), অফলাইন সাপোর্টসহ"""
    gh = os.path.join(HERE, 'github')
    shutil.copytree(os.path.join(HERE, 'github_static'), gh, dirs_exist_ok=True)
    os.makedirs(os.path.join(gh, 'data'), exist_ok=True)
    for f in glob.glob(os.path.join(gh, 'data', '*.txt')):
        os.remove(f)
    for i, c in enumerate(packed):
        open(os.path.join(gh, 'data', f'{i}.txt'), 'w').write(c)
    title = 'ইতালি প্রবাসীদের আইনি বিশ্বকোষ'
    head = f"""<meta name="description" content="{PUB_DESC}"><meta name="author" content="ফয়সাল জামান মনি"><meta name="theme-color" content="#003f30">
<link rel="canonical" href="{PUB_URL}"><link rel="manifest" href="manifest.webmanifest"><link rel="icon" href="icons/192.png"><link rel="apple-touch-icon" href="icons/180.png">
<meta property="og:type" content="website"><meta property="og:title" content="{title}"><meta property="og:description" content="{PUB_DESC}"><meta property="og:url" content="{PUB_URL}"><meta property="og:image" content="{PUB_URL}icons/og.png"><meta name="twitter:card" content="summary_large_image">
<script>window.AK_PUB=1</script>"""
    page = re.sub(r'<meta name="claude:search"[^>]*>\n', '', tpl.replace('<!--CHUNKS-->\n', '').replace('<!--PUBHEAD-->', head))
    open(os.path.join(gh, 'index.html'), 'w', encoding='utf-8').write(page)


def write_app(data):
    laws, arts = data['laws'], data['articles']
    li = {l['key']: i for i, l in enumerate(laws)}
    drop = {'src', 'kw', 'status', 'law', 'part'}
    rows, chunks, cur, law = [], [], [], None
    for a in arts:
        if len(cur) >= CHUNK or (cur and a['law'] != law and len(cur) > 25):
            chunks.append(cur)
            cur = []
        law = a['law']
        cur.append({k: v for k, v in a.items() if k not in drop and v} | {'law': law, 'part': a['part']})
        if a.get('related'):
            cur[-1]['related'] = [str(r).lstrip('_') for r in a['related']]
        rows.append([a['id'], li[law], PARTS.index(a['part']), a['num'], a.get('title_bn', ''), a.get('title_it', ''),
                     a.get('kw', ''), a.get('simple', ''), flag(a), len(chunks)])
    chunks.append(cur)
    with multiprocessing.Pool(min(4, os.cpu_count() or 1)) as pool:
        packed = pool.map(pack, chunks, 4)
    mb = round(sum(map(len, packed)) / 1e6 + 3)
    idx = pack({'built': data['built'], 'laws': laws, 'rows': rows, 'glossary': data['glossary'], 'nc': len(chunks), 'mb': mb,
                'h': [hashlib.sha1(c.encode()).hexdigest()[:10] for c in packed]})
    tpl = open(os.path.join(HERE, 'template.html'), encoding='utf-8').read()
    tpl = tpl.replace('__FONTS__', fonts_css()).replace('__IDX_B64__', idx)
    web = os.path.join(HERE, 'web')
    os.makedirs(os.path.join(web, 'data'), exist_ok=True)
    open(os.path.join(web, 'index.html'), 'w', encoding='utf-8').write(tpl.replace('<!--CHUNKS-->\n', '').replace('<!--PUBHEAD-->\n', ''))
    for i, c in enumerate(packed):
        open(os.path.join(web, 'data', f'{i}.txt'), 'w').write(c)
    write_github(tpl, packed)
    one = tpl.replace('<!--PUBHEAD-->\n', '').replace('<!--CHUNKS-->', '\n'.join(
        f'<script id="c{i}" type="application/octet-stream">{c}</script>' for i, c in enumerate(packed)))
    open(os.path.join(HERE, 'index.html'), 'w', encoding='utf-8').write(one)
    print(f'chunks={len(chunks)} web_index={len(tpl)/1e6:.2f}MB flags={[sum(r[8] == f for r in rows) for f in (0, 1, 2)]}')
    return len(one) / 1e6


TERM_FIX = [('কুয়েরেলা', 'কেরেলা'), ('কন্তুমাচে', 'কোন্তুমাচে'), ('রিকর্সো', 'রিকোর্সো'), ('দেনুনচা', 'দেনুন্‌চা'), ('শান্তি বিচারক', 'শান্তি-বিচারক'),
            ('বসবাসের অনুমতি (permesso', 'বসবাসের অনুমতিপত্র (permesso'), ('থাকার অনুমতি (permesso', 'বসবাসের অনুমতিপত্র (permesso'),
            ('থাকার অনুমতিপত্র', 'বসবাসের অনুমতিপত্র')]
OLD_TR = re.compile(r'(?:পুরোনো|পুরনো|পুরানো|আগের) (?:বাংলা )?অনুবাদ|অনুবাদটা? [^।\n]{0,25}(?:পুরোনো|পুরনো|সেই) [^।\n]{0,6}পাঠের|অনুবাদটা? [০-৯]+ সালের')


def drop_old_note(t):
    """নতুন করে অনুবাদ করা ধারায় "বাংলা অনুবাদটা পুরোনো পাঠের" জাতীয় কথা সরায়; সাথে পুরোনো আইনের খবর থাকলে সেটুকু রাখে"""
    out = []
    for line in t.split('\n'):
        keep = []
        for snt in re.findall(r'[^।]*।?', line):
            if not snt or not OLD_TR.search(snt):
                keep.append(snt)
                continue
            m = re.search(r'(?:;|,|—)\s*(?:তাই )?(?:সেখানে|তখন)\s*(.+)$', snt)
            if m:
                y = re.search(r'[০-৯]{4} সালের', snt)
                lead = re.match(r'\s*(?:•\s*)?(?:সতর্কতা|সাবধান)?\s*[:—]?\s*', snt)[0]
                keep.append(lead + (y[0] + ' ' if y else '') + 'পুরোনো আইনে ' + m[1].strip())
            elif snt.strip().endswith(':'):
                keep.append('আগের আইন থেকে কী বদলেছে:')
        x = ''.join(keep)
        if x.strip() and x.strip() not in ('•',) or not line.strip():
            out.append(x.rstrip())
    return '\n'.join(out).strip()


def polish(arts):
    same = json.load(open(os.path.join(ROOT, 'translations', '_baki_2027', 'src', 'same_text.json')))
    for a in arts:
        it, ti = (a.get('it') or '').strip(), a.get('title_it') or ''
        if len(it) < 15 and len(ti) > 300:  # Normattiva-তে পাঠটা শিরোনামের ঘরে ঢুকে গেছে
            m = re.match(r'[\s(]*((?:Norme in materia di competenza)|(?:Norma transitoria))[).\s]*(.*)$', ti, re.S)
            if m:
                a['title_it'], a['it'] = m[1], re.sub(r'\)+\s*$', '', m[2]).strip()
                a['bn'] = re.sub(r'^\[Normattiva-তে এই ধারার পাঠ[^\]]*\]\s*', '', a['bn'])
                for f in ('detail',):
                    a[f] = re.sub(r'^এটা কী: Normattiva-তে এই ধারার আসল লেখা ভুল করে শিরোনামের ঘরে ঢুকে গেছে; বিষয়টা হলো', 'এটা কী: বিষয়টা হলো', a.get(f) or '')
        chk = a.get('check') or ''
        if flag(a) == 1 and a['part'] == 'code' and a['num'] in same.get(a['law'], ()):  # পুরোনো আর চালু ইতালিয়ান পাঠ শব্দে শব্দে এক
            a['check'] = chk = 'বাংলা অনুবাদ বর্তমানে চালু পাঠের সাথে মেলে (মূল পাঠ বদলায়নি)।'
        now = chk.startswith('বাংলা অনুবাদ বর্তমানে চালু পাঠের')
        for f, v in list(a.items()):
            if not isinstance(v, str) or f in ('it', 'title_it', 'id', 'num', 'law', 'check'):
                continue
            for x, y in TERM_FIX:
                v = v.replace(x, y)
            if now and f in ('simple', 'detail', 'example', 'amend', 'todo', 'against', 'bring', 'evidence', 'conseq') and OLD_TR.search(v):
                v = drop_old_note(v)
            a[f] = v
    sys.path.insert(0, HERE)  # python3 -I স্ক্রিপ্টের ফোল্ডার ধরে না
    import topic_guides
    print('বিষয়ভিত্তিক পথ বসেছে:', topic_guides.fill(arts))


def main():
    load_record_files()
    tr = os.path.join(ROOT, 'translations')
    for f in sorted(f for f in glob.glob(os.path.join(tr, '**', '*.txt'), recursive=True) if not re.search(r'_batches|_input|/MASTER/|/review/', f)):
        print('txt', os.path.basename(f), load_article_txt(f))
    js = sorted(glob.glob(os.path.join(tr, '**', 'json', '*.json'), recursive=True) +
                [f for f in glob.glob(os.path.join(tr, '**', '*.jsonl'), recursive=True)
                 if not re.search(r'_batches|_input|/MASTER/|/review/', f)] +
                glob.glob(os.path.join(ROOT, 'encyclopedia', 'laws', '*.json')))
    for f in js:
        print('json', os.path.relpath(f, ROOT), load_json_file(f))
    fill_from_source_it()

    # laws the user asked to leave out of the app (translation files are kept)
    EXCLUDED_LAWS = {'dlgs-2010-66'}
    arts = [a for a in ARTS.values() if a.get('bn') and a['law'] not in EXCLUDED_LAWS]
    seen = set()
    for a in arts:
        if a['part'] == 'decree' and a['law'] not in ANNEX_LAWS:
            a['part'] = 'code'
            a['id'] = a['law'] + '-' + slug(a['num'])
        if a['id'] in seen:
            a['id'] += '-2'
            a['dup'] = 1
        seen.add(a['id'])
    # a sample record without Italian text duplicates an article of a full translation: keep the translation
    full = {(a['law'], a['num']) for a in arts if a.get('status') == 'draft_current'}
    arts = [a for a in arts if not (a.get('status') != 'draft_current' and not a.get('it') and (a['law'], a['num']) in full)]
    # a sample record turned from 'decree' to 'code' can collide with the full translation: keep the translation
    cur = {a['id'] for a in arts if a.get('status') == 'draft_current'}
    arts = [a for a in arts if not (a.get('status') != 'draft_current' and a['id'] + '-2' in cur)]
    for a in arts:
        if a.pop('dup', 0) and a['id'].endswith('-2') and a.get('status') == 'draft_current' and a['id'][:-2] not in {b['id'] for b in arts}:
            a['id'] = a['id'][:-2]
        if not a.get('title_bn') and a.get('title_it'):
            ls = a['bn'].split('\n')
            if len(ls) > 1 and len(ls[0]) < 90:
                a['title_bn'], a['bn'] = ls[0].strip().strip('।').strip(), '\n'.join(ls[1:]).strip()
    for a in arts:
        a.setdefault('status', '')
        if a['status'] in ('historical_translation_draft',):
            a['status'] = 'historical'
        elif a['status'] in ('COMPLETE',):
            a['status'] = 'complete'
        elif a['status'] != 'draft_current':
            a['status'] = 'draft'
        a.pop('rid', None)
    polish(arts)
    order = {l['key']: (l.get('order', 99), l['key']) for l in LAWS.values()}
    arts.sort(key=lambda a: (order[a['law']], PART_ORDER.index(a['part']), nkey(a['num'])))
    counts = {}
    for a in arts:
        c = counts.setdefault(a['law'], {'n': 0, 'x': 0})
        c['n'] += 1
        c['x'] += 1 if (a.get('simple') or a.get('example')) else 0
    laws = []
    for l in sorted(LAWS.values(), key=lambda l: (l.get('order', 99), l['key'])):
        if l['key'] in EXCLUDED_LAWS:
            continue
        c = counts.get(l['key'], {'n': 0, 'x': 0})
        if c['n'] == 0 and l.get('order', 99) > 10 and not l.get('n_source'):
            continue
        laws.append({k: l.get(k) for k in ('key', 'urn', 'short_it', 'name_it', 'name_bn', 'topic', 'relevance',
                                           'history', 'todo', 'n_source')} | {'n': c['n'], 'nx': c['x']})
    gl = []
    gp = os.path.join(tr, 'poribhasha_glossary.json')
    if os.path.exists(gp):
        gl = json.load(open(gp, encoding='utf-8')).get('terms', [])
    from datetime import date
    data = {'built': date.today().isoformat(), 'laws': laws, 'articles': arts, 'glossary': gl}
    raw = json.dumps(data, ensure_ascii=False, separators=(',', ':'))
    open(os.path.join(HERE, 'data.json'), 'w', encoding='utf-8').write(raw)
    size = write_app(data)
    print(f'articles={len(arts)} laws={len(laws)} glossary={len(gl)} json={len(raw)/1e6:.1f}MB offline={size:.1f}MB')
    for l in laws:
        print(' ', l['key'], l['n'], l['nx'])


if __name__ == '__main__':
    if '--pack' in sys.argv:  # শুধু নকশা বদলালে: আগের data.json থেকেই অ্যাপ বানায়
        write_app(json.load(open(os.path.join(HERE, 'data.json'), encoding='utf-8')))
    else:
        main()
