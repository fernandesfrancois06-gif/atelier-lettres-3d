const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:900,height:600}});const errs=[];p.on('pageerror',e=>errs.push(String(e).slice(0,200)));
await p.goto('http://localhost:8765/index.html');await p.waitForTimeout(4000);
await p.evaluate(()=>{const h=document.getElementById('helpOk');h&&h.click()});
await p.click('#hNew');await p.waitForTimeout(2000);
await p.click('#steps button[data-s="5"]');await p.waitForTimeout(500);
await p.click('#decor button[data-d="lieu"]').catch(async()=>{await p.click('#decor button:has-text("Lieux réels")')});await p.waitForTimeout(1500);
const L=fs.readFileSync('/root/ph/scripts/new_lieux2.txt','utf8').trim().split('\n').map(l=>l.split('|'));
for(const [n,lab,k,c] of L){if(fs.existsSync(`/tmp/rot/${n}_270.jpg`))continue;
 await p.evaluate(c=>{const s=document.querySelector(`#lieux .lcats span[data-c="${c}"]`);s&&s.click()},c);await p.waitForTimeout(300);
 await p.click(`#lieux button[data-l="${n}"]`);await p.waitForTimeout(3500);
 for(const r of [0,90,180,270]){await p.evaluate(r=>{const e=document.getElementById('lieuRot');e.value=r;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))},r);await p.waitForTimeout(700);
  await p.locator('#view canvas').first().screenshot({path:`/tmp/rot/${n}_${r}.jpg`,type:'jpeg',quality:60})}
 console.log('ok',n)}
console.log('ERRS',JSON.stringify(errs));await b.close()})();
