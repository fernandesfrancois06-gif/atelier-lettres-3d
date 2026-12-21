const {chromium}=require('playwright');(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:1440,height:900}});p.on('pageerror',e=>console.log('ERR',e.stack.slice(0,400)));p.on('console',m=>{if(m.type()==='error')console.log('CE',m.text().slice(0,200))});
await p.goto('file://'+process.argv[2]);await p.waitForTimeout(5000);
console.log(await p.evaluate(()=>[...document.querySelectorAll('#steps button')].map(b=>b.dataset.s+':'+b.innerHTML+':'+getComputedStyle(b).display).join('\n')));
console.log(await p.evaluate(()=>[!!document.getElementById('p8'),document.body.className,document.getElementById('nMode')?.textContent,document.querySelectorAll('#steps').length,document.querySelectorAll('.panes').length]));
await b.close()})();
