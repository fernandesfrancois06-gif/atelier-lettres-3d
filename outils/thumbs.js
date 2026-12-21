const {chromium}=require('playwright');
(async()=>{
 const [file,out]=process.argv.slice(2);
 const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const p=await b.newPage({viewport:{width:1280,height:820}});
 await p.goto('file://'+file);await p.waitForTimeout(5000);
 await p.click("text=C'est parti").catch(()=>{});
 await p.click('#tpls button >> nth=0',{force:true});await p.waitForTimeout(2500);
 await p.evaluate(()=>{const T=window.__atelier._t;T.set({decor:'lieu',base:'mural'});T.ui();T.build&&T.build(true);T.stage()});
 await p.evaluate(()=>{document.querySelector('#lieux .lcats span[data-c="f"]').click()});
 const ids=await p.$$eval('#lieux button[data-f]',a=>a.map(x=>x.dataset.f));
 for(const id of ids){
  await p.evaluate(id=>document.querySelector(`#lieux button[data-f="${id}"]`).click(),id);
  await p.waitForFunction(()=>{const L=window.__atelier._t.LIEU;for(const k in L){if(!L[k].tex)return false}return true},{timeout:60000});await p.waitForTimeout(2500);
  const a=await p.evaluate(()=>window.__atelier._t.photo(480,300,"image/jpeg",.9));require('fs').writeFileSync(out+id+'.jpg',Buffer.from(a.split(',')[1],'base64'));
 }
 await b.close();})();
