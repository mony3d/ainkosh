import re,json,sys,collections
def parse(path, textkey):
    recs=[];cur=None;key=None
    for line in open(path,encoding='utf-8'):
        l=line.rstrip('\n')
        if l.strip() in('RECORD START','===== RECORD START ====='): cur={};key=None;continue
        if l.strip() in('RECORD END','===== RECORD END ====='):
            if cur is not None: recs.append(cur)
            cur=None;continue
        if cur is None: continue
        m=re.match(r'^([A-Z_]+):\s?(.*)$',l)
        if m and (key is None or m.group(1) in ('RECORD_ID','LAW','ARTICOLO','TITLE_IT','SOURCE_SHA256','TRANSLATION_STATUS','BANGLA_TRANSLATION','ORIGINAL_TEXT_IT','TEAM_MARK','RECOVERED_FROM','TEAM','COMMA','LETTERA','ORIGINAL_BANGLA_TRANSLATION','SIMPLE_BANGLA','GRAMEEN_BANGLA','LEGAL_PURPOSE','LEGAL_HISTORY','PREVIOUS_ARTICLE','NEXT_ARTICLE','RELATED_ARTICLES','PRACTICAL_EXAMPLE','SOURCE_REFERENCE','VERIFICATION_STATUS') ):
            key=m.group(1); cur[key]=m.group(2); continue
        if key: cur[key]+='\n'+l
    return recs
