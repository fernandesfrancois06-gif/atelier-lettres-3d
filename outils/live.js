const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 for(const vp of [{width:1440,height:900},{width:390,height:844,isMobile:true,hasTouch:true}]){
 const ctx=await b.newContext({viewport:{width:vp.width,height:vp.height},isMobile:!!vp.isMobile,hasTouch:!!vp.hasTouch});const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(String(e)));p.on('console',m=>{if(m.type()==='error')errs.push('c:'+m.text().slice(0,200))});
 await p.goto('https://fernandesfrancois06-gif.github.io/atelier-lettres-3d/');await p.waitForTimeout(8000);
 await p.screenshot({path:`/tmp/live_${vp.width}_0.jpg`,type:'jpeg',quality:70});
 await p.click("text=C'est parti").catch(()=>{});await p.waitForTimeout(500);
 await p.evaluate(()=>document.querySelector('#tpls button').click());await p.waitForTimeout(4000);
 await p.screenshot({path:`/tmp/live_${vp.width}_1.jpg`,type:'jpeg',quality:70});
 console.log(vp.width,'errors',JSON.stringify(errs.slice(0,8)));await ctx.close()}
 await b.close()})();
