const {chromium}=require('playwright');
(async()=>{
 const [file,out]=process.argv.slice(2);
 const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const p=await b.newPage({viewport:{width:1280,height:820}});
 const errs=[];p.on('pageerror',e=>errs.push(String(e)));
 await p.goto('file://'+file);await p.waitForTimeout(5000);
 await p.click("text=C'est parti").catch(()=>{});
 await p.click('#tpls button >> nth=2',{force:true});await p.waitForTimeout(2500);
 const cases=[['f_pierre',{finish:'or_feuille',face:'#ffffff'}]];
 for(const [id,o] of cases){
  await p.evaluate(o=>{const T=window.__atelier._t;T.set(Object.assign({decor:'lieu',base:'mural'},o));T.ui();T.build&&T.build(true);T.stage()},o);
  await p.evaluate(()=>{document.querySelector('#lieux .lcats span[data-c="f"]').click()});
  await p.evaluate(id=>document.querySelector(`#lieux button[data-f="${id}"]`).click(),id);
  await p.waitForFunction(()=>{const L=window.__atelier._t.LIEU;for(const k in L){if(!L[k].tex)return false}return true},{timeout:60000});await p.waitForTimeout(2500);
  const t0=Date.now();
  const r=await p.evaluate(async()=>{const c=await window.__rp(1200,800,24,()=>true);return c.toDataURL('image/jpeg',.9)});
  console.log(id,'render ms',Date.now()-t0);require('fs').writeFileSync(out+'_'+id+'.jpg',Buffer.from(r.split(',')[1],'base64'));
 }
 console.log('errors',JSON.stringify(errs.slice(0,10)));await b.close();})();
