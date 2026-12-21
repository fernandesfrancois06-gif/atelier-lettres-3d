import sys
path=sys.argv[1]; s=open(path,encoding='utf-8').read()
if 'MODE SIMPLE (2026-12)' in s: print('déjà'); sys.exit()
anchor="{const _al=applyLogo;applyLogo=async function(){const r=await _al.apply(this,arguments);setTimeout(faceView,120);return r}}"
assert s.count(anchor)==1
JS=r"""
/* MODE SIMPLE (2026-12) : 4 étapes guidées, options avancées cachées, grand nuancier */
const MAINC=[['#ffffff','Blanc'],['#111111','Noir'],['#373F43','Gris anthracite (RAL 7016)'],['#CBD0CC','Gris clair (RAL 7035)'],['#d71920','Rouge vif'],['#C1121C','Rouge signalisation (RAL 3020)'],['#8D1D2C','Bordeaux (RAL 3003)'],['#E75B12','Orange (RAL 2004)'],['#F7B500','Jaune (RAL 1023)'],['#c9a24a','Doré'],['#48A43F','Vert pomme (RAL 6018)'],['#008754','Vert (RAL 6024)'],['#00a19a','Turquoise'],['#2874B2','Bleu ciel (RAL 5015)'],['#0E518D','Bleu (RAL 5017)'],['#2B2C7C','Bleu outremer (RAL 5002)'],['#992572','Violet (RAL 4006)'],['#ff5fa2','Rose'],['#5A3A29','Marron (RAL 8011)'],['#E6D2B5','Ivoire (RAL 1015)']];
const MOREC=[['#F7F9EF','Blanc pur (RAL 9010)'],['#F7FBF5','Blanc signalisation (RAL 9016)'],['#E3D9C6','Blanc perlé (RAL 1013)'],['#f4efe6','Crème'],['#F9A800','Jaune de sécurité (RAL 1003)'],['#FACA30','Jaune zinc (RAL 1018)'],['#F6B600','Jaune colza (RAL 1021)'],['#80643F','Or perlé (RAL 1036)'],['#E15501','Orange signalisation (RAL 2009)'],['#AB2524','Rouge feu (RAL 3000)'],['#5E2028','Rouge vin (RAL 3005)'],['#E1A6AD','Rose clair (RAL 3015)'],['#83639D','Lilas bleu (RAL 4005)'],['#154889','Bleu de sécurité (RAL 5005)'],['#13447C','Bleu gentiane (RAL 5010)'],['#3481B8','Bleu clair (RAL 5012)'],['#6A93B0','Bleu pastel (RAL 5024)'],['#0F4336','Vert mousse (RAL 6005)'],['#B7D9B1','Vert pastel (RAL 6019)'],['#007243','Vert menthe (RAL 6029)'],['#0F8558','Vert de sécurité (RAL 6032)'],['#474A50','Gris graphite (RAL 7024)'],['#9DA3A6','Gris fenêtre (RAL 7040)'],['#A5A8A6','Aluminium blanc (RAL 9006)'],['#8F8F8C','Aluminium gris (RAL 9007)'],['#44322D','Brun chocolat (RAL 8017)'],['#0A0A0D','Noir foncé (RAL 9005)']];
const isSimple=()=>document.body.classList.contains('simple');
{const st=document.createElement('style');st.textContent=`
body.simple .pane:not(.showadv) .adv{display:none!important}
body.simple #steps button[data-s="1"],body.simple #steps button[data-s="3"],body.simple #steps button[data-s="6"],body.simple #steps button[data-s="7"]{display:none}
body.simple #steps button{font-size:15px;padding:10px 14px}
body.simple #vFront,body.simple #vHuman,body.simple #vNight,body.simple #vRot,body.simple #vAI,body.simple #vPhoto,body.simple #hTarifs{display:none!important}
.moreopt{display:block;width:100%;margin:14px 0 4px;padding:11px;border:1.5px dashed #b9b4aa;border-radius:12px;background:transparent;font:inherit;font-size:14px;color:inherit;cursor:pointer}
body:not(.simple) .moreopt{display:none}
#swF .bigc{width:40px;height:40px;border-radius:50%;border:2px solid rgba(0,0,0,.12)}
#swF .bigc[aria-pressed=true]{outline:3px solid #1f6feb;outline-offset:2px}
#swF details{flex-basis:100%;width:100%;margin-top:6px}
#swF summary{cursor:pointer;font-weight:600;padding:8px 0}
#swF details .sw2{display:flex;flex-wrap:wrap;gap:8px}
#swF details button{width:34px;height:34px;border-radius:50%;border:2px solid rgba(0,0,0,.12)}
#swF details button[aria-pressed=true]{outline:3px solid #1f6feb;outline-offset:2px}
#swF .exact{display:flex;align-items:center;gap:8px;flex-basis:100%;margin-top:6px;font-weight:600}
#swF .exact input{width:48px;height:36px}
#swF .cname{flex-basis:100%;margin:6px 0 0;font-size:14px}
#swF .hint{flex-basis:100%;margin:0 0 4px;font-size:13px;opacity:.75}
.bigacts{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.bigacts button{display:flex;flex-direction:column;align-items:flex-start;gap:3px;text-align:left;padding:14px;border-radius:14px;border:1.5px solid #e2ddd3;background:#fff;font:inherit;font-size:22px;cursor:pointer;color:#222}
.bigacts button b{font-size:15px}.bigacts button small{font-size:12px;opacity:.7}
.bigacts button.main{background:#1f1d1a;color:#fff;border-color:#1f1d1a}
#nMode{font-size:13px}
.steps button[data-s="8"]{--c:#059669}
.backres{margin-bottom:10px}body:not(.simple) .backres{display:none}
@media (max-width:600px){.bigacts{grid-template-columns:1fr}#nMode .ml{display:none}}
`;document.head.appendChild(st)}
/* étape 8 : Résultat */
{const p=document.createElement('div');p.className='pane';p.id='p8';p.innerHTML=`<h3>Votre enseigne est prête 🎉</h3><p class="note" style="margin-bottom:12px">Que voulez-vous faire maintenant ?</p><div class="bigacts">
<button class="main" data-act="vRender" title="Calcule une belle image très réaliste à envoyer au client">📸<b>Photo réaliste</b><small>Une belle image à envoyer au client</small></button>
<button data-act="vMont" title="Pose l'enseigne en vraie perspective sur la photo de la façade du client">🧱<b>Sur la photo du client</b><small>L'enseigne posée sur sa façade</small></button>
<button data-act="vPresent" title="Plein écran pour montrer au client">▶️<b>Présenter</b><small>En plein écran, devant le client</small></button>
<button data-go="6" title="Prix indicatif HT">💶<b>Le prix</b><small>Devis indicatif</small></button>
<button data-go="7" title="BAT, plaquette, fichiers de découpe">📁<b>Les fichiers</b><small>BAT, PDF, découpe</small></button>
<button data-go="1" title="Nom, téléphone, date de livraison">👤<b>Infos client</b><small>Nom, téléphone, date</small></button></div>`;
 document.querySelector('.panes').appendChild(p);
 p.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;if(b.dataset.act){const t=$(b.dataset.act);t&&t.click()}else if(b.dataset.go){step.f=true;step(+b.dataset.go);step.f=false}});
 setTimeout(()=>{const t=document.createElement('button');t.setAttribute('role','tab');t.dataset.s='8';t.innerHTML='<em>8</em>Résultat';$('steps').appendChild(t);},0);
 ['p1','p6','p7'].forEach(id=>{const b=document.createElement('button');b.className='btn g sm backres';b.textContent='← Retour au résultat';b.onclick=()=>step(8);$(id).prepend(b)})}
{const _step=step;step=function(n){if(isSimple()&&(n===3||(n===1&&!step.f)))n=2;return _step.call(this,n)}}
/* couleur en premier dans l'étape Couleurs */
{const p4=$('p4'),cb=$('colBox');p4.prepend(cb);const h=p4.querySelector('h3:not(#colTitle)');if(h&&/Finition/.test(h.textContent))h.textContent='✨ Finition'}
/* éléments « avancés » */
function markAdv(){const adv=el=>el&&el.classList.add('adv');const lab=id=>{const e=$(id);return e&&e.closest('label')};
 adv(lab('fontFile'));adv($('align'));adv($('align').previousElementSibling);
 const p4=$('p4');p4.querySelectorAll('h3').forEach(h=>{if(/Chants/.test(h.textContent))adv(h)});adv($('sideMode'));adv($('sideBox'));adv(lab('multi'));adv($('multiBox'));
 const p5=$('p5');p5.querySelectorAll('h3').forEach(h=>{if(/Fixation|Placer la pièce/.test(h.textContent))adv(h)});['fix','wBH','wPose','wStand','wBC'].forEach(id=>adv($(id)));
 ['lieuRot','lieuY','lieuX','lieuZ'].forEach(id=>adv(lab(id)));
 ['p2','p4','p5'].forEach(id=>{const p=$(id),nx=p.querySelector('.next');const b=document.createElement('button');b.type='button';b.className='moreopt';b.textContent='➕ Plus d’options';b.title='Afficher les réglages avancés de cette étape';
  b.onclick=()=>{const on=p.classList.toggle('showadv');b.textContent=on?'➖ Moins d’options':'➕ Plus d’options'};p.insertBefore(b,nx)})}
markAdv();
{const p5=$('p5'),lt=$('light'),h=lt.previousElementSibling,lb=$('lightBox'),nt=$('night').closest('label');if(h&&h.tagName==='H3'&&nt){nt.after(h);h.after(lt);lt.after(lb);h.textContent='💡 Éclairage LED'}}
/* finitions : les principales visibles, les autres dans « Plus d'options » */
const MAINFIN=['brut','satin','brillant','or_feuille','metal','miroir','print','plexi_blanc'];
{const _fu=finsUI;finsUI=function(){const r=_fu.apply(this,arguments);$('fins').querySelectorAll('.gh').forEach(g=>g.classList.add('adv'));$('fins').querySelectorAll('button').forEach(b=>{if(!MAINFIN.includes(b.dataset.k)&&b.dataset.k!==S.finish)b.classList.add('adv')});return r}}
/* grand nuancier */
{const _cu=colUI;colUI=function(){const F=FACE[S.finish]||FACE.satin;if(F.paint===2||S.finish==='fluo'||(!F.paint&&!isSimple()))return _cu.apply(this,arguments);
 $('printLbl').hidden=S.finish!=='print';$('colBox').hidden=false;$('colTitle').textContent='🎨 Couleur des lettres';
 const cur=String(S.face).toLowerCase(),btn=([c,n],k)=>`<button class="${k}" style="background:${c}" data-c="${c}" aria-label="${esc(n)}" title="${esc(n)}" aria-pressed="${c.toLowerCase()===cur}"></button>`;
 const inMore=MOREC.some(c=>c[0].toLowerCase()===cur),nm=(MAINC.concat(MOREC).find(c=>c[0].toLowerCase()===cur)||[0,'couleur sur mesure '+S.face])[1];
 $('swF').innerHTML=(!F.paint?'<p class="hint">Touchez une couleur : les lettres seront peintes.</p>':'')+MAINC.map(c=>btn(c,'bigc')).join('')+
  `<details${inMore?' open':''}><summary>➕ Plus de couleurs (nuancier RAL)</summary><div class="sw2">${MOREC.map(c=>btn(c,'')).join('')}</div></details>`+
  `<label class="exact">🎯 Couleur exacte du client <input type="color" value="${/^#[0-9a-f]{6}$/i.test(S.face)?S.face:'#d71920'}" aria-label="Couleur exacte (RAL, Pantone)"></label>`+(F.paint?`<p class="cname">Choisie : <b>${esc(nm)}</b></p>`:'')}}
{const sw=$('swF'),toPaint=()=>{const F=FACE[S.finish];if(F&&!F.paint)S.finish='satin'};
 sw.addEventListener('click',e=>{if(e.target.closest('button'))toPaint()},true);sw.addEventListener('change',e=>{if(e.target.type==='color')toPaint()},true)}
/* bascule simple / expert */
const P3K=[...$('p3').children].slice(0,3);const P3N=P3K[2].nextElementSibling;
function applyMode(){const simple=localStorage.getItem('al3d_mode')!=='expert';document.body.classList.toggle('simple',simple);
 $('nMode').innerHTML=simple?'🛠️<span class="ml"> Mode expert</span>':'🧭<span class="ml"> Mode simple</span>';$('nMode').title=simple?'Afficher toutes les options (pour les pros)':'Revenir à l’affichage simple en 4 étapes';
 const L=simple?{2:'✏️ Texte',4:'🎨 Couleur',5:'📍 Lieu',8:'📸 Résultat'}:null;const num={2:1,4:2,5:3,8:4};
 document.querySelectorAll('#steps button').forEach(b=>{const k=+b.dataset.s;if(!b.dataset.o)b.dataset.o=b.innerHTML;b.innerHTML=L&&L[k]?`<em>${num[k]}</em>${L[k]}`:b.dataset.o});
 const nx=(id,n,t)=>{const b=$(id).querySelector('.next');if(!b)return;if(!b.dataset.o){b.dataset.o=b.textContent;b.dataset.on=b.dataset.next}b.dataset.next=simple?n:b.dataset.on;b.textContent=simple?t:b.dataset.o};
 nx('p2',4,'Étape suivante : la couleur →');nx('p4',5,'Étape suivante : le lieu →');nx('p5',8,'Voir le résultat →');
 if(simple){const p2=$('p2'),n2=p2.querySelector('.moreopt');P3K.forEach(e=>p2.insertBefore(e,n2));if(P3K[0].tagName==='H3')P3K[0].textContent='📏 Taille'}
 else{P3K.forEach(e=>$('p3').insertBefore(e,P3N));if(P3K[0].tagName==='H3')P3K[0].textContent='Taille rapide'}
 const on=document.querySelector('.pane.on');if(simple&&on&&['p1','p3'].includes(on.id))step(2);try{finsUI()}catch(e){}}
{const b=document.createElement('button');b.className='tb';b.id='nMode';$('nUndo').before(b);b.onclick=()=>{localStorage.setItem('al3d_mode',isSimple()?'expert':'simple');applyMode();toast(isSimple()?'Mode simple : 4 étapes':'Mode expert : toutes les options')}}
setTimeout(applyMode,0);
"""
s=s.replace(anchor,anchor+JS)
open(path,'w',encoding='utf-8').write(s);print('ok fixes22')
s=open(path,encoding='utf-8').read()
a=s[s.find('<h2>Comment ça marche ?</h2>'):s.find('<p class="note">Tout reste sur cet appareil')]
assert a.count('<ol>')==1
b='''<h2>Comment ça marche ?</h2>
    <ol>
      <li>✏️ <b>Texte</b> : écrivez le mot du client (ou ajoutez son logo) et choisissez la taille.</li>
      <li>🎨 <b>Couleur</b> : touchez une couleur, puis la finition (mat, brillant, doré…).</li>
      <li>📍 <b>Lieu</b> : choisissez où poser l'enseigne (boutique, salon, façade…).</li>
      <li>📸 <b>Résultat</b> : photo réaliste, présentation au client, prix et fichiers.</li>
    </ol>
    <p class="note">Encore plus rapide : écrivez la demande en haut de l'accueil, l'atelier prépare 3 propositions. Besoin de tous les réglages ? Touchez « 🛠️ Mode expert » en haut à droite.</p>
    '''
s=s.replace(a,b)
open(path,'w',encoding='utf-8').write(s);print('ok aide')
