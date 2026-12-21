import sys
path=sys.argv[1]; s=open(path,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
if 'VUE DE FACE (2026-12)' in s: print('déjà'); sys.exit()
rep("{const _fit=fit;fit=function(){if(S.decor==='lieu'&&S.facade&&!box.isEmpty()){facCam();return}return _fit.apply(this,arguments)}}",
r"""{const _fit=fit;fit=function(mode){if(S.decor==='lieu'&&S.facade&&!box.isEmpty()){facCam();return}
  /* VUE DE FACE (2026-12) : dans un lieu réel ou sur photo, l'enseigne est toujours présentée de face */
  if((S.decor==='lieu'||S.decor==='photo')&&mode!==1)mode='front';return _fit.call(this,mode)}}
function faceView(){if(ctl.autoRotate){ctl.autoRotate=false;const r=$('vRot');if(r)r.setAttribute('aria-pressed','false')}fit('front')}
$('lieux').addEventListener('click',e=>{const b=e.target.closest('button');if(b&&(b.dataset.l||b.dataset.f))setTimeout(faceView,90)});
$('decor').addEventListener('click',e=>{if(e.target.closest('button'))setTimeout(faceView,90)});
{const _st3=stage;stage=function(){const r=_st3.apply(this,arguments);const lim=(S.decor==='lieu'||S.decor==='photo')?Math.PI*.25:Infinity;ctl.minAzimuthAngle=-lim;ctl.maxAzimuthAngle=lim;return r}}
{const _al=applyLogo;applyLogo=async function(){const r=await _al.apply(this,arguments);setTimeout(faceView,120);return r}}""")
open(path,'w',encoding='utf-8').write(s);print('ok fixes20')
