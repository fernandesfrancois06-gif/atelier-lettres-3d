const {chromium}=require('playwright');
(async()=>{
 const [file,out]=process.argv.slice(2);
 const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const p=await b.newPage({viewport:{width:1280,height:900}});
 const errs=[];p.on('pageerror',e=>errs.push(String(e)));
 await p.goto('file://'+file);await p.waitForTimeout(5000);
 await p.click("text=C'est parti").catch(()=>{});
 let k=0;for(const t of ['Mariage de Julie et Karim : « LOVE » 1 m posé au sol','Stand salon : DISTRIHUB 80 cm de haut en bleu sur socle','Pour la boutique Léa, le mot SOLDES 50 cm posé au sol dans le magasin']){
  await p.fill('#askText',t);await p.click('#askGo');await p.waitForFunction(()=>!document.getElementById('askOut').hidden&&document.querySelectorAll('#askProps .prop').length,{timeout:120000});await p.waitForTimeout(800);
  console.log(t.slice(0,20),await p.$$eval('#askProps .prop small:first-of-type',a=>a.map(x=>x.textContent).join(' | ')));
  await p.evaluate(()=>document.getElementById('askProps').scrollIntoView());await p.screenshot({path:out+'_'+(k++)+'.jpg',type:'jpeg',quality:78})}
 console.log('errors',JSON.stringify(errs.slice(0,10)));await b.close();})();
