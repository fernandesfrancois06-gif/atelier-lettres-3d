import sys
path=sys.argv[1]; s=open(path,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
rep("const p=lastAsk;const NV=variants(p,seed);if(p.width)NV.forEach(v=>fitWidth(v,p.width));",
r"""const p=lastAsk;const NV=variants(p,seed);if(p.width)NV.forEach(v=>fitWidth(v,p.width));
    {const sc=sceneFor(raw);const free=NV.filter(v=>v.base!=='mural');for(let i=0;i<free.length;i++){const id=sc[(i+seed)%sc.length],info=LIEUX.find(l=>l[0]===id);if(!info)continue;free[i].decor='lieu';free[i].lieu=id;free[i].lieuRot=info[5];free[i].lx=free[i].ly=free[i].lz=0}
     const need=[...new Set(free.map(v=>v.lieu).filter(Boolean))];if(need.length){const ok=await Promise.all(need.map(lieuReady));need.forEach((id,k)=>{if(!ok[k])free.forEach(v=>{if(v.lieu===id){v.decor='studio';delete v.lieu}})})}}""")
rep("async function runAsk(more){",r"""const SCENES=[[/mariage|bapteme|fiancailles|noces|love/,['marry_hall','mirrored_hall','warm_reception_dinner','dancing_hall']],[/anniversaire|\bans\b|fete|soiree|gala|evenement|bienvenue/,['events_hall_interior','dancing_hall','warm_reception_dinner','music_hall_02']],
 [/salon|stand|expo|foire|congres/,['royal_esplanade','hamburg_hbf','rostock_laage_airport','sculpture_exhibition']],[/centre commercial|galerie|mall/,['royal_esplanade','leadenhall_market','st_fagans_interior','rostock_arches']],
 [/restaurant|bar\b|cafe|brasserie|boulangerie|patisserie|pizz|traiteur/,['warm_restaurant','comfy_cafe','boma','bush_restaurant']],[/boutique|magasin|commerce|vitrine|showroom|pharmacie|coiff|opticien/,['decor_shop','phone_shop','gear_store','witsand_woolshop']],
 [/accueil|entreprise|bureau|hall|siege|reception|agence/,['newman_lobby','st_fagans_interior','cinema_lobby','entrance_hall']],[/entrepot|usine|atelier|garage|hangar|logistique/,['empty_warehouse_01','hangar_interior','autoshop_01','machine_shop_03']],
 [/exterieur|dehors|place|rue|parvis|plage|jardin|mairie|ville/,['dresden_square','palermo_sidewalk','canary_wharf','potsdamer_platz']],[/studio|photo|tournage|plateau/,['tv_studio','white_studio_01','wooden_studio_10']]];
function sceneFor(raw){const t=raw.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();for(const [re,ids] of SCENES)if(re.test(t))return ids;return['decor_shop','royal_esplanade','events_hall_interior','dresden_square']}
function lieuReady(id){if(!LIEU[id])loadLieu(id);return new Promise(res=>{const t0=Date.now();(function w(){if(LIEU[id]&&LIEU[id].tex)return res(true);if(!LIEU[id]||Date.now()-t0>25000)return res(false);setTimeout(w,120)})()})}
async function runAsk(more){""")
open(path,'w',encoding='utf-8').write(s);print('ok fixes13')
