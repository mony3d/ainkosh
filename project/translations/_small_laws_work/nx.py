import json,sys
d=json.load(open('/mnt/project-files/translations/D.Lgs_66-2010_Samorik_Ain/_input/in.json'));k=list(d)
i=k.index(sys.argv[1]); n=int(sys.argv[2])
print(','.join(k[i:i+n]))
