import sys,base64,os
path,d=sys.argv[1],sys.argv[2]
names=sys.argv[3].split(',')
s=open(path,encoding='utf-8').read()
k='<script>window.ASSETDATA={';assert s.count(k)==1
add=''.join('"lieu_%s.jpg": "%s", '%(n,base64.b64encode(open(os.path.join(d,'lieu_'+n+'.jpg'),'rb').read()).decode()) for n in names)
s=s.replace(k,k+add)
open(path,'w',encoding='utf-8').write(s);print(len(s))
