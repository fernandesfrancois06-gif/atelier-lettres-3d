const {chromium}=require('playwright');
(async()=>{
 const [file,logo,out]=process.argv.slice(2);
 const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const p=await b.newPage({viewport:{width:1440,height:900}});
 const errs=[];p.on('pageerror',e=>errs.push(String(e)));p.on('console',m=>{if(!/WebGL/.test(m.text()))errs.push(m.type()+': '+m.text())});
 await p.goto('file://'+file);await p.waitForTimeout(5000);
 await p.click("text=C'est parti").catch(()=>{});
 await p.click('#tpls button >> nth=1',{force:true});await p.waitForTimeout(3000);
 await p.click('#steps button[data-s="2"]',{force:true});await p.waitForTimeout(800);
 await p.setInputFiles('#logoFile',logo);
 for(let i=0;i<20;i++){await p.waitForTimeout(1500);const t=await p.textContent('#toast');if(/Logo|logo|image|PDF|SVG/.test(t)){console.log('toast',t);break}}
 await p.waitForTimeout(3000);
 console.log('ed',await p.isVisible('#sEd'),'home',await p.isVisible('#sHome'));
 await p.screenshot({path:out});
 console.log('errors',JSON.stringify(errs.slice(0,10)));await b.close();})();
