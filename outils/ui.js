const {chromium}=require('playwright');
(async()=>{
 const [file,out,w,h]=process.argv.slice(2);
 const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
 const p=await b.newPage({viewport:{width:+w||1440,height:+h||900}});
 const errs=[];p.on('pageerror',e=>errs.push(String(e)));
 await p.goto((file.startsWith('http')?'':'file://')+file,{waitUntil:'load',timeout:120000});
 await p.waitForTimeout(6000);
 await p.click('text=C\'est parti').catch(()=>{});await p.waitForTimeout(500);await p.screenshot({path:out+'_home.png'});
 // ouvrir un exemple
 const ex=await p.$('text=Enseigne boutique');
 await p.evaluate(()=>{const T=window.__atelier&&window.__atelier._t;if(T){T.set({text:'BOULANGERIE',decor:'lieu',lieu:'leadenhall_market',lieuRot:0});}});
 
 if(ex){await ex.click();await p.waitForTimeout(6000);await p.screenshot({path:out+'_editor.png'});}
 for(const s of [2,4,5,6,7]){await p.click(`#steps button[data-s="${s}"]`).catch(()=>{});await p.waitForTimeout(1500);await p.screenshot({path:out+'_step'+s+'.png'});}
 console.log('errors',JSON.stringify(errs));await b.close();})();
