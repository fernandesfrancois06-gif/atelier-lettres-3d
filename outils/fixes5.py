import sys
path=sys.argv[1]; s=open(path,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
# accumuler les propositions
rep("const p=lastAsk;lastVars=variants(p,seed);if(p.width)lastVars.forEach(v=>fitWidth(v,p.width));",
    "const p=lastAsk;const NV=variants(p,seed);if(p.width)NV.forEach(v=>fitWidth(v,p.width));const R0=NV.map(render);NV.forEach((v,i)=>{v.__img=R0[i].img;v.__price=R0[i].price;v.__w=R0[i].w;v.__h=R0[i].h;v.__sel=true});lastVars=seed?lastVars.concat(NV):NV;lastVars.forEach((v,i)=>{v.__L=PLET[i]||String(i+1);v.__idx=i});")
rep("const L=['A','B','C'];const R2=lastVars.map(render);","const R2=lastVars.map(v=>({img:v.__img,price:v.__price,w:v.__w,h:v.__h}));const L=lastVars.map(v=>v.__L);")
rep("""<span class="pp">${eur(r.price)} HT</span></div></button>`).join('');""","""<span class="pp">${eur(r.price)} HT</span><span class="pick${lastVars[i].__sel?' on':''}" data-k="${i}" role="checkbox" aria-checked="${!!lastVars[i].__sel}">${lastVars[i].__sel?'★ Pour le client':'☆ Pour le client'}</span></div></button>`).join('')+(seed?`<p class="note" style="grid-column:1/-1;margin:0">${lastVars.length} propositions gardées. Touchez « ☆ Pour le client » pour choisir celles de la présentation et de la plaquette PDF.</p>`:'');""")
rep("    lastVars.forEach((v,i)=>v.__img=R2[i].img);\n","")
rep("const L3=['A','B','C','D','E'];","const L3='ABCDEFGHIJKLMNOPQRSTUVWXYZ'.split('');const PLET=L3;\nfunction chosenVars(){const c=lastVars.filter(v=>v.__sel);return c.length?c:lastVars}")
# pick toggle (avant l'ouverture)
rep("$('askProps').addEventListener('click',e=>{const b=e.target.closest('.prop');if(b)pickVariant(+b.dataset.i)});",
    "$('askProps').addEventListener('click',e=>{const t=e.target.closest('.pick');if(t){e.preventDefault();e.stopPropagation();const v=lastVars[+t.dataset.k];v.__sel=!v.__sel;t.classList.toggle('on',v.__sel);t.setAttribute('aria-checked',v.__sel);t.textContent=(v.__sel?'★':'☆')+' Pour le client';return}const b=e.target.closest('.prop');if(b)pickVariant(+b.dataset.i)});")
rep("$('askBoard').onclick=()=>boardPDF();$('askPresent').onclick=()=>present(lastVars,0,true);",
    "$('askBoard').onclick=()=>{let c=chosenVars();if(c.length>6){toast('Plaquette : les 6 premières propositions cochées ★');c=c.slice(0,6)}boardPDF(c)};$('askPresent').onclick=()=>present(chosenVars(),0,true);")
rep("doc.text('PROPOSITION '+L3[i],x,18)","doc.text('PROPOSITION '+(v.__L||L3[i]),x,18)")
rep("doc.text('Proposition '+L3[i],x+9,51+w/1.5)","doc.text('Proposition '+(v.__L||L3[i]),x+9,51+w/1.5)")
rep('<button data-i="${k}">${L3[k]}</button>','<button data-i="${k}">${v.__L||L3[k]}</button>')
rep("'Proposition '+L3[i]+' · '","'Proposition '+(presList[i].__L||L3[i])+' · '")
rep("lastVars[i]=Object.assign(lastVars[i]||{},presList[i]);pickVariant(i,'valide')","const li=presList[i].__idx!=null?presList[i].__idx:i;lastVars[li]=Object.assign(lastVars[li]||{},presList[i]);pickVariant(li,'valide')")
rep("function pickVariant(i,status){const v=JSON.parse(JSON.stringify(lastVars[i]));delete v.__img;","function pickVariant(i,status){const v=JSON.parse(JSON.stringify(lastVars[i]));['__img','__L','__idx','__sel','__price','__w','__h'].forEach(k=>delete v[k]);")
k='/* ===== Couleurs pro (2026-12)'
rep(k,".prop .pick{display:inline-block;margin-top:8px;padding:4px 10px;border-radius:99px;font-size:12.5px;font-weight:650;border:1.5px solid var(--line);color:var(--mute);cursor:pointer}\n.prop .pick.on{background:#fef3c7;border-color:#f59e0b;color:#92400e}\n"+k)
open(path,'w',encoding='utf-8').write(s);print('ok fixes5')
