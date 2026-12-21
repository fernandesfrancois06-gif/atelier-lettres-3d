import sys
path=sys.argv[1]; s=open(path,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a[:60],s.count(a)); s=s.replace(a,b)
# 1. handler logo -> fonction réutilisable
rep("$('logoFile').addEventListener('change',async e=>{const f=e.target.files[0];e.target.value='';if(!f)return;let t;const old=S.logo,oldH=S.logoH;",
    "async function applyLogo(f){if(!f)return;let t;const old=S.logo,oldH=S.logoH;")
rep("""(PNG, SVG ou PDF)")}});\n$('logoDel')""","""(PNG, SVG ou PDF)")}}
$('logoFile').addEventListener('change',e=>{const f=e.target.files[0];e.target.value='';applyLogo(f)});
$('logoDel')""")
# 2. boutons Logo du client (accueil + 3D)
LA='accept=".svg,image/svg+xml,image/png,image/jpeg,.jpg,.jpeg,.png,.pdf,application/pdf"'
rep('<button class="big" id="askGo">','<label class="big ghost logo-cta" id="askLogoLbl" title="Le logo envoyé par le client (JPG, PNG, SVG ou PDF)">🏷️ Logo du client<input type="file" id="askLogo" '+LA+' hidden></label><button class="big" id="askGo">')
rep('<span class="sp"></span><button id="vAI" class="ai">','<label class="vbtn vlogo" id="vLogoLbl">🏷️ Logo du client<input type="file" id="vLogo" '+LA+' hidden></label><span class="sp"></span><button id="vAI" class="ai">')
k="function undoBar(msg,fn)"
rep(k,"""let pendingLogo=null;
$('vLogo').addEventListener('change',e=>{const f=e.target.files[0];e.target.value='';applyLogo(f)});
$('askLogo').addEventListener('change',e=>{const f=e.target.files[0];e.target.value='';if(!f)return;pendingLogo=f;$('askLogoLbl').firstChild.textContent='✓ Logo ajouté ';toast('Logo enregistré : il sera posé sur le modèle que vous ouvrez')});
{const _oe2=openEditor;openEditor=function(st){_oe2(st);if(pendingLogo){const f=pendingLogo;pendingLogo=null;$('askLogoLbl').firstChild.textContent='🏷️ Logo du client';setTimeout(()=>applyLogo(f),120)}}}
"""+k)
open(path,'w',encoding='utf-8').write(s);print('ok fixes3')
