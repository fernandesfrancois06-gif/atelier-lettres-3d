const {chromium}=require('playwright');
(async()=>{
 const [file,out,ids]=process.argv.slice(2);
 const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const p=await b.newPage({viewport:{width:1280,height:820}});
 const errs=[];p.on('pageerror',e=>errs.push(String(e)));
 await p.goto('file://'+file);await p.waitForTimeout(5000);
 await p.click("text=C'est parti").catch(()=>{});
 await p.click('#tpls button >> nth=0',{force:true});await p.waitForTimeout(2500);
 await p.click('#steps button[data-s="5"]',{force:true});
 await p.evaluate(()=>{const T=window.__atelier._t;T.set({decor:'lieu',lieu:'gear_store',lieuRot:0});T.ui();T.stage()});
 await p.waitForTimeout(500);
 const n=await p.$$eval('#lieux .lcats span',a=>a.map(x=>x.textContent).join(' / '));console.log('cats',n);
 await p.click('#lieux .lcats span >> nth=3',{timeout:5000}).catch(e=>console.log('cat click fail'));await p.waitForTimeout(400);console.log('w count',await p.$$eval('#lieux button',a=>a.length));
 await p.evaluate(()=>document.getElementById('lieuBox').scrollIntoView());
 await p.screenshot({path:out+'_gal.jpg',type:'jpeg',quality:75});
 for(const id of ids.split(',')){
  await p.evaluate(id=>{const T=window.__atelier._t;T.set({decor:'lieu',lieu:id,lieuRot:0});T.ui();T.stage()},id);
  await p.waitForFunction(id=>{const L=window.__atelier._t.LIEU[id];return L&&L.tex},id,{timeout:40000}).catch(()=>errs.push('timeout '+id));
  await p.evaluate(()=>{const T=window.__atelier._t;T.stage();T.fit(1)});await p.click('#vHuman');await p.waitForTimeout(1500);
  const data=await p.evaluate(()=>window.__atelier._t.photo(900,600,"image/jpeg",.85));
  require('fs').writeFileSync(out+'_'+id+'.jpg',Buffer.from(data.split(',')[1],'base64'));await p.click('#vHuman');
 }
 console.log('errors',JSON.stringify(errs.slice(0,10)));await b.close();})();
