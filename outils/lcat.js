const {chromium}=require('playwright');(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:1440,height:900}});const errs=[];p.on('pageerror',e=>errs.push(String(e).slice(0,200)));
await p.goto(process.argv[2]);await p.waitForTimeout(4000);await p.evaluate(()=>{const h=document.getElementById('helpOk');h&&h.click()});
await p.click('#hNew');await p.waitForTimeout(2000);await p.click('#steps button[data-s="5"]');await p.waitForTimeout(500);
await p.click('#decor button:has-text("Lieux réels")');await p.waitForTimeout(1000);
for(const c of ['g','m']){await p.click(`#lieux .lcats span[data-c="${c}"]`);await p.waitForTimeout(400);await p.click('#lieux button[data-l]');await p.waitForTimeout(4000);await p.screenshot({path:`/tmp/lcat_${c}.png`})}
console.log('ERRS',JSON.stringify(errs));await b.close()})();
