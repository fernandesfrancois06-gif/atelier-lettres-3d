const {chromium}=require('playwright');
(async()=>{
 const [file,out]=process.argv.slice(2);
 const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const p=await b.newPage({viewport:{width:1280,height:900}});
 const errs=[];p.on('pageerror',e=>errs.push(String(e)));
 await p.goto('file://'+file);await p.waitForTimeout(5000);
 await p.click("text=C'est parti").catch(()=>{});
 const desc=async()=>(await p.$$eval('#askProps .prop small:first-of-type',a=>a.map(x=>x.textContent))).join(' | ');
 await p.fill('#askText','Pour la boulangerie Martin, le mot BOULANGERIE en lettres dorées de 30 cm, pose sur la façade, livraison le 15 janvier');
 await p.click('#askGo');await p.waitForTimeout(4000);console.log('1:',await desc());
 await p.click('#askMore');await p.waitForTimeout(4000);console.log('2:',await desc(),'|',await p.textContent('#toast'));
 await p.screenshot({path:out,type:'jpeg',quality:85,fullPage:false});
 await p.fill('#askText','3 autres idées');await p.click('#askGo');await p.waitForTimeout(4000);console.log('3:',await desc(),'| txt=',(await p.inputValue('#askText')).slice(0,30));
 await p.fill('#askText','Mariage de Julie et Karim : « LOVE » 1 m posé au sol');await p.click('#askGo');await p.waitForTimeout(4000);console.log('4:',await desc());
 await p.click('#askMore');await p.waitForTimeout(4000);console.log('5:',await desc());
 await p.click('#askProps .prop >> nth=0',{force:true});await p.waitForTimeout(3000);
 await p.fill('#cmdIn','d\'autres propositions');await p.press('#cmdIn','Enter');await p.waitForTimeout(5000);console.log('6 home',await p.isVisible('#sHome'),await desc());
 console.log('errors',JSON.stringify(errs.slice(0,10)));await b.close();})();
