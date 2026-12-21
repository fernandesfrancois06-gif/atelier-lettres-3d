# Outils de contrôle et de correction (Atelier Lettres 3D)

- `fixesNN.py <fichier.html>` : patchs successifs, idempotents (marqueur dans le code). `index.html` du dépôt les contient déjà tous jusqu'au plus récent.
- `crawl.js <fichier> <largeur> <hauteur> <mobile 0|1>` : robot qui clique sur tous les boutons et signale les erreurs JS et débordements. Lancer en 1440×900, 1280×529 et 390×844 mobile.
- `simple.js` : parcours du mode simple (4 étapes) avec captures dans /tmp/simp.
- Navigateur : `executablePath:'/usr/bin/google-chrome'`, args `--use-angle=swiftshader --enable-unsafe-swiftshader`.
- Publication : pousser `main` puis `HEAD:gh-pages`, changer la clé de cache dans `sw.js`.
- Règles : tout reste gratuit, rien n'est envoyé à l'extérieur sans l'accord de François.
