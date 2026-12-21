const {chromium}=require('playwright');(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:1440,height:900}});const errs=[];p.on('pageerror',e=>errs.push(e.stack.slice(0,400)));
await p.goto('file://'+process.argv[2]);await p.waitForTimeout(4000);await p.evaluate(()=>{const h=document.getElementById('helpOk');h&&h.click()});
await p.click('#hNew');await p.waitForTimeout(2000);await p.click('#steps button[data-s="5"]');await p.waitForTimeout(500);
await p.click('#decor button[data-v="expo"]');await p.waitForTimeout(3000);await p.screenshot({path:'/tmp/expo1.png'});
await p.click('#vNight',{force:true}).catch(()=>{});await p.evaluate(()=>{const n=document.getElementById('night');n.click()});await p.waitForTimeout(2000);await p.screenshot({path:'/tmp/expo2.png'});
console.log('ERRS',JSON.stringify(errs));await b.close()})();
