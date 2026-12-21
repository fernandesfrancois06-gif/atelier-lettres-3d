const {chromium}=require('playwright');
(async()=>{
 const [file,logo,out]=process.argv.slice(2);
 const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const p=await b.newPage({viewport:{width:1280,height:820},deviceScaleFactor:1});
 const errs=[];p.on('pageerror',e=>errs.push(String(e)));
 await p.goto('file://'+file);await p.waitForTimeout(5000);
 await p.click("text=C'est parti").catch(()=>{});await p.waitForTimeout(500);
 await p.screenshot({path:out+'_home.jpg',type:'jpeg',quality:85});
 await p.setInputFiles('#askLogo',logo);await p.waitForTimeout(800);
 console.log('lbl',await p.textContent('#askLogoLbl'));
 await p.click('#tpls button >> nth=1',{force:true});
 for(let i=0;i<20;i++){await p.waitForTimeout(1500);const t=await p.textContent('#toast');if(/Logo ajout|logo|redessin/.test(t)&&!/enregistré/.test(t)){console.log('toast',t);break}}
 await p.waitForTimeout(2500);
 console.log('logoOpts visible',await p.isVisible('#logoOpts'),'ed',await p.isVisible('#sEd'));
 await p.click('#steps button[data-s="2"]',{force:true});await p.waitForTimeout(800);
 await p.screenshot({path:out+'_ed.jpg',type:'jpeg',quality:85});
 await p.setInputFiles('#vLogo',logo);await p.waitForTimeout(6000);console.log('toast2',await p.textContent('#toast'));
 console.log('errors',JSON.stringify(errs.slice(0,10)));await b.close();})();
