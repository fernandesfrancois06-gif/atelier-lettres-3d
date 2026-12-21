const {chromium}=require('playwright');(async()=>{const [,,file,vw,vh,mob]=process.argv;const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:+vw,height:+vh},deviceScaleFactor:1,isMobile:!!+mob,hasTouch:!!+mob});const errs=[];p.on('pageerror',e=>errs.push(e.stack.slice(0,400)));
await p.goto('file://'+file);await p.waitForTimeout(5000);const tag=vw+'x'+vh;
await p.screenshot({path:`/tmp/simp/${tag}_00help.png`});await p.click('#helpOk');await p.waitForTimeout(500);await p.screenshot({path:`/tmp/simp/${tag}_0home.png`});
await p.click('#hNew');await p.waitForTimeout(2500);await p.screenshot({path:`/tmp/simp/${tag}_1texte.png`});
await p.click('#steps button[data-s="4"]');await p.waitForTimeout(800);await p.screenshot({path:`/tmp/simp/${tag}_2couleur.png`});
// choisir brut puis une couleur => repasse en peint
await p.click('#fins button[data-k="brut"]');await p.waitForTimeout(600);await p.click('#swF .bigc[title^="Bleu (RAL"]');await p.waitForTimeout(800);
console.log('finish',await p.evaluate(()=>document.querySelector('#fins button[aria-pressed=true]')?.dataset.k));
await p.click('#swF summary');await p.waitForTimeout(300);await p.screenshot({path:`/tmp/simp/${tag}_2b.png`});
await p.click('#p4 .next');await p.waitForTimeout(800);await p.screenshot({path:`/tmp/simp/${tag}_3lieu.png`});
await p.click('#p5 .next');await p.waitForTimeout(800);await p.screenshot({path:`/tmp/simp/${tag}_4res.png`});
await p.click('#p8 [data-go="6"]');await p.waitForTimeout(800);await p.screenshot({path:`/tmp/simp/${tag}_5prix.png`});
await p.click('#nMode');await p.waitForTimeout(800);await p.screenshot({path:`/tmp/simp/${tag}_6expert.png`});
console.log('steps visible expert',await p.evaluate(()=>[...document.querySelectorAll('#steps button')].filter(b=>b.offsetParent).length));
await p.click('#nMode');await p.waitForTimeout(500);
console.log('ERRS',JSON.stringify(errs));await b.close()})();
