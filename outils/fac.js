const {chromium}=require('playwright');
(async()=>{
 const [file,out,ids]=process.argv.slice(2);
 const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const p=await b.newPage({viewport:{width:1280,height:820}});
 const errs=[];p.on('pageerror',e=>errs.push(String(e)));p.on('console',m=>{if(m.type()==='error')errs.push('c:'+m.text())});
 await p.goto('file://'+file);await p.waitForTimeout(5000);
 await p.click("text=C'est parti").catch(()=>{});
 await p.click('#tpls button >> nth=2',{force:true});await p.waitForTimeout(2500);
 await p.evaluate(()=>{const T=window.__atelier._t;T.set({decor:'lieu',base:'mural'});T.ui();T.build&&T.build(true);T.stage()});
 await p.evaluate(()=>{document.querySelector('#lieux .lcats span[data-c="f"]').click()});
 console.log(await p.evaluate(()=>document.querySelector('#lieux').innerText.slice(0,300)));
 for(const id of ids.split(',')){
  await p.evaluate(id=>document.querySelector(`#lieux button[data-f="${id}"]`).click(),id);
  await p.waitForTimeout(800);
  const st=await p.evaluate(()=>{const S=window.__atelier._t.S||{};return JSON.stringify({})});
  await p.waitForFunction(()=>{const T=window.__atelier._t;const L=T.LIEU;for(const k in L){if(!L[k].tex)return false}return true},{timeout:60000});
  await p.waitForTimeout(2500);
  const a=await p.evaluate(()=>window.__atelier._t.photo(1200,800,"image/jpeg",.88));require('fs').writeFileSync(out+'_'+id+'.jpg',Buffer.from(a.split(',')[1],'base64'));
 }
 console.log('errors',JSON.stringify(errs.slice(0,10)));await b.close();})();
