const {chromium}=require('playwright');
(async()=>{
 const [file,out,logo]=process.argv.slice(2);
 const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const p=await b.newPage({viewport:{width:1280,height:820},acceptDownloads:true});
 const errs=[];p.on('pageerror',e=>errs.push(String(e)));
 await p.goto('file://'+file);await p.waitForTimeout(5000);
 await p.click("text=C'est parti").catch(()=>{});
 await p.setInputFiles('#askPhoto',logo);await p.waitForTimeout(1500);console.log('ax visible',await p.isVisible('#askPhotoLbl + .ax'));
 await p.click('#askPhotoLbl + .ax');await p.waitForTimeout(600);console.log('after x',await p.textContent('#askPhotoLbl'));
 await p.click('#tpls button >> nth=1',{force:true});await p.waitForTimeout(2500);
 await p.setInputFiles('#vClient',logo);await p.waitForTimeout(2500);console.log('vClientX',await p.isVisible('#vClientX'));
 await p.setInputFiles('#vLogo',logo);await p.waitForTimeout(8000);console.log('vLogoX',await p.isVisible('#vLogoX'));
 await p.screenshot({path:out+'_ed.jpg',type:'jpeg',quality:75});
 await p.click('#vLogoX');await p.waitForTimeout(800);console.log('logo removed, x hidden',await p.isHidden('#vLogoX'));
 await p.click('#undoBar button');await p.waitForTimeout(1500);console.log('logo back',await p.isVisible('#vLogoX'));
 await p.click('#vClientX');await p.waitForTimeout(1000);console.log('photo removed',await p.isHidden('#vClientX'));
 await p.click('#nSave');await p.waitForTimeout(800);
 await p.click('#nBack');await p.waitForTimeout(1500);
 console.log('jobs',await p.$$eval('#jobs .job',a=>a.length));
 await p.screenshot({path:out+'_home.jpg',type:'jpeg',quality:75,fullPage:true});
 await p.click('#jobs .job .jdel');await p.waitForTimeout(800);console.log('after del jobs',await p.$$eval('#jobs .job',a=>a.length),'home',await p.isVisible('#sHome'));
 await p.click('#undoBar button');await p.waitForTimeout(800);console.log('restored',await p.$$eval('#jobs .job',a=>a.length));
 // fichiers : zip + stl
 await p.click('#jobs .job');await p.waitForTimeout(3000);await p.click('#nExport');await p.waitForTimeout(800);
 try{const [dl]=await Promise.all([p.waitForEvent('download',{timeout:240000}),p.click('#eAll')]);console.log('zip',dl.suggestedFilename())}catch(e){console.log('zip fail',String(e).slice(0,80))}
 await p.waitForFunction(()=>!document.getElementById('busy')||getComputedStyle(document.getElementById('busy')).display==='none'||!document.getElementById('busy').classList.contains('on'),{timeout:120000}).catch(()=>{});
 try{const [dl]=await Promise.all([p.waitForEvent('download',{timeout:120000}),p.click('#p7 .exb >> nth=7',{force:true})]);console.log('stl',dl.suggestedFilename())}catch(e){console.log('stl fail',String(e).slice(0,80))}
 console.log('errors',JSON.stringify(errs.slice(0,10)));await b.close();})();
