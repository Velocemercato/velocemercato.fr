# VM Studio — conducteur automatique du journal

## Ce qui fonctionne

Le workflow `.github/workflows/vm-studio-briefing.yml` :
- se déclenche quand `articles.json` ou les scripts du conducteur changent ;
- peut être lancé manuellement depuis GitHub Actions ;
- vérifie le fuseau `Europe/Paris` pour le créneau du journal de 19 h ;
- conserve les fichiers produits comme artefact GitHub pendant 14 jours.

GitHub programme en UTC. Le workflow teste les deux créneaux UTC possibles (17 h et 18 h) et n'exécute la génération que si l'heure locale française est 19 h. Le lancement automatique dépend du service GitHub Actions et peut subir un retard.

## Chaîne de production

1. `build_daily_briefing.py` sélectionne les articles du site publiés dans les dernières 36 heures par défaut.
2. Chaque sujet conserve le résumé existant, la date, la catégorie, le média et son URL HTTPS. Aucun lien interne d'article n'est deviné.
3. `build_show_draft.py` transforme cette sélection en conducteur de plateau avec VM Pronos, Scorpion, Black et Pablo.
4. Le conducteur est produit en JSON et en Markdown.
5. Piper synthétise localement les répliques en clips WAV. Les modèles français publics sont téléchargés au premier passage puis conservés en cache GitHub Actions.
6. Le briefing, le conducteur et les pistes audio sont archivés ensemble.

## Fichiers produits

- `briefing-latest.json` : veille issue du contenu du site.
- `show-draft-latest.json` : conducteur structuré pour une étape de production ultérieure.
- `show-draft-latest.md` : version lisible et éditable.
- `audio/show/*.wav` : pistes vocales individuelles.
- `audio/show/audio-manifest.json` : rôle, sujet, texte, durée, modèle et fréquence d'échantillonnage de chaque clip.

## Limites importantes

Ce flux ne constitue pas un JT terminé. Les articles et leurs sources ne sont pas automatiquement vérifiés dans leur contenu intégral. Les répliques d'analyse sont des gabarits, pas une analyse journalistique. Une vérification humaine est obligatoire avant enregistrement ou diffusion.

Le workflow génère maintenant des clips WAV locaux, mais ne rend pas les scènes Blender, ne monte pas de MP4 et ne publie rien sur Facebook, Instagram, TikTok ou YouTube. Les clips sont des brouillons synthétiques : ils doivent être écoutés, les prononciations contrôlées et les voix approuvées avant toute utilisation. Les profils VM Pronos, Pablo, Black et Scorpion partagent actuellement le modèle UPMC avec des réglages différents ; cinq timbres réellement indépendants ne sont pas garantis. La créatrice utilise SIWIS. Les anciens scripts de production datés du 16 novembre 2026 ne doivent pas être considérés comme un pipeline d'édition actuelle.

## Lancer manuellement

Dans GitHub : **Actions → VM Studio — briefing et conducteur quotidien → Run workflow**.

Pour une édition plus complète, modifier les sources et les articles du site, puis lancer le workflow. Vérifier les sources et le conducteur avant toute utilisation à l'antenne.
