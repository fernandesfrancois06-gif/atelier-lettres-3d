import sys,json
path=sys.argv[1]; s=open(path,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
TIPS={
'#nHome':"Revenir à l'accueil",'#nBack':"Revenir à la liste des dossiers clients",'#nUndo':"Annuler la dernière modification",'#nRedo':"Refaire la modification annulée",
'#nSave':"Enregistrer le dossier sur cet appareil",'#nExport':"Devis, BAT PDF et fichiers de découpe à télécharger",
'#askMic':"Dicter la demande à voix haute",'#askPhotoLbl':"Ajouter la photo de l'emplacement envoyée par le client : les lettres seront posées dessus",
'#askLogoLbl':"Ajouter le logo du client (JPG, PNG, SVG ou PDF) : il sera mis en 3D",'#askGo':"Créer 3 propositions en 3D à partir de la demande",
'#askPresent':"Montrer les propositions ★ au client, en plein écran",'#askBoard':"Créer un PDF avec les propositions ★, à envoyer au client",
'#askMore':"Ajouter 3 nouvelles idées sans effacer les autres",'#hNew':"Créer un dossier en remplissant les étapes une par une",
'#hTarifs':"Voir et modifier vos prix",'#hHelp':"Petit guide de l'appli",'#search':"Chercher un dossier par nom de client",
'#hBackup':"Enregistrer une copie de tous les dossiers (à garder en sécurité)",
'#vFit':"Remettre la pièce au centre de la vue",'#vFront':"Voir la pièce bien de face",'#vHuman':"Ajouter une personne de 1,75 m pour montrer la taille",
'#vNight':"Voir la pièce de nuit (utile avec les LED)",'#vRot':"Faire tourner la pièce toute seule",'#vClientLbl':"Mettre la photo du client en fond, pour placer les lettres dessus",
'#vLogoLbl':"Ajouter le logo du client sur la pièce",'#vAI':"Préparer une image très réaliste",'#vPhoto':"Enregistrer une belle image de la vue",
'#vPresent':"Montrer cette proposition au client, en plein écran",'#cmdIn':"Écrivez un changement simple : « plus grand », « en rouge », « sur socle noir »…",
'#surprise':"4 idées de finitions au hasard",'#multi':"Chaque ligne de texte a sa propre couleur",'#night':"Montrer la lumière du soir",
'#lieuRot':"Faire tourner le décor autour de la pièce",'#lieuY':"Monter la pièce, par exemple pour la mettre sur un mur",
'#lieuX':"Déplacer la pièce vers la gauche ou la droite",'#lieuZ':"Avancer ou reculer la pièce dans le lieu",
'#lieuWall':"Monter la pièce à 1,50 m, comme sur un mur",'#lieuFloor':"Reposer la pièce par terre",
'#logoDel':"Enlever le logo de la pièce",'#logoOrig':"Garder les couleurs du logo au lieu de la couleur des lettres",
'#openTarifs':"Modifier vos prix et les formats de plaque",'#eAll':"Télécharger tout le dossier d'un coup",
'#pChoose':"Le client choisit celle-ci : le dossier est créé",'#pClose':"Fermer la présentation",'#pPhoto':"Enregistrer une belle image",'#pNight':"Voir de nuit",
'#placePad [data-m=up]':"Monter la pièce de 10 cm",'#placePad [data-m=down]':"Descendre la pièce de 10 cm",'#placePad [data-m=left]':"Déplacer vers la gauche",
'#placePad [data-m=right]':"Déplacer vers la droite",'#placePad [data-m=fwd]':"Rapprocher la pièce",'#placePad [data-m=back]':"Éloigner la pièce",
'#placePad [data-m=rot]':"Tourner le décor de 15°",'#placePad [data-m=wall]':"Monter la pièce à 1,50 m (sur un mur)",
'#steps [data-s="1"]':"Le client : nom, contact, date de pose",'#steps [data-s="2"]':"Le texte et la police",'#steps [data-s="3"]':"La taille et l'épaisseur",
'#steps [data-s="4"]':"Les couleurs et finitions",'#steps [data-s="5"]':"La fixation et le décor",'#steps [data-s="6"]':"Le prix",'#steps [data-s="7"]':"Les fichiers : BAT, découpe, images",
'.prop .del':"Supprimer cette proposition",'.prop .pick':"★ = à montrer au client et à mettre dans la plaquette",'.prop':"Ouvrir cette proposition pour la modifier",
}
js=r"""
/* bulles d'aide : survol à la souris, appui long au doigt */
const TIPS=%s;
(function(){const bub=document.createElement('div');bub.id='tipBub';bub.setAttribute('role','tooltip');document.body.append(bub);let tm=0,cur=null,lp=0,eatClick=false;
  const tipOf=el=>{for(let e=el;e&&e!==document.body;e=e.parentElement){if(e.dataset&&e.dataset.tip)return[e,e.dataset.tip];if(e.title){e.dataset.tip=e.title;e.removeAttribute('title');return[e,e.dataset.tip]}for(const k in TIPS){try{if(e.matches&&e.matches(k))return[e,TIPS[k]]}catch(_){}}}return null};
  const show=(el,t)=>{bub.textContent=t;bub.classList.add('on');const r=el.getBoundingClientRect(),bw=bub.offsetWidth,bh=bub.offsetHeight;let x=r.left+r.width/2-bw/2,y=r.top-bh-10,below=false;if(y<6){y=r.bottom+10;below=true}x=Math.max(6,Math.min(innerWidth-bw-6,x));bub.style.left=x+'px';bub.style.top=y+'px';bub.classList.toggle('below',below);bub.style.setProperty('--ax',(r.left+r.width/2-x)+'px');cur=el};
  const hide=()=>{clearTimeout(tm);bub.classList.remove('on');cur=null};
  document.addEventListener('pointerover',e=>{if(e.pointerType!=='mouse')return;const f=tipOf(e.target);if(!f){hide();return}if(f[0]===cur)return;clearTimeout(tm);tm=setTimeout(()=>show(f[0],f[1]),cur?60:380)});
  document.addEventListener('pointerout',e=>{if(e.pointerType==='mouse'&&cur&&!cur.contains(e.relatedTarget))hide()});
  document.addEventListener('pointerdown',e=>{if(e.pointerType==='mouse'){hide();return}const f=tipOf(e.target);clearTimeout(lp);if(!f)return;lp=setTimeout(()=>{show(f[0],f[1]);eatClick=true;try{navigator.vibrate&&navigator.vibrate(15)}catch(_){}clearTimeout(tm);tm=setTimeout(hide,2600)},480)},{passive:true});
  ['pointerup','pointercancel','pointermove'].forEach(t=>document.addEventListener(t,e=>{if(t==='pointermove'&&e.pointerType==='mouse')return;if(t!=='pointermove'||Math.abs(e.movementX)+Math.abs(e.movementY)>6)clearTimeout(lp)},{passive:true}));
  document.addEventListener('click',e=>{if(eatClick){eatClick=false;e.preventDefault();e.stopPropagation()}},true);
  document.addEventListener('contextmenu',e=>{if(eatClick)e.preventDefault()});
  addEventListener('scroll',hide,true);
  if(matchMedia('(pointer:coarse)').matches&&!localStorage.getItem('tipHint')){setTimeout(()=>{try{toast('Astuce : restez appuyé sur un bouton pour savoir à quoi il sert')}catch(_){}localStorage.setItem('tipHint','1')},2500)}
})();
""" % json.dumps(TIPS,ensure_ascii=False)
k="function undoBar(msg,fn)"
rep(k,js+k)
k='/* ===== Couleurs pro (2026-12)'
rep(k,"""#tipBub{position:fixed;z-index:60;max-width:260px;background:#1e1b4b;color:#fff;font-size:13px;line-height:1.35;font-weight:500;padding:8px 11px;border-radius:10px;box-shadow:0 8px 24px rgba(30,27,75,.3);pointer-events:none;opacity:0;transform:translateY(4px) scale(.97);transition:opacity .15s,transform .15s;left:0;top:0}
#tipBub.on{opacity:1;transform:none}
#tipBub::after{content:"";position:absolute;left:var(--ax,50%);bottom:-5px;width:10px;height:10px;background:#1e1b4b;transform:translateX(-50%) rotate(45deg)}
#tipBub.below::after{bottom:auto;top:-5px}
"""+k)
open(path,'w',encoding='utf-8').write(s);print('ok fixes8')
