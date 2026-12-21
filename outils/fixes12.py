import sys,json,base64,os,re
path,mode=sys.argv[1],sys.argv[2]   # mode: offline | online
s=open(path,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
# ---- 1. nouveaux lieux + catégories
m=re.search(r"const LIEUX=(\[.*?\]);\nconst LIEUTH=(\{.*?\});",s,re.S);assert m
L=json.loads(m.group(1));TH=json.loads(m.group(2))
CAT=dict(leadenhall_market='c',pretville_street='e',urban_street_04='e',modern_evening_street='e',potsdamer_platz='e',dresden_square='e',hansaplatz='e',cobblestone_street_night='e',phone_shop='b',decor_shop='b',comfy_cafe='b',warm_restaurant='b',warm_bar='b',newman_lobby='o',cinema_lobby='c',entrance_hall='c',events_hall_interior='s',marry_hall='s',mirrored_hall='s',warm_reception_dinner='s')
for l in L: l.append(CAT[l[0]])
SUN=json.load(open('/root/ph/out4/sun.json'))
for line in open('/root/ph/scripts/new_lieux.txt',encoding='utf-8'):
    if not line.strip():continue
    n,lab,k,c=[x.strip() for x in line.split('|')]
    L.append([n,lab,k,SUN[n][0],SUN[n][1],0,c])
    TH[n]='data:image/jpeg;base64,'+base64.b64encode(open(f'/root/ph/out4/th_{n}.jpg','rb').read()).decode()
s=s[:m.start()]+"const LIEUX="+json.dumps(L,ensure_ascii=False)+";\nconst LIEUTH="+json.dumps(TH)+";\nconst LCAT=[['b','Boutiques & restos'],['c','Centres commerciaux & halls'],['e','Extérieur & devantures'],['w','Entrepôts & ateliers'],['s','Salles, événements & studios'],['o','Bureaux & accueil']];"+s[m.end():]
# galerie par catégorie, avec onglets
rep("function lieuUI(){const el=$('lieux');if(!el.children.length)el.innerHTML=LIEUX.map(l=>`<button data-l=\"${l[0]}\" title=\"${l[1]}\"><img src=\"${LIEUTH[l[0]]}\" alt=\"\"><span>${l[1]}</span></button>`).join('');",
 "let lcat='';function lieuUI(){const el=$('lieux');if(!lcat){const cur=LIEUX.find(l=>l[0]===S.lieu);lcat=cur?cur[6]:'b'}if(el.dataset.cat!==lcat){el.dataset.cat=lcat;el.innerHTML=`<div class=\"lcats\">${LCAT.map(c=>`<span data-c=\"${c[0]}\" class=\"${c[0]===lcat?'on':''}\">${c[1]} <i>${LIEUX.filter(l=>l[6]===c[0]).length}</i></span>`).join('')}</div>`+LIEUX.filter(l=>l[6]===lcat).map(l=>`<button data-l=\"${l[0]}\" title=\"${l[1]}\"><img src=\"${LIEUTH[l[0]]}\" alt=\"\" loading=\"lazy\"><span>${l[1]}</span></button>`).join('')}")
rep("$('lieux').addEventListener('click',e=>{","$('lieux').addEventListener('click',e=>{const c=e.target.closest('.lcats span');if(c){lcat=c.dataset.c;lieuUI();return}")
# lieux non intégrés au fichier : chargés depuis le site en ligne
if mode=='offline':
    rep("return 'assets/'+n}","return (location.protocol==='file:'?'https://fernandesfrancois06-gif.github.io/atelier-lettres-3d/assets/':'assets/')+n}")
rep("toast('Ce lieu n\\'a pas pu être chargé')","toast(location.protocol==='file:'?'Ce lieu se télécharge depuis internet : vérifiez la connexion':'Ce lieu n\\'a pas pu être chargé')")
# ---- 2. bonhomme cartoon de 1,75 m
i=s.index('function makeHuman(){');j=s.index('function glyphContours',i)
s=s[:i]+r"""function makeHuman(){const g=new THREE.Group();const M=(c,r)=>new THREE.MeshStandardMaterial({color:new THREE.Color(c).convertSRGBToLinear(),roughness:r==null?.6:r});
  const add=(geo,mat,x,y,z,rx,ry,rz)=>{const m=new THREE.Mesh(geo,mat);m.position.set(x,y,z);if(rx||ry||rz)m.rotation.set(rx||0,ry||0,rz||0);m.castShadow=true;g.add(m);return m};
  const skin=M('#f2c29b',.55),hood=M('#6d4aff',.7),jean=M('#2f4b7c',.8),shoe=M('#ffffff',.5),sole=M('#ff6a2b',.5),cap=M('#ff6a2b',.5),white=M('#ffffff',.2),black=M('#15161a',.3),cheek=M('#ff8f8f',.6);
  // chaussures
  [-10,10].forEach(x=>{add(new THREE.SphereGeometry(8,20,14).scale(1,.55,1.5),shoe,x,5,4);add(new THREE.CylinderGeometry(8.2,8.2,2,20).scale(1,1,1.5),sole,x,1,4)});
  // jambes
  [-10,10].forEach(x=>add(new THREE.CylinderGeometry(7.5,6.5,62,16),jean,x,40,0));
  add(new THREE.SphereGeometry(18,24,16).scale(1.05,.55,.8),jean,0,72,0);
  // corps (sweat)
  add(new THREE.CylinderGeometry(16,19,52,24).scale(1,1,.8),hood,0,100,0);
  add(new THREE.SphereGeometry(16,24,16).scale(1,.5,.8),hood,0,126,0);
  add(new THREE.TorusGeometry(9,2.2,10,24),hood,0,128,0,Math.PI/2);
  // bras : un le long du corps, un qui fait coucou
  add(new THREE.CylinderGeometry(5,4.5,40,14),hood,-21,104,0,0,0,-.18);add(new THREE.SphereGeometry(5.5,14,10),skin,-25,82,0);
  add(new THREE.CylinderGeometry(5,4.5,40,14),hood,23,136,0,0,0,-.55-Math.PI/2+Math.PI/2.6);add(new THREE.SphereGeometry(5.5,14,10),skin,36,154,0);
  // tête
  add(new THREE.CylinderGeometry(5,5,8,12),skin,0,133,0);
  add(new THREE.SphereGeometry(20,32,24),skin,0,152,0);
  [-7.5,7.5].forEach(x=>{add(new THREE.SphereGeometry(4.6,16,12),white,x,155,16.5);add(new THREE.SphereGeometry(2.3,12,10),black,x,155.4,20.6);add(new THREE.SphereGeometry(3,12,8).scale(1,.5,.3),cheek,x*1.6,146,15.5)});
  add(new THREE.SphereGeometry(3.2,14,10),skin,0,150,20);
  add(new THREE.TorusGeometry(6.5,1.1,8,20,Math.PI),black,0,145.5,17.2,0,0,Math.PI);
  [-20,20].forEach(x=>add(new THREE.SphereGeometry(4,12,10).scale(.6,1,1),skin,x,152,0));
  // casquette
  add(new THREE.SphereGeometry(20.8,28,14,0,Math.PI*2,0,Math.PI/2),cap,0,156,0);
  add(new THREE.CylinderGeometry(15,15,1.6,24,1,false,-Math.PI/2,Math.PI).scale(1,1,.9),cap,0,157,10);
  add(new THREE.SphereGeometry(2.2,10,8),cap,0,177,0);
  g.scale.setScalar(175/177.2);return g}

"""+s[j:]
rep('>Silhouette 1,75 m<','>🙂 Bonhomme 1,75 m<')
s=s.replace('"#vHuman": "Ajouter une personne de 1,75 m pour montrer la taille"','"#vHuman": "Afficher ou masquer le bonhomme de 1,75 m qui montre la taille réelle"')
k='/* ===== Couleurs pro (2026-12)'
rep(k,""".lcats{grid-column:1/-1;display:flex;flex-wrap:wrap;gap:6px;margin-bottom:4px}
.lcats span{padding:6px 11px;border-radius:99px;border:1.5px solid var(--line);font-size:12.5px;font-weight:600;cursor:pointer;background:var(--bg);color:var(--ink)}
.lcats span i{font-style:normal;color:var(--mute);font-weight:500}
.lcats span.on{background:var(--acc);border-color:var(--acc);color:#fff}.lcats span.on i{color:#dfe0ff}
"""+k)
open(path,'w',encoding='utf-8').write(s);print('ok fixes12',mode,len(s))
