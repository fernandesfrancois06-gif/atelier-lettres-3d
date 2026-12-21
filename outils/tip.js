const {chromium}=require('playwright');
(async()=>{
 const [file,out]=process.argv.slice(2);
 const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const p=await b.newPage({viewport:{width:1280,height:820}});
 const errs=[];p.on('pageerror',e=>errs.push(String(e)));
 await p.goto('file://'+file);await p.waitForTimeout(5000);
 await p.click("text=C'est parti").catch(()=>{});
 await p.hover('#askLogoLbl');await p.waitForTimeout(700);
 console.log('tip1',await p.textContent('#tipBub'),await p.evaluate(()=>document.getElementById('tipBub').classList.contains('on')));
 await p.screenshot({path:out+'_home.jpg',type:'jpeg',quality:80});
 await p.click('#tpls button >> nth=1',{force:true});await p.waitForTimeout(2500);
 await p.hover('#vHuman');await p.waitForTimeout(700);console.log('tip2',await p.textContent('#tipBub'));
 await p.hover('#steps [data-s="4"]');await p.waitForTimeout(300);console.log('tip3',await p.textContent('#tipBub'));
 await p.screenshot({path:out+'_ed.jpg',type:'jpeg',quality:80});
 // appui long tactile simulé
 const r=await p.evaluate(()=>new Promise(res=>{const el=document.getElementById('vFront');const o={pointerType:'touch',bubbles:true};el.dispatchEvent(new PointerEvent('pointerdown',o));setTimeout(()=>{el.dispatchEvent(new PointerEvent('pointerup',o));let clicked=false;const h=()=>clicked=true;el.addEventListener('click',h);el.click();el.removeEventListener('click',h);res([document.getElementById('tipBub').textContent,document.getElementById('tipBub').classList.contains('on'),clicked])},700)}));
 console.log('long press',JSON.stringify(r));
 console.log('errors',JSON.stringify(errs.slice(0,10)));await b.close();})();
