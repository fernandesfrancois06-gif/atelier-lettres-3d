import sys
path=sys.argv[1]; s=open(path,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
# le lieu se décale autour de la pièce (= la pièce bouge dans le lieu)
rep("m.onBeforeRender=(r,sc,c)=>{m.position.x=c.position.x;m.position.z=c.position.z;m.updateMatrixWorld()}",
    "m.onBeforeRender=(r,sc,c)=>{m.position.x=c.position.x-(S.lx||0);m.position.z=c.position.z-(S.lz||0);m.position.y=h-(S.ly||0);m.updateMatrixWorld()}")
rep("shadowCatcher.material.opacity=k==='o'?.55:.42;shadowCatcher.scale.set(span*8,span*8,1)}",
    "shadowCatcher.material.opacity=k==='o'?.55:.42;shadowCatcher.scale.set(span*8,span*8,1);shadowCatcher.position.y=.02-(S.ly||0)}")
# réglages dans le panneau
rep('<input type="range" id="lieuRot" min="0" max="355" step="5"></label></div>',
 '<input type="range" id="lieuRot" min="0" max="355" step="5"></label>'
 '<h3>Placer la pièce</h3>'
 '<label class="lab"><span class="row">Hauteur au-dessus du sol <b id="vLY"></b></span><input type="range" id="lieuY" min="0" max="500" step="5"></label>'
 '<label class="lab"><span class="row">Gauche / droite <b id="vLX"></b></span><input type="range" id="lieuX" min="-500" max="500" step="10"></label>'
 '<label class="lab"><span class="row">Avancer / reculer <b id="vLZ"></b></span><input type="range" id="lieuZ" min="-500" max="500" step="10"></label>'
 '<div style="display:flex;gap:8px;flex-wrap:wrap"><button class="btn g sm" id="lieuWall">Coller au mur (1,50 m)</button><button class="btn g sm" id="lieuFloor">Poser au sol</button></div>'
 '<p class="note" style="margin:0">Astuce : tournez d\'abord le lieu pour avoir le mur en face, puis montez la pièce. Les flèches sur la vue 3D font la même chose.</p></div>')
rep("$('lieuRot').addEventListener('input',",r"""function lieuPos(){[['X','lx'],['Y','ly'],['Z','lz']].forEach(([a,k])=>{const v=Math.round(S[k]||0);$('lieu'+a).value=v;$('vL'+a).textContent=fmt(Math.abs(v))+(a==='X'&&v?(v<0?' à gauche':' à droite'):a==='Z'&&v?(v<0?' en arrière':' en avant'):'')})}
{const _lu=lieuUI;lieuUI=function(){_lu();lieuPos()}}
[['X','lx'],['Y','ly'],['Z','lz']].forEach(([a,k])=>{$('lieu'+a).addEventListener('input',e=>{S[k]=+e.target.value;lieuPos();stage()});$('lieu'+a).addEventListener('change',()=>pushHist())});
$('lieuWall').onclick=()=>{S.ly=150;lieuPos();stage();pushHist();if(S.base!=='mural')toast('Pièce montée à 1,50 m. Pour une vraie pose murale, choisissez « Mural » à l’étape Pose')};
$('lieuFloor').onclick=()=>{S.ly=0;lieuPos();stage();pushHist()};
const pad=document.createElement('div');pad.id='placePad';pad.hidden=true;pad.innerHTML='<b>Déplacer</b><div class="pg"><span></span><button data-m="up" title="Monter">▲</button><span></span><button data-m="left" title="Vers la gauche">◀</button><button data-m="down" title="Descendre">▼</button><button data-m="right" title="Vers la droite">▶</button></div><div class="prow"><button data-m="fwd">Avancer</button><button data-m="back">Reculer</button></div><div class="prow"><button data-m="rot">↻ Pivoter</button><button data-m="wall">Au mur</button></div>';
$('view').append(pad);
pad.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const m=b.dataset.m,st=10;
  const f=new THREE.Vector3().subVectors(cam.position,ctl.target);f.y=0;if(f.lengthSq()<1e-6)f.set(0,0,1);f.normalize();const r=new THREE.Vector3(f.z,0,-f.x);
  const mv=(v,d)=>{S.lx=Math.max(-500,Math.min(500,(S.lx||0)+v.x*d));S.lz=Math.max(-500,Math.min(500,(S.lz||0)+v.z*d))};
  if(m==='up')S.ly=Math.min(500,(S.ly||0)+st);else if(m==='down')S.ly=Math.max(0,(S.ly||0)-st);
  else if(m==='left')mv(r,-st);else if(m==='right')mv(r,st);else if(m==='fwd')mv(f,st);else if(m==='back')mv(f,-st);
  else if(m==='rot'){S.lieuRot=((S.lieuRot||0)+345)%360}else if(m==='wall'){$('lieuWall').onclick();return}
  lieuUI();stage();clearTimeout(pad.t);pad.t=setTimeout(pushHist,600)});
$('lieuRot').addEventListener('input',""")
# visibilité du pavé
rep("  if(d==='lieu'){if(!S.lieu){S.lieu=LIEUX[0][0];","  {const pp=$('placePad');if(pp)pp.hidden=d!=='lieu'}\n  if(d==='lieu'){if(!S.lieu){S.lieu=LIEUX[0][0];")
k='/* ===== Couleurs pro (2026-12)'
rep(k,"""#placePad{position:absolute;right:12px;bottom:52px;z-index:3;background:light-dark(rgba(255,255,255,.9),rgba(20,23,29,.88));border:1px solid var(--line);border-radius:12px;padding:8px;box-shadow:0 6px 20px rgba(0,0,0,.18);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);display:flex;flex-direction:column;gap:6px;align-items:center;font-size:12px}
#placePad[hidden]{display:none}
#placePad b{font-size:11px;text-transform:uppercase;letter-spacing:.06em;color:var(--acc)}
#placePad .pg{display:grid;grid-template-columns:repeat(3,38px);gap:4px}
#placePad .prow{display:flex;gap:4px}
#placePad button{min-height:36px;min-width:38px;border-radius:8px;border:1px solid var(--line);background:var(--bg);color:var(--ink);font-weight:650;font-size:13px;padding:0 8px;cursor:pointer}
#placePad button:hover{border-color:var(--acc);color:var(--acc)}
#placePad button:active{background:var(--acc);color:#fff}
"""+k)
open(path,'w',encoding='utf-8').write(s);print('ok fixes7')
