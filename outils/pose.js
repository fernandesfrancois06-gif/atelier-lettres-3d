const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader']});
 const p=await b.newPage();await p.goto('file:///root/w/final11_test.html');await p.waitForTimeout(4000);
 const code=require('fs').readFileSync('/tmp/mtpose.js','utf8');
 const r=await p.evaluate(code=>{eval(code+';window.__mp=mtPose');const pts=[[0.3811,0.2859],[0.7527,0.3195],[0.751,0.437],[0.3815,0.4289]];const iw=2400,ih=1600,Wz=400;const po=__mp(pts,iw,ih,Wz);
   const cam=new THREE.PerspectiveCamera(po.fov,iw/ih,1,1e5);cam.position.copy(po.C);cam.quaternion.copy(po.q);cam.updateMatrixWorld();
   const W=[[0,po.Hz],[Wz,po.Hz],[Wz,0],[0,0]].map(([x,y])=>{const v=new THREE.Vector3(x,y,0).project(cam);return[(v.x+1)/2,(1-v.y)/2].map(n=>+n.toFixed(4))});return {W,f:po.f,Hz:po.Hz,C:po.C,ok:po.ok}},code);
 console.log(JSON.stringify(r));await b.close()})();
