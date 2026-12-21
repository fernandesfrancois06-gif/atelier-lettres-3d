const {chromium}=require('playwright');
(async()=>{
 const [file]=process.argv.slice(2);
 const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const p=await b.newPage({viewport:{width:1440,height:900},acceptDownloads:true});
 const errs=[];p.on('pageerror',e=>errs.push(String(e)));
 await p.goto('file://'+file);await p.waitForTimeout(5000);await p.click("text=C'est parti").catch(()=>{});
 await p.fill('#askIn, textarea', 'MERCI en lettres blanches hauteur 40cm épaisseur 10cm sur socle').catch(e=>console.log('fill',String(e).slice(0,80)));
 await p.click('#askGo',{force:true});await p.waitForTimeout(8000);
 await p.screenshot({path:'/root/ph/ui/final_props.png'});
 await p.click('#askProps .prop >> nth=0',{force:true});await p.waitForTimeout(5000);
 await p.click('#steps button[data-s="7"]',{force:true});await p.waitForTimeout(1500);
 for(const k of ['bat','dxf','svg','png','stl']){const [d]=await Promise.all([p.waitForEvent('download',{timeout:90000}).catch(()=>null),p.click(`.exb[data-k="${k}"]`,{force:true})]);console.log(k,d?d.suggestedFilename():'AUCUN');}
 await p.click('#nBack',{force:true});await p.waitForTimeout(1500);console.log('home after back',await p.isVisible('#sHome'));
 await p.screenshot({path:'/root/ph/ui/final_home.png'});
 console.log('errors',JSON.stringify(errs));await b.close();})();
