const {chromium}=require('playwright');
(async()=>{
 const [file,out,ids,base]=process.argv.slice(2);
 const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
 const p=await b.newPage({viewport:{width:1280,height:800}});
 const errs=[];p.on('pageerror',e=>errs.push(String(e)));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
 await p.goto('file://'+file,{waitUntil:'load',timeout:120000});
 await p.waitForTimeout(8000);
 if(base)await p.evaluate(b=>{const T=window.__atelier._t;T.set(JSON.parse(b));T.ui();T.build(true)},base);
 for(const idr of ids.split(",").flatMap(i=>[0,90,180,270].map(r=>i+":"+r))){const [id,rr]=idr.split(":");
  await p.evaluate(([id,rr])=>{const T=window.__atelier._t;T.set({decor:"lieu",lieu:id,lieuRot:+rr});T.ui();T.stage()},[id,rr]);
  await p.waitForFunction(id=>{const L=window.__atelier._t.LIEU;return L[id]&&L[id].tex},id,{timeout:60000}).catch(()=>errs.push('timeout '+id));
  await p.evaluate(()=>{const T=window.__atelier._t;T.stage();T.fit(1)});await p.waitForTimeout(800);
  const data=await p.evaluate(()=>window.__atelier._t.photo(480,320,"image/jpeg",.8));
  require('fs').writeFileSync(out+'/'+id+'_'+rr+'.jpg',Buffer.from(data.split(',')[1],'base64'));
 }
 console.log('errors:',JSON.stringify(errs.slice(0,10)));
 await b.close();
})();
