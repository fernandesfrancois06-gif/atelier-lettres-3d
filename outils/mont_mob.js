const {chromium}=require('playwright');
(async()=>{const file=process.argv[2];
 const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const p=await b.newPage({viewport:{width:390,height:844},isMobile:true,hasTouch:true,deviceScaleFactor:1,acceptDownloads:true});const errs=[];p.on('pageerror',e=>errs.push(String(e)));p.on('console',m=>{if(m.type()==='error')errs.push('c:'+m.text())});
 await p.goto('file://'+file);await p.waitForTimeout(5000);await p.click("text=C'est parti").catch(()=>{});
 await p.evaluate(()=>document.querySelector('#tpls button').click());await p.waitForTimeout(2500);
 await p.evaluate(()=>{const T=window.__atelier._t;T.set({base:'mural',finish:'or_feuille',mont:{p:[[0.3811,0.2859],[0.7527,0.3195],[0.751,0.437],[0.3815,0.4289]],wz:400,az:-40,el:35,sh:.5}});T.ui();T.build(true);T.stage()});
 await p.setInputFiles('#vClient','/tmp/facade_test.jpg');await p.waitForTimeout(3000);
 await p.evaluate(()=>{const T=window.__atelier._t;T.set({mont:{p:[[0.3811,0.2859],[0.7527,0.3195],[0.751,0.437],[0.3815,0.4289]],wz:400,az:-40,el:35,sh:.5}});document.getElementById('mtAz').dispatchEvent(new Event('input'))});await p.waitForTimeout(1500);
 console.log('modal',await p.isVisible('#mt'),await p.textContent('#mtInfo'));
 await p.screenshot({path:'/tmp/mont_mob.jpg',type:'jpeg',quality:80});
 // glisser un coin
 const h=await p.$('#mt .hd[data-i="1"]');const bb=await h.boundingBox();await p.mouse.move(bb.x+15,bb.y+15);await p.mouse.down();await p.mouse.move(bb.x+25,bb.y+20,{steps:4});await p.mouse.up();await p.waitForTimeout(600);
 console.log('after drag',await p.textContent('#mtInfo'));
 await p.mouse.move(bb.x+25,bb.y+20);await p.mouse.down();await p.mouse.move(bb.x+15,bb.y+15,{steps:4});await p.mouse.up();await p.waitForTimeout(600);
 const t0=Date.now();const [dl]=await Promise.all([p.waitForEvent('download',{timeout:300000}),p.click('#mtSave')]);await dl.saveAs('/tmp/mont_mob_out.jpg');console.log('saved',dl.suggestedFilename(),Date.now()-t0,'ms');
 await p.click('#mtClose');await p.waitForTimeout(800);await p.screenshot({path:'/tmp/mont_mob_after.jpg',type:'jpeg',quality:70});
 console.log('errors',JSON.stringify(errs));await b.close()})();
