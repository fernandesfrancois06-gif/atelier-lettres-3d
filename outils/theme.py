import sys
p,css=sys.argv[1],open(sys.argv[2],encoding='utf-8').read()
s=open(p,encoding='utf-8').read()
i=s.find('\n</style>');assert i>0 and i<200000
if '/* ===== Thème « pro & simple »' in s: raise SystemExit('déjà appliqué')
s=s[:i]+'\n'+css+s[i:]
# couleur de la barre navigateur
s=s.replace('content="#1240e0"','content="#ffffff"')
open(p,'w',encoding='utf-8').write(s);print('ok')
