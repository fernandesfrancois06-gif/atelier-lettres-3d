import sys
path=sys.argv[1]; s=open(path,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
rep("['nUndo','nRedo','nSave','nExport'].forEach(b=>$(b).disabled=!ed);","['nUndo','nRedo','nSave','nExport'].forEach(b=>{$(b).disabled=!ed;$(b).hidden=!ed});")
rep("$('nExport').onclick=()=>step(7)","$('nExport').onclick=()=>{step(7);const p=$('p7')||document.querySelector('.panes');requestAnimationFrame(()=>{const st=$('steps');(st&&st.getBoundingClientRect().top>innerHeight*.6||st&&st.getBoundingClientRect().bottom<0?st:p).scrollIntoView({behavior:'smooth',block:'start'});p.classList.remove('flash');void p.offsetWidth;p.classList.add('flash')})}")
rep("function undo(d){const n=hi+d;if(n<0||n>=hist.length)return;","function undo(d){const n=hi+d;if(n<0||n>=hist.length){toast(d<0?'Rien à annuler':'Rien à refaire');return}")
k='/* ===== Couleurs pro (2026-12)'
rep(k,"@keyframes flashP{0%{box-shadow:inset 0 0 0 3px var(--acc)}100%{box-shadow:inset 0 0 0 3px transparent}}\n.flash{animation:flashP 1.2s ease-out}\n.top .tb[hidden]{display:none!important}\n"+k)
open(path,'w',encoding='utf-8').write(s);print('ok fixes9')
