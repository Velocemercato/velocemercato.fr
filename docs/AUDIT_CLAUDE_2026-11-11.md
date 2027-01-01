# Audit du site pour Claude

État mesuré le 2027-01-01T23:45:16.482291+01:00.

## Périmètre et limites

4184 pages HTML inventoriées. Toutes leurs cibles internes sont contrôlées dans le dépôt. 4494 URL uniques issues des liens externes, des cibles internes absentes et des sources des articles sont interrogées en HTTP.

Un statut 404 ou 410 indique une URL introuvable. Les refus 401/403, les limites 429, les erreurs serveur et les délais dépassés demandent une vérification complémentaire. Le test ne valide pas le visionnage géographique des vidéos ni la véracité des articles. Les classements signalés par mots-clés doivent être relus avant déplacement.

## Reprise de la demande de Romain

Retirer les accès transversaux aux anciennes applications et leurs invitations à installer. L’accueil doit commencer directement par le bureau. Garder un retour simple à l’accueil. Corriger tout texte sombre sur fond sombre. Réserver Multisport aux disciplines hors football et aux contenus sportifs réels. Réserver ses Pastilles au genre Multisport. Maintenir les conseils pronos fournis par Romain.

## Résultats

- Liens confirmés introuvables en HTTP, 18.
- Cibles internes absentes du dépôt, 86. Certaines peuvent être servies par Cloudflare, lire leur résultat HTTP avant correction.
- Ancres à vérifier, 59. Certaines sont gérées par JavaScript.
- Articles à relire pour leur classement, 2.
- Replays réellement publiés par genre, {"foot": 58, "actus": 27, "gaming": 5}.

Le fichier JSON associé contient toutes les références, pages et lignes. Les chemins correspondent au commit indiqué dans ce rapport.

## Liens introuvables

