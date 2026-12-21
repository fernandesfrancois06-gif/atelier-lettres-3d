import sys
path=sys.argv[1]; s=open(path,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
# matières : grain fin du polystyrène peint
rep("case 'mat':Object.assign(P,{roughness:.88,envMapIntensity:.6});break;",
    "case 'mat':Object.assign(P,{roughness:.88,envMapIntensity:.6,bumpMap:tx('billes'),bumpScale:.012});tx('billes').repeat.set(.12,.12);break;")
rep("case 'satin':Object.assign(P,{roughness:.45,clearcoat:.35,clearcoatRoughness:.35});break;",
    "case 'satin':Object.assign(P,{roughness:.45,clearcoat:.35,clearcoatRoughness:.35,bumpMap:tx('billes'),bumpScale:.006});tx('billes').repeat.set(.12,.12);break;")
# bouton
rep('<button id="vPhoto"','<button id="vRender" class="vrender" title="Calculer une image très réaliste à montrer au client (ombres douces, reflets, flou d\'arrière-plan), en 4K">📸 Rendu photo</button><button id="vPhoto"')
k="function shot(w,h,type='image/jpeg',q=.88,fast){"
rep(k,r"""/* rendu photo : image calculée en plusieurs passes (anticrénelage, ombres douces, occlusion, profondeur de champ) */
async function renderPhoto(w,h,N,prog){const V=THREE.Vector3,oa=cam.aspect,opr=R.getPixelRatio(),ms=sun.shadow.mapSize.x,oexp=R.toneMappingExposure;
  if(ms<4096){sun.shadow.mapSize.set(4096,4096);if(sun.shadow.map){sun.shadow.map.dispose();sun.shadow.map=null}}
  R.setPixelRatio(1);R.setSize(w,h,false);cam.aspect=w/h;cam.updateProjectionMatrix();
  const p0=cam.position.clone(),tg=ctl.target.clone(),sp0=sun.position.clone(),st=sun.target.position.clone(),sd=sp0.clone().sub(st),sl=sd.length();
  const fwd=tg.clone().sub(p0),fd=fwd.length();fwd.normalize();const right=new V().crossVectors(fwd,cam.up).normalize(),upv=new V().crossVectors(right,fwd).normalize();
  const ap=fd*.0045;const bx=box.isEmpty()?new THREE.Box3(new V(-100,0,-100),new V(100,100,100)):box.clone();if(human.visible)bx.expandByObject(human);const c=bx.getCenter(new V()),sz=bx.getSize(new V()),span=Math.max(sz.x,sz.y,sz.z,50);
  const sky=new THREE.DirectionalLight(0xffffff,S.decor==='lieu'?.28:.22);sky.castShadow=true;sky.shadow.mapSize.set(2048,2048);sky.shadow.bias=-.0003;sky.shadow.normalBias=.8;
  const sc=sky.shadow.camera;sc.left=sc.bottom=-span*1.6;sc.right=sc.top=span*1.6;sc.near=1;sc.far=span*8;sc.updateProjectionMatrix();sky.target.position.copy(c);scene.add(sky,sky.target);
  R.toneMappingExposure=oexp*.93;const wasRun=running;running=false;
  const cv=document.createElement('canvas');cv.width=w;cv.height=h;const g=cv.getContext('2d',{willReadFrequently:true});
  const acc=new Float32Array(w*h*3),lut=new Float32Array(256);for(let i=0;i<256;i++)lut[i]=Math.pow(i/255,2.2);
  const out=document.createElement('canvas');out.width=w;out.height=h;const og=out.getContext('2d');
  const cur=new Float32Array(4097);for(let i=0;i<=4096;i++){const v=Math.pow(i/4096,1/2.2);cur[i]=255*Math.min(1,Math.max(0,v+.09*(v-.5)*(1-Math.abs(2*v-1))*2))}
  const flush=n=>{const id=og.createImageData(w,h),d=id.data,inv=4096/n;for(let i=0,j=0;i<acc.length;i+=3,j+=4){d[j]=cur[Math.min(4096,acc[i]*inv|0)];d[j+1]=cur[Math.min(4096,acc[i+1]*inv|0)];d[j+2]=cur[Math.min(4096,acc[i+2]*inv|0)];d[j+3]=255}og.putImageData(id,0,0)};
  try{for(let n=0;n<N;n++){
      cam.setViewOffset(w,h,Math.random()-.5,Math.random()-.5,w,h);
      const r=Math.sqrt(Math.random())*ap,a=Math.random()*Math.PI*2;cam.position.copy(p0).addScaledVector(right,r*Math.cos(a)).addScaledVector(upv,r*Math.sin(a));cam.lookAt(tg);
      const j=new V(Math.random()-.5,Math.random()-.5,Math.random()-.5).multiplyScalar(sl*.07);sun.position.copy(st).add(sd).add(j);
      const el=Math.asin(Math.sqrt(.07+.93*Math.random())),az=Math.random()*Math.PI*2;sky.position.copy(c).add(new V(Math.cos(az)*Math.cos(el),Math.sin(el),Math.sin(az)*Math.cos(el)).multiplyScalar(span*3));
      if(R.domElement.width!==w||R.domElement.height!==h){R.setSize(w,h,false)}cam.aspect=w/h;cam.updateProjectionMatrix();R.render(scene,cam);g.drawImage(R.domElement,0,0,w,h);const d=g.getImageData(0,0,w,h).data;
      for(let i=0,k=0;k<d.length;i+=3,k+=4){acc[i]+=lut[d[k]];acc[i+1]+=lut[d[k+1]];acc[i+2]+=lut[d[k+2]]}
      if(prog&&(n%6===5||n===N-1)){flush(n+1);if(prog(n+1,N,out)===false)break}
      await new Promise(r=>setTimeout(r,0))}
    flush(N);
    const vg=og.createRadialGradient(w/2,h/2,Math.min(w,h)*.38,w/2,h/2,Math.max(w,h)*.78);vg.addColorStop(0,'rgba(0,0,0,0)');vg.addColorStop(1,`rgba(0,0,0,${S.night?.4:.18})`);og.fillStyle=vg;og.fillRect(0,0,w,h);
    return out}
  finally{running=wasRun;cam.clearViewOffset();cam.position.copy(p0);cam.lookAt(tg);sun.position.copy(sp0);scene.remove(sky,sky.target);sky.dispose&&sky.dispose();R.toneMappingExposure=oexp;
    if(ms<4096){sun.shadow.mapSize.set(ms,ms);if(sun.shadow.map){sun.shadow.map.dispose();sun.shadow.map=null}}
    R.setPixelRatio(opr);size();if(view.clientWidth&&view.clientHeight)cam.aspect=view.clientWidth/view.clientHeight;else cam.aspect=oa;cam.updateProjectionMatrix()}}
let rpStop=false;
async function openRender(){let m=$('rp');if(!m){m=document.createElement('div');m.id='rp';m.innerHTML='<div class="rpbox"><div class="rph"><b>📸 Rendu photo</b><span id="rpTxt"></span><button class="btn g sm" id="rpClose">Fermer</button></div><div class="rpimg"><canvas id="rpCv"></canvas></div><div class="rpbar"><i id="rpBar"></i></div><div class="rpf"><button class="btn" id="rpSave" disabled>⬇ Enregistrer l\'image (4K)</button><span class="note">Calcul de la lumière en plusieurs passes : plus c\'est long, plus c\'est beau.</span></div></div>';document.body.append(m);
    $('rpClose').onclick=()=>{rpStop=true;m.classList.remove('on')}}
  m.classList.add('on');rpStop=false;$('rpSave').disabled=true;const mob=matchMedia('(pointer:coarse)').matches||Math.min(screen.width,screen.height)<700;
  const vw=view.clientWidth||1600,vh=view.clientHeight||1000,asp=Math.max(.6,Math.min(2.2,vw/vh));const L=mob?2400:3840;const w=asp>=1?L:Math.round(L*asp),h=asp>=1?Math.round(L/asp):L;const N=mob?28:56;
  const pc=$('rpCv');pc.width=Math.round(w/3);pc.height=Math.round(h/3);const pg=pc.getContext('2d');$('rpTxt').textContent='Calcul en cours…';$('rpBar').style.width='0%';
  ctl.enabled=false;const wasRot=ctl.autoRotate;ctl.autoRotate=false;
  try{const res=await renderPhoto(w,h,N,(n,t,img)=>{pg.drawImage(img,0,0,pc.width,pc.height);$('rpBar').style.width=Math.round(n/t*100)+'%';$('rpTxt').textContent='Passe '+n+' sur '+t;return !rpStop});
    pg.drawImage(res,0,0,pc.width,pc.height);$('rpTxt').textContent='Terminé · '+w+' × '+h+' px';$('rpBar').style.width='100%';
    $('rpSave').disabled=false;$('rpSave').onclick=()=>{dl(base()+' rendu photo.jpg',dataBlob(res.toDataURL('image/jpeg',.94)));toast('Image enregistrée')}}
  catch(e){console.error(e);$('rpTxt').textContent='Le calcul a échoué sur cet appareil';toast('Rendu photo impossible ici : essayez « Photo HD »')}
  finally{ctl.enabled=true;ctl.autoRotate=wasRot}}
$('vRender').onclick=openRender;
"""+k)
k='/* ===== Couleurs pro (2026-12)'
rep(k,""".vt .vrender{background:linear-gradient(135deg,#f59e0b,#db2777)!important;color:#fff!important;border:0!important;font-weight:700}
#rp{position:fixed;inset:0;z-index:40;background:rgba(10,12,20,.82);display:none;align-items:center;justify-content:center;padding:16px}
#rp.on{display:flex}
#rp .rpbox{background:var(--bg);border-radius:16px;max-width:1200px;width:100%;max-height:96vh;display:flex;flex-direction:column;overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.4)}
#rp .rph{display:flex;align-items:center;gap:12px;padding:12px 16px;border-bottom:1px solid var(--line)}#rp .rph span{flex:1;color:var(--mute);font-size:13px}
#rp .rpimg{flex:1;min-height:0;background:#111;display:flex;align-items:center;justify-content:center}#rp canvas{max-width:100%;max-height:70vh;display:block}
#rp .rpbar{height:4px;background:var(--soft2)}#rp .rpbar i{display:block;height:100%;width:0;background:var(--grad);transition:width .2s}
#rp .rpf{display:flex;align-items:center;gap:12px;padding:12px 16px;flex-wrap:wrap}
"""+k)
s=s.replace('"#vPhoto": "Enregistrer une belle image de la vue"','"#vPhoto": "Image rapide de la vue (pour un rendu plus beau : 📸 Rendu photo)"')
open(path,'w',encoding='utf-8').write(s);print('ok fixes14')
