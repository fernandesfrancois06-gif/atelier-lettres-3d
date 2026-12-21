import sys,re
path=sys.argv[1]; s=open(path,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
i=s.index("pad.innerHTML='<b>Déplacer</b>");j=s.index("';",i)+2
s=s[:i]+"""pad.innerHTML='<b>Glissez les lettres pour :</b><div class="prow"><button data-mode="move" aria-pressed="true" title="Glisser les lettres pour les déplacer au sol">✋ Déplacer</button><button data-mode="up" title="Glisser les lettres vers le haut ou le bas (ou Maj + glisser)">↕ Monter</button><button data-mode="rot" title="Glisser à gauche ou à droite pour tourner la pièce">↻ Tourner</button></div><div class="prow"><button data-m="wall" title="Monter la pièce à 1,50 m">Au mur</button><button data-m="floor" title="Reposer la pièce par terre">Au sol</button></div><small>Glisser à côté des lettres = tourner la vue</small>';"""+s[j:]
rep("$('view').append(pad);",r"""$('view').append(pad);
let dragMode='move';
pad.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;if(b.dataset.mode){dragMode=b.dataset.mode;pad.querySelectorAll('[data-mode]').forEach(x=>x.setAttribute('aria-pressed',String(x===b)))}if(b.dataset.m==='floor')$('lieuFloor').onclick()});
/* glisser les lettres à la souris ou au doigt (décor Lieux réels) */
(function(){const rc=new THREE.Raycaster(),nd=new THREE.Vector2(),el=R.domElement;let drag=null;
  const ray=e=>{const r=el.getBoundingClientRect();nd.set((e.clientX-r.left)/r.width*2-1,-(e.clientY-r.top)/r.height*2+1);rc.setFromCamera(nd,cam);return rc.ray};
  const hit=e=>{if(S.decor!=='lieu')return null;ray(e);const h=rc.intersectObject(group,true);return h.length?h[0].point.clone():null};
  const onPlane=(pl,e)=>{const p=new THREE.Vector3();return ray(e).intersectPlane(pl,p)?p:null};
  $('view').addEventListener('pointerdown',e=>{if(e.target!==el||e.button>0)return;const g=hit(e);if(!g)return;e.stopPropagation();e.preventDefault();
    const mode=e.shiftKey?'up':dragMode;let pl=null;
    if(mode==='move')pl=new THREE.Plane(new THREE.Vector3(0,1,0),-g.y);
    else if(mode==='up'){const n=new THREE.Vector3().subVectors(cam.position,g);n.y=0;if(n.lengthSq()<1e-6)n.set(0,0,1);n.normalize();pl=new THREE.Plane().setFromNormalAndCoplanarPoint(n,g)}
    drag={mode,g,pl,x:e.clientX,id:e.pointerId,moved:false};ctl.enabled=false;try{el.setPointerCapture(e.pointerId)}catch(_){}el.style.cursor='grabbing'},true);
  el.addEventListener('pointermove',e=>{if(!drag){if(e.pointerType==='mouse'&&S.decor==='lieu'){clearTimeout(el.hv);el.hv=setTimeout(()=>{el.style.cursor=hit(e)?'grab':''},30)}return}
    if(e.pointerId!==drag.id)return;drag.moved=true;
    if(drag.mode==='move'){const p=onPlane(drag.pl,e);if(!p)return;const d=new THREE.Vector3(drag.g.x-p.x,0,drag.g.z-p.z);if(d.length()>2000)return;cam.position.add(d);ctl.target.add(d)}
    else if(drag.mode==='up'){const p=onPlane(drag.pl,e);if(!p)return;const old=S.ly||0;const ny=Math.max(0,Math.min(500,old+(p.y-drag.g.y)));const dy=ny-old;S.ly=ny;cam.position.y-=dy;ctl.target.y-=dy;drag.g.y=drag.g.y;stage();lieuPos()}
    else{const dx=e.clientX-drag.x;drag.x=e.clientX;const a=dx*.008;S.lieuRot=(((S.lieuRot||0)+a*180/Math.PI)%360+360)%360;const v=new THREE.Vector3().subVectors(cam.position,ctl.target).applyAxisAngle(new THREE.Vector3(0,1,0),a);cam.position.copy(ctl.target).add(v);stage();lieuUI()}
    cam.lookAt(ctl.target);ctl.update()});
  const end=e=>{if(!drag||e.pointerId!==drag.id)return;const m=drag.moved;drag=null;ctl.enabled=true;el.style.cursor='';try{el.releasePointerCapture(e.pointerId)}catch(_){}if(m){S.lieuRot=Math.round(S.lieuRot||0);lieuUI();pushHist()}};
  el.addEventListener('pointerup',end);el.addEventListener('pointercancel',end);
})();""")
# style du pavé simplifié
rep("#placePad b{","#placePad small{font-size:11px;color:var(--mute)}\n#placePad button[aria-pressed=true]{background:var(--acc);color:#fff;border-color:var(--acc)}\n#placePad b{")
open(path,'w',encoding='utf-8').write(s);print('ok fixes11')
