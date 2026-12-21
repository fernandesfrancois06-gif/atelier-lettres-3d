import sys
p,css=sys.argv[1],open(sys.argv[2],encoding='utf-8').read()
s=open(p,encoding='utf-8').read()
k='/* ===== Thème « pro & simple »'
i=s.find(k);assert i>0
j=s.find('\n</style>',i);assert j>0
if '/* ===== Couleurs pro (2026-12)' in s: raise SystemExit('déjà')
s=s[:j]+'\n'+css+s[j:]
open(p,'w',encoding='utf-8').write(s);print('ok color')
