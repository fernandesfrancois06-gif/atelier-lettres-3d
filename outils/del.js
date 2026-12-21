const {chromium}=require('playwright');
(async()=>{
 const [file]=process.argv.slice(2);
 const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const p=await b.newPage({viewport:{width:1440,height:900}});
 const errs=[];p.on('pageerror',e=>errs.push(String(e)));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
 await p.goto('file://'+file);await p.waitForTimeout(5000);
 await p.click("text=C'est parti").catch(()=>{});
 await p.click('text=Enseigne boutique');await p.waitForTimeout(3000);
 await p.click('#nSave');await p.waitForTimeout(800);
 await p.click('text=Supprimer ce dossier');await p.click('text=Touchez encore pour confirmer');await p.waitForTimeout(1500);
 console.log('home visible',await p.isVisible('#sHome'));await p.screenshot({path:'/root/ph/ui/del1.png'});
 await p.goBack().catch(e=>console.log('back',String(e).slice(0,80)));await p.waitForTimeout(1000);
 console.log('url',p.url().slice(-30));
 await p.screenshot({path:'/root/ph/ui/del0.png'});await p.click('text=Stand salon');await p.waitForTimeout(3000);
 console.log('editor visible',await p.isVisible('#sEd'));
 await p.screenshot({path:'/root/ph/ui/del.png'});
 console.log('errors',JSON.stringify(errs));await b.close();})();
