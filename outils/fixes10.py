import sys
path=sys.argv[1]; s=open(path,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
# ✕ sur chaque dossier client
rep('<button class="job" data-id="${esc(j.id)}">','<button class="job" data-id="${esc(j.id)}"><span class="del jdel" data-del="${esc(j.id)}" role="button" aria-label="Supprimer ce dossier" title="Supprimer ce dossier (avec Annuler)">✕</span>')
rep("$('jobs').addEventListener('click',e=>{const b=e.target.closest('.job');if(!b)return;",
 "$('jobs').addEventListener('click',async e=>{const x=e.target.closest('.jdel');if(x){e.preventDefault();e.stopPropagation();const id=x.dataset.del,gone=jobs.find(j=>j.id===id);if(!gone)return;try{await DB.del(id)}catch(_){}jobs=jobs.filter(j=>j.id!==id);home();undoBar('Dossier « '+(gone.client||gone.ref||'sans nom')+' » supprimé',async()=>{try{await DB.put(gone)}catch(_){}jobs.push(gone);home();toast('Dossier restauré')});return}const b=e.target.closest('.job');if(!b)return;")
# ✕ photo du client / logo sur la vue 3D
rep('<label class="vbtn vlogo" id="vLogoLbl">','<button class="vx" id="vClientX" hidden title="Retirer la photo du client">✕</button><label class="vbtn vlogo" id="vLogoLbl">')
rep('<span class="sp"></span><button id="vAI" class="ai">','<button class="vx" id="vLogoX" hidden title="Retirer le logo">✕</button><span class="sp"></span><button id="vAI" class="ai">')
rep("let pendingLogo=null;",r"""let pendingLogo=null;
function xUI(){const a=$('vClientX'),b=$('vLogoX');if(a)a.hidden=S.decor!=='photo';if(b)b.hidden=!S.logo}
$('vClientX').onclick=()=>{const old=S.decor,tex=photoTex;S.decor='studio';ui();stage();pushHist();xUI();undoBar('Photo du client retirée',()=>{photoTex=tex;S.decor=old;ui();stage();pushHist();xUI()})};
$('vLogoX').onclick=()=>{const old=S.logo,oh=S.logoH,op=S.logoPos;S.logo=null;if(S.logoPos==='alone')S.logoPos='left';logoUI();build();pushHist();xUI();undoBar('Logo retiré',()=>{S.logo=old;S.logoH=oh;S.logoPos=op;logoUI();build();pushHist();xUI()})};
setInterval(()=>{if(running)xUI()},700);
// ✕ sur l'accueil pour annuler la photo / le logo en attente
{const mk=(lbl,fn)=>{const x=document.createElement('button');x.type='button';x.className='ax';x.textContent='✕';x.title='Retirer';x.hidden=true;$(lbl).after(x);x.onclick=fn;return x};
 const px=mk('askPhotoLbl',()=>{pendingPhoto=null;$('askPhotoLbl').firstChild.textContent='📷 Photo du client';px.hidden=true;toast('Photo retirée')});
 const lx=mk('askLogoLbl',()=>{pendingLogo=null;$('askLogoLbl').firstChild.textContent='🏷️ Logo du client';lx.hidden=true;toast('Logo retiré')});
 setInterval(()=>{px.hidden=!pendingPhoto;lx.hidden=!pendingLogo},400)}""")
k='/* ===== Couleurs pro (2026-12)'
rep(k,""".job{position:relative}
.job .jdel{position:absolute;top:8px;right:8px;width:30px;height:30px;border-radius:50%;background:rgba(17,19,24,.7);color:#fff;display:flex;align-items:center;justify-content:center;font-size:14px;z-index:2;cursor:pointer}
.job .jdel:hover{background:#d92d20}
.vt .vx{pointer-events:auto;width:34px;min-width:34px;padding:0;margin-left:-6px;border-radius:8px;background:#d92d20!important;color:#fff!important;border:0!important;font-weight:700}
.vt .vx[hidden]{display:none}
.ax{min-width:34px;min-height:34px;border-radius:50%;border:0;background:#d92d20;color:#fff;font-weight:700;cursor:pointer;margin:0 8px 0 -4px;align-self:center}
.ax[hidden]{display:none}
"""+k)
open(path,'w',encoding='utf-8').write(s);print('ok fixes10')
