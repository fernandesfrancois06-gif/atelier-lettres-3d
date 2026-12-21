const {chromium}=require('playwright');
(async()=>{const [file,vw,vh,mob]=process.argv.slice(2);
 const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const ctx=await b.newContext({viewport:{width:+vw,height:+vh},isMobile:mob==='1',hasTouch:mob==='1',acceptDownloads:true});
 const p=await ctx.newPage();let cur='load';const errs=[];
 p.on('pageerror',e=>errs.push(cur+' :: '+e.stack.slice(0,700)));p.on('console',m=>{if(m.type()==='error'&&!/favicon|net::ERR|Failed to load resource/.test(m.text()))errs.push(cur+' :: c:'+m.text().slice(0,200))});
 p.on('dialog',d=>d.dismiss().catch(()=>{}));p.on('download',d=>d.cancel().catch(()=>{}));
 await p.goto(file.startsWith('http')?file:'file://'+file);await p.waitForTimeout(6000);
 await p.click("text=C'est parti").catch(()=>{});
 const SKIP=/vRender|mtSave|rpSave|hRestore|Restaurer|nExport|Supprimer ce dossier|Confirmer|aiGo|vAI/;
 const closeAll=async()=>{await p.evaluate(()=>{for(const id of ['rpClose','mtClose'])document.getElementById(id)&&document.getElementById(id).offsetParent&&document.getElementById(id).click();document.querySelectorAll('.modal.on .x, #pres.on .px, #pres.on [data-close]').forEach(x=>x.click())}).catch(()=>{});await p.keyboard.press('Escape').catch(()=>{})};
 const visibleButtons=async sel=>p.$$eval(sel,(a)=>a.filter(x=>x.offsetParent&&!x.disabled&&x.getBoundingClientRect().width>0).map((x,i)=>({i,id:x.id,t:(x.textContent||x.title||'').trim().slice(0,30),k:x.dataset?JSON.stringify(x.dataset).slice(0,60):''})));
 const openEd=async()=>{const onEd=await p.evaluate(()=>!document.getElementById('sEd').hidden&&document.getElementById('sEd').offsetParent!==null||document.getElementById('sEd').classList.contains('on'));if(onEd)return;await p.evaluate(()=>document.querySelector('#tpls button').click());await p.waitForTimeout(2500)};
 let clicks=0;
 // accueil
 cur='home';for(const bt of await visibleButtons('#sHome button')){if(SKIP.test(bt.id+bt.t))continue;cur='home:'+(bt.id||bt.t);
   const ok=await p.evaluate(({i})=>{const a=[...document.querySelectorAll('#sHome button')].filter(x=>x.offsetParent&&!x.disabled&&x.getBoundingClientRect().width>0);if(!a[i])return false;a[i].click();return true},bt).catch(()=>false);if(ok)clicks++;await p.waitForTimeout(400);await closeAll();
   const home=await p.evaluate(()=>document.getElementById('sHome').offsetParent!==null);if(!home){await p.evaluate(()=>{const b=document.getElementById('nHome')||[...document.querySelectorAll('button')].find(x=>/Dossiers/.test(x.textContent));b&&b.click()});await p.waitForTimeout(800)}}
 console.log(JSON.stringify(errs,null,1));await b.close();return;
 await openEd();
 for(let st=1;st<=7;st++){await p.evaluate(s=>{const b=document.querySelector(`#steps button[data-s="${s}"]`);b&&b.click()},st).catch(()=>{});await p.waitForTimeout(400);
   const list=await visibleButtons(`#p${st} button, #p${st} label.btn`);
   for(const bt of list){if(SKIP.test(bt.id+bt.t))continue;cur=`step${st}:`+(bt.id||bt.t)+bt.k;
     await p.evaluate(({st,i})=>{const a=[...document.querySelectorAll(`#p${st} button, #p${st} label.btn`)].filter(x=>x.offsetParent&&!x.disabled&&x.getBoundingClientRect().width>0);a[i]&&a[i].tagName==='BUTTON'&&a[i].click()},{st,i:bt.i}).catch(e=>errs.push(cur+' eval '+e));clicks++;await p.waitForTimeout(350);await closeAll();await openEd();
     await p.evaluate(s=>{const b=document.querySelector(`#steps button[data-s="${s}"]`);b&&b.click()},st).catch(()=>{})}}
 // barre 3D
 for(const bt of await visibleButtons('.vt button')){if(SKIP.test(bt.id+bt.t))continue;cur='vt:'+(bt.id||bt.t);await p.evaluate(id=>{const b=document.getElementById(id);b&&b.click()},bt.id).catch(()=>{});clicks++;await p.waitForTimeout(900);await closeAll();await openEd()}
 // en-tête
 for(const id of ['nUndo','nRedo','nSave','nExport']){cur='top:'+id;await p.evaluate(id=>{const b=document.getElementById(id);b&&b.offsetParent&&b.click()},id);clicks++;await p.waitForTimeout(500);await closeAll();await openEd()}
 // pavé de placement
 await p.evaluate(()=>{const b=[...document.querySelectorAll('#decor button')].find(x=>x.dataset.v==='lieu');b&&b.click()});await p.waitForTimeout(4000);
 for(const bt of await visibleButtons('#placePad button')){cur='pad:'+bt.t;await p.evaluate(i=>{const a=[...document.querySelectorAll('#placePad button')].filter(x=>x.offsetParent);a[i]&&a[i].click()},bt.i);clicks++;await p.waitForTimeout(300)}
 // tous les décors
 for(const bt of await visibleButtons('#decor button')){cur='decor:'+bt.k;await p.evaluate(i=>{const a=[...document.querySelectorAll('#decor button')].filter(x=>x.offsetParent);a[i]&&a[i].click()},bt.i);clicks++;await p.waitForTimeout(1500)}
 // présentation
 cur='present';await p.evaluate(()=>document.getElementById('vPresent').click());await p.waitForTimeout(2500);
 for(const bt of await visibleButtons('#pres button')){cur='pres:'+(bt.id||bt.t);if(/Choisir|choisir/.test(bt.t))continue;await p.evaluate(i=>{const a=[...document.querySelectorAll('#pres button')].filter(x=>x.offsetParent);a[i]&&a[i].click()},bt.i);clicks++;await p.waitForTimeout(700)}
 await closeAll();
 // overflow : éléments qui dépassent de l'écran
 const over=await p.evaluate(()=>{const W=innerWidth;return [...document.querySelectorAll('button,label.btn,input')].filter(x=>x.offsetParent&&!x.closest('.vt')&&!x.closest('.lieux')&&!x.closest('.scroll')).filter(x=>{const r=x.getBoundingClientRect();return r.width>0&&(r.right>W+2||r.left<-2)}).map(x=>(x.id||x.textContent.trim()).slice(0,30)).slice(0,15)});
 console.log(JSON.stringify({vp:vw+'x'+vh,clicks,errors:errs.length,over}));errs.slice(0,40).forEach(e=>console.log(' -',e));
 await b.close()})();
