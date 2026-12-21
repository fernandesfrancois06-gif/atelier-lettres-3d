import sys
path=sys.argv[1]; s=open(path,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
if 'MONTAGE PHOTO (2026-12)' in s: print('déjà'); sys.exit()
rep('<button id="vPhoto">Photo HD</button>','<button id="vMont" class="vmont" title="Poser l\'enseigne en vraie perspective sur la photo de la façade du client">🧱 Montage photo</button><button id="vPhoto">Photo HD</button>')
CSS=r"""
/* MONTAGE PHOTO (2026-12) */
.vmont{background:linear-gradient(135deg,#0d9488,#2563eb)!important;color:#fff!important;border-color:transparent!important}
#mt{position:fixed;inset:0;z-index:41;background:rgba(10,12,20,.86);display:none;align-items:center;justify-content:center;padding:12px}#mt.on{display:flex}
#mt .mtbox{background:var(--bg);border-radius:16px;max-width:1300px;width:100%;max-height:97vh;display:flex;flex-direction:column;overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.4)}
#mt .mth{display:flex;align-items:center;gap:10px;padding:10px 14px;border-bottom:1px solid var(--line);flex-wrap:wrap}#mt .mth span{flex:1;color:var(--mute);font-size:13px;min-width:200px}
#mt .mtst{position:relative;flex:1;min-height:0;background:#111;display:flex;align-items:center;justify-content:center;overflow:hidden;touch-action:none}
#mt .mtwrap{position:relative;line-height:0}#mt canvas{max-width:100%;max-height:66vh;display:block}
#mt svg{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}
#mt .hd{position:absolute;width:30px;height:30px;margin:-15px 0 0 -15px;border-radius:50%;background:rgba(255,255,255,.25);border:3px solid #fff;box-shadow:0 0 0 2px #0d9488,0 4px 12px rgba(0,0,0,.5);cursor:grab;touch-action:none;z-index:2}
#mt .hd b{position:absolute;left:50%;top:-24px;transform:translateX(-50%);font:700 11px/1 system-ui;color:#fff;background:#0d9488;padding:3px 6px;border-radius:6px;white-space:nowrap}
#mt.clean .hd,#mt.clean svg{display:none}
#mt .hd i{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font:700 13px/1 system-ui;color:#fff;font-style:normal;text-shadow:0 1px 2px #000}
@media(max-width:700px){#mt .hd{width:24px;height:24px;margin:-12px 0 0 -12px;border-width:2px}#mt .hd b{display:none}#mt .hd i{font-size:11px}}
#mt .mtf{display:flex;align-items:center;gap:14px;padding:10px 14px;flex-wrap:wrap}#mt .mtf label{display:flex;align-items:center;gap:6px;font-size:13px}#mt .mtf input[type=number]{width:84px}
#mt .mtbar{height:4px;background:var(--soft2)}#mt .mtbar i{display:block;height:100%;width:0;background:var(--grad);transition:width .2s}
"""
rep("#rp{position:fixed;", CSS+"#rp{position:fixed;")
JS=r"""
/* MONTAGE PHOTO (2026-12) : les lettres 3D posées en vraie perspective sur la photo du client (4 coins → position de l'appareil photo) */
let mtImg=null,mtTex=null,mtEnv=null,mtBusy=false,mtStop=false;
function solveLin(A,b){const n=b.length;for(let i=0;i<n;i++){let p=i;for(let r=i+1;r<n;r++)if(Math.abs(A[r][i])>Math.abs(A[p][i]))p=r;[A[i],A[p]]=[A[p],A[i]];[b[i],b[p]]=[b[p],b[i]];if(Math.abs(A[i][i])<1e-12)return null;for(let r=i+1;r<n;r++){const f=A[r][i]/A[i][i];for(let c=i;c<n;c++)A[r][c]-=f*A[i][c];b[r]-=f*b[i]}}
  const x=new Array(n);for(let i=n-1;i>=0;i--){let v=b[i];for(let c=i+1;c<n;c++)v-=A[i][c]*x[c];x[i]=v/A[i][i]}return x}
function homog(src,dst){const A=[],b=[];for(let i=0;i<4;i++){const [X,Y]=src[i],[x,y]=dst[i];A.push([X,Y,1,0,0,0,-x*X,-x*Y]);b.push(x);A.push([0,0,0,X,Y,1,-y*X,-y*Y]);b.push(y)}const h=solveLin(A,b);return h?[[h[0],h[1],h[2]],[h[3],h[4],h[5]],[h[6],h[7],1]]:null}
function mtPose(pts,iw,ih,Wz){ // pts : 4 coins (HG, HD, BD, BG) en 0..1 de la photo
  const P=pts.map(([u,v])=>[u*iw-iw/2,v*ih-ih/2]);const H=homog([[0,1],[1,1],[1,0],[0,0]],P);if(!H)return null;
  const c=k=>[H[0][k],H[1][k],H[2][k]],h1=c(0),h2=c(1),h3=c(2),M=Math.max(iw,ih);
  let f2=-(h1[0]*h2[0]+h1[1]*h2[1])/(h1[2]*h2[2]);let f=(isFinite(f2)&&f2>0)?Math.sqrt(f2):.8*M;f=Math.min(2.6*M,Math.max(.55*M,f));
  const ki=v=>[v[0]/f,v[1]/f,v[2]],r1p=ki(h1),r2p=ki(h2),tp=ki(h3),nr=v=>Math.hypot(v[0],v[1],v[2]),n1=nr(r1p),n2=nr(r2p);
  const Hz=Wz*n2/n1;let sc=n1/Wz;let t=tp.map(x=>x/sc);let r1=r1p.map(x=>x/n1),r2=r2p.map(x=>x/n2);if(t[2]<0){t=t.map(x=>-x);r1=r1.map(x=>-x);r2=r2.map(x=>-x)}
  const d=r1[0]*r2[0]+r1[1]*r2[1]+r1[2]*r2[2];r2=r2.map((x,i)=>x-d*r1[i]);const m2=nr(r2);r2=r2.map(x=>x/m2);
  const r3=[r1[1]*r2[2]-r1[2]*r2[1],r1[2]*r2[0]-r1[0]*r2[2],r1[0]*r2[1]-r1[1]*r2[0]];
  const xc=new THREE.Vector3(r1[0],r2[0],r3[0]),yc=new THREE.Vector3(r1[1],r2[1],r3[1]),zc=new THREE.Vector3(r1[2],r2[2],r3[2]);
  const C=new THREE.Vector3(-(r1[0]*t[0]+r1[1]*t[1]+r1[2]*t[2]),-(r2[0]*t[0]+r2[1]*t[1]+r2[2]*t[2]),-(r3[0]*t[0]+r3[1]*t[1]+r3[2]*t[2]));
  const q=new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(xc,yc.clone().negate(),zc.clone().negate()));
  return{C,q,f,Hz,fov:2*Math.atan(ih/2/f)*180/Math.PI,ok:C.z>0}}
function mtDefaults(){if(!S.mont)S.mont={};const m=S.mont;if(!m.p)m.p=[[.3,.3],[.7,.3],[.7,.45],[.3,.45]];if(!m.wz){const W=box.isEmpty()?150:box.max.x-box.min.x;m.wz=Math.max(50,Math.round(W*1.3/10)*10)}if(m.az==null)m.az=-35;if(m.el==null)m.el=40;if(m.sh==null)m.sh=.5;return m}
function mtSetup(w,h){const m=mtDefaults(),iw=mtImg.naturalWidth||mtImg.width,ih=mtImg.naturalHeight||mtImg.height;const po=mtPose(m.p,iw,ih,m.wz);if(!po)return null;
  const bx=box.isEmpty()?new THREE.Box3(new THREE.Vector3(-60,0,-5),new THREE.Vector3(60,40,5)):box,c=bx.getCenter(new THREE.Vector3()),zw=bx.min.z;
  const off=new THREE.Vector3(c.x-m.wz/2,c.y-po.Hz/2,zw);
  const st={vis:[set.visible,human.visible,shadowCatcher.visible,facG.visible,skyMesh?skyMesh.visible:null],bg:scene.background,env:scene.environment,fog:scene.fog,pos:cam.position.clone(),q:cam.quaternion.clone(),fov:cam.fov,asp:cam.aspect,exp:R.toneMappingExposure,
    sun:[sun.position.clone(),sun.target.position.clone(),sun.intensity,sun.color.getHex()],hemi:hemi.intensity,fill:fill.intensity};
  set.visible=false;human.visible=false;shadowCatcher.visible=false;facG.visible=false;if(skyMesh)skyMesh.visible=false;
  scene.background=mtTex;scene.environment=mtEnv||st.env;scene.fog=null;R.toneMappingExposure=1;
  cam.position.copy(po.C).add(off);cam.quaternion.copy(po.q);cam.fov=po.fov;cam.aspect=w/h;cam.updateProjectionMatrix();cam.updateMatrixWorld();
  const span=Math.max(bx.max.x-bx.min.x,bx.max.y-bx.min.y,60),a=m.az*Math.PI/180,e=m.el*Math.PI/180,dir=new THREE.Vector3(Math.sin(a)*Math.cos(e),Math.sin(e),Math.cos(a)*Math.cos(e));
  sun.target.position.copy(c);sun.position.copy(c).addScaledVector(dir,span*3);sun.intensity=1.25;sun.color.set(0xfff4e6);hemi.intensity=.35;fill.intensity=.1;
  const scm=sun.shadow.camera;scm.left=scm.bottom=-span*1.5;scm.right=scm.top=span*1.5;scm.near=1;scm.far=span*8;scm.updateProjectionMatrix();
  const wall=new THREE.Mesh(new THREE.PlaneGeometry(span*8,span*8),new THREE.ShadowMaterial({opacity:m.sh}));wall.position.set(c.x,c.y,zw+.15);wall.receiveShadow=true;scene.add(wall);
  return{po,st,wall,dir,c,span}}
function mtRestore(k){const st=k.st;scene.remove(k.wall);k.wall.geometry.dispose();k.wall.material.dispose();
  [set.visible,human.visible,shadowCatcher.visible,facG.visible]=st.vis;if(skyMesh&&st.vis[4]!=null)skyMesh.visible=st.vis[4];
  scene.background=st.bg;scene.environment=st.env;scene.fog=st.fog;cam.position.copy(st.pos);cam.quaternion.copy(st.q);cam.fov=st.fov;cam.aspect=st.asp;cam.updateProjectionMatrix();R.toneMappingExposure=st.exp;
  sun.position.copy(st.sun[0]);sun.target.position.copy(st.sun[1]);sun.intensity=st.sun[2];sun.color.setHex(st.sun[3]);hemi.intensity=st.hemi;fill.intensity=st.fill;
  R.setPixelRatio(DPR);size();if(view.clientWidth&&view.clientHeight){cam.aspect=view.clientWidth/view.clientHeight;cam.updateProjectionMatrix()}ctl.update()}
async function mtRender(w,h,N,prog){const k=mtSetup(w,h);if(!k)throw new Error('pose');const ms=sun.shadow.mapSize.x;if(N>1&&ms<4096){sun.shadow.mapSize.set(4096,4096);if(sun.shadow.map){sun.shadow.map.dispose();sun.shadow.map=null}}
  const out=document.createElement('canvas');out.width=w;out.height=h;const og=out.getContext('2d');
  try{R.setPixelRatio(1);R.setSize(w,h,false);
    if(N<=1){R.render(scene,cam);og.drawImage(R.domElement,0,0,w,h);return out}
    const g=document.createElement('canvas');g.width=w;g.height=h;const gg=g.getContext('2d',{willReadFrequently:true});const acc=new Float32Array(w*h*3),lut=new Float32Array(256);for(let i=0;i<256;i++)lut[i]=Math.pow(i/255,2.2);
    const base=sun.position.clone().sub(sun.target.position),bl=base.length();
    const flush=n=>{const id=og.createImageData(w,h),d=id.data;for(let i=0,j=0;i<acc.length;i+=3,j+=4){d[j]=255*Math.pow(acc[i]/n,1/2.2);d[j+1]=255*Math.pow(acc[i+1]/n,1/2.2);d[j+2]=255*Math.pow(acc[i+2]/n,1/2.2);d[j+3]=255}og.putImageData(id,0,0)};
    for(let n=0;n<N;n++){cam.setViewOffset(w,h,Math.random()-.5,Math.random()-.5,w,h);const j=new THREE.Vector3(Math.random()-.5,Math.random()-.5,Math.random()-.5).multiplyScalar(bl*.06);sun.position.copy(sun.target.position).add(base).add(j);
      if(R.domElement.width!==w||R.domElement.height!==h)R.setSize(w,h,false);R.render(scene,cam);gg.drawImage(R.domElement,0,0,w,h);const d=gg.getImageData(0,0,w,h).data;for(let i=0,q=0;q<d.length;i+=3,q+=4){acc[i]+=lut[d[q]];acc[i+1]+=lut[d[q+1]];acc[i+2]+=lut[d[q+2]]}
      if(prog&&(n%4===3||n===N-1)){flush(n+1);if(prog(n+1,N,out)===false)break}await new Promise(r=>setTimeout(r,0))}
    return out}
  finally{cam.clearViewOffset();if(N>1&&ms<4096){sun.shadow.mapSize.set(ms,ms);if(sun.shadow.map){sun.shadow.map.dispose();sun.shadow.map=null}}mtRestore(k)}}
function mtSetPhoto(img){mtImg=img;if(mtTex)mtTex.dispose();mtTex=new THREE.Texture(img);mtTex.encoding=THREE.sRGBEncoding;mtTex.needsUpdate=true;
  try{const e=new THREE.Texture(img);e.mapping=THREE.EquirectangularReflectionMapping;e.encoding=THREE.sRGBEncoding;e.needsUpdate=true;const pm=new THREE.PMREMGenerator(R);if(mtEnv)mtEnv.dispose();mtEnv=pm.fromEquirectangular(e).texture;pm.dispose();e.dispose()}catch(err){mtEnv=null}}
function mtPick(){const i=document.createElement('input');i.type='file';i.accept='image/*';i.onchange=()=>{const f=i.files[0];if(!f)return;const im=new Image();im.onload=()=>{mtSetPhoto(im);if(S.mont)S.mont.p=null;openMont()};im.onerror=()=>toast("Cette photo n'a pas pu être ouverte");im.src=URL.createObjectURL(f)};i.click()}
let mtRaf=0;function mtPreview(){if(mtRaf)return;mtRaf=requestAnimationFrame(async()=>{mtRaf=0;const cv=$('mtCv');if(!cv||!mtImg||mtBusy)return;const wasRun=running;running=false;try{const r=await mtRender(cv.width,cv.height,1);cv.getContext('2d').drawImage(r,0,0)}catch(e){}finally{running=wasRun}mtHandles()})}
function mtHandles(){const cv=$('mtCv'),m=mtDefaults(),hs=[...document.querySelectorAll('#mt .hd')];const W=cv.clientWidth,H=cv.clientHeight;hs.forEach((h,i)=>{h.style.left=m.p[i][0]*W+'px';h.style.top=m.p[i][1]*H+'px'});
  const pl=$('mtPoly');if(pl)pl.setAttribute('points',m.p.map(p=>p[0]*W+','+p[1]*H).join(' '));const k=mtPose(m.p,mtImg.naturalWidth||mtImg.width,mtImg.naturalHeight||mtImg.height,m.wz);$('mtInfo').textContent=k?('Zone marquée : '+fmt(m.wz)+' × '+fmt(Math.round(k.Hz))+(k.ok?'':' · ⚠ coins dans le mauvais ordre ?')):'Placez les 4 coins'}
async function openMont(){if(!mtImg){if(photoTex&&photoTex.image)mtSetPhoto(photoTex.image);else{toast('Choisissez la photo de la façade du client');mtPick();return}}
  if(box.isEmpty()){toast('Créez d\'abord les lettres');return}
  let m=$('mt');if(!m){m=document.createElement('div');m.id='mt';m.innerHTML=`<div class="mtbox"><div class="mth"><b>🧱 Montage sur la photo du client</b><span id="mtInfo"></span><button class="btn g sm" id="mtNew">Changer de photo</button><button class="btn g sm" id="mtClose">Fermer</button></div>
    <div class="mtst"><div class="mtwrap"><canvas id="mtCv"></canvas><svg><polygon id="mtPoly" fill="rgba(13,148,136,.12)" stroke="#2dd4bf" stroke-width="2" stroke-dasharray="6 5"/></svg>${['Haut gauche','Haut droite','Bas droite','Bas gauche'].map((t,i)=>`<div class="hd" data-i="${i}"><b>${t}</b><i>${'↖↗↘↙'[i]}</i></div>`).join('')}</div></div><div class="mtbar"><i id="mtBar"></i></div>
    <div class="mtf"><span class="note" style="flex-basis:100%;margin:0">1. Glissez les 4 points aux coins de la zone où va l'enseigne (bandeau, mur). 2. Indiquez sa largeur réelle. 3. Réglez la lumière, puis enregistrez.</span>
    <label>Largeur réelle de la zone <input type="number" id="mtW" min="20" max="5000" step="10"> cm</label><label>Soleil <input type="range" id="mtAz" min="-85" max="85" step="1"></label><label>Hauteur <input type="range" id="mtEl" min="5" max="85" step="1"></label><label>Ombre <input type="range" id="mtSh" min="0" max="90" step="5"></label>
    <span class="sp" style="flex:1"></span><button class="btn g sm" id="mtClean">👁 Voir sans repères</button><button class="btn" id="mtSave">⬇ Enregistrer le montage (HD)</button></div></div>`;document.body.append(m);
    $('mtClose').onclick=()=>{mtStop=true;m.classList.remove('on');pushHist()};$('mtNew').onclick=mtPick;$('mtClean').onclick=()=>m.classList.toggle('clean');
    const bind=(id,k,f)=>$(id).addEventListener('input',e=>{mtDefaults()[k]=f(+e.target.value);mtPreview()});bind('mtW','wz',v=>Math.max(20,v||100));bind('mtAz','az',v=>v);bind('mtEl','el',v=>v);bind('mtSh','sh',v=>v/100);
    let drag=-1;m.querySelectorAll('.hd').forEach(h=>h.addEventListener('pointerdown',e=>{drag=+h.dataset.i;h.setPointerCapture(e.pointerId);e.preventDefault()}));
    m.addEventListener('pointermove',e=>{if(drag<0)return;const r=$('mtCv').getBoundingClientRect();const p=mtDefaults().p;p[drag]=[Math.min(1,Math.max(0,(e.clientX-r.left)/r.width)),Math.min(1,Math.max(0,(e.clientY-r.top)/r.height))];mtHandles();mtPreview()});
    m.addEventListener('pointerup',()=>{drag=-1});
    $('mtSave').onclick=async()=>{if(mtBusy)return;mtBusy=true;mtStop=false;const mob=matchMedia('(pointer:coarse)').matches;const iw=mtImg.naturalWidth||mtImg.width,ih=mtImg.naturalHeight||mtImg.height,L=mob?2400:3600,sc=Math.min(1,L/Math.max(iw,ih)),w=Math.round(iw*sc),h=Math.round(ih*sc);
      $('mtSave').disabled=true;const wasRun=running;running=false;const cv=$('mtCv'),g=cv.getContext('2d');
      try{const res=await mtRender(w,h,mob?12:24,(n,t,img)=>{g.drawImage(img,0,0,cv.width,cv.height);$('mtBar').style.width=Math.round(n/t*100)+'%';return !mtStop});dl(base()+' montage photo.jpg',dataBlob(res.toDataURL('image/jpeg',.93)));toast('Montage enregistré ('+w+' × '+h+' px)')}
      catch(e){console.error(e);toast('Le montage a échoué : replacez les 4 coins')}finally{running=wasRun;mtBusy=false;$('mtSave').disabled=false;$('mtBar').style.width='0%'}}}
  const md=mtDefaults();$('mtW').value=md.wz;$('mtAz').value=md.az;$('mtEl').value=md.el;$('mtSh').value=Math.round(md.sh*100);
  m.classList.add('on');m.classList.remove('clean');const iw=mtImg.naturalWidth||mtImg.width,ih=mtImg.naturalHeight||mtImg.height,cv=$('mtCv'),sc=Math.min(1,1100/Math.max(iw,ih));cv.width=Math.round(iw*sc);cv.height=Math.round(ih*sc);
  requestAnimationFrame(()=>{mtHandles();mtPreview()})}
$('vMont').onclick=openMont;
{const _u=useClientPhoto;useClientPhoto=function(t){_u(t);if(t&&t.image){mtSetPhoto(t.image);if(S.mont)S.mont.p=null;if(S.base==='mural'||S.decor==='photo')setTimeout(openMont,300)}}}
addEventListener('resize',()=>{if($('mt')&&$('mt').classList.contains('on'))mtHandles()});
"""
rep("let rpStop=false;", JS+"let rpStop=false;")
open(path,'w',encoding='utf-8').write(s);print('ok fixes18')
