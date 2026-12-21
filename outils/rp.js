const {chromium}=require('playwright');
(async()=>{
 const [file,out]=process.argv.slice(2);
 const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const p=await b.newPage({viewport:{width:1280,height:820}});
 const errs=[];p.on('pageerror',e=>errs.push(String(e)));
 await p.goto('file://'+file);await p.waitForTimeout(5000);
 await p.click("text=C'est parti").catch(()=>{});
 await p.click('#tpls button >> nth=2',{force:true});await p.waitForTimeout(2500);
 await p.evaluate(()=>{const T=window.__atelier._t;T.set({decor:'lieu',lieu:'marry_hall',lieuRot:270,finish:'or_feuille'});T.ui();T.stage()});
 await p.waitForFunction(()=>{const L=window.__atelier._t.LIEU['marry_hall'];return L&&L.tex},{timeout:60000});
 await p.evaluate(()=>{const T=window.__atelier._t;T.ui();T.build&&T.build(true);T.stage();T.fit(1)});await p.waitForTimeout(1500);
 const a=await p.evaluate(()=>window.__atelier._t.photo(1200,800,"image/jpeg",.9));require('fs').writeFileSync(out+'_photo.jpg',Buffer.from(a.split(',')[1],'base64'));
 const t0=Date.now();
 const r=await p.evaluate(async()=>{const c=await window.__rp(1200,800,24,()=>true);return c.toDataURL('image/jpeg',.9)});
 console.log('render ms',Date.now()-t0);require('fs').writeFileSync(out+'_render.jpg',Buffer.from(r.split(',')[1],'base64'));
 
 console.log('errors',JSON.stringify(errs.slice(0,10)));await b.close();})();
