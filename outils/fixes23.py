import sys,json,base64,os
path=sys.argv[1]; s=open(path,encoding='utf-8').read()
if 'DECORS 2026-12-B' in s: print('déjà'); sys.exit()
def rep(a,b):
    global s; assert s.count(a)==1,(a[:60],s.count(a)); s=s.replace(a,b)
ROT=json.load(open('/root/ph/scripts/rot5.json')) if os.path.exists('/root/ph/scripts/rot5.json') else {}
sun=json.load(open('/root/ph/scripts/sun5.json')) if os.path.exists('/root/ph/scripts/sun5.json') else json.load(open('/root/ph/scripts/sun5.json'))
rows=[l.strip().split('|') for l in open('/root/ph/scripts/new_lieux2.txt',encoding='utf-8') if l.strip()]
rep("const LCAT=[['b','Boutiques & restos'],","/* DECORS 2026-12-B */const LCAT=[['g','Grands halls & salons'],['b','Boutiques & restos'],")
rep("['w','Entrepôts & ateliers'],","['w','Entrepôts & ateliers'],['m','Murs bruts & chantiers'],")
new=[[n,lab,k,sun[n][0],sun[n][1],ROT.get(n,0),c] for n,lab,k,c in rows]
i=s.find('const LIEUX=[');j=s.find('];',i)
s=s[:j]+','+json.dumps(new,ensure_ascii=False)[1:-1]+s[j:]
th={n:'data:image/jpeg;base64,'+base64.b64encode(open(f'/root/ph/out5/th_{n}.jpg','rb').read()).decode() for n,*_ in rows}
i=s.find('const LIEUTH={');j=s.find('};',i)
s=s[:j]+','+json.dumps(th)[1:-1]+s[j:]
open(path,'w',encoding='utf-8').write(s);print('ok fixes23',len(new))
