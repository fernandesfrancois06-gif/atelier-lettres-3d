import sys,re
path,pdfdir=sys.argv[1],sys.argv[2]
s=open(path,encoding='utf-8').read()
def rep(old,new,count=1):
    global s
    n=s.count(old);assert n==count,(old[:70],n);s=s.replace(old,new)
# ---------- 1. suppression fiable + annulation
m=re.search(r"delBtn\.onclick=async\(\)=>\{if\(!J\)return;if\(Date\.now\(\)-delArm>4000\).*?home\(\)\};",s,re.S);assert m
s=s[:m.start()]+r"""delBtn.onclick=async()=>{if(!J)return;
  if(!delBtn.dataset.arm){delBtn.dataset.arm='1';delBtn.textContent='Confirmer : supprimer définitivement';delBtn.classList.add('danger');clearTimeout(delBtn.t);delBtn.t=setTimeout(()=>{delete delBtn.dataset.arm;delBtn.textContent='Supprimer ce dossier';delBtn.classList.remove('danger')},8000);return}
  delete delBtn.dataset.arm;clearTimeout(delBtn.t);delBtn.classList.remove('danger');delBtn.textContent='Supprimer ce dossier';
  clearTimeout(markDirty.t);const gone=JSON.parse(JSON.stringify(Object.assign({},J,{s:S})));J=null;dirty=false;
  try{await DB.del(gone.id)}catch(err){}
  jobs=jobs.filter(x=>x.id!==gone.id);home();
  undoBar('Dossier « '+(gone.client||gone.ref||'sans nom')+' » supprimé',async()=>{try{await DB.put(gone)}catch(err){}jobs.push(gone);home();toast('Dossier restauré')})};"""+s[m.end():]
# ---------- 2. retour : bouton visible + bouton « précédent » du navigateur / iPhone
rep('<span id="jobName"></span>','<button class="tb" id="nBack" hidden>← Dossiers</button><span id="jobName"></span>')
rep("if(!ed)$('jobName').textContent=''}","if(!ed)$('jobName').textContent='';$('nBack').hidden=!ed;if(ed&&history.state!=='ed')history.pushState('ed','');if(!ed&&history.state==='ed')history.replaceState(null,'')}")
# ---------- 3. logo JPG / PNG / PDF
rep('id="logoFile" accept=".svg,image/svg+xml,image/png,image/jpeg"','id="logoFile" accept=".svg,image/svg+xml,image/png,image/jpeg,.jpg,.jpeg,.png,.pdf,application/pdf"')
m=re.search(r"async function traceImage\(f\)\{.*?return new XMLSerializer\(\)\.serializeToString\(doc\)\}",s,re.S);assert m
s=s[:m.start()]+r"""async function logoCanvas(f){const isPdf=/pdf/.test(f.type)||/\.pdf$/i.test(f.name);const MAX=1100;
  if(isPdf){if(!window.pdfjsLib)throw new Error('pdf');const pdf=await pdfjsLib.getDocument({data:new Uint8Array(await f.arrayBuffer()),isEvalSupported:false}).promise;const pg=await pdf.getPage(1);const v0=pg.getViewport({scale:1});const sc=Math.min(6,MAX/Math.max(v0.width,v0.height));const v=pg.getViewport({scale:sc});
    const c=document.createElement('canvas');c.width=Math.ceil(v.width);c.height=Math.ceil(v.height);const g=c.getContext('2d');g.fillStyle='#fff';g.fillRect(0,0,c.width,c.height);await pg.render({canvasContext:g,viewport:v,background:'#ffffff'}).promise;return c}
  const img=new Image();img.src=URL.createObjectURL(f);await img.decode();const k=Math.min(1.6,MAX/Math.max(img.width,img.height));const c=document.createElement('canvas');c.width=Math.max(8,img.width*k|0);c.height=Math.max(8,img.height*k|0);const g=c.getContext('2d');g.fillStyle='#fff';g.fillRect(0,0,c.width,c.height);g.imageSmoothingQuality='high';g.drawImage(img,0,0,c.width,c.height);return c}
async function traceImage(f){const c=await logoCanvas(f);const g=c.getContext('2d');const id=g.getImageData(0,0,c.width,c.height),d=id.data,W=c.width,H=c.height;
  // couleur du fond = médiane des bords
  const rs=[],gs=[],bs=[];const push=i=>{rs.push(d[i]);gs.push(d[i+1]);bs.push(d[i+2])};for(let x=0;x<W;x+=2){push(x*4);push(((H-1)*W+x)*4)}for(let y=0;y<H;y+=2){push(y*W*4);push((y*W+W-1)*4)}
  const med=a=>a.sort((p,q)=>p-q)[a.length>>1];const bg=[med(rs),med(gs),med(bs)];
  // nettoyage : tout ce qui ressemble au fond devient blanc pur (supprime le bruit JPEG)
  let ink=0;for(let i=0;i<d.length;i+=4){const dd=Math.hypot(d[i]-bg[0],d[i+1]-bg[1],d[i+2]-bg[2]);if(dd<70){d[i]=d[i+1]=d[i+2]=255}else ink++}
  if(ink<W*H*.002)throw new Error('vide');
  const bgW=[255,255,255];
  const svg=ImageTracer.imagedataToSVG(id,{numberofcolors:5,colorsampling:2,mincolorratio:.01,ltres:.6,qtres:.6,pathomit:Math.max(12,(W*H)/40000|0),rightangleenhance:true,blurradius:0,strokewidth:0,linefilter:true,roundcoords:2,viewbox:true,desc:false});
  const doc=new DOMParser().parseFromString(svg,'image/svg+xml');doc.querySelectorAll('path').forEach(p=>{const m=(p.getAttribute('fill')||'').match(/\d+/g);const op=+(p.getAttribute('opacity')||p.getAttribute('fill-opacity')||1);if(!m||op<.5){p.remove();return}const dd=Math.hypot(m[0]-bgW[0],m[1]-bgW[1],m[2]-bgW[2]);if(dd<60)p.remove()});
  return new XMLSerializer().serializeToString(doc)}"""+s[m.end():]
