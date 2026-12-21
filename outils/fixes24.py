import sys
path=sys.argv[1]; s=open(path,encoding='utf-8').read()
if 'SALON EXPO (2026-12)' in s: print('déjà'); sys.exit()
def rep(a,b):
    global s; assert s.count(a)==1,(a[:60],s.count(a)); s=s.replace(a,b)
rep("{const fv=d==='lieu'?50:32;","{const fv=d==='lieu'?50:d==='expo'?42:32;")
rep("stand:'studio_small_09',","stand:'studio_small_09',expo:'photo_studio_loft_hall',")
rep("['stand','Stand salon','linear-gradient(#f5f5f3 55%,#3d4452 55%)'],","['stand','Stand salon','linear-gradient(#f5f5f3 55%,#3d4452 55%)'],['expo','Salon expo','linear-gradient(90deg,#e8473c 0 18%,#f4f4f2 18% 40%,#2f6fd6 40% 58%,#f4f4f2 58% 80%,#1f9d6b 80%) top/100% 45% no-repeat,linear-gradient(#cfd3da 45%,#3e4a63 45%)'],")
JS=r"""
  if(d==='expo'){ /* SALON EXPO (2026-12) : hall d'exposition, stands voisins, produits et visiteurs */
    sun.intensity=night?.12:.85;hemi.intensity=night?.05:.18;fill.intensity=night?.02:.12;R.toneMappingExposure=night?1.05:.85;let sd=7;const rnd=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};
    scene.background=new THREE.Color(night?0x0c0d12:0xd6dae1);scene.fog=new THREE.Fog(night?0x0c0d12:0xd6dae1,1600,5200);
    const SW=Math.max(stats.W*1.5+120,420),SD=Math.max(320,span*1.4),bz=mural?0:back;const zc=bz+SD/2;
    // sol du hall + allées moquette
    const HW=7000,HD=6000;box_(HW,2,HD,c.x,-1.2,bz-HD/2+1400,pbr('sol_beton',HW,HD,new THREE.Color(night?.3:.8,night?.3:.8,night?.32:.82),.6)||M({color:lin(night?'#2a2b2e':'#9a9893'),roughness:.6}));
    box_(SW,1.4,SD+200,c.x,-.2,zc+100,M({color:lin(night?'#2a0f12':'#5a161c'),roughness:1}));
    box_(HW,1,300,c.x,-.4,bz+SD+260,M({color:lin(night?'#1e2330':'#4b5772'),roughness:1}));
    // stand du client : cloison du fond + profils alu + bandeau
    const wh=Math.max(260,span*1.25);const panel=M({color:lin(night?'#2b2d33':'#f7f7f5'),roughness:.8}),alu=M({color:0xc4c8ce,metalness:1,roughness:.3});
    if(mural){box_(SW,wh,4,c.x,wh/2,bz-2,panel);for(let x=-SW/2;x<=SW/2+1;x+=SW/Math.max(2,Math.round(SW/100)))box_(4,wh,6,c.x+x,wh/2,bz,alu);box_(SW+8,6,6,c.x,wh,bz,alu);
    [-1,1].forEach(sg=>{box_(4,wh,SD*.55,c.x+sg*SW/2,wh/2,bz+SD*.275,panel);box_(6,wh,6,c.x+sg*SW/2,wh/2,bz+SD*.55,alu)})}
    else{box_(SW+10,3,6,c.x,1.5,zc+100+(SD+200)/2,alu);box_(SW+10,3,6,c.x,1.5,zc+100-(SD+200)/2,alu)}
    const NAMES=['NOVA','KUBE','OCÉA','TERRA','PIXEL','SOLARIS','VERTIGO','MAISON M','BIOLAB','ALTO','ZÉNITH','LUMEN','ORIGAMI','ATLAS'];
    const COLS2=['#e8473c','#2f6fd6','#1f9d6b','#f2a516','#7a4bd8','#111317','#e2337a','#0ea5b7'];
    const fascia=(txt,col)=>{const cv=document.createElement('canvas');cv.width=512;cv.height=96;const g=cv.getContext('2d');g.fillStyle=col;g.fillRect(0,0,512,96);g.fillStyle='#fff';g.font='bold 54px Montserrat, Arial, sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText(txt,256,52);const t=new THREE.CanvasTexture(cv);t.encoding=THREE.sRGBEncoding;t.anisotropy=4;return M({map:t,roughness:.6,emissive:night?new THREE.Color(.25,.25,.25):new THREE.Color(0,0,0),emissiveMap:night?t:null})};
    const skin=['#f1c7a5','#d9a07a','#a8714f','#6e4630','#f5d2b8'],cloth=['#1d2433','#3b4252','#7a1f2b','#2c5e8f','#e8e3d8','#556b2f','#202020','#8a5a3b','#b9c2cf','#5b2a86'];
    const MS={};const mat=(c,r)=>MS[c+r]||(MS[c+r]=M({color:lin(c),roughness:r}));
    const person=(x,z,ry,h)=>{const g=new THREE.Group();const k=h/175,top=cloth[(rnd()*cloth.length)|0],leg=cloth[(rnd()*4)|0],sk=skin[(rnd()*skin.length)|0];
      const add=(geo,m,px,py,pz)=>{const o=new THREE.Mesh(geo,m);o.position.set(px,py,pz);o.castShadow=true;g.add(o);return o};
      [-9,9].forEach(px=>{add(new THREE.CylinderGeometry(6.5,5,86,10),mat(leg,.85),px,43,0);add(new THREE.BoxGeometry(11,6,24),mat('#151515',.5),px,3,4)});
      add(new THREE.CylinderGeometry(19,16,62,14).scale(1,1,.62),mat(top,.8),0,118,0);add(new THREE.SphereGeometry(19,14,10).scale(1,.4,.62),mat(top,.8),0,148,0);
      [-23,23].forEach(px=>{const a=add(new THREE.CylinderGeometry(5,4.2,60,10),mat(top,.8),px,118,0);a.rotation.z=px>0?-.08:.08;add(new THREE.SphereGeometry(4.6,10,8),mat(sk,.6),px*1.08,86,0)});
      add(new THREE.CylinderGeometry(5.5,6,10,10),mat(sk,.6),0,155,0);add(new THREE.SphereGeometry(11,16,12).scale(.9,1.12,1),mat(sk,.55),0,169,0);
      if(rnd()<.6){const hc=['#1b1410','#3a2617','#6b4a2b','#bfa37a','#8c8c8c'][(rnd()*5)|0];add(new THREE.SphereGeometry(11.6,16,12,0,Math.PI*2,0,Math.PI*.55).scale(.92,1.1,1.04),mat(hc,.9),0,171,-.5)}
      if(rnd()<.3){const t=add(new THREE.BoxGeometry(22,15,1.2),mat('#111',.3),-14,108,16);t.rotation.x=-.9}
      g.scale.setScalar(k);g.position.set(x,0,z);g.rotation.y=ry;set.add(g)};
    const product=(x,z,col)=>{const r=rnd();
      if(r<.3){box_(70,200,3,x,100,z,M({color:lin(col),roughness:.6}),true);box_(76,8,26,x,4,z,alu)}
      else if(r<.55){box_(110,8,55,x,100,z,M({color:lin('#f3f3f1'),roughness:.35}),true);box_(100,96,45,x,48,z,M({color:lin(col),roughness:.6}),true);[0,1,2].forEach(i=>box_(16,12+rnd()*22,16,x-30+i*30,112,z,M({color:lin(COLS2[(rnd()*8)|0]),roughness:.45}),true))}
      else if(r<.75){box_(4,150,4,x,75,z,alu);const sc=box_(120,70,5,x,165,z,M({color:0x090a0c,roughness:.2}),true);const em=new THREE.Mesh(new THREE.PlaneGeometry(112,63),new THREE.MeshBasicMaterial({color:new THREE.Color(col).multiplyScalar(night?1.3:.9)}));em.position.set(x,165,z+2.6);set.add(em)}
      else{const pot=new THREE.Mesh(new THREE.CylinderGeometry(20,15,45,16),M({color:lin('#e9e6df'),roughness:.5}));pot.position.set(x,22,z);pot.castShadow=true;set.add(pot);const lf=new THREE.Mesh(new THREE.IcosahedronGeometry(42,1),M({color:lin('#2f6b2f'),roughness:.9}));lf.position.set(x,95,z);lf.scale.set(1,1.4,1);lf.castShadow=true;set.add(lf)}};
    // stands voisins (2 rangées derrière + côtés)
    let ni=0;const SN=300,SH=250;
    const stand=(x,z,face)=>{const col=COLS2[(rnd()*COLS2.length)|0],nm=NAMES[ni++%NAMES.length];
      box_(SN,SH,4,x,SH/2,z-SN/2*face,panel);box_(4,SH,SN,x-SN/2,SH/2,z,panel);
      box_(SN,4,SN,x,-.1,z,M({color:lin(['#3e4a63','#5a2a2a','#2b4a3a','#4b4b4b'][(rnd()*4)|0]),roughness:1}));
      const f=box_(SN*.8,44,6,x,SH+28,z+SN/2*face*.2,fascia(nm,col));if(face<0)f.rotation.y=Math.PI;
      product(x-60+rnd()*40,z-SN*.25*face,col);if(rnd()<.8)product(x+70,z+SN*.05*face,col);
      if(rnd()<.85)person(x+(rnd()-.5)*SN*.5,z+SN*.3*face,face<0?Math.PI:0,165+rnd()*20)};
    const gap=SN+40,rowZ=bz-260;
    for(let i=-6;i<=6;i++){if(Math.abs(i*gap)<SW/2+SN+150)continue;stand(c.x+i*gap,bz+SN/2-20,1)}
    for(let i=-6;i<=6;i++)stand(c.x+i*gap+gap/2,rowZ-SN/2-380,1);
    for(let i=-6;i<=6;i++)stand(c.x+i*gap,rowZ-SN*1.5-980,1);
    for(let i=-6;i<=6;i++)stand(c.x+i*gap+gap/2,bz+SD+560+SN/2,-1);
    // visiteurs dans les allées (pas devant les lettres)
    for(let i=0;i<26;i++){let x=c.x+(rnd()-.5)*4200;const z=[bz+SD+200+rnd()*120,rowZ-120-rnd()*120,rowZ-SN-560-rnd()*160][(rnd()*3)|0];if(Math.abs(x-c.x)<SW*.6&&z>bz)x+=Math.sign(x-c.x||1)*SW;person(x,z,rnd()*Math.PI*2,158+rnd()*28)}
    // charpente et éclairage du hall
    const tm=M({color:0x9aa0a8,metalness:.8,roughness:.4,wireframe:true});for(let k=-3;k<=2;k++){const tr=new THREE.Mesh(new THREE.BoxGeometry(HW,60,60),tm);tr.position.set(c.x,1100,bz+k*900);set.add(tr)}
    const lm=new THREE.MeshBasicMaterial({color:new THREE.Color(1,.98,.92).multiplyScalar(night?1.6:1.2)});for(let k=-3;k<=2;k++)for(let i=-5;i<=5;i++){const l=new THREE.Mesh(new THREE.BoxGeometry(120,8,30),lm);l.position.set(c.x+i*600,1060,bz+k*900+200);set.add(l)}
    box_(HW,1400,20,c.x,700,bz-3200,M({color:lin(night?'#1a1c22':'#c9ccd2'),roughness:.9}));
    const wm=new THREE.PointLight(0xfff2e0,night?.9:.15,span*6,2);wm.position.set(c.x,wh+120,bz+SD*.8);set.add(wm);
    {const tz=box.max.z+span*.9;const tr2=new THREE.Mesh(new THREE.BoxGeometry(SW,22,22),tm);tr2.position.set(c.x,Math.max(320,c.y*2+120),tz);set.add(tr2);
    for(let i=-1;i<=1;i++){const x=c.x+i*SW*.3;spot(x,Math.max(310,c.y*2+110),tz,x*.5+c.x*.5,c.y,box.max.z,0xfff4e6,night?2.4:.55,.45,i===0)}}}
"""
rep("  if(d==='bois'){ // salle de réception",JS+"  if(d==='bois'){ // salle de réception")
open(path,'w',encoding='utf-8').write(s);print('ok fixes24')
