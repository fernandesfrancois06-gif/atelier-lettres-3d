import sys
path=sys.argv[1]; s=open(path,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
if 'FACADE AUTO (2026-12)' in s: print('déjà'); sys.exit()
rep("free[i].decor='lieu';free[i].lieu=id;","free[i].decor='lieu';free[i].facade='';free[i].lieu=id;")
rep("free.forEach(v=>{if(v.lieu===id){v.decor='studio';delete v.lieu}})})}}",
"""free.forEach(v=>{if(v.lieu===id){v.decor='studio';delete v.lieu}})})}}
    /* FACADE AUTO (2026-12) : les enseignes murales sont montrées sur une vraie façade 3D */
    {const fz=facFor(raw),mur=NV.filter(v=>v.base==='mural');mur.forEach((v,i)=>{const hx=String(v.face||'#fff').replace('#',''),lum=hx.length>=6?(parseInt(hx.slice(0,2),16)*.3+parseInt(hx.slice(2,4),16)*.59+parseInt(hx.slice(4,6),16)*.11)/255:1,dark=lum<.3&&!/or_feuille|miroir|metal/.test(v.finish||'');let cand=fz.filter(id=>!dark||!/f_noir|f_nuit/.test(id));if(!cand.length)cand=['f_enduit','f_pierre'];const f=FAC.find(x=>x[0]===cand[(i+seed)%cand.length]);if(!f)return;v.decor='lieu';v.facade=f[0];v.lieu=f[3];v.lieuRot=(LIEUX.find(l=>l[0]===f[3])||[])[5]||0;v.lx=v.lz=0;v.ly=-1});
     const need=[...new Set(mur.map(v=>v.lieu).filter(Boolean))];await Promise.all([...new Set(mur.map(v=>v.facade&&FAC.find(x=>x[0]===v.facade)[4]).filter(Boolean))].map(id=>new Promise(res=>{const t=facInt(id),t0=Date.now();(function w(){if(t.image||Date.now()-t0>15000)return res();setTimeout(w,100)})()})));if(need.length){const ok=await Promise.all(need.map(lieuReady));need.forEach((id,k)=>{if(!ok[k])mur.forEach(v=>{if(v.lieu===id){v.decor='brique';v.facade='';delete v.lieu;v.ly=0}})})}}""")
rep("function facadeSync(){const f=S.decor==='lieu'&&S.facade&&FAC.find(x=>x[0]===S.facade);",
"""function facFor(raw){const t=raw.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase();
  if(/restaurant|bar\\b|cafe|brasserie|boulangerie|patisserie|pizz|traiteur|bistro/.test(t))return['f_brique','f_bois','f_nuit','f_pierre'];
  if(/entreprise|bureau|agence|siege|cabinet|banque|assurance|immobili|notaire|avocat/.test(t))return['f_beton','f_noir','f_pierre','f_enduit'];
  if(/boutique|magasin|commerce|vitrine|pharmacie|coiff|opticien|mode|beaute|institut|fleur/.test(t))return['f_noir','f_enduit','f_blanc','f_pierre'];
  return['f_noir','f_enduit','f_brique','f_beton']}
function facadeSync(){const f=S.decor==='lieu'&&S.facade&&FAC.find(x=>x[0]===S.facade);if(f&&S.ly<0&&!box.isEmpty()){S.ly=Math.max(0,Math.round(300-box.min.y))}""")
rep("{const _st=stage;stage=function(){","{const _fit=fit;fit=function(){if(S.decor==='lieu'&&S.facade&&!box.isEmpty()){facCam();return}return _fit.apply(this,arguments)}}\n{const _st=stage;stage=function(){")
rep("[/feuille d'?or|dorure|dore a la feuille/,'or_feuille']","[/feuille d['’ ]?or|dorure|dore a la feuille|doree? a la feuille/,'or_feuille']")
open(path,'w',encoding='utf-8').write(s);print('ok fixes17')