- https://embed.radiofrance.fr/fip/player?id_station=7 — HTTP 404 — vm-radio/index.html ligne 53
- https://embed.radiofrance.fr/franceinfo/player?id_station=2 — HTTP 404 — vm-radio/index.html ligne 52
- https://histovec.interieur.gouv.fr/ — HTTP 404 — comparateur/index.html ligne 112
- https://velocemercato.fr/a/rss-v2-0fe323c23f7a612ca6c326.html — HTTP 404 — a/rss-v2-65cd3432c413223448c834.html ligne 98
- https://velocemercato.fr/a/rss-v2-15cc0d0c1fb945e13acd04.html — HTTP 404 — a/rss-v2-66cd7ed54591009030f93b.html ligne 98, a/rss-v2-a743813a8606f84a2f669b.html ligne 98, a/rss-v2-6ab3de48dc62885beb0171.html ligne 98, a/rss-v2-0e56b6523267e7888732b1.html ligne 98
- https://velocemercato.fr/a/rss-v2-380707bcad068798301a11.html — HTTP 404 — a/rss-v2-c8fa11a66a1d4139905c49.html ligne 98, a/rss-v2-f6167c62a059f48c78c4b8.html ligne 98, a/rss-v2-e1d41ac5a71fabc8bdbdc5.html ligne 98
- https://velocemercato.fr/a/rss-v2-3d83d83e0a726382cf996f.html — HTTP 404 — a/rss-v2-65cd3432c413223448c834.html ligne 98
- https://velocemercato.fr/a/rss-v2-587df4721e1335551ef209.html — HTTP 404 — a/rss-v2-b65c9934943d806d9f1e07.html ligne 98, a/rss-v2-32c1cf9bc59edfdf838d25.html ligne 98, a/rss-v2-16295c0793e40e4b8372c0.html ligne 98, a/rss-v2-92403cd6641532d005bdf2.html ligne 98, a/rss-v2-729602c30edab266638523.html ligne 98, a/rss-v2-601c30dead8041c6f17800.html ligne 98
- https://velocemercato.fr/a/rss-v2-61ccacd34ff367c1df1757.html — HTTP 404 — a/rss-v2-bbb701c167e3becab2e807.html ligne 98, a/rss-v2-f906a43aa7939d2654e241.html ligne 98, a/rss-v2-766a655299e667b214a29f.html ligne 98, a/rss-v2-0bb48e2f5a2faee7e82fc3.html ligne 98
- https://velocemercato.fr/a/rss-v2-810130c2ef3b3da48fb47f.html — HTTP 404 — a/rss-v2-b65c9934943d806d9f1e07.html ligne 98, a/rss-v2-32c1cf9bc59edfdf838d25.html ligne 98, a/rss-v2-16295c0793e40e4b8372c0.html ligne 98, a/rss-v2-92403cd6641532d005bdf2.html ligne 98, a/rss-v2-729602c30edab266638523.html ligne 98, a/rss-v2-601c30dead8041c6f17800.html ligne 98
- https://velocemercato.fr/a/rss-v2-841da3198387c4bdf91a03.html — HTTP 404 — a/rss-v2-a4a9186f185bcf9c6cb6f3.html ligne 98, a/rss-v2-bc7566ccf219a65c687066.html ligne 98, a/rss-v2-e141cfb3bdbb9780ad7959.html ligne 98, a/rss-v2-1252c0be11fe03ddab891d.html ligne 98, a/rss-v2-4b1444d2ece96ff3ec6149.html ligne 98, a/rss-v2-7c81de61dd2de44c21eaa9.html ligne 98
- https://velocemercato.fr/a/rss-v2-be40daf45e2ddae12fdf85.html — HTTP 404 — a/rss-v2-085acfe06814508bb43ac8.html ligne 98, a/rss-v2-6dbd59cb85d4514f745cf9.html ligne 98, a/rss-v2-152c9d56a991307afd9761.html ligne 98, a/rss-v2-874b393dbb6477e67fd0b1.html ligne 98, a/rss-v2-ac4c29696df906c79462d1.html ligne 98, a/rss-v2-1ab5f194879d8575932335.html ligne 98
- https://velocemercato.fr/a/rss-v2-d35d05b8dc173e17198673.html — HTTP 404 — a/rss-v2-50b89266996a4a99045a00.html ligne 98
- https://velocemercato.fr/a/rss-v2-eb6dfe25fa63d6afffd5a5.html — HTTP 404 — a/rss-v2-b65c9934943d806d9f1e07.html ligne 98, a/rss-v2-32c1cf9bc59edfdf838d25.html ligne 98, a/rss-v2-16295c0793e40e4b8372c0.html ligne 98, a/rss-v2-92403cd6641532d005bdf2.html ligne 98, a/rss-v2-729602c30edab266638523.html ligne 98, a/rss-v2-601c30dead8041c6f17800.html ligne 98
- https://www.arte.tv/fr/videos/130279-000-A/manga-tout-un-art/ — HTTP 404 — index.html ligne 1289
- https://www.bbc.co.uk/sounds/play/p0phk7vv?at_medium=RSS&at_campaign=rss — HTTP 404 — a/rss-v2-9867cda669795253a23231.html ligne 91
- https://www.bbc.co.uk/sounds/play/p0pm5xwv?at_medium=RSS&at_campaign=rss — HTTP 404 — a/rss-v2-52863dbec13741a99e5b15.html ligne 92
- https://www.bbc.co.uk/sounds/play/p0pvh2t7?at_medium=RSS&at_campaign=rss — HTTP 404 — a/rss-v2-cc02eb2e7c36bd4f6ebd6b.html ligne 95

## Articles à relire

- articles.json — rss-v2-ae6f08dee029d4fab506d1 — Mort de Diógenes Vinicius : le pilote du bateau donne sa version de l'accident — À relire, aucun indice net de la rubrique dans la brève
- vm-gaming/news.json — rss-v2-edd98fd9a40fba6405b253 — Skyblivion, le mod remake d'Oblivion, sortira le 20 mars 2027 — À relire, aucun indice net de la rubrique dans la brève

## Corrections déjà apportées dans cette reprise

- Le rendu Multisport ne charge plus fil.json ni une Pastille Foot. Les titres de jeux vidéo sont filtrés dans la collecte et dans les volets.
- Le style commun de lecture impose des couleurs lisibles et masque les anciennes invitations à installer.
- La préparation de publication applique la navigation simplifiée aux pages historiques et aux nouveaux articles.
- Le filtre Multisport existe dans le catalogue des Pastilles. Compléter les vidéos uniquement avec des publications confirmées.

## Travail restant pour Claude

Corriger les liens confirmés introuvables en s’appuyant sur leur fichier et leur ligne. Relire les anomalies de rubrique avec leurs sources. Contrôler les liens protégés depuis un accès autorisé. Vérifier ensuite l’accueil et les lecteurs sur téléphone. Refaire cet audit après les corrections et publier la version contrôlée.

L’en-tête ajouté par une éventuelle transformation Cloudflare doit aussi rester masqué sur le domaine. Les consignes et le contexte sont dans docs/PASSATION_VM_2026-11-10.md.
