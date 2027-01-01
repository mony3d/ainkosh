import sys,json,re
import xml.etree.ElementTree as ET
NS='{http://docs.oasis-open.org/legaldocml/ns/akn/3.0}'
def main(path,out):
    root=ET.parse(path).getroot()
    res={}
    for d in root.iter(NS+'doc'):
        name=d.get('name','')
        mb=d.find(NS+'mainBody')
        if mb is None: continue
        t=''.join(mb.itertext())
        t=re.sub(r'[ \t]+',' ',t); t=re.sub(r'\n\s*\n+','\n',t).strip()
        res[name]=t
    json.dump(res,open(out,'w'),ensure_ascii=False,indent=0)
    print(len(res))
main(sys.argv[1],sys.argv[2])
