import sys,re
path=sys.argv[1]; s=open(path,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
rep("lastVars.forEach((v,i)=>{v.__L=PLET[i]||String(i+1);v.__idx=i});","if(!seed)letN=0;NV.forEach(v=>{v.__L=PLET[letN]||String(letN+1);letN++});")
i=s.index("    const R2=lastVars.map(v=>({img:v.__img");j=s.index("    $('askOut').hidden=false;$('askOut').scrollIntoView",i)
body=s[i:j]
s=s[:i]+"    drawProps();\n"+s[j:]
body=body.replace("(seed?`","(lastVars.length>3?`").replace("const R2=","lastVars.forEach((v,i)=>v.__idx=i);const R2=")
body=body.replace('<span class="pp">','<span class="del" data-k="${i}" role="button" aria-label="Supprimer cette proposition" title="Supprimer">✕</span><span class="pp">')
import re as _r
body=_r.sub(r"propositions gardées\..*?plaquette PDF\.","propositions gardées. ✕ pour supprimer celles que vous ne gardez pas. ★ = va dans la présentation et la plaquette PDF.",body,flags=_r.S)
rep("async function runAsk(more){","let letN=0;\nfunction drawProps(){\n"+body+"  if(!lastVars.length)$('askOut').hidden=true}\nasync function runAsk(more){")
rep("$('askProps').addEventListener('click',e=>{","$('askProps').addEventListener('click',e=>{const d=e.target.closest('.del');if(d){e.preventDefault();e.stopPropagation();const k=+d.dataset.k,v=lastVars[k];lastVars.splice(k,1);drawProps();undoBar('Proposition '+v.__L+' supprimée',()=>{lastVars.splice(Math.min(k,lastVars.length),0,v);$('askOut').hidden=false;drawProps()});return}")
k='/* ===== Couleurs pro (2026-12)'
rep(k,".prop{position:relative}\n.prop .del{position:absolute;top:8px;right:8px;width:32px;height:32px;border-radius:50%;background:rgba(17,19,24,.72);color:#fff;display:flex;align-items:center;justify-content:center;font-size:15px;cursor:pointer;backdrop-filter:blur(6px)}\n.prop .del:hover{background:#d92d20}\n"+k)
open(path,'w',encoding='utf-8').write(s);print('ok fixes6')
