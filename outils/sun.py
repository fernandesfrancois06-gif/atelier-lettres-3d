import sys,os,json
import numpy as np
from PIL import Image
d=sys.argv[1];names=sys.argv[2].split(',')
out={}
for n in names:
    a=np.asarray(Image.open(os.path.join(d,'lieu_'+n+'.jpg')).convert('RGB').resize((256,128)),dtype=np.float32)/255
    L=(.2126*a[...,0]+.7152*a[...,1]+.0722*a[...,2])
    up=L[:58]  # au-dessus de l'horizon (élévation > ~8°)
    thr=np.quantile(up,.997);ys,xs=np.nonzero(up>=thr)
    w=up[ys,xs]
    # moyenne circulaire de l'azimut
    ang=(xs+.5)/256*2*np.pi;u=(np.arctan2((np.sin(ang)*w).sum(),(np.cos(ang)*w).sum())%(2*np.pi))/(2*np.pi)
    v=float(((ys+.5)/128*w).sum()/w.sum())
    k=float(up[ys,xs].mean()/max(np.median(L),1e-3))
    out[n]=[round(float(u),3),round(v,3),round(k,2),round(float(L.mean()),3)]
print(json.dumps(out))
