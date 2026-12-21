const {chromium}=require('playwright');
(async()=>{
 const [file,out,W]=process.argv.slice(2);
 const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const p=await b.newPage({viewport:{width:+W,height:760},acceptDownloads:true});
 const errs=[];p.on('pageerror',e=>errs.push(String(e)));
 await p.goto('file://'+file);await p.waitForTimeout(5000);
 await p.click("text=C'est parti").catch(()=>{});
 console.log('home export visible',await p.isVisible('#nExport'));
 await p.click('#tpls button >> nth=1',{force:true});await p.waitForTimeout(2500);
 await p.click('#nExport');await p.waitForTimeout(1200);
 console.log('sel',await p.getAttribute('#steps button[data-s="7"]','aria-selected'),'p7 inview',await p.evaluate(()=>{const r=document.getElementById('p7').getBoundingClientRect();return r.top<innerHeight&&r.bottom>0}));
 await p.screenshot({path:out,type:'jpeg',quality:75});
 const ids=await p.$$eval('#p7 button',a=>a.map(x=>x.id+':'+x.textContent.trim().slice(0,30)));console.log(ids.join(' | '));
 for(const sel of ['#p7 .exb >> nth=6']){
   try{const [dl]=await Promise.all([p.waitForEvent('download',{timeout:60000}),p.click(sel,{force:true})]);console.log('dl',dl.suggestedFilename())}catch(e){console.log('no dl for',sel,String(e).slice(0,60))}
   await p.waitForTimeout(800)}
 console.log('errors',JSON.stringify(errs.slice(0,10)));await b.close();})();
