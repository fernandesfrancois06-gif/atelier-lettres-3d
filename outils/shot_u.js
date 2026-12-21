const {chromium}=require('playwright');
(async()=>{
 const [file,out,ids,base]=process.argv.slice(2);
 const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
 const p=await b.newPage({viewport:{width:1280,height:800}});
 const errs=[];p.on('pageerror',e=>errs.push(String(e)));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
 await p.goto((file.startsWith("http")?"":"file://")+file,{waitUntil:'load',timeout:120000});
 await p.waitForTimeout(8000);
 if(base)await p.evaluate(b=>{const T=window.__atelier._t;T.set(JSON.parse(b));T.ui();T.build(true)},base);
 for(const id of ids.split(',')){
  await p.evaluate(id=>{const T=window.__atelier._t;T.set({decor:"lieu",lieu:id,});T.ui();T.stage()},id);
  await p.waitForFunction(id=>{const L=window.__atelier._t.LIEU;return L[id]&&L[id].tex},id,{timeout:60000}).catch(()=>errs.push('timeout '+id));
  await p.evaluate(()=>{const T=window.__atelier._t;T.stage();T.fit(1)});await p.waitForTimeout(2500);
  const data=await p.evaluate(()=>window.__atelier._t.photo(1200,800,"image/jpeg",.85));
  require('fs').writeFileSync(out+'/'+id+'.jpg',Buffer.from(data.split(',')[1],'base64'));
 }
 console.log('errors:',JSON.stringify(errs.slice(0,10)));
 await b.close();
})();
