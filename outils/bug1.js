const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const p=await b.newPage({viewport:{width:1440,height:900}});p.on('pageerror',e=>console.log('ERR',e.stack.slice(0,900)));
 await p.goto('file://'+process.argv[2]);await p.waitForTimeout(5000);await p.click("text=C'est parti").catch(()=>{});
 await p.evaluate(()=>document.getElementById('hTarifs').click());await p.waitForTimeout(800);
 await b.close()})();
