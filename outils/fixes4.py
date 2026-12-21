import sys
path=sys.argv[1]; s=open(path,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
# bouton visible
rep('<button class="btn g sm" id="askMore">3 autres idées</button>','<button class="btn sm more-cta" id="askMore">🔄 3 autres idées</button>')
# variantes vraiment différentes à chaque série
rep("    out.push(v)}\n  return out}","""    if(seed){const k=seed/3,j=i+k;
      if(!p.s.font)v.font=pool[(i*3+k*2)%pool.length];
      if(p.s.face){const BC=['#111111','#ffffff','#3a3d42','#0b2a5b','#c9a24a','#8c6a3b'];v.bcol=BC[(j*5+1)%BC.length];if(v.bcol.toLowerCase()===String(v.face).toLowerCase())v.bcol='#8a8f98';
        const FIN=FACE[v.finish]&&FACE[v.finish].paint===2?['metal','miroir','or_feuille','brillant']:['brillant','mat','satin','vernis'];const fz=FIN.filter(f=>FACE[f]);if(!p.s.finish&&fz.length)v.finish=fz[j%fz.length]}
      if(!p.s.base){const BS=v.h>=80?['none','socle','none']:(v.decor==='brique'||p.s.decor==='brique')?['mural','socle','plaque']:['socle','plaque','none'];v.base=BS[j%3];v.fix={none:'sol',socle:'socle',plaque:'plaque',mural:'colle'}[v.base];if(v.base==='plaque')v.bh=1}
      if(!p.s.light&&i===(k%3)&&v.base!=='none')v.light='halo';
      v.decor=p.s.decor||(v.base==='mural'?'brique':'studio')}
    out.push(v)}
  return out}""")
# « 3 autres idées » tapé dans la demande
rep("async function runAsk(more){const raw=$('askText').value.trim();if(!raw){","""const MORE_RE=/^\\s*(?:donne[- ]moi\\s+|encore\\s+|propose[- ]moi\\s+)?(?:\\d+|trois|deux|quelques)?\\s*(?:autres?|nouvelles?|d.autres|plus\\s+d.)\\s*(?:\\d+\\s*)?(?:idees?|idées?|propositions?|variantes?|modeles?|modèles?|choix)\\s*[.!?]*\\s*$/i;
let lastRaw='';
async function runAsk(more){let raw=$('askText').value.trim();if(MORE_RE.test(raw)){if(lastRaw){$('askText').value=lastRaw;raw=lastRaw;more=true}else{toast('Écrivez d’abord la demande du client, puis « 3 autres idées »');return}}if(!raw){""")
rep("try{if(!more){lastAsk=parseRequest(raw);seed=0}else seed+=3;","try{if(!more||!lastAsk||raw!==lastRaw){lastAsk=parseRequest(raw);seed=0;lastRaw=raw}else seed+=3;")
rep("$('askOut').hidden=false;$('askOut').scrollIntoView({behavior:'smooth',block:'start'})}","$('askOut').hidden=false;$('askOut').scrollIntoView({behavior:'smooth',block:'start'});if(seed)toast('3 nouvelles idées (série '+(seed/3+1)+')')}")
# commande dans l'éditeur
rep("const v=$('cmdIn').value.trim();if(!v)return;applyCommand(v);","const v=$('cmdIn').value.trim();if(!v)return;if(MORE_RE.test(v)&&lastRaw){$('cmdIn').value='';$('nHome').onclick();setTimeout(()=>{$('askText').value=lastRaw;runAsk(true)},300);return}applyCommand(v);")
# style
k='/* ===== Couleurs pro (2026-12)'
rep(k,".more-cta{background:linear-gradient(135deg,#0d9488,#4f46e5)!important;color:#fff!important;border:0!important;font-weight:650}\n"+k)
open(path,'w',encoding='utf-8').write(s);print('ok fixes4')
