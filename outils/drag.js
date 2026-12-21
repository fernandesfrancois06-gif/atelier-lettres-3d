const {chromium}=require('playwright');
(async()=>{
 const [file,out]=process.argv.slice(2);
 const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const p=await b.newPage({viewport:{width:1280,height:820}});
 const errs=[];p.on('pageerror',e=>errs.push(String(e)));
 await p.goto('file://'+file);await p.waitForTimeout(5000);
 await p.click("text=C'est parti").catch(()=>{});
 await p.click('#tpls button >> nth=1',{force:true});await p.waitForTimeout(2500);
 await p.evaluate(()=>{const T=window.__atelier._t;T.set({decor:'lieu',lieu:'hansaplatz',lieuRot:0});T.ui();T.stage()});
 await p.waitForFunction(()=>{const L=window.__atelier._t.LIEU['hansaplatz'];return L&&L.tex},{timeout:60000});
 await p.evaluate(()=>{const T=window.__atelier._t;T.ui();T.stage();T.fit(1)});await p.waitForTimeout(1500);
 await p.screenshot({path:out+'_a.jpg',type:'jpeg',quality:75});
 const box=await p.$eval('#view canvas',c=>{const r=c.getBoundingClientRect();return{x:r.left,y:r.top,w:r.width,h:r.height}});
 // trouver un point sur les lettres : balayer
 let pt=null;for(let yy=0.35;yy<0.7&&!pt;yy+=0.04)for(let xx=0.3;xx<0.7&&!pt;xx+=0.04){await p.mouse.move(box.x+box.w*xx,box.y+box.h*yy);await p.waitForTimeout(60);const c=await p.$eval('#view canvas',c=>c.style.cursor);if(c==='grab')pt=[box.x+box.w*xx,box.y+box.h*yy]}
 console.log('grab point',pt);
 await p.mouse.down();for(let i=1;i<=10;i++){await p.mouse.move(pt[0]-25*i,pt[1]+8*i);await p.waitForTimeout(40)}await p.mouse.up();await p.waitForTimeout(1200);
 await p.screenshot({path:out+'_b.jpg',type:'jpeg',quality:75});
 await p.click('#placePad [data-mode=up]');
 const pt2=[pt[0]-250,pt[1]+80];await p.mouse.move(pt2[0],pt2[1]);await p.mouse.down();for(let i=1;i<=10;i++){await p.mouse.move(pt2[0],pt2[1]-15*i);await p.waitForTimeout(40)}await p.mouse.up();await p.waitForTimeout(1200);
 console.log('ly',await p.textContent('#vLY'));
 await p.screenshot({path:out+'_c.jpg',type:'jpeg',quality:75});
 console.log('errors',JSON.stringify(errs.slice(0,10)));await b.close();})();