m=re.search(r"\$\('logoFile'\)\.addEventListener\('change',async e=>\{const f=e\.target\.files\[0\];e\.target\.value='';if\(!f\)return;let t;.*?catch\(err\)\{toast\(\"Ce SVG ne contient pas de formes pleines exploitables\"\)\}\}\);",s,re.S);assert m,'logo handler'
s=s[:m.start()]+r"""$('logoFile').addEventListener('change',async e=>{const f=e.target.files[0];e.target.value='';if(!f)return;let t;const old=S.logo,oldH=S.logoH;
  if(/svg/.test(f.type)||/\.svg$/i.test(f.name))t=await f.text();
  else{busy(true);await new Promise(r=>setTimeout(r,30));try{t=await traceImage(f)}catch(err){busy(false);toast(err&&err.message==='vide'?"Le logo semble vide : utilisez un fichier avec le logo sur fond uni":/pdf/i.test(f.name)?"Ce PDF n'a pas pu être lu : essayez le logo en JPG, PNG ou SVG":"Cette image n'a pas pu être redessinée : essayez un PNG ou un SVG");return}busy(false)}
  try{if(!logoContours(t).length)throw 0;S.logo=t;if(!S.logoH)S.logoH=S.h*1.4;logoUI();build();toast(/svg/i.test(f.name)?'Logo ajouté':'Logo ajouté et redessiné en contour de découpe : vérifiez-le avant le BAT')}
  catch(err){S.logo=old;S.logoH=oldH;logoUI();try{build()}catch(e2){}toast("Ce logo n'a pas de formes exploitables : essayez une version plus nette (PNG, SVG ou PDF)")}});"""+s[m.end():]
