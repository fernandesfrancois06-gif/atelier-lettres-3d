const {chromium}=require('playwright');
(async()=>{
 const [file]=process.argv.slice(2);
 const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const p=await b.newPage();await p.goto('file://'+file);await p.waitForTimeout(4000);
 const P=["Je veux le prénom Léa en rose pailleté 50 cm pour un anniversaire",
 "logo du client en polystyrène 1m20 de large peint en noir mat posé au sol",
 "MERCI en lettres blanches hauteur 40cm épaisseur 10cm sur socle",
 "lettres 3D polystyrène pour un mariage, Sarah & Tom, dorées, 1 mètre",
 "enseigne pharmacie verte lumineuse 25 cm sur la façade",
 "il me faut des lettres pour un salon, texte DISTRIHUB, bleu, 2 m de long",
 "Chiffre 18 géant argent pour anniversaire",
 "BIENVENUE en bois 30cm au mur de l'accueil"];
 for(const t of P){const r=await p.evaluate(t=>{try{return JSON.stringify(window.__parse(t))}catch(e){return 'ERR '+e}},t);console.log('> '+t+'\n  '+r.slice(0,400))}
 await b.close();})();
