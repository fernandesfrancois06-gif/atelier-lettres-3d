const {chromium}=require('playwright');
(async()=>{
 const [file]=process.argv.slice(2);
 const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const p=await b.newPage({viewport:{width:1440,height:900}});
 const errs=[];p.on('pageerror',e=>errs.push(String(e)));p.on('console',m=>errs.push(m.type()+': '+m.text()));
 await p.goto('file://'+file);await p.waitForTimeout(5000);
 await p.click("text=C'est parti").catch(()=>{});
 await p.click('text=Enseigne boutique');await p.waitForTimeout(3000);
 const del=p.locator('#p1 button.btn.g.sm').first();
 console.log('label0',await del.textContent());
 await del.click({force:true});await p.waitForTimeout(500);console.log('label1',await del.textContent());
 await del.click({force:true});await p.waitForTimeout(3000);console.log('label2',await del.textContent());
 console.log('home',await p.isVisible('#sHome'),'ed',await p.isVisible('#sEd'),'undo',await p.isVisible('#undoBar.on'));await p.click('#undoBar button',{force:true});await p.waitForTimeout(1500);console.log('jobs',await p.locator('.job').count());
 console.log('errors',JSON.stringify(errs.filter(x=>!/WebGL/.test(x)).slice(0,12)));await b.close();})();
