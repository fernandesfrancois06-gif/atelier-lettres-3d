import sys
path=sys.argv[1]; s=open(path,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
if 'BARRE COMPACTE (2026-12)' in s: print('déjà'); sys.exit()
CSS="""
/* BARRE COMPACTE (2026-12) : une seule ligne de boutons sur ordinateur, la 3D reste visible */
@media (min-width:701px){.vt{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;gap:5px;padding-bottom:2px}.vt::-webkit-scrollbar{display:none}.vt button,.vt .vbtn,.vt .vx{flex:none;min-height:30px;padding:0 9px;font-size:12px;white-space:nowrap}.vt .sp{display:none}}
.vt>*{order:5}.vt>#vClientLbl,.vt>#vClientX,.vt>#vLogoLbl,.vt>#vLogoX{order:1}.vt>#vRender{order:2}.vt>#vMont{order:3}.vt>#vPresent{order:4}
@media (min-width:701px){.vt{-webkit-mask-image:linear-gradient(90deg,#000 calc(100% - 40px),transparent);mask-image:linear-gradient(90deg,#000 calc(100% - 40px),transparent);padding-right:30px}}
#placePad button[aria-pressed=true]:hover{color:#fff}
@media (max-height:760px){#placePad{padding:5px;bottom:46px}#placePad>b,#placePad>small,#placePad>div>b:only-child{display:none}#placePad button{min-height:30px;font-size:12px;padding:0 7px}}
@media (min-width:701px) and (max-height:760px){.vt button,.vt .vbtn{min-height:28px;padding:0 8px;font-size:11.5px}#dims span{font-size:11px;padding:3px 7px}}
"""
i=s.find("/* MONTAGE PHOTO (2026-12) */")
s=s[:i]+CSS+s[i:]
JS=r"""
document.querySelector('.vt').addEventListener('wheel',e=>{const t=e.currentTarget;if(t.scrollWidth>t.clientWidth&&Math.abs(e.deltaY)>Math.abs(e.deltaX)){t.scrollLeft+=e.deltaY;e.preventDefault()}},{passive:false});
/* ancien décor « façade brique » remplacé par la vraie façade 3D */
function upgradeBrique(){if(S.decor!=='brique')return false;const id=S.night?'f_nuit':'f_brique',f=FAC.find(x=>x[0]===id);S.decor='lieu';S.facade=id;S.lieu=f[3];S.lieuRot=(LIEUX.find(l=>l[0]===f[3])||[])[5]||0;S.lx=S.lz=0;S.ly=S.base==='mural'?-1:0;facKey='';return true}
{const _st2=stage;stage=function(){const up=upgradeBrique();const r=_st2.apply(this,arguments);if(up){if(typeof ui==='function')try{ui()}catch(e){}setTimeout(()=>{if(S.decor==='lieu'&&S.facade)facCam()},60)}return r}}
"""
rep("$('vMont').onclick=openMont;", "$('vMont').onclick=openMont;"+JS)
open(path,'w',encoding='utf-8').write(s);print('ok fixes19')