# pdf.js (Apache 2.0) intégré, hors ligne, sans worker séparé
pdfmin=open(pdfdir+'/pdf.min.js',encoding='utf-8').read();pdfw=open(pdfdir+'/pdf.worker.min.js',encoding='utf-8').read()
assert '</script' not in pdfmin and '</script' not in pdfw
k='<script>/* Atelier Lettres 3D'
assert s.count(k)==1
s=s.replace(k,'<script>/* pdf.js 3.11.174 (Mozilla, Apache 2.0) : lecture des logos PDF */\n'+pdfmin+'\n</script>\n<script>'+pdfw+'\n</script>\n<script>try{pdfjsLib.GlobalWorkerOptions.workerSrc=\'\'}catch(e){}</script>\n'+k)
# ---------- 4. gros bouton « Photo du client » (accueil + vue 3D)
rep('<button class="big" id="askGo">Préparer les propositions</button>','<label class="big ghost photo-cta" id="askPhotoLbl" title="La photo de l\'emplacement envoyée par le client">📷 Photo du client<input type="file" id="askPhoto" accept="image/*" hidden></label><button class="big" id="askGo">Préparer les propositions</button>')
rep('<span class="sp"></span><button id="vAI" class="ai">','<label class="vbtn" id="vClientLbl">📷 Photo du client<input type="file" id="vClient" accept="image/*" hidden></label><span class="sp"></span><button id="vAI" class="ai">')
k="window.__atelier={get S(){return S},"
assert s.count(k)==1
s=s.replace(k,r"""/* ---- photo du client, barre d'annulation, retour ---- */
let pendingPhoto=null;
function loadClientPhoto(f,cb){const url=URL.createObjectURL(f);new THREE.TextureLoader().load(url,t=>{t.encoding=THREE.sRGBEncoding;cb(t)},undefined,()=>toast("Cette photo n'a pas pu être ouverte"))}
function useClientPhoto(t){photoTex=t;S.decor='photo';ui();stage();pushHist();toast('Photo du client en fond : faites glisser la vue et zoomez pour placer les lettres')}
$('vClient').addEventListener('change',e=>{const f=e.target.files[0];e.target.value='';if(f)loadClientPhoto(f,useClientPhoto)});
$('askPhoto').addEventListener('change',e=>{const f=e.target.files[0];e.target.value='';if(!f)return;loadClientPhoto(f,t=>{pendingPhoto=t;$('askPhotoLbl').firstChild.textContent='✓ Photo du client ajoutée ';toast('Photo enregistrée : écrivez la demande puis « Préparer les propositions », ou ouvrez un modèle')})});
{const _oe=openEditor;openEditor=function(st){_oe(st);if(pendingPhoto){const t=pendingPhoto;pendingPhoto=null;$('askPhotoLbl').firstChild.textContent='📷 Photo du client';setTimeout(()=>useClientPhoto(t),60)}}}
function undoBar(msg,fn){let b=$('undoBar');if(!b){b=document.createElement('div');b.id='undoBar';document.body.append(b)}b.innerHTML='<span></span><button type="button">Annuler</button>';b.firstChild.textContent=msg;b.classList.add('on');clearTimeout(b.t);b.t=setTimeout(()=>b.classList.remove('on'),10000);b.querySelector('button').onclick=()=>{b.classList.remove('on');fn()}}
$('nBack').onclick=()=>$('nHome').onclick();
window.addEventListener('popstate',()=>{if($('sEd').classList.contains('on'))$('nHome').onclick()});
"""+k)
# styles
k='/* ===== Thème « pro & simple »'
assert s.count(k)==1
s=s.replace(k,""".photo-cta{display:inline-flex;align-items:center;cursor:pointer;margin-right:8px}
.vt .vbtn{pointer-events:auto;display:inline-flex;align-items:center;cursor:pointer;background:var(--ink);color:var(--bg);border-radius:8px;min-height:34px;padding:0 12px;font-weight:600;font-size:12.5px;box-shadow:0 1px 2px rgba(0,0,0,.12)}
.btn.danger{background:#d92d20!important;color:#fff!important;border-color:#d92d20!important}
#undoBar{position:fixed;left:50%;bottom:calc(22px + env(safe-area-inset-bottom));transform:translate(-50%,20px);background:var(--ink);color:var(--bg);border-radius:12px;padding:8px 8px 8px 16px;display:flex;align-items:center;gap:14px;font-size:14px;box-shadow:0 10px 30px rgba(0,0,0,.25);opacity:0;pointer-events:none;transition:opacity .2s,transform .2s;z-index:31;max-width:92vw}
#undoBar.on{opacity:1;transform:translate(-50%,0);pointer-events:auto}
#undoBar button{background:var(--bg);color:var(--ink);border:0;border-radius:8px;min-height:36px;padding:0 14px;font-weight:650}
#nBack{font-weight:600}
"""+k)
open(path,'w',encoding='utf-8').write(s);print('ok',len(s))
