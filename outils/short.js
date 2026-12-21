const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const p=await b.newPage({viewport:{width:1280,height:529}});const errs=[];p.on('pageerror',e=>errs.push(String(e)));
 await p.goto('file://'+process.argv[2]);await p.waitForTimeout(5000);await p.click("text=C'est parti").catch(()=>{});
 await p.evaluate(()=>{[...document.querySelectorAll('#tpls button')].find(x=>/Enseigne/.test(x.textContent)).click()});
 await p.waitForFunction(()=>{const L=window.__atelier._t.LIEU;const k=Object.keys(L);return k.length&&k.every(x=>L[x].tex)},{timeout:60000}).catch(()=>errs.push('lieu timeout'));await p.waitForTimeout(3000);
 await p.screenshot({path:'/tmp/short.jpg',type:'jpeg',quality:75});
 console.log('errors',JSON.stringify(errs));await b.close()})();
