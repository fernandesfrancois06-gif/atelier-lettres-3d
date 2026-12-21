const {chromium}=require('playwright');(async()=>{const [file,out]=process.argv.slice(2);const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:1280,height:820}});const errs=[];p.on('pageerror',e=>errs.push(String(e)));
await p.goto('file://'+file);await p.waitForTimeout(5000);await p.click("text=C'est parti").catch(()=>{});
await p.click('#tpls button >> nth=1',{force:true});await p.waitForTimeout(2500);
await p.evaluate(()=>{const T=window.__atelier._t;T.set({decor:'expo'});T.ui();T.stage();T.fit&&T.fit()});await p.waitForTimeout(2500);
await p.screenshot({path:out+'_screen.png'});
const r=await p.evaluate(async()=>{const c=await window.__rp(1200,800,16,()=>true);return c.toDataURL('image/jpeg',.9)});
require('fs').writeFileSync(out+'.jpg',Buffer.from(r.split(',')[1],'base64'));console.log('errors',JSON.stringify(errs.slice(0,5)));await b.close()})();
