const {chromium}=require('playwright');
(async()=>{
 const [file,out]=process.argv.slice(2);
 const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const p=await b.newPage({viewport:{width:1280,height:900}});
 const errs=[];p.on('pageerror',e=>errs.push(String(e)));
 await p.goto('file://'+file);await p.waitForTimeout(5000);
 await p.click("text=C'est parti").catch(()=>{});
 let k=0;for(const t of ['Enseigne murale pour la boulangerie Chez Paul : PAUL 60 cm en feuille d or sur la façade','Lettres murales pour le cabinet Martin, MARTIN 40 cm noir au mur de la facade']){
  await p.fill('#askText',t);await p.click('#askGo');await p.waitForFunction(()=>!document.getElementById('askOut').hidden&&document.querySelectorAll('#askProps .prop').length,{timeout:120000});await p.waitForTimeout(800);
  console.log(t.slice(0,20),await p.$$eval('#askProps .prop small:first-of-type',a=>a.map(x=>x.textContent).join(' | ')));
  await (await p.$('#askProps')).screenshot({path:out+'_'+(k++)+'.jpg',type:'jpeg',quality:78})}
 console.log('errors',JSON.stringify(errs.slice(0,10)));await b.close();})();
