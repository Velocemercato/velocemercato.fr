# Dossier Claude — Véloce Mercato, site et réseaux

État établi le 2026-12-22T13:04+01:00.

Ce dossier remplace les anciennes consignes de restauration intégrale et les anciennes cadences. Il décrit le travail autorisé par Romain dans cette conversation. Les accès et conversations de ChatGPT ne sont pas automatiquement accessibles dans Claude.

## Guide des accès pour Claude

Lire [ACCES_CLAUDE_VM_2026-11-11.md](ACCES_CLAUDE_VM_2026-11-11.md) : dépôts, Cloudflare, connexions Meta, marque Metricool, programmateur TikTok, contrôles et accès à connecter dans Claude. Aucun secret n’est inclus et aucun accès Claude n’a été créé automatiquement.

## Priorités et périmètre

- Conserver l’accueil bureau et tous les boutons validés. Le site vitrine vmunivers.fr conserve sa présentation : seul son tableau de réseaux a été modifié à la demande suivante de Romain.
- Le volet Foot propose « Ouvrir la rubrique complète » vers https://velocemercato.fr/foot/. Cette page reprend index.html du commit d488e7e20ea3db047e026465139156f5dd109445, dernier changement de cette page avant 21 h Paris le 4 novembre 2026. Ses fichiers JSON sont les flux actuels, pas les informations figées du 4 novembre.
- Vérifier la rubrique Foot et ses lecteurs sur téléphone avant toute autre refonte. Ne pas remplacer le bureau par l’ancien accueil.
- Les conseils pronos restent gérés avec Romain ; le pouf VM Prono ouvre https://t.me/VMCONSEILSPRONOS. Ne pas inventer de conseil ou de résultat.

## Carte des accès du bureau

| Élément | Destination |
|---|---|
| Logo VM rond près du titre | https://vmunivers.fr/ |
| Micro | Facebook Véloce Mercato |
| Fauteuil, plaque Facebook VMunivers.fr | Facebook VM Univers |
| Globe, plaque Facebook VM Actus Pronos | Facebook VM Actus et Pronos |
| Pouf VM PRONO · TELEGRAM | https://t.me/VMCONSEILSPRONOS |
| Cadres | Foot, Multisport sans Foot, Actus et régions, Gaming, Manga & Séries, Studio, Pastilles |
| Réseaux en bas | Les deux Facebook et les Instagram/TikTok ajoutés par Romain ; YouTube, Snapchat, Discord, Twitch conservés |

## Correction complémentaire du tableau VM Univers

Sur vmunivers.fr, Romain a demandé : première case à gauche Facebook https://www.facebook.com/share/1FEt9Kprhi/ ; quatrième case à gauche Facebook VM Actus et Pronos https://www.facebook.com/share/1KCGttXow1/ ; cinquième case à droite TikTok https://www.tiktok.com/@vmunivers.fr. Il a confirmé que le deuxième lien était bien Facebook. Le reste de la vitrine est conservé. La correction est dans Velocemercato/vmunivers, commit 262e40c324ef3eb8bbd9ca028cb5286433ec4746.

## Publications dont les liens sont confirmés

| Destination | Nombre relevé dans les reçus de cette reprise |
|---|---|
| Véloce Mercato · facebook | 171 |
| Véloce Mercato · instagram | 107 |
| VM Actus et Pronos · facebook | 142 |
| VM Univers · facebook | 80 |
| VM Univers · instagram | 26 |

Ces nombres comptent les identifiants uniques avec confirmation et URL publique. Un statut programmé, envoi ou workflow réussi ne suffit pas. Les reçus détaillés sont dans studio/editorial-status.json et dans le kit https://velocemercato.fr/studio/kit-automatique.html.

## Programme actif et responsabilités

| Canal | Responsable technique | Objectif demandé |
|---|---|---|
| Facebook Véloce Mercato | editorial-vm.yml, connexion meta | Article Foot ou Multisport toutes les 10 minutes, 24 h/24 |
| Facebook VM Actus | editorial-vm.yml, connexion meta_pronos | Actualités variées toutes les 10 minutes, 24 h/24 |
| Facebook VM Univers | editorial-vm.yml, connexion meta_univers | Un projet chaque heure, 24 h/24 |
| Instagram veloce.mercato | Même circuit, identité vérifiée | Un contenu sport toutes les 15 minutes selon quota |
| Instagram vmunivers.fr | Même circuit, identité vérifiée | Un projet toutes les 15 minutes selon quota |
| Troisième Instagram | Aucun | Identité et connexion à fournir ; aucun envoi vers un compte supposé |
| TikTok @velocemercato | Tâche ChatGPT/Metricool b430a95c… | Trois vidéos par bloc, 9 h / 12 h / 20 h Paris, neuf par jour si disponibles |
| Rendus vidéo | teasers-vm.yml + chaîne des JT existante | Flashes originaux, voix Piper et musique VM, puis ajout au kit |
| YouTube | Workflows existants | Les JT existants sont conservés ; la production de flashes n’ajoute pas neuf uploads YouTube |
| Conseils pronos, choix éditoriaux et validation artistique | Romain | Garder sa maîtrise |

Un seul expéditeur TikTok est retenu : la tâche Metricool. Le workflow tiktok-metricool.yml reste un diagnostic privé. Ne pas le réactiver en production en parallèle. Les envois ont un accusé avant l’appel API ; une réponse ambiguë n’est jamais relancée automatiquement. Les anciens circuits d’articles cèdent la main uniquement après confirmation de la connexion du nouveau circuit. Les JT/Reels, campagnes et conseils existants gardent leurs propres reçus.

Les cadences sont des objectifs, pas une promesse de remplissage. Les plafonds de rédaction actuels restent 48 brèves Foot, 36 Actus et 16 Gaming par jour, plus les titres Multisport. S’il manque du contenu inédit ou un quota, laisser le créneau vide. GitHub peut retarder ses cron. Les quotas Instagram sont vérifiés au moment des envois.

## Sources envoyées par Romain

Les 30 références sont transcrites dans sources/demandees-romain.json. Les résultats de contrôle sont dans sources/flux-valides.json. Aucune source existante n’a été supprimée. Les ajouts ne sont activés qu’après validation du flux et respect des accès autorisés. L’Équipe, CIES et Reuters demandent une revue éditoriale ou contractuelle ; aucun accès payant n’est contourné. Les titres étrangers nécessitent une rédaction française, sans copie intégrale.

| Source | Résultat actuel |
|---|---|
| Jeuxvideo.com | deja_configuree_acces_non_verifie |
| Gamekult | deja_configuree_acces_non_verifie |
| IGN France | robots_ou_acces_non_autorise |
| Gameblog | robots_ou_acces_non_autorise |
| Canard PC | robots_ou_acces_non_autorise |
| L’Équipe | validation_editoriale_requise |
| Eurosport Football | robots_ou_acces_non_autorise |
| Goal | robots_ou_acces_non_autorise |
| Foot Mercato | valide |
| So Foot | robots_ou_acces_non_autorise |
| Top Mercato | robots_ou_acces_non_autorise |
| Maxifoot | robots_ou_acces_non_autorise |
| Observatoire CIES | validation_editoriale_requise |
| Le Monde | robots_ou_acces_non_autorise |
| Le Figaro | robots_ou_acces_non_autorise |
| Libération | robots_ou_acces_non_autorise |
| 20 Minutes | deja_configuree_acces_non_verifie |
| franceinfo | deja_configuree_acces_non_verifie |
| Ouest-France | deja_configuree_acces_non_verifie |
| BFMTV | robots_ou_acces_non_autorise |
| France 24 | deja_configuree_acces_non_verifie |
| Reuters | validation_editoriale_requise |
| Le Point | robots_ou_acces_non_autorise |
| ESPN | robots_ou_acces_non_autorise |
| Sports.fr | robots_ou_acces_non_autorise |
| Le Monde Sport | robots_ou_acces_non_autorise |
| Marca | robots_ou_acces_non_autorise |
| La Gazzetta dello Sport | robots_ou_acces_non_autorise |
| Corriere dello Sport | robots_ou_acces_non_autorise |
| Tuttosport | robots_ou_acces_non_autorise |

Pour Multisport, les flux français validés Sports.fr et Le Monde Sport sont raccordés. Les autres sources étrangères restent au catalogue pour ajout de la traduction dans la chaîne éditoriale. La dernière lettre isolée « S » de la photo multisport n’a pas été interprétée comme un média.

## Audit des pages, liens et classements

- Pages HTML examinées : 3601.
- URL interrogées : 3890.
- HTTP 404/410 confirmés : 16.
- Cibles internes absentes du dépôt : 86.
- Liens protégés/non vérifiables automatiquement : 1617.
- Ancres à relire : 60. Certaines existent seulement après chargement JavaScript.
- Classements à relire : 0.

Le détail exhaustif des contrôles effectués, avec fichiers et lignes, est dans docs/AUDIT_CLAUDE_2026-11-11.json et son résumé Markdown. Un refus 403/429 ne prouve pas un lien mort. Cet audit ne certifie pas tous les faits d’actualité, la disponibilité géographique des vidéos, les paiements ou les espaces authentifiés.

## Vidéos, référence musicale et reste à faire

Le dernier rendu répertorie 3 nouveaux flashes, bloc 2026-12-16T20:00:00+01:00. Lire studio/teasers.json pour les URLs réelles.

Lire docs/CLAUDE_VIDEO_VM_2026-11-11.md : référence fournie, storyboard, paroles originales proposées, format de livraison, accès CapCut non vérifié, chant encore à produire et dixième clip promotionnel non programmé. Les neuf créneaux TikTok ne constituent pas neuf confirmations de publication.

## Reprise concrète pour Claude

1. Lire main et ce dossier ; conserver les changements récents des autres assistants. Ne pas faire de restauration globale ni de force-push.
2. Contrôler /foot/ : visuel du 4 novembre, flux du jour, ouverture des articles, filtres, scores, mobile, lisibilité et lien retour. Tester aussi le clic au doigt sur les cadres SVG du bureau : un ancien test de centre géométrique avait ouvert un autre volet, même si le clavier sélectionnait le bon.
3. Corriger les vrais liens morts, puis les cibles internes et ancres réellement manquantes. Lire les références du JSON ; ne pas supprimer un lien protégé sur la seule base de 403/429.
4. Relire les articles signalés, notamment un ancien One Piece mal placé dans Gaming. Le filtre Multisport exclut les jeux vidéo et ne charge plus les brèves Foot. Vérifier les cartes anciennes de type Coupe du monde de rugby 2023 dont un RSS annonce une date récente.
5. Vérifier les réservations et URLs de chaque réseau avant toute action ; ne pas remplacer la clé de l’état chiffré, ni effacer les reçus pour recommencer un lot.
6. Identifier le troisième Instagram avec Romain et vérifier son droit de publication avant de le raccorder. Les deux identités confirmées sont veloce.mercato et vmunivers.fr.
7. Améliorer les nouvelles animations et produire le refrain chanté original, puis le dixième clip promotionnel. Vérifier les propres accès de Claude à Metricool, GitHub et, si nécessaire, CapCut. Ne pas annoncer un accès hérité de ChatGPT.
8. Refaire les tests concernés, publier via deployer-accueil-cloudflare.yml, contrôler le domaine public et actualiser ce dossier à partir des reçus.

## Liens des publications confirmées

- meta/facebook —  — https://www.facebook.com/122106465861520366/posts/122113259493520366
- meta/facebook — AC Milan : Gonçalo Ramos traverse une passe très difficile devant le but — https://www.facebook.com/122106465861520366/posts/122113068327520366
- meta/facebook — ASSE : Ian Cathro salue la trêve hivernale alors que l'infirmerie se remplit — https://www.facebook.com/122106465861520366/posts/122118195531520366
- meta/facebook — ASSE à Reims : des supporters stéphanois interdits de déplacement veulent malgré tout se rendre au stade — https://www.facebook.com/122106465861520366/posts/122112988269520366
- meta/facebook — Adrien Rabiot évoque à nouveau son départ de l’OM, qu’il dit avoir tourné la page — https://www.facebook.com/122106465861520366/posts/122113167927520366
- meta/facebook — Affaire Negreira : Florentino Pérez attaque le Barça et Javier Tebas — https://www.facebook.com/122106465861520366/posts/122112972123520366
- meta/facebook — Affluence 2026 de la F1 : record de 7,2 millions de spectateurs - Formula Live Pulse — https://www.facebook.com/122106465861520366/posts/122118941583520366
- meta/facebook — Aguerd assure n'avoir jamais voulu quitter l'OM l'été dernier — https://www.facebook.com/122106465861520366/posts/122117447463520366
- meta/facebook — Alexander Zverev rejoint sans surprise Carlos Alcaraz en finale du Masters de Turin - franceinfo — https://www.facebook.com/122106465861520366/posts/122113079799520366
- meta/facebook — Alicia Keys et John Legend annoncés, possible apparition de Rihanna : le show de la mi-temps du Super Bowl de Jay-Z se précise - L'Équipe — https://www.facebook.com/122106465861520366/posts/122113009233520366
- meta/facebook — Analyse : Larkin découvre l’autre côté de la médaille - NHL.com — https://www.facebook.com/122106465861520366/posts/122117837889520366
- meta/facebook — Andy Delort revient sur sa mise au point avec Islam Slimani autour des binationaux — https://www.facebook.com/122106465861520366/posts/122117007717520366
- meta/facebook — Angers SCO : Mael Gernigon, 17 ans, déjà titulaire face à l'OM en Ligue 1 — https://www.facebook.com/122106465861520366/posts/122113007829520366
- meta/facebook — Antonio Nusa : le RB Leipzig fixerait son prix à 100 M€ pour un départ cet hiver — https://www.facebook.com/122106465861520366/posts/122117872131520366
- meta/facebook — Aprilia Racing remporte le Championnat des Équipes MotoGP grâce à la victoire de Bezzecchi lors du sprint au Portugal - Motorcycle Sports — https://www.facebook.com/122106465861520366/posts/122113018137520366
- meta/facebook — Arsenal : Ezri Konsa salue le retour de William Saliba — https://www.facebook.com/122106465861520366/posts/122115496725520366
- meta/facebook — Barcelone-Manchester City : les Catalans favoris au Camp Nou, sans Yamal ni Pedri — https://www.facebook.com/122106465861520366/posts/122116649703520366
- meta/facebook — Barça : Joao Cancelo exclu pour un geste envers l'arbitre à Saragosse — https://www.facebook.com/122106465861520366/posts/122117998185520366
- meta/facebook — Barça : nouvelle inquiétude physique pour Jules Koundé face à l'Atlético — https://www.facebook.com/122106465861520366/posts/122115635973520366
- meta/facebook — Basket : porté par Victor Wembanyama, San Antonio se hisse en finale de la NBA Cup et affrontera Boston - Le Figaro — https://www.facebook.com/122106465861520366/posts/122116724439520366
- meta/facebook — Biathlon : Grand-Bornand, de nouvelles places en vente lundi 23 novembre à 9h - ski-nordique.net — https://www.facebook.com/122106465861520366/posts/122112980247520366
- meta/facebook — Bordeaux revendique près de 6.000 abonnés en Régional 1 avant Boulazac — https://www.facebook.com/122106465861520366/posts/122112964893520366
- meta/facebook — Botman suspendu six mois du permis après une utilisation de téléphone au volant — https://www.facebook.com/122106465861520366/posts/122114313693520366
- meta/facebook — Brighton : Luka Vušković, la recrue à 55 M€ qui s'impose en Premier League — https://www.facebook.com/122106465861520366/posts/122113038219520366
- meta/facebook — Bundesliga : Dortmund prend la tête, Leverkusen écrase Paderborn avec un doublé de Moreira — https://www.facebook.com/122106465861520366/posts/122113061271520366
- meta/facebook — CAF Awards 2026 : la CAF dévoile les finalistes masculins, le Cap-Vert en lice — https://www.facebook.com/122106465861520366/posts/122113912017520366
- meta/facebook — CAN 2025 : Mendy raconte comment il a déstabilisé Brahim Diaz avant sa panenka ratée — https://www.facebook.com/122106465861520366/posts/122112948507520366
- meta/facebook — Carlos Alcaraz s'impose au tie-break contre Ben Shelton et rallie la finale des Finales ATP - L'Équipe — https://www.facebook.com/122106465861520366/posts/122113057323520366
- meta/facebook — Championnat des Nations - À quelle heure et sur quelle chaîne voir le duel au sommet Angleterre - Nouvelle-Zélande - Rugbyrama — https://www.facebook.com/122106465861520366/posts/122112942219520366
- meta/facebook — Chapecoense : comment le club brésilien s'est reconstruit après le crash de 2016 — https://www.facebook.com/122106465861520366/posts/122114505435520366
- meta/facebook — Cherki sur le banc ? Chanot conseille Zidane avant l'Espagne — https://www.facebook.com/122106465861520366/posts/122112944643520366
- meta/facebook — Coupe de France : Monaco élimine Riviera 6-0 et se qualifie pour les 16es — https://www.facebook.com/122106465861520366/posts/122118773397520366
- meta/facebook — Cyclisme : Picnic PostNL du Breton Warren Barguil perd sa licence World Team : quelles conséquences ? - Actu.fr — https://www.facebook.com/122106465861520366/posts/122117281371520366
- meta/facebook — DNCG : trois clubs placés en sursis à statuer, d'autres soumis à un encadrement — https://www.facebook.com/122106465861520366/posts/122113767021520366
- meta/facebook — Daouda Weidmann, ancien du PSG, s'illustre à Twente et attire des clubs européens — https://www.facebook.com/122106465861520366/posts/122112962787520366
- meta/facebook — Des relais de FOLIE, Jeanmonnot, Fillon Maillet... Toutes les MÉDAILLES des BLEUS du biathlon aux JO - TV-Programme.com — https://www.facebook.com/122106465861520366/posts/122115711903520366
- meta/facebook — Diogo Moreira, meilleur rookie MotoGP malgré sa chute au GP du Portugal - Motorcycle Sports — https://www.facebook.com/122106465861520366/posts/122113985913520366
- meta/facebook — Endrick : Mourinho recadre l'agent du joueur, le Real Madrid veut le garder — https://www.facebook.com/122106465861520366/posts/122118093297520366
- meta/facebook — Endrick, Haaland, Watkins : le point sur trois dossiers chauds du mercato — https://www.facebook.com/122106465861520366/posts/122118535179520366
- meta/facebook — Eric Perrot, « oui, je gagne très bien ma vie » - www.ski-nordique.net — https://www.facebook.com/122106465861520366/posts/122113060041520366
- meta/facebook — Exclu Midol. Transferts/Top 14 - L’international italien, Paolo Garbisi, prolonge l’aventure avec Perpignan - Rugbyrama — https://www.facebook.com/122106465861520366/posts/122112996759520366
- meta/facebook — Ezri Konsa en difficulté face à Mbappé, Arteta défend son choix de plan de jeu — https://www.facebook.com/122106465861520366/posts/122116913043520366
- meta/facebook — Football amateur : Pierre Samsonoff dénonce le recul de la FFF sur le terrain — https://www.facebook.com/122106465861520366/posts/122119017339520366
- meta/facebook — France U17 : Alcocer regrette la défaite face à l'Arabie saoudite — https://www.facebook.com/122106465861520366/posts/122113286307520366
- meta/facebook — GP d'Abu Dhabi de F1 - La réaction de Laurent Mekies après les qualifications : "Isack mérite amplement la pole" - Turbo.fr — https://www.facebook.com/122106465861520366/posts/122116098507520366
- meta/facebook — GP de Las Vegas de F1 - La réaction d'Isack Hadjar après les qualifications : "Ça va être la guerre demain avec toutes les lignes droites" - Turbo.fr — https://www.facebook.com/122106465861520366/posts/122113006089520366
- meta/facebook — GP de Las Vegas de F1 - La réaction de Charles Leclerc après les qualifications : "Ça va être extrêmement compliqué" - Turbo.fr — https://www.facebook.com/122106465861520366/posts/122112998691520366
- meta/facebook — GP de Las Vegas de F1 - La réaction de Flavio Briatore à l'arrivée de la course : "De nombreuses raisons d'être optimistes - Turbo.fr — https://www.facebook.com/122106465861520366/posts/122113687479520366
- meta/facebook — GP de Las Vegas de F1 - La réaction de Frédéric Vasseur après les qualifications : "On s'attendait à souffrir, mais pas à ce point-là" - Turbo.fr — https://www.facebook.com/122106465861520366/posts/122113023075520366
- meta/facebook — GP de Las Vegas de F1 - La réaction de Pierre Gasly après les qualifications : "La bagarre se fera avec les Racing Bulls" - Turbo.fr — https://www.facebook.com/122106465861520366/posts/122112992637520366
- meta/facebook — GP de Valence de MotoGP : le classement des Essais Libres 2, Johann Zarco et Fabio Quartararo à la peine avant la Q1, Marc Marquez discret - Turbo.fr — https://www.facebook.com/122106465861520366/posts/122114538027520366
- meta/facebook — GP du Portugal de MotoGP - La réaction de Johann Zarco à l'arrivée de la course Sprint : "Sans cette chute, nous aurions pu terminer 6e" - Turbo.fr — https://www.facebook.com/122106465861520366/posts/122113076523520366
- meta/facebook — GP du Portugal de MotoGP : Le crash de Diogo Moreira en vidéo en Q1 - Turbo.fr — https://www.facebook.com/122106465861520366/posts/122112973941520366
- meta/facebook — GP du Portugal de MotoGP : chaînes TV et horaires du week-end pour la France, le Sprint avancé de 30 minutes - Turbo.fr — https://www.facebook.com/122106465861520366/posts/122113011933520366
- meta/facebook — GP du Portugal de MotoGP : la grille de départ, pas de coup d'éclat pour Johann Zarco, Fabio Quartararo nulle part - Turbo.fr — https://www.facebook.com/122106465861520366/posts/122112978261520366
- meta/facebook — GP du Portugal de MotoGP : le classement des Essais Libres 2, Johann Zarco se rassure sur le mouillé, bilan plus mitigé pour Fabio Quartararo - Turbo.fr — https://www.facebook.com/122106465861520366/posts/122112990003520366
- meta/facebook — GP du Portugal de MotoGP : le classement final de la course Sprint, Johann Zarco part à la faute, Fabio Quartararo dans les points - Turbo.fr — https://www.facebook.com/122106465861520366/posts/122113015065520366
- meta/facebook — GP du Portugal de MotoGP : le classement final de la course Sprint, Johann Zarco part à la faute, la solide remontée de Fabio Quartararo - Turbo.fr — https://www.facebook.com/122106465861520366/posts/122113066935520366
- meta/facebook — GP du Portugal – Sprint : Bezzecchi vainqueur, Márquez au tapis ! - AutoHebdo — https://www.facebook.com/122106465861520366/posts/122113028097520366
- meta/facebook — Grille définitive à Las Vegas : Verstappen en pole, les Ferrari 10e et 11e - F1 news — https://www.facebook.com/122106465861520366/posts/122113063137520366
- meta/facebook — Grille définitive à Las Vegas : Verstappen en pole, les Ferrari 10e et 11e - f1news.fr — https://www.facebook.com/122106465861520366/posts/122113040175520366
- meta/facebook — Guillaume Restes, du Téfécé aux Bleus : la confiance et la régularité au cœur de sa progression — https://www.facebook.com/122106465861520366/posts/122115794451520366
- meta/facebook — Guy Novès réagit à l’éviction de Servat du XV de France - Quinze Ovalie — https://www.facebook.com/122106465861520366/posts/122118263193520366
- meta/facebook — HAC : Rauzier annonce un mercato hivernal agité après la défaite contre Troyes — https://www.facebook.com/122106465861520366/posts/122112960657520366
- meta/facebook — Headway relance l'idée de remplaçants temporaires pour commotion — https://www.facebook.com/122106465861520366/posts/122117739483520366
- meta/facebook — INTERVIEW: Jai Hindley : «L'objectif principal reste évidemment le Giro d'Italia» - Cyclism'Actu — https://www.facebook.com/122106465861520366/posts/122117185797520366
- meta/facebook — Indice UEFA : le Danemark double la France et prend la tête du classement — https://www.facebook.com/122106465861520366/posts/122118353301520366
- meta/facebook — Jamal Musiala : Rummenigge doute d'un retour à son meilleur niveau au Bayern — https://www.facebook.com/122106465861520366/posts/122113010667520366
- meta/facebook — Johanna Puff enfin de retour : IBU Cup à Obertilliach puis Coupe du monde à Pokljuka - www.ski-nordique.net — https://www.facebook.com/122106465861520366/posts/122117936799520366
- meta/facebook — Jokić et Morant expulsés après un incident en NBA - KarloBag.eu — https://www.facebook.com/122106465861520366/posts/122118023163520366
- meta/facebook — Jules Koundé de retour dans le groupe du Barça face à Villarreal — https://www.facebook.com/122106465861520366/posts/122112995151520366
- meta/facebook — Justin Tucker va rejouer en NFL, avec les Kansas City Chiefs - L'Équipe — https://www.facebook.com/122106465861520366/posts/122115406437520366
- meta/facebook — Kevin De Bruyne sur le départ de Naples, selon RMC Sport — https://www.facebook.com/122106465861520366/posts/122118872643520366
- meta/facebook — L'Américain Jimmy Connors, ancien numéro 1 mondial de tennis, souffre d'un cancer de l'oreille - franceinfo — https://www.facebook.com/122106465861520366/posts/122112986541520366
- meta/facebook — L'US Pays de Cassel menacé de quitter son terrain synthétique à Noordpeene — https://www.facebook.com/122106465861520366/posts/122117122527520366
- meta/facebook — LOSC : Maxima Goffi, 18 ans, suivi par plusieurs clubs de Premier League — https://www.facebook.com/122106465861520366/posts/122116752363520366
- meta/facebook — LOSC : Tanguy Nianzou sort en pleurs lors du match face à Lyon — https://www.facebook.com/122106465861520366/posts/122113081119520366
- meta/facebook — La LFP condamne les propos racistes tenus lors d'OM-Nice et ouvre une procédure — https://www.facebook.com/122106465861520366/posts/122116399575520366
- meta/facebook — La franchise de Newark poursuit son impressionnante série en NHL avec un nouveau succès, décroché samedi à Boston (3-5). Timo Meier a été l'homme du match. - Facebook — https://www.facebook.com/122106465861520366/posts/122117416869520366
- meta/facebook — La nuit des Français en NBA : Moussa Diabaté égale son record, Nolan Traoré sort sur blessure - L'Équipe — https://www.facebook.com/122106465861520366/posts/122112982869520366
- meta/facebook — Lamine Camara : Liverpool prépare une offre de 70 M€ à Monaco — https://www.facebook.com/122106465861520366/posts/122113046115520366
- meta/facebook — Lamouchi raconte son éviction express de la Tunisie après le Mondial 2026 — https://www.facebook.com/122106465861520366/posts/122114191875520366
- meta/facebook — Le Mans : Sébastien Sirot annonce son départ du club après sept saisons — https://www.facebook.com/122106465861520366/posts/122113020237520366
- meta/facebook — Lens s'impose 5-2 à Angers et retrouve le chemin de la victoire — https://www.facebook.com/122106465861520366/posts/122114624259520366
- meta/facebook — Les Hawks d'Atlanta s'imposent face aux Pistons de Detroit en NBA, match manqué pour Cade Cunningham - L'Équipe — https://www.facebook.com/122106465861520366/posts/122113406931520366
- meta/facebook — Les espoirs de MotoGP de Toprak Razgatlioglu tempérés par Nicolò Bulega - Motorcycle Sports — https://www.facebook.com/122106465861520366/posts/122116209813520366
- meta/facebook — Lewis Hamilton révèle un double revers pour Ferrari au Grand Prix de Las Vegas - Motorcycle Sports — https://www.facebook.com/122106465861520366/posts/122113069905520366
- meta/facebook — Liga : Mourinho dénonce une « main noire » après le retard du Real sur le Barça — https://www.facebook.com/122106465861520366/posts/122118844059520366
- meta/facebook — Liga : Séville arrache le nul dans le derby face au Betis (1-1) — https://www.facebook.com/122106465861520366/posts/122113058619520366
- meta/facebook — Ligue 1 : Rennes renverse Brest 4-3 dans un derby breton spectaculaire — https://www.facebook.com/122106465861520366/posts/122116277115520366
- meta/facebook — Ligue 2 : Montpellier surpris 1-0 à Laval, Kanté décisif à la 21e minute — https://www.facebook.com/122106465861520366/posts/122113013709520366
- meta/facebook — Ligue 2 : Noah Fatar ouvre le score d'une frappe somptueuse à Metz — https://www.facebook.com/122106465861520366/posts/122112966135520366
- meta/facebook — Ligue 2 : Saint-Étienne s'impose à Reims et reste leader — https://www.facebook.com/122106465861520366/posts/122113071543520366
- meta/facebook — Ligue 3 : La Roche-sur-Yon prend le large, Versailles grimpe sur le podium — https://www.facebook.com/122106465861520366/posts/122113016577520366
- meta/facebook — Lille-Lyon : l'OL prend les devants avant la pause grâce à Bidstrup — https://www.facebook.com/122106465861520366/posts/122113066281520366
- meta/facebook — Liverpool : Hugo Ekitike devrait revenir en janvier, selon Foot Mercato — https://www.facebook.com/122106465861520366/posts/122113025739520366
- meta/facebook — Losc : Ethan Mbappé de retour dans le groupe, Ancelotti lui garde sa confiance — https://www.facebook.com/122106465861520366/posts/122118439971520366
- meta/facebook — L’Angleterre surclasse les All Blacks et met la pression sur le XV de France - Quinze Mondial — https://www.facebook.com/122106465861520366/posts/122113047603520366
- meta/facebook — Man Utd menacé de relégation : la BBC détaille les conséquences financières et l'impact de Pochettino — https://www.facebook.com/122106465861520366/posts/122115051705520366
- meta/facebook — Manchester City - Fulham : Anderson sauve un point d'une volée somptueuse — https://www.facebook.com/122106465861520366/posts/122113004067520366
- meta/facebook — Manchester City : Rayan Cherki retrouve les terrains après deux matchs sans jouer — https://www.facebook.com/122106465861520366/posts/122116180017520366
- meta/facebook — Mara Guth - Maria Andrienko EN DIRECT 22/11/2026 | Tennis - Flashscore.fr — https://www.facebook.com/122106465861520366/posts/122113072989520366
- meta/facebook — Marc Marquez chute à un tour et demi du titre tandis que Bezzecchi remporte le sprint au Portugal et maintient le championnat en vie - Motorcycle Sports — https://www.facebook.com/122106465861520366/posts/122113032759520366
- meta/facebook — Mercato : l'Atlético Madrid relancerait son intérêt pour Mason Greenwood — https://www.facebook.com/122106465861520366/posts/122112958833520366
- meta/facebook — Messi confie avoir perdu la joie de jouer après le décès de son père — https://www.facebook.com/122106465861520366/posts/122116540905520366
- meta/facebook — Monaco-Auxerre : Faivre ouvre le score pour l'AJA sur une frappe puissante — https://www.facebook.com/122106465861520366/posts/122113064415520366
- meta/facebook — MotoGP 2027 : les nouvelles motos 850cc déjà plus rapides que le record du tour en course des 1000cc à Valence - Le Mag Sport Auto — https://www.facebook.com/122106465861520366/posts/122116359765520366
- meta/facebook — National 2 : Cestas change d'entraîneur, Philippe Ollier remplace Vincent Bourhis — https://www.facebook.com/122106465861520366/posts/122112991263520366
- meta/facebook — National 2 : Noham Bensoula offre la victoire à l'AS Vitré face à Saint-Brieuc — https://www.facebook.com/122106465861520366/posts/122117630565520366
- meta/facebook — National 2 : le FC Bourgoin-Jallieu ne s'inquiète pas après sa première défaite de la saison — https://www.facebook.com/122106465861520366/posts/122114720145520366
- meta/facebook — Neymar atteint les 500 buts en carrière selon son propre décompte — https://www.facebook.com/122106465861520366/posts/122114919063520366
- meta/facebook — Nice : Elye Wahi se dit épanoui et ouvert à un avenir au Gym — https://www.facebook.com/122106465861520366/posts/122112957729520366
- meta/facebook — Nice-PSG : Désiré Doué se blesse gravement au genou après avoir marqué — https://www.facebook.com/122106465861520366/posts/122113034199520366
- meta/facebook — Nice-PSG : Marquinhos et Dembélé de retour dans le groupe parisien — https://www.facebook.com/122106465861520366/posts/122112954357520366
- meta/facebook — Nicolas Bruna - Lorenzo Gagliardo EN DIRECT 27/11/2026 | Tennis - Flashscore.fr — https://www.facebook.com/122106465861520366/posts/122114281779520366
- meta/facebook — OL - OM : date, heure et chaîne de l’Olympico de Ligue 1 — https://www.facebook.com/122106465861520366/posts/122117092551520366
- meta/facebook — OM : De Zerbi évoque des tensions entre Longoria et Benatia pendant son passage — https://www.facebook.com/122106465861520366/posts/122112976425520366
- meta/facebook — Océane Dodin - Mina Hodzic EN DIRECT 03/12/2026 | Tennis - Flashscore.fr — https://www.facebook.com/122106465861520366/posts/122115604005520366
- meta/facebook — Ohtani, joueur vedette de la MLB, revient sur sa saison décevante - NHKニュース — https://www.facebook.com/122106465861520366/posts/122114117247520366
- meta/facebook — PSG : Dominique Sévérac suggère un prêt de six mois de Bradley Barcola — https://www.facebook.com/122106465861520366/posts/122114757321520366
- meta/facebook — PSG : Rothen salue le sacre mais tire la sonnette d'alarme — https://www.facebook.com/122106465861520366/posts/122118165849520366
- meta/facebook — PSG : pas de recrue inutile cet hiver, Rabiot décisif avec l'AC Milan — https://www.facebook.com/122106465861520366/posts/122115185913520366
- meta/facebook — PSG-PFC : le Paris FC s'incline 2-0, Trapp appelle à ne pas douter — https://www.facebook.com/122106465861520366/posts/122117347647520366
- meta/facebook — Pedro Acosta – « Il avait déjà assez sur la moto pour atteindre le prochain virage. » - Motorcycle Sports — https://www.facebook.com/122106465861520366/posts/122113065759520366
- meta/facebook — Penalty contre Chelsea : la décision de l'arbitre Michael Oliver expliquée — https://www.facebook.com/122106465861520366/posts/122113049685520366
- meta/facebook — Premier League : Chelsea s'effondre face à Leeds, Tottenham s'impose — https://www.facebook.com/122106465861520366/posts/122113030557520366
- meta/facebook — Premier League : La légende du football américain Tom Brady devient actionnaire de Chelsea - DHnet — https://www.facebook.com/122106465861520366/posts/122112946821520366
- meta/facebook — Pro D2 : Alban Placines (Biarritz) mettra un terme à sa carrière à l’issue de la saison - Rugby Scope — https://www.facebook.com/122106465861520366/posts/122119043505520366
- meta/facebook — Pro D2 – Béziers : Gurthrö Steenkamp poussé vers la sortie par les joueurs ? - Rugby Scope — https://www.facebook.com/122106465861520366/posts/122116947303520366
- meta/facebook — Pro D2. Dix défaites et un vestiaire à reconstruire : les coulisses du réveil de Nevers - Rugby Scope — https://www.facebook.com/122106465861520366/posts/122112955857520366
- meta/facebook — Protoxyde d'azote dans le football : un usage jugé répandu chez les pros — https://www.facebook.com/122106465861520366/posts/122114079657520366
- meta/facebook — Provence Rugby perd l’un de ses joyaux, direction Toulon - Quinze Ovalie — https://www.facebook.com/122106465861520366/posts/122116820445520366
- meta/facebook — Pérez durcit le ton chez Cadillac : être en F1 ne suffit plus - F1 news — https://www.facebook.com/122106465861520366/posts/122112969897520366
- meta/facebook — Qatar — Course : Kimi Antonelli en tête à l’arrivée - F1 news — https://www.facebook.com/122106465861520366/posts/122114829549520366
- meta/facebook — Rafael Nadal proposé au conseil d'administration du Real Madrid — https://www.facebook.com/122106465861520366/posts/122112940695520366
- meta/facebook — Rams : Matthew Stafford joue malgré une blessure au coude - DAZN — https://www.facebook.com/122106465861520366/posts/122117661693520366
- meta/facebook — Raul Fernandez deuxième du Sprint MotoGP du Portugal à Portimão - Motorcycle Sports — https://www.facebook.com/122106465861520366/posts/122113054509520366
- meta/facebook — Raul Fernandez prend la deuxième place dans le Sprint MotoGP du Portugal à Portimão - Motorcycle Sports — https://www.facebook.com/122106465861520366/posts/122113051233520366
- meta/facebook — Real Madrid - Celta Vigo : les compositions annoncées par Foot Mercato — https://www.facebook.com/122106465861520366/posts/122113052577520366
- meta/facebook — Real Madrid-Celta Vigo : Mbappé et les Merengues reprennent la Liga ce samedi — https://www.facebook.com/122106465861520366/posts/122113042497520366
- meta/facebook — Reims-ASSE : près de 1.000 supporters stéphanois empêchés d'entrer au stade — https://www.facebook.com/122106465861520366/posts/122113055673520366
- meta/facebook — Rennes : Mathieu Le Scornet pourrait rejoindre le staff de Walid Regragui — https://www.facebook.com/122106465861520366/posts/122116026225520366
- meta/facebook — Santos : Neymar critique sévèrement l'arbitre après la défaite face à Grêmio — https://www.facebook.com/122106465861520366/posts/122113646103520366
- meta/facebook — Seahawks-Cowboys (36-10) : Charbonnet et Seattle roulent sur Dallas - DAZN — https://www.facebook.com/122106465861520366/posts/122116577541520366
- meta/facebook — Senna Agius prend la pole au Portugal en Moto2 alors que Guevara devance González - Motorcycle Sports — https://www.facebook.com/122106465861520366/posts/122113035849520366
- meta/facebook — Senny Mayulu, la trajectoire du jeune milieu du PSG vers les Bleus — https://www.facebook.com/122106465861520366/posts/122115905253520366
- meta/facebook — Serie A : l'Inter Milan accroché 4-4 par l'Atalanta après avoir mené 3-1 à deux reprises — https://www.facebook.com/122106465861520366/posts/122113447539520366
- meta/facebook — Serie A : la Lazio s'impose 3-0 contre Lecce, Côme bat Cagliari 2-0 — https://www.facebook.com/122106465861520366/posts/122113077945520366
- meta/facebook — Serie A : le Napoli s'impose 1-0 face au Torino grâce à McTominay — https://www.facebook.com/122106465861520366/posts/122113074531520366
- meta/facebook — Six Kings Slam 2026 : dates, joueurs, tableau, prize money et diffusion TV - Univers Tennis — https://www.facebook.com/122106465861520366/posts/122115154605520366
- meta/facebook — Ski alpin : Antoine Azzolin, « Je suis sur mon petit nuage » - ski-nordique.net — https://www.facebook.com/122106465861520366/posts/122117535285520366
- meta/facebook — Sports d’hiver : le programme complet des Français du 30 novembre au 6 décembre 2026 - Dicodusport — https://www.facebook.com/122106465861520366/posts/122115282339520366
- meta/facebook — Stade Français : les nouvelles ne sont pas rassurantes pour Tanginoa Halaifonua - Rugby Scope — https://www.facebook.com/122106465861520366/posts/122118703899520366
- meta/facebook — Stade Toulousain : Marc-Élie Kouassi prolonge jusqu’en 2030 - Rugby Scope — https://www.facebook.com/122106465861520366/posts/122118378657520366
- meta/facebook — Stade Toulousain : actualités, résultats et calendrier - Rugby Scope — https://www.facebook.com/122106465861520366/posts/122114954997520366
- meta/facebook — Top 14 : Clermont s’en sort face à Montpellier et enchaîne une troisième victoire - Rugby Scope — https://www.facebook.com/122106465861520366/posts/122118597117520366
- meta/facebook — Tottenham manque de finition et réclame un penalty à Anfield — https://www.facebook.com/122106465861520366/posts/122118673725520366
- meta/facebook — Tour d'horizon des matchs du 18 décembre - NHL.com — https://www.facebook.com/122106465861520366/posts/122118510357520366
- meta/facebook — UFC Fight Night : à quelle heure et sur quelle chaîne regarder le combat Adesanya – Kopylov ce samedi ? - Ariase — https://www.facebook.com/122106465861520366/posts/122115996759520366
- meta/facebook — UFC Qatar – Procházka vs Stirling : Tous les résultats - ActuMMA — https://www.facebook.com/122106465861520366/posts/122112984657520366
- meta/facebook — Un combattant de MMA provoque la controverse en utilisant son... aine pour mettre son adversaire KO. - Vietnam.vn — https://www.facebook.com/122106465861520366/posts/122113868553520366
- meta/facebook — Un highside à plus de 200 km/h au MotoGP du Portugal : les images du vol plané vertigineux de Diogo Moreira - Actu.fr — https://www.facebook.com/122106465861520366/posts/122113001997520366
- meta/facebook — VM · Bilan du 21 novembre — https://www.facebook.com/122106465861520366/posts/122113255347520366
- meta/facebook — Vers une indemnisation des clubs formateurs de joueurs de Ligue des champions — https://www.facebook.com/122106465861520366/posts/122115370461520366
- meta/facebook — Warren Zaïre-Emery, Senny Mayulu et les Franciliens qui font briller le PSG — https://www.facebook.com/122106465861520366/posts/122117254449520366
- meta/facebook — XV de France : Galthié pourrait prolonger jusqu’en 2031 - Quinze Ovalie — https://www.facebook.com/122106465861520366/posts/122116458657520366
- meta/facebook — XV de France : Thomas Ramos avoue avoir « failli arrêter » - Quinze Ovalie — https://www.facebook.com/122106465861520366/posts/122114392587520366
- meta/facebook — XV de France : vers un forfait de Jean-Baptiste Gros, Rodrigue Neti titulaire ? - Rugby Scope — https://www.facebook.com/122106465861520366/posts/122113044321520366
- meta/facebook — Zverev - Alcaraz, ATP Finals, Masters (Turin), Finale, match en direct le 22-11-2026 - L'Équipe — https://www.facebook.com/122106465861520366/posts/122113207611520366
- meta/facebook — À quelle heure et sur quelle chaîne voir San Antonio Spurs - New Orleans Pelicans en NBA ? - L'Équipe — https://www.facebook.com/122106465861520366/posts/122112952077520366
- meta/facebook — À quelle heure et sur quelle chaîne voir pays de Galles - Australie, le match de la sixième journée - Rugbyrama — https://www.facebook.com/122106465861520366/posts/122112939159520366
- meta/instagram — AS Rome : Matias Soulé s'offre un doublé face à Monza — https://www.instagram.com/p/DgViD2_DZbc/
- meta/instagram — ASSE à Reims : des supporters stéphanois interdits de déplacement veulent malgré tout se rendre au stade — https://www.instagram.com/p/DgAXI5ajPk-/
- meta/instagram — Affaire Negreira : Florentino Pérez attaque le Barça et Javier Tebas — https://www.instagram.com/p/DgAPEzcl3vK/
- meta/instagram — Andy Delort rejoint le FC Eccica Suarella en Régional 2, comme joueur et directeur sportif — https://www.instagram.com/p/DgQYfUpo9WZ/
- meta/instagram — Angers SCO : Mael Gernigon, 17 ans, déjà titulaire face à l'OM en Ligue 1 — https://www.instagram.com/p/DgAjsGLjRWd/
- meta/instagram — Aprilia Racing remporte le Championnat des Équipes MotoGP grâce à la victoire de Bezzecchi lors du sprint au Portugal - Motorcycle Sports — https://www.instagram.com/p/DgAs2BPlybq/
- meta/instagram — Auxerre : Will Still salue la réaction de ses joueurs après le nul à Monaco — https://www.instagram.com/p/DgCpkiElfGy/
- meta/instagram — Aymeric Laporte se félicite d'avoir choisi l'Espagne plutôt que la France — https://www.instagram.com/p/Dg-uzmImCpB/
- meta/instagram — Basket : le Paris Basketball écrase Dunkerque et conforte sa place de leader - Le Figaro — https://www.instagram.com/p/DgDggVbGDTz/
- meta/instagram — Basket-ball (NBA) : Wembanyama impérial et vers un premier titre ? - La Voix du Nord — https://www.instagram.com/p/DgubHD3l8EE/
- meta/instagram — Bayern : un homme s'évade de l'hôpital psychiatrique et se rend au domicile de Kimmich — https://www.instagram.com/p/DhOLlQBGW1x/
- meta/instagram — Blackpool nomme Travis Binnion, ancien coach de Manchester United, comme entraîneur — https://www.instagram.com/p/DgarrC8DTE9/
- meta/instagram — Brest : Giovani Versini évoque son passé à l'OM avant le choc de janvier — https://www.instagram.com/p/DgLO44CCQmz/
- meta/instagram — Brighton : Luka Vušković, la recrue à 55 M€ qui s'impose en Premier League — https://www.instagram.com/p/DgA03PSDf4w/
- meta/instagram — CAF Awards 2026 : Roger Milla critique l'organisation et s'interroge sur les votes — https://www.instagram.com/p/DghjH84DanL/
- meta/instagram — CAN 2025 : le Maroc hésite encore à contester la décision du TAS — https://www.instagram.com/p/DgSGWQFDb7F/
- meta/instagram — Championnat des Nations - À quelle heure et sur quelle chaîne voir le duel au sommet Angleterre - Nouvelle-Zélande - Rugbyrama — https://www.instagram.com/p/DgAKhSbF8HX/
- meta/instagram — Championnat des Nations 2026 : les joueurs du TOP 14 en chiffres - Top 14 - Site Officiel — https://www.instagram.com/p/DgkH6mLAPRQ/
- meta/instagram — Chargers : pourquoi Justin Herbert teste ses anciens appuis - DAZN — https://www.instagram.com/p/DgzkssGjLTb/
- meta/instagram — Cherki sur le banc ? Chanot conseille Zidane avant l'Espagne — https://www.instagram.com/p/Df_96GmlKMp/
- meta/instagram — Colombie-Maroc au Mondial de personnes de petite taille : bagarre générale après le coup de sifflet final — https://www.instagram.com/p/DgHzMEjkr7C/
- meta/instagram — Coupe de la Confédération : Farid Chaâl sauve la vie d’un adversaire — https://www.instagram.com/p/DhJB-fbjRy4/
- meta/instagram — Daouda Weidmann, ancien du PSG, s'illustre à Twente et attire des clubs européens — https://www.instagram.com/p/DgAINZcF4zG/
- meta/instagram — De retour en pleine forme, Joe Burrow peut prétendre au trophée de MVP en NFL avec les Cincinnati Bengals - L'Équipe — https://www.instagram.com/p/Dg4uRkhDU5U/
- meta/instagram — Dijon lance Footix+, un abonnement mensuel sans engagement pour ses matchs à domicile — https://www.instagram.com/p/DgvSDzuGIC8/
- meta/instagram — Eric Perrot, « oui, je gagne très bien ma vie » - www.ski-nordique.net — https://www.instagram.com/p/DgBE4EkF6-V/
- meta/instagram — Exclu Midol. Transferts/Top 14 - L’international italien, Paolo Garbisi, prolonge l’aventure avec Perpignan - Rugbyrama — https://www.instagram.com/p/DgAfGgWjbKQ/
- meta/instagram — Football amateur : la précarité des entraîneurs pose la question du temps accordé aux projets — https://www.instagram.com/p/Dgr2WZgoaXa/
- meta/instagram — GP de Las Vegas de F1 - La réaction de Charles Leclerc après les qualifications : "Ça va être extrêmement compliqué" - Turbo.fr — https://www.instagram.com/p/DgAiitEF7ts/
- meta/instagram — GP de Las Vegas de F1 - La réaction de Frédéric Vasseur après les qualifications : "On s'attendait à souffrir, mais pas à ce point-là" - Turbo.fr — https://www.instagram.com/p/DgAwRwNFPE2/
- meta/instagram — GP de Las Vegas de F1 - La réaction de Pierre Gasly après les qualifications : "La bagarre se fera avec les Racing Bulls" - Turbo.fr — https://www.instagram.com/p/DgAbrOHDQRf/
- meta/instagram — GP du Portugal de MotoGP - La réaction de Johann Zarco à l'arrivée de la course Sprint : "Sans cette chute, nous aurions pu terminer 6e" - Turbo.fr — https://www.instagram.com/p/DgBSm8sDY8L/
- meta/instagram — GP du Portugal de MotoGP : Le crash de Diogo Moreira en vidéo en Q1 - Turbo.fr — https://www.instagram.com/p/DgARXeQiUN6/
- meta/instagram — GP du Portugal de MotoGP : la grille de départ, pas de coup d'éclat pour Johann Zarco, Fabio Quartararo nulle part - Turbo.fr — https://www.instagram.com/p/DgAYO8HCbiX/
- meta/instagram — GP du Portugal de MotoGP : le classement final de la course Sprint, Johann Zarco part à la faute, Fabio Quartararo dans les points - Turbo.fr — https://www.instagram.com/p/DgApZ0dHNuo/
- meta/instagram — GP du Portugal – Sprint : Bezzecchi vainqueur, Márquez au tapis ! - AutoHebdo — https://www.instagram.com/p/DgAzs2ijXwS/
- meta/instagram — Grille définitive à Las Vegas : Verstappen en pole, les Ferrari 10e et 11e - F1 news — https://www.instagram.com/p/DgBIS9kJXlH/
- meta/instagram — Grille définitive à Las Vegas : Verstappen en pole, les Ferrari 10e et 11e - f1news.fr — https://www.instagram.com/p/DgA3JL1F6Ck/
- meta/instagram — Jamal Musiala : Rummenigge doute d'un retour à son meilleur niveau au Bayern — https://www.instagram.com/p/DgAnI5-Eouu/
- meta/instagram — Jessica Hawkins fait rouler une F1 en Corée du Sud, une première féminine - F1 news — https://www.instagram.com/p/DgZ0v_5l0oa/
- meta/instagram — Jordie Barrett capitaine des All Blacks contre l’Angleterre - Quinze Ovalie — https://www.instagram.com/p/DgNztl2jdxR/
- meta/instagram — Jules Koundé de retour dans le groupe du Barça face à Villarreal — https://www.instagram.com/p/DgAc2oukpWr/
- meta/instagram — Juventus : Spalletti refuse de s'enflammer après la victoire contre la Roma — https://www.instagram.com/p/DhKv3g7j29r/
- meta/instagram — L'ASSE intéresse le jeune défenseur marocain Adam Soudi, selon Foot01 — https://www.instagram.com/p/Dgf1QrjIbEr/
- meta/instagram — L'OM prévoit de faire monter Ibrahim Gomis en numéro 2 dès janvier — https://www.instagram.com/p/Dgk-1txjrM7/
- meta/instagram — L1 : Canal+ a bien participé aux discussions sur les droits TV de la Ligue 1 — https://www.instagram.com/p/DhD4Zf9CWXh/
- meta/instagram — LOSC : Tanguy Nianzou sort en pleurs lors du match face à Lyon — https://www.instagram.com/p/DgBTwgpkocj/
- meta/instagram — Lamine Camara : Liverpool prépare une offre de 70 M€ à Monaco — https://www.instagram.com/p/DgA4SP-oz4E/
- meta/instagram — Le Mans : Sébastien Sirot annonce son départ du club après sept saisons — https://www.instagram.com/p/DgAqjwgF3Ff/
- meta/instagram — Le Tour de France crée un nouveau prix pour récompenser un Français à chaque étape - Le Figaro — https://www.instagram.com/p/Dge-VHlEQUZ/
- meta/instagram — Leandro Paredes élu sportif argentin de l'année 2026, devant Messi — https://www.instagram.com/p/DhP5b7gD7fN/
- meta/instagram — Lens-Le Havre : vive explication entre Didier Digard et Yacine Alaoui — https://www.instagram.com/p/DgmsuVwD_iM/
- meta/instagram — Les Hawks d'Atlanta s'imposent face aux Pistons de Detroit en NBA, match manqué pour Cade Cunningham - L'Équipe — https://www.instagram.com/p/DgFOX5iF29a/
- meta/instagram — Liga : Séville arrache le nul dans le derby face au Betis (1-1) — https://www.instagram.com/p/DgBClckH-yp/
- meta/instagram — Ligue 2 : Saint-Étienne s'impose à Reims et reste leader — https://www.instagram.com/p/DgBM4R2GoyE/
- meta/instagram — Liverpool : Hugo Ekitike devrait revenir en janvier, selon Foot Mercato — https://www.instagram.com/p/DgAt_ebjSW5/
- meta/instagram — Lorient-Lille : Alexsandro jette le crampon d'Isaak Touré, carton jaune insolite — https://www.instagram.com/p/Dg5lNvNjbeZ/
- meta/instagram — L’Angleterre surclasse les All Blacks et met la pression sur le XV de France - Quinze Mondial — https://www.instagram.com/p/DgA-AlqF1UL/
- meta/instagram — Manchester City - Fulham : Anderson sauve un point d'une volée somptueuse — https://www.instagram.com/p/DgAgQSKlyLQ/
- meta/instagram — Mbappé éblouit face à Arsenal, Le Parisien pointe trois cadres du PSG — https://www.instagram.com/p/Dgw_5yVoEAB/
- meta/instagram — Mercato : l'Atlético Madrid relancerait son intérêt pour Mason Greenwood — https://www.instagram.com/p/DgALoTNF4KT/
- meta/instagram — Monaco-Auxerre : Faivre ouvre le score pour l'AJA sur une frappe puissante — https://www.instagram.com/p/DgBGBEWjXfD/
- meta/instagram — Naples : Massimiliano Allegri s'emporte après une attente en zone mixte — https://www.instagram.com/p/Dg7TFpPDnmM/
- meta/instagram — National 2 : Cestas change d'entraîneur, Philippe Ollier remplace Vincent Bourhis — https://www.instagram.com/p/DgAZYCsFy54/
- meta/instagram — Netflix acquiert les droits de diffusion aux États-Unis des deux prochaines Coupes du monde — https://www.instagram.com/p/Dg0bp0qGsrI/
- meta/instagram — Nice : Elye Wahi se dit épanoui et ouvert à un avenir au Gym — https://www.instagram.com/p/DgAEzF3ErfK/
- meta/instagram — Nice-PSG : Désiré Doué se blesse gravement au genou après avoir marqué — https://www.instagram.com/p/DgAxbORl4rN/
- meta/instagram — Nice-PSG : Marquinhos et Dembélé de retour dans le groupe parisien — https://www.instagram.com/p/DgABXafl9P_/
- meta/instagram — OM : De Zerbi évoque des tensions entre Longoria et Benatia pendant son passage — https://www.instagram.com/p/DgASh1hoanI/
- meta/instagram — OM-Nice : les gardes-à-vue de deux membres de la délégation niçoise prolongées — https://www.instagram.com/p/DgqIbcwHMiw/
- meta/instagram — PSG : Senny Mayulu impliqué sur sept buts en six matchs, selon Foot Mercato — https://www.instagram.com/p/DgM8w7PoFZZ/
- meta/instagram — PSG : une série documentaire de 12 épisodes sur Disney+ à partir du 29 janvier — https://www.instagram.com/p/Dg2JeJHDMQU/
- meta/instagram — Pedro Acosta – « Il avait déjà assez sur la moto pour atteindre le prochain virage. » - Motorcycle Sports — https://www.instagram.com/p/DgBO6QInw4d/
- meta/instagram — Penalty contre Chelsea : la décision de l'arbitre Michael Oliver expliquée — https://www.instagram.com/p/DgA7udIDM3J/
- meta/instagram — Pierre Gasly avant le GP du Qatar de F1 : "J'espère que nous pourrons conserver cette dynamique" - Turbo.fr — https://www.instagram.com/p/DgKX-MvoMg4/
- meta/instagram — Pierre Mignoni se ressource entre le Var et la Corse : Peut-il vraiment intégrer le staff du XV de France - Blog RCT — https://www.instagram.com/p/DhGdMIujaMO/
- meta/instagram — Premier League : La légende du football américain Tom Brady devient actionnaire de Chelsea - DHnet — https://www.instagram.com/p/DgAANFDEm1Q/
- meta/instagram — Pro D2. Dix défaites et un vestiaire à reconstruire : les coulisses du réveil de Nevers - Rugby Scope — https://www.instagram.com/p/DgAHFjrgIat/
- meta/instagram — Préformation : hausse des indemnités pour les clubs amateurs, selon Foot Amateur — https://www.instagram.com/p/DhAcqeqABAU/
- meta/instagram — Pérez durcit le ton chez Cadillac : être en F1 ne suffit plus - F1 news — https://www.instagram.com/p/DgAN8EIIGFg/
- meta/instagram — Qatar : Pirelli limite chaque train de pneus à 27 tours - F1 news — https://www.instagram.com/p/Df_8xDml0kN/
- meta/instagram — Raul Fernandez prend la deuxième place dans le Sprint MotoGP du Portugal à Portimão - Motorcycle Sports — https://www.instagram.com/p/DgBBcWXDYSa/
- meta/instagram — Real Madrid : Tchouaméni en difficulté physique et mentale selon Kiko Casilla — https://www.instagram.com/p/DgcZhyRDQzq/
- meta/instagram — Reims-ASSE : près de 1.000 supporters stéphanois empêchés d'entrer au stade — https://www.instagram.com/p/DgA_KA7kbpc/
- meta/instagram — Serie A : le Napoli s'impose 1-0 face au Torino grâce à McTominay — https://www.instagram.com/p/DgBQTzECX8i/
- meta/instagram — Six Kings Slam 2026 : dates, joueurs, tableau, prize money et diffusion TV - Univers Tennis — https://www.instagram.com/p/DgYG0vbo1fF/
- meta/instagram — Ski de fond : 115 victoires, Johannes Klæbo seul au sommet – le palmarès des rois de la Coupe du monde - www.ski-nordique.net — https://www.instagram.com/p/DgnjqYoEWnH/
- meta/instagram — Ski de fond : Linn Svahn intouchable à Davos, premier podium pour Sonjaa Schmidt - ski-nordique.net — https://www.instagram.com/p/Dg3AaOnGm82/
- meta/instagram — Sunday Night Football : Gibbs et la défense des Lions font plier les Vikings (27-24) - DAZN — https://www.instagram.com/p/DhNUpYCjUh8/
- meta/instagram — Tenerife dédie sa qualification en Coupe du Roi à Jesus de Miguel — https://www.instagram.com/p/DhFmR61nlC_/
- meta/instagram — Top 14 : Lyon a-t-il un vrai coup à jouer cette saison ? - Rugby Scope — https://www.instagram.com/p/DgPhikKDmW3/
- meta/instagram — Top 14 : expulsé pour avoir craché sur un adversaire, que risque Lucien Richardis ? - Rugby Scope — https://www.instagram.com/p/DgUsSZxiXmF/
- meta/instagram — Top 14 : l’UBB avec Jalibert, Poirot et Woki pour préparer le déplacement à Toulon - Sud Ouest — https://www.instagram.com/p/DgdQeScGhs3/
- meta/instagram — Top 14 : l’international anglais Jonny Hill s’engage pour les deux prochaines saisons à l’Aviron Bayonnais - Sud Ouest — https://www.instagram.com/p/DgpRhSAl9d6/
- meta/instagram — Top 14 : pourquoi Stade Français – Stade Toulousain ne sera pas diffusé sur Canal+ ? - Rugby Scope — https://www.instagram.com/p/Dg9332iDp7j/
- meta/instagram — Top 14. UBB – Montpellier : la charnière assure en l’absence des tauliers - Sud Ouest — https://www.instagram.com/p/DgS9S5IDVnb/
- meta/instagram — Top 14. À Vannes, l’Aviron Bayonnais tire un deuxième coup de canon - Sud Ouest — https://www.instagram.com/p/DgiaEP0jakZ/
- meta/instagram — Tournoi des six nations : les arbitres pour les matchs du XV de France dévoilés - Le Figaro — https://www.instagram.com/p/DhDBfcJoa_j/
- meta/instagram — Transferts : Anthony Belleau vers le Stade Français - Rugby Scope — https://www.instagram.com/p/DhBUwIcHbA9/
- meta/instagram — Transferts : C'est officiel pour Samuel Ezeala - Rugby Scope — https://www.instagram.com/p/DgstKtOlTzb/
- meta/instagram — Un highside à plus de 200 km/h au MotoGP du Portugal : les images du vol plané vertigineux de Diogo Moreira - Actu.fr — https://www.instagram.com/p/DgAl-QVIWzT/
- meta/instagram — VM · Bilan du 21 novembre — https://www.instagram.com/p/DgDIb2aF1HI/
- meta/instagram — Verchaix - À Joux Plane, le Haute-Savoie Nordic Opening lance la saison de ski de fond - Savoie News — https://www.instagram.com/p/DhLm0GVD48z/
- meta/instagram — Will Jordan forfait pour Angleterre – All Blacks - Quinze Ovalie — https://www.instagram.com/p/DgIqGmRoOdE/
- meta/instagram — XV de France : vers un forfait de Jean-Baptiste Gros, Rodrigue Neti titulaire ? - Rugby Scope — https://www.instagram.com/p/DgA6k1ZF3Dn/
- meta/instagram — « C'est un match de merde » : Sébastien Tillous-Borde ne mâche pas ses mots après la défaite de Montauban - Rugby Scope — https://www.instagram.com/p/DhILDFhGkDT/
- meta/instagram — À quelle heure et sur quelle chaîne voir San Antonio Spurs - New Orleans Pelicans en NBA ? - L'Équipe — https://www.instagram.com/p/DgADoyjl4eK/
- meta_pronos/facebook —  — https://www.facebook.com/1757379583055094/posts/1784276200365432
- meta_pronos/facebook — ASSE à Reims : des supporters stéphanois interdits de déplacement veulent malgré tout se rendre au stade — https://www.facebook.com/1757379583055094/posts/1782973883828997
- meta_pronos/facebook — Affaire JonBenét Ramsey : une mini-série Netflix relance un crime non élucidé — https://www.facebook.com/1757379583055094/posts/1791160189677033
- meta_pronos/facebook — Affaire Negreira : Florentino Pérez attaque le Barça et Javier Tebas — https://www.facebook.com/1757379583055094/posts/1782914030501649
- meta_pronos/facebook — Affluence 2026 de la F1 : record de 7,2 millions de spectateurs - Formula Live Pulse — https://www.facebook.com/1757379583055094/posts/1819599740166411
- meta_pronos/facebook — Alexander Zverev rejoint sans surprise Carlos Alcaraz en finale du Masters de Turin - franceinfo — https://www.facebook.com/1757379583055094/posts/1783428427116876
- meta_pronos/facebook — Angers SCO : Mael Gernigon, 17 ans, déjà titulaire face à l'OM en Ligue 1 — https://www.facebook.com/1757379583055094/posts/1783077180485334
- meta_pronos/facebook — Appareils connectés : l'Enisa met en garde contre les cyberattaques domestiques — https://www.facebook.com/1757379583055094/posts/1818083423651376
- meta_pronos/facebook — Aprilia Racing remporte le Championnat des Équipes MotoGP grâce à la victoire de Bezzecchi lors du sprint au Portugal - Motorcycle Sports — https://www.facebook.com/1757379583055094/posts/1783202150472837
- meta_pronos/facebook — Bahreïn accuse l'Iran d'une frappe ayant causé un incendie sur un site industriel — https://www.facebook.com/1757379583055094/posts/1783415957118123
- meta_pronos/facebook — Barcelone-Manchester City : les Catalans favoris au Camp Nou, sans Yamal ni Pedri — https://www.facebook.com/1757379583055094/posts/1803975251728860
- meta_pronos/facebook — Belgique : après la démission du gouvernement De Wever, vers de nouvelles élections ? — https://www.facebook.com/1757379583055094/posts/1809720897820962
- meta_pronos/facebook — Brésil : une quinzaine d'Awás-Guajás sort de l'isolement en Amazonie, selon franceinfo — https://www.facebook.com/1757379583055094/posts/1783329560460096
- meta_pronos/facebook — Budget 2027 : le Sénat adopte la partie recettes, avant des négociations à Matignon — https://www.facebook.com/1757379583055094/posts/1792789859514066
- meta_pronos/facebook — Budget de l'UE : Antonio Costa propose 204 milliards d'euros d'économies, rejeté par la France — https://www.facebook.com/1757379583055094/posts/1782859657173753
- meta_pronos/facebook — Bundesliga : Dortmund prend la tête, Leverkusen écrase Paderborn avec un doublé de Moreira — https://www.facebook.com/1757379583055094/posts/1783173330475719
- meta_pronos/facebook — CAF Awards 2026 : Roger Milla critique l'organisation et s'interroge sur les votes — https://www.facebook.com/1757379583055094/posts/1798457485613970
- meta_pronos/facebook — CAN 2025 : le TAS attribue le titre au Sénégal, le Maroc va contester — https://www.facebook.com/1757379583055094/posts/1786777323448653
- meta_pronos/facebook — Carlos Alcaraz s'impose au tie-break contre Ben Shelton et rallie la finale des Finales ATP - L'Équipe — https://www.facebook.com/1757379583055094/posts/1783395153786870
- meta_pronos/facebook — Cherki sur le banc ? Chanot conseille Zidane avant l'Espagne — https://www.facebook.com/1757379583055094/posts/1782782837181435
- meta_pronos/facebook — Chine : la noix de bétel, classée cancérigène par l'OMS, fait l'objet de restrictions de vente — https://www.facebook.com/1757379583055094/posts/1799742065485512
- meta_pronos/facebook — Colombie-Maroc au Mondial de personnes de petite taille : bagarre générale après le coup de sifflet final — https://www.facebook.com/1757379583055094/posts/1786313996828319
- meta_pronos/facebook — Colorants et contaminants alimentaires : deux études françaises évoquent un risque accru de maladies chroniques — https://www.facebook.com/1757379583055094/posts/1803504218442630
- meta_pronos/facebook — Cyberpunk 2077 : un mod ajoute Capri d'Edgerunners 2 dans la tête de V — https://www.facebook.com/1757379583055094/posts/1800224322103953
- meta_pronos/facebook — Cybersécurité : l'intelligence artificielle, un outil de plus en plus utilisé par les cybercriminels — https://www.facebook.com/1757379583055094/posts/1782791260513926
- meta_pronos/facebook — Cyclisme : Picnic PostNL du Breton Warren Barguil perd sa licence World Team : quelles conséquences ? - Actu.fr — https://www.facebook.com/1757379583055094/posts/1808497151276670
- meta_pronos/facebook — Daouda Weidmann, ancien du PSG, s'illustre à Twente et attire des clubs européens — https://www.facebook.com/1757379583055094/posts/1782868943839491
- meta_pronos/facebook — Députés et sénateurs trouvent un accord sur le projet de loi de fin de gestion 2026 — https://www.facebook.com/1757379583055094/posts/1782963887163330
- meta_pronos/facebook — En Espagne, Santiago Abascal (Vox) en position de faiseur de roi avant les législatives — https://www.facebook.com/1757379583055094/posts/1784440650348987
- meta_pronos/facebook — Endrick, Haaland, Watkins : le point sur trois dossiers chauds du mercato — https://www.facebook.com/1757379583055094/posts/1816945630431822
- meta_pronos/facebook — Eric Perrot, « oui, je gagne très bien ma vie » - www.ski-nordique.net — https://www.facebook.com/1757379583055094/posts/1783344410458611
- meta_pronos/facebook — Europe : la droite et l'extrême droite veulent réviser les directives Oiseaux et Habitats — https://www.facebook.com/1757379583055094/posts/1790445703081815
- meta_pronos/facebook — Exclu Midol. Transferts/Top 14 - L’international italien, Paolo Garbisi, prolonge l’aventure avec Perpignan - Rugbyrama — https://www.facebook.com/1757379583055094/posts/1783033177156401
- meta_pronos/facebook — Fallout 1 : un fan développe un remaster HD complet, seul — https://www.facebook.com/1757379583055094/posts/1783229937136725
- meta_pronos/facebook — GP de Las Vegas de F1 - La réaction d'Isack Hadjar après les qualifications : "Ça va être la guerre demain avec toutes les lignes droites" - Turbo.fr — https://www.facebook.com/1757379583055094/posts/1783106980482354
- meta_pronos/facebook — GP de Las Vegas de F1 - La réaction de Charles Leclerc après les qualifications : "Ça va être extrêmement compliqué" - Turbo.fr — https://www.facebook.com/1757379583055094/posts/1783045473821838
- meta_pronos/facebook — GP de Las Vegas de F1 - La réaction de Pierre Gasly après les qualifications : "La bagarre se fera avec les Racing Bulls" - Turbo.fr — https://www.facebook.com/1757379583055094/posts/1783001137159605
- meta_pronos/facebook — GP du Portugal de MotoGP - La réaction de Johann Zarco à l'arrivée de la course Sprint : "Sans cette chute, nous aurions pu terminer 6e" - Turbo.fr — https://www.facebook.com/1757379583055094/posts/1783422363784149
- meta_pronos/facebook — GP du Portugal de MotoGP : Le crash de Diogo Moreira en vidéo en Q1 - Turbo.fr — https://www.facebook.com/1757379583055094/posts/1782900483836337
- meta_pronos/facebook — GP du Portugal de MotoGP : le classement final de la course Sprint, Johann Zarco part à la faute, Fabio Quartararo dans les points - Turbo.fr — https://www.facebook.com/1757379583055094/posts/1783156060477446
- meta_pronos/facebook — GP du Portugal de MotoGP : le classement final de la course Sprint, Johann Zarco part à la faute, la solide remontée de Fabio Quartararo - Turbo.fr — https://www.facebook.com/1757379583055094/posts/1783387753787610
- meta_pronos/facebook — GTA 6 : Vicki, la barmaid gothique, séduit déjà les joueurs — https://www.facebook.com/1757379583055094/posts/1782891427170576
- meta_pronos/facebook — GTA 6 : l'actrice Jesse James Rose révèle jouer le premier personnage non-binaire de la série — https://www.facebook.com/1757379583055094/posts/1782991983827187
- meta_pronos/facebook — GTA 6 : la version japonaise censure nudité et violence, selon Jeuxvideo.com — https://www.facebook.com/1757379583055094/posts/1782840280509024
- meta_pronos/facebook — GTA 6 : où trouver la Mitsubishi Eclipse façon Fast and Furious — https://www.facebook.com/1757379583055094/posts/1782943223832063
- meta_pronos/facebook — GTA 6 : un OVNI et un mystère extraterrestre à découvrir à Kelly County — https://www.facebook.com/1757379583055094/posts/1783147673811618
- meta_pronos/facebook — GTA 6 : un easter egg Super Mario Bros permet de gagner deux casquettes exclusives — https://www.facebook.com/1757379583055094/posts/1793993612727024
- meta_pronos/facebook — GTA 6 et Zelda visés par une guerre de notes sur Metacritic — https://www.facebook.com/1757379583055094/posts/1783193793807006
- meta_pronos/facebook — GTA 6 sur PC : aucune annonce officielle à ce jour, selon JV France — https://www.facebook.com/1757379583055094/posts/1783316800461372
- meta_pronos/facebook — GTA VI réalise un lancement record avec plus de 3,79 milliards de dollars en 24 heures — https://www.facebook.com/1757379583055094/posts/1783097477149971
- meta_pronos/facebook — Gran Turismo 7 à 33,49 € sur PS5 pendant le Black Friday 2026 — https://www.facebook.com/1757379583055094/posts/1788009926658726
- meta_pronos/facebook — Grille définitive à Las Vegas : Verstappen en pole, les Ferrari 10e et 11e - F1 news — https://www.facebook.com/1757379583055094/posts/1783350653791320
- meta_pronos/facebook — Grille définitive à Las Vegas : Verstappen en pole, les Ferrari 10e et 11e - f1news.fr — https://www.facebook.com/1757379583055094/posts/1783237563802629
- meta_pronos/facebook — Hassan Hajjaj expose « My Rock Stars » au Musée de la musique à Paris — https://www.facebook.com/1757379583055094/posts/1782982927161426
- meta_pronos/facebook — INTERVIEW: Jai Hindley : «L'objectif principal reste évidemment le Giro d'Italia» - Cyclism'Actu — https://www.facebook.com/1757379583055094/posts/1807721238020928
- meta_pronos/facebook — Jamal Musiala : Rummenigge doute d'un retour à son meilleur niveau au Bayern — https://www.facebook.com/1757379583055094/posts/1783119963814389
- meta_pronos/facebook — Jordie Barrett capitaine des All Blacks contre l’Angleterre - Quinze Ovalie — https://www.facebook.com/1757379583055094/posts/1789238953202490
- meta_pronos/facebook — Jules Koundé de retour dans le groupe du Barça face à Villarreal — https://www.facebook.com/1757379583055094/posts/1783023150490737
- meta_pronos/facebook — Justin Tucker va rejouer en NFL, avec les Kansas City Chiefs - L'Équipe — https://www.facebook.com/1757379583055094/posts/1796037992522586
- meta_pronos/facebook — Kojima promet un OD très effrayant, mais accessible à tous les joueurs — https://www.facebook.com/1757379583055094/posts/1800982268694825
- meta_pronos/facebook — L'ASSE intéresse le jeune défenseur marocain Adam Soudi, selon Foot01 — https://www.facebook.com/1757379583055094/posts/1797700052356380
- meta_pronos/facebook — L'IBEX 35 ouvre en hausse puis revient à l'équilibre après les législatives espagnoles — https://www.facebook.com/1757379583055094/posts/1793536402772745
- meta_pronos/facebook — L'UE et l'Indonésie signent un accord commercial visant à ouvrir leurs marchés — https://www.facebook.com/1757379583055094/posts/1783294967130222
- meta_pronos/facebook — LOSC : Maxima Goffi, 18 ans, suivi par plusieurs clubs de Premier League — https://www.facebook.com/1757379583055094/posts/1804767908316261
- meta_pronos/facebook — La princesse Kate partage son expérience du cancer dans le documentaire « Heal » — https://www.facebook.com/1757379583055094/posts/1783086710484381
- meta_pronos/facebook — Lamine Camara : Liverpool prépare une offre de 70 M€ à Monaco — https://www.facebook.com/1757379583055094/posts/1783262627133456
- meta_pronos/facebook — Le Maine-et-Loire gagne 24 572 habitants entre 2019 et 2025, selon l’Insee — https://www.facebook.com/1757379583055094/posts/1815118650614520
- meta_pronos/facebook — Le Real Madrid dépasse le Bayern avec plus de 1,2 milliard d'euros de revenus — https://www.facebook.com/1757379583055094/posts/1783184523807933
- meta_pronos/facebook — Le nageur britannique Lewis Pugh a nagé dans le détroit d'Ormuz pour alerter sur la guerre — https://www.facebook.com/1757379583055094/posts/1783254100467642
- meta_pronos/facebook — Le nombre de loups en France estimé à 1 360 en 2026, en hausse de 25 % — https://www.facebook.com/1757379583055094/posts/1805988948194157
- meta_pronos/facebook — Le testament de Gaudí, rendu public, révèle qu'il a légué ses biens à la Sagrada Familia — https://www.facebook.com/1757379583055094/posts/1787526366707082
- meta_pronos/facebook — Lens s'impose 5-2 à Angers et retrouve le chemin de la victoire — https://www.facebook.com/1757379583055094/posts/1791602306299488
- meta_pronos/facebook — Les Etats-Unis publient une nouvelle série de documents sur les ovnis et les phénomènes anormaux — https://www.facebook.com/1757379583055094/posts/1783138307145888
- meta_pronos/facebook — Liga : Séville arrache le nul dans le derby face au Betis (1-1) — https://www.facebook.com/1757379583055094/posts/1783337330459319
- meta_pronos/facebook — Ligue 2 : Saint-Étienne s'impose à Reims et reste leader — https://www.facebook.com/1757379583055094/posts/1783434553782930
- meta_pronos/facebook — Ligue 3 : La Roche-sur-Yon prend le large, Versailles grimpe sur le podium — https://www.facebook.com/1757379583055094/posts/1783129243813461
- meta_pronos/facebook — Lille-Lyon : l'OL prend les devants avant la pause grâce à Bidstrup — https://www.facebook.com/1757379583055094/posts/1783363037123415
- meta_pronos/facebook — Liverpool : Hugo Ekitike devrait revenir en janvier, selon Foot Mercato — https://www.facebook.com/1757379583055094/posts/1783164240476628
- meta_pronos/facebook — Lorient-Lille : Alexsandro jette le crampon d'Isaak Touré, carton jaune insolite — https://www.facebook.com/1757379583055094/posts/1810193337773718
- meta_pronos/facebook — Losc : Ethan Mbappé de retour dans le groupe, Ancelotti lui garde sa confiance — https://www.facebook.com/1757379583055094/posts/1816251953834523
- meta_pronos/facebook — Lyon : les commerçants de Bellecour inquiets du retour des manifestations en centre-ville — https://www.facebook.com/1757379583055094/posts/1782773550515697
- meta_pronos/facebook — L’Angleterre surclasse les All Blacks et met la pression sur le XV de France - Quinze Mondial — https://www.facebook.com/1757379583055094/posts/1783279577131761
- meta_pronos/facebook — Malaisie : hausse de la haine en ligne visant les Rohingyas et expulsions de Birmans — https://www.facebook.com/1757379583055094/posts/1785149140278138
- meta_pronos/facebook — Marathon de Paris : la nouvelle directrice détaille ses projets pour la 50e édition — https://www.facebook.com/1757379583055094/posts/1797250732401312
- meta_pronos/facebook — Marathon retrouve de l'affluence avec la mise à jour Symbiose — https://www.facebook.com/1757379583055094/posts/1806507924808926
- meta_pronos/facebook — Mercato : l'Atlético Madrid relancerait son intérêt pour Mason Greenwood — https://www.facebook.com/1757379583055094/posts/1782823557177363
- meta_pronos/facebook — Mexique : arrestation d'un chef de cartel suivie de violences à Guasave — https://www.facebook.com/1757379583055094/posts/1783066390486413
- meta_pronos/facebook — Monaco-Auxerre : Faivre ouvre le score pour l'AJA sur une frappe puissante — https://www.facebook.com/1757379583055094/posts/1783369863789399
- meta_pronos/facebook — Naples : Massimiliano Allegri s'emporte après une attente en zone mixte — https://www.facebook.com/1757379583055094/posts/1810940424365676
- meta_pronos/facebook — Nice-PSG : Désiré Doué se blesse gravement au genou après avoir marqué — https://www.facebook.com/1757379583055094/posts/1783221723804213
- meta_pronos/facebook — Nintendo Switch Online accueille Mr. Nutz, mascotte française, avec deux jeux peu connus en Europe — https://www.facebook.com/1757379583055094/posts/1812707877522264
- meta_pronos/facebook — Nioh 3 : une Complete Edition repérée sur des classifications en Corée du Sud et au Japon — https://www.facebook.com/1757379583055094/posts/1783271110465941
- meta_pronos/facebook — OM : De Zerbi évoque des tensions entre Longoria et Benatia pendant son passage — https://www.facebook.com/1757379583055094/posts/1782924313833954
- meta_pronos/facebook — OverBlood Collection pourrait arriver sur PS5 et Switch via Limited Run Games — https://www.facebook.com/1757379583055094/posts/1794753699317682
- meta_pronos/facebook — PSG : Dominique Sévérac suggère un prêt de six mois de Bradley Barcola — https://www.facebook.com/1757379583055094/posts/1792347062891679
- meta_pronos/facebook — Pedro Acosta – « Il avait déjà assez sur la moto pour atteindre le prochain virage. » - Motorcycle Sports — https://www.facebook.com/1757379583055094/posts/1783356383790747
- meta_pronos/facebook — Premier League : La légende du football américain Tom Brady devient actionnaire de Chelsea - DHnet — https://www.facebook.com/1757379583055094/posts/1782807637178955
- meta_pronos/facebook — Pro D2 : Alban Placines (Biarritz) mettra un terme à sa carrière à l’issue de la saison - Rugby Scope — https://www.facebook.com/1757379583055094/posts/1820278363431882
- meta_pronos/facebook — Présidentielle 2027 : cinq candidats débattent de l’intelligence artificielle — https://www.facebook.com/1757379583055094/posts/1798954338897618
- meta_pronos/facebook — Présidentielle 2027 : Éric Zemmour officialise sa candidature, Sarah Knafo en soutien clé — https://www.facebook.com/1757379583055094/posts/1782748097184909
- meta_pronos/facebook — Pérez durcit le ton chez Cadillac : être en F1 ne suffit plus - F1 news — https://www.facebook.com/1757379583055094/posts/1782954430497609
- meta_pronos/facebook — Qatar : Pirelli limite chaque train de pneus à 27 tours - F1 news — https://www.facebook.com/1757379583055094/posts/1782756180517434
- meta_pronos/facebook — Quand Sochaux a changé le foot français — https://www.facebook.com/1757379583055094/posts/1784313670361685
- meta_pronos/facebook — Raul Fernandez deuxième du Sprint MotoGP du Portugal à Portimão - Motorcycle Sports — https://www.facebook.com/1757379583055094/posts/1783323277127391
- meta_pronos/facebook — Raul Fernandez prend la deuxième place dans le Sprint MotoGP du Portugal à Portimão - Motorcycle Sports — https://www.facebook.com/1757379583055094/posts/1783286863797699
- meta_pronos/facebook — Red Dead Redemption 2 reçoit un mod ajoutant le ray tracing sur PC — https://www.facebook.com/1757379583055094/posts/1782799280513124
- meta_pronos/facebook — Reims-ASSE : près de 1.000 supporters stéphanois empêchés d'entrer au stade — https://www.facebook.com/1757379583055094/posts/1783302440462808
- meta_pronos/facebook — Romancing SaGa 3 : Destinies United sortira le 4 février avec cinq compagnons présentés — https://www.facebook.com/1757379583055094/posts/1788757609917291
- meta_pronos/facebook — Réparations de l'esclavage : que disent les orientations de l'ONU sur la responsabilité européenne ? — https://www.facebook.com/1757379583055094/posts/1811449374314781
- meta_pronos/facebook — Saint-Nazaire : un adolescent de 16 ans meurt après une fusillade — https://www.facebook.com/1757379583055094/posts/1805260514933667
- meta_pronos/facebook — Saint-Étienne : des chèques-cadeaux à moitié prix pour soutenir les commerces du centre-ville — https://www.facebook.com/1757379583055094/posts/1783012130491839
- meta_pronos/facebook — Sainte-Sophie : 420 mètres de galeries souterraines dégagés à Istanbul — https://www.facebook.com/1757379583055094/posts/1782878720505180
- meta_pronos/facebook — Salah Abdeslam mis en examen pour recel après une clé USB remise en prison — https://www.facebook.com/1757379583055094/posts/1796536155806103
- meta_pronos/facebook — Serie A : le Napoli s'impose 1-0 face au Torino grâce à McTominay — https://www.facebook.com/1757379583055094/posts/1783408097118909
- meta_pronos/facebook — Ski de fond : 115 victoires, Johannes Klæbo seul au sommet – le palmarès des rois de la Coupe du monde - www.ski-nordique.net — https://www.facebook.com/1757379583055094/posts/1801466838646368
- meta_pronos/facebook — Soupçonné de fuites liées au RN, le préfet Hugues Moutouh demande à être relevé de ses fonctions — https://www.facebook.com/1757379583055094/posts/1783380007121718
- meta_pronos/facebook — Sports d’hiver : le programme complet des Français du 30 novembre au 6 décembre 2026 - Dicodusport — https://www.facebook.com/1757379583055094/posts/1795272932599092
- meta_pronos/facebook — Struffoli et mostaccioli : le Noël gourmand de Naples — https://www.facebook.com/1757379583055094/posts/1817402613719457
- meta_pronos/facebook — Séisme dans le nord-ouest de la Chine : au moins 62 morts, la course contre le froid — https://www.facebook.com/1757379583055094/posts/1812207804238938
- meta_pronos/facebook — THEA1200 : premiers tests entre enthousiasme et déception — https://www.facebook.com/1757379583055094/posts/1818509246942127
- meta_pronos/facebook — TeddyBear évoque les médicaments qui aident à vivre dans son titre « Les Monstres » — https://www.facebook.com/1757379583055094/posts/1783212893805096
- meta_pronos/facebook — The Chronicles of Riddick : l'annulation cachée aux développeurs — https://www.facebook.com/1757379583055094/posts/1782934730499579
- meta_pronos/facebook — The Duskbloods : une Switch 2 en édition limitée et une Collector's Edition annoncées — https://www.facebook.com/1757379583055094/posts/1807243754735343
- meta_pronos/facebook — Top 14 : Lyon a-t-il un vrai coup à jouer cette saison ? - Rugby Scope — https://www.facebook.com/1757379583055094/posts/1789977089795343
- meta_pronos/facebook — Top 14 : l’international anglais Jonny Hill s’engage pour les deux prochaines saisons à l’Aviron Bayonnais - Sud Ouest — https://www.facebook.com/1757379583055094/posts/1802249318568120
- meta_pronos/facebook — Tournoi des six nations : les arbitres pour les matchs du XV de France dévoilés - Le Figaro — https://www.facebook.com/1757379583055094/posts/1814667737326278
- meta_pronos/facebook — Transferts : Anthony Belleau vers le Stade Français - Rugby Scope — https://www.facebook.com/1757379583055094/posts/1813966524063066
- meta_pronos/facebook — Un cargo russe attaqué par drone dans le golfe de Finlande — https://www.facebook.com/1757379583055094/posts/1783309480462104
- meta_pronos/facebook — Un chauffeur VTC reconnu coupable dans l'incendie de Pacific Palisades à Los Angeles — https://www.facebook.com/1757379583055094/posts/1782832130509839
- meta_pronos/facebook — Un enfant aurait tiré trois Mew RGB d'un seul booster Pokémon, sans preuve vidéo — https://www.facebook.com/1757379583055094/posts/1819166306876421
- meta_pronos/facebook — Un highside à plus de 200 km/h au MotoGP du Portugal : les images du vol plané vertigineux de Diogo Moreira - Actu.fr — https://www.facebook.com/1757379583055094/posts/1783056177154101
- meta_pronos/facebook — Une loi sur la « réparation résiliente » après catastrophe naturelle promulguée au Journal officiel — https://www.facebook.com/1757379583055094/posts/1808958854563833
- meta_pronos/facebook — VM · Bilan du 21 novembre — https://www.facebook.com/1757379583055094/posts/1784251100367942
- meta_pronos/facebook — Vitraux de Notre-Dame : une ancienne directrice du patrimoine critique leur installation — https://www.facebook.com/1757379583055094/posts/1802729615186757
- meta_pronos/facebook — Warrants : A Ready or Not Story, un thriller narratif en civil annoncé sur PC — https://www.facebook.com/1757379583055094/posts/1813488754110843
- meta_pronos/facebook — Washington adopte une interdiction de 15 ans sur les voitures chinoises, Mercedes-Benz pourrait être épargné — https://www.facebook.com/1757379583055094/posts/1815798533879865
- meta_pronos/facebook — XV de France : vers un forfait de Jean-Baptiste Gros, Rodrigue Neti titulaire ? - Rugby Scope — https://www.facebook.com/1757379583055094/posts/1783245773801808
- meta_pronos/facebook — Zverev - Alcaraz, ATP Finals, Masters (Turin), Finale, match en direct le 22-11-2026 - L'Équipe — https://www.facebook.com/1757379583055094/posts/1784002537059465
- meta_pronos/facebook — À Saint-Étienne, des chèques-cadeaux pour relancer le commerce avant Noël — https://www.facebook.com/1757379583055094/posts/1783401330452919
- meta_pronos/facebook — À quelle heure et sur quelle chaîne voir San Antonio Spurs - New Orleans Pelicans en NBA ? - L'Équipe — https://www.facebook.com/1757379583055094/posts/1782848590508193
- meta_pronos/facebook — À quelle heure et sur quelle chaîne voir pays de Galles - Australie, le match de la sixième journée - Rugbyrama — https://www.facebook.com/1757379583055094/posts/1782763917183327
- meta_pronos/facebook — Égypte : le média indépendant Mada Masr visé par une fermeture ordonnée par la justice — https://www.facebook.com/1757379583055094/posts/1782815987178120
- meta_univers/facebook —  — https://www.facebook.com/122098313661535169/posts/122112986463535169
- meta_univers/facebook — "Sale boulot", leaders appelés à s'imposer... Le MHR passe un test au Michelin - Rugbyrama — https://www.facebook.com/122098313661535169/posts/122120469741535169
- meta_univers/facebook — 61 % des joueurs Steam jugent Valve en situation de monopole — https://www.facebook.com/122098313661535169/posts/122116077057535169
- meta_univers/facebook — Arsenal-Manchester City (2-2) : Manchester City demande des explications à la Ligue après plusieurs décisions arbitrales — https://www.facebook.com/122098313661535169/posts/122115668781535169
- meta_univers/facebook — Atomic Heart : The CUBE, un spin-off connecté dans un monde en rotation — https://www.facebook.com/122098313661535169/posts/122119687065535169
- meta_univers/facebook — Barça : Joao Cancelo exclu pour un geste envers l'arbitre à Saragosse — https://www.facebook.com/122098313661535169/posts/122119902333535169
- meta_univers/facebook — Belgique : après la démission du gouvernement De Wever, vers de nouvelles élections ? — https://www.facebook.com/122098313661535169/posts/122119235361535169
- meta_univers/facebook — Biathlon aujourd'hui - Coupe du monde Hochfilzen 2026 - Programme, résultats et suivi Live - www.ski-nordique.net — https://www.facebook.com/122098313661535169/posts/122116391229535169
- meta_univers/facebook — Boucher : Un deuil et un défi d’adaptation - NHL.com — https://www.facebook.com/122098313661535169/posts/122117862915535169
- meta_univers/facebook — Budget de la Sécu : Lecornu engage le 49.3, PS et LFI déposent une motion de censure — https://www.facebook.com/122098313661535169/posts/122118023907535169
- meta_univers/facebook — CAF Awards 2026 : Roger Milla critique l'organisation et s'interroge sur les votes — https://www.facebook.com/122098313661535169/posts/122116849401535169
- meta_univers/facebook — Celtic : Camilo Duran décisif face à Torreense, mais des doutes persistent — https://www.facebook.com/122098313661535169/posts/122114687643535169
- meta_univers/facebook — Cesc Fabregas s'explique après ses propos sur les élections en Espagne — https://www.facebook.com/122098313661535169/posts/122115935403535169
- meta_univers/facebook — Chargers : pourquoi Justin Herbert teste ses anciens appuis - DAZN — https://www.facebook.com/122098313661535169/posts/122118720729535169
- meta_univers/facebook — Chine : la noix de bétel, classée cancérigène par l'OMS, fait l'objet de restrictions de vente — https://www.facebook.com/122098313661535169/posts/122117127813535169
- meta_univers/facebook — Clair Obscur : Expedition 33 annonce une seconde date au Stade de France en 2028 — https://www.facebook.com/122098313661535169/posts/122120237313535169
- meta_univers/facebook — Combiné nordique - Coupe du monde Trondheim 2026 - Résultats - www.ski-nordique.net — https://www.facebook.com/122098313661535169/posts/122117459193535169
- meta_univers/facebook — Dans l'Estérel, des pistes forestières goudronnées sont remplacées par de la rhyolite — https://www.facebook.com/122098313661535169/posts/122120012067535169
- meta_univers/facebook — Dominik Livaković au Barça : un départ hivernal envisagé selon Sport — https://www.facebook.com/122098313661535169/posts/122120682171535169
- meta_univers/facebook — En Corée du Sud, le quotidien des habitants attire de plus en plus de touristes — https://www.facebook.com/122098313661535169/posts/122120168013535169
- meta_univers/facebook — En Turquie, des milliers de personnes manifestent à Ankara contre la pauvreté et pour la démocratie — https://www.facebook.com/122098313661535169/posts/122119056855535169
- meta_univers/facebook — Explosion du port de Beyrouth : l'ancien commandant de l'armée libanaise arrêté — https://www.facebook.com/122098313661535169/posts/122121043143535169
- meta_univers/facebook — F1 au Rwanda : un Grand Prix signé pour dix ans · SNA - Sport News Africa — https://www.facebook.com/122098313661535169/posts/122120792523535169
- meta_univers/facebook — Ferrari reconnaît une erreur sur la couleur de sa Luce électrique — https://www.facebook.com/122098313661535169/posts/122118218895535169
- meta_univers/facebook — Football amateur : la précarité des entraîneurs pose la question du temps accordé aux projets — https://www.facebook.com/122098313661535169/posts/122117950047535169
- meta_univers/facebook — GTA 6 : où trouver Christine, la voiture maléfique inspirée de Stephen King — https://www.facebook.com/122098313661535169/posts/122114851599535169
- meta_univers/facebook — God of War Laufey : Sony annule les précommandes de l'édition collector — https://www.facebook.com/122098313661535169/posts/122121107751535169
- meta_univers/facebook — Guild Wars 3 : une quatrième espèce jouable, les Vahti, dévoilée par ArenaNet — https://www.facebook.com/122098313661535169/posts/122120393967535169
- meta_univers/facebook — Israël annonce avoir tué le chef militaire du Hamas à Gaza — https://www.facebook.com/122098313661535169/posts/122117336355535169
- meta_univers/facebook — Juventus : Spalletti refuse de s'enflammer après la victoire contre la Roma — https://www.facebook.com/122098313661535169/posts/122120824287535169
- meta_univers/facebook — Kid Icarus, l'ange oublié de Nintendo dans l'ombre de Metroid — https://www.facebook.com/122098313661535169/posts/122120581173535169
- meta_univers/facebook — Kojima promet un OD très effrayant, mais accessible à tous les joueurs — https://www.facebook.com/122098313661535169/posts/122117376303535169
- meta_univers/facebook — Le PSG porte plainte contre X après des saluts nazis de supporters de la Roma — https://www.facebook.com/122098313661535169/posts/122116660041535169
- meta_univers/facebook — Le Tour de France crée un nouveau prix pour récompenser un Français à chaque étape - Le Figaro — https://www.facebook.com/122098313661535169/posts/122116576245535169
- meta_univers/facebook — Le nombre de nouvelles contaminations au VIH stagne malgré les progrès du dépistage — https://www.facebook.com/122098313661535169/posts/122115985629535169
- meta_univers/facebook — Les créateurs de Mortal Kombat soutiennent une campagne pour un enfant malade — https://www.facebook.com/122098313661535169/posts/122117203305535169
- meta_univers/facebook — Liga : Mourinho dénonce une « main noire » après le retard du Real sur le Barça — https://www.facebook.com/122098313661535169/posts/122121009969535169
- meta_univers/facebook — Ligue 3 : le programme et les enjeux de la 15e journée — https://www.facebook.com/122098313661535169/posts/122118156651535169
- meta_univers/facebook — Manchester United en crise : 19e de Premier League après 13 journées — https://www.facebook.com/122098313661535169/posts/122117085363535169
- meta_univers/facebook — Mega Man Legends : un possible retour se dessine chez Capcom selon Gamekult — https://www.facebook.com/122098313661535169/posts/122121258411535169
- meta_univers/facebook — MotoGP : Bezzecchi remporte la course sprint à Valence, la moto de Marquez en feu - Yahoo Actualités — https://www.facebook.com/122098313661535169/posts/122115165999535169
- meta_univers/facebook — Mémoire cash : Unreal Tournament face à Quake III Arena à la fin de 1999 — https://www.facebook.com/122098313661535169/posts/122116530159535169
- meta_univers/facebook — New England Revolution en finale de MLS Cup après une victoire 2-0 sur Charlotte — https://www.facebook.com/122098313661535169/posts/122119180641535169
- meta_univers/facebook — Neymar atteint les 500 buts en carrière selon son propre décompte — https://www.facebook.com/122098313661535169/posts/122115621135535169
- meta_univers/facebook — No Man's Sky : la mise à niveau QSSR arrive sur PS5 — https://www.facebook.com/122098313661535169/posts/122115322233535169
- meta_univers/facebook — OM-Nice : deux auteurs de propos racistes en garde à vue, invoquant l'humour — https://www.facebook.com/122098313661535169/posts/122117711625535169
- meta_univers/facebook — PSG : Rothen salue le sacre mais tire la sonnette d'alarme — https://www.facebook.com/122098313661535169/posts/122120130027535169
- meta_univers/facebook — PSG : le Parc des Princes pourrait passer à 70.000 places, selon Foot01 — https://www.facebook.com/122098313661535169/posts/122118799113535169
- meta_univers/facebook — PSG : une série documentaire de 12 épisodes sur Disney+ à partir du 29 janvier — https://www.facebook.com/122098313661535169/posts/122118983277535169
- meta_univers/facebook — Panne mondiale touchant Instagram, WhatsApp et Facebook — https://www.facebook.com/122098313661535169/posts/122119404723535169
- meta_univers/facebook — Pourquoi les textures de la première PlayStation tremblaient-elles autant ? — https://www.facebook.com/122098313661535169/posts/122115082023535169
- meta_univers/facebook — Préformation : hausse des indemnités pour les clubs amateurs, selon Foot Amateur — https://www.facebook.com/122098313661535169/posts/122119939371535169
- meta_univers/facebook — Pérou : une coulée de boue fait au moins 25 morts, selon un nouveau bilan — https://www.facebook.com/122098313661535169/posts/122121222747535169
- meta_univers/facebook — Quinze Français détenus en RDC : l'ambassade de France assure la protection consulaire — https://www.facebook.com/122098313661535169/posts/122115752937535169
- meta_univers/facebook — Roger Craig Smith serait aussi la voix de Batman dans le prochain Arkham — https://www.facebook.com/122098313661535169/posts/122119303005535169
- meta_univers/facebook — Salt and Sacrilege : le troisième opus annoncé pour 2027 sur PC et consoles — https://www.facebook.com/122098313661535169/posts/122118470643535169
- meta_univers/facebook — Serbie : Radomir Saicic désigné candidat du mouvement étudiant à la présidentielle — https://www.facebook.com/122098313661535169/posts/122115021093535169
- meta_univers/facebook — Square Enix relance son programme Collective pour soutenir des créateurs hors du Japon — https://www.facebook.com/122098313661535169/posts/122118296667535169
- meta_univers/facebook — Steam enregistre une baisse de revenus en novembre, un recul attribué à GTA 6 — https://www.facebook.com/122098313661535169/posts/122116301463535169
- meta_univers/facebook — Stephan veut la VAR en Championnat pour des situations précises — https://www.facebook.com/122098313661535169/posts/122119795629535169
- meta_univers/facebook — Sydney : une installation lumineuse en hommage aux victimes de Bondi — https://www.facebook.com/122098313661535169/posts/122116927431535169
- meta_univers/facebook — Test Acer Predator XB273U F5 : un 27 pouces QHD 360 Hz avec G-Sync Pulsar — https://www.facebook.com/122098313661535169/posts/122117596563535169
- meta_univers/facebook — Top 14 : expulsé pour avoir craché sur un adversaire, que risque Lucien Richardis ? - Rugby Scope — https://www.facebook.com/122098313661535169/posts/122115374961535169
- meta_univers/facebook — Top 14 : l’international anglais Jonny Hill s’engage pour les deux prochaines saisons à l’Aviron Bayonnais - Sud Ouest — https://www.facebook.com/122098313661535169/posts/122117639727535169
- meta_univers/facebook — Top 14 : pourquoi Stade Français – Stade Toulousain ne sera pas diffusé sur Canal+ ? - Rugby Scope — https://www.facebook.com/122098313661535169/posts/122119724523535169
- meta_univers/facebook — Toulouse - Rennes : Oppong ouvre le score dès la 2e minute — https://www.facebook.com/122098313661535169/posts/122115463011535169
- meta_univers/facebook — Transferts : Tom Staniforth (Castres) pourrait quitter le Top 14 - Rugby Scope — https://www.facebook.com/122098313661535169/posts/122118550023535169
- meta_univers/facebook — Transferts : le Stade Français aurait bouclé l’arrivée d’un demi de mêlée sud-africain - Rugby Scope — https://www.facebook.com/122098313661535169/posts/122119535049535169
- meta_univers/facebook — Un policier auteur d'un livre sur l'affaire libyenne visé par une enquête administrative — https://www.facebook.com/122098313661535169/posts/122118417141535169
- meta_univers/facebook — Un village du Maine-et-Loire reçoit un legs de 400 000 euros pour l'entretien de son église — https://www.facebook.com/122098313661535169/posts/122114750451535169
- meta_univers/facebook — Une extension gratuite récupère automatiquement les jeux PC offerts sur Steam et l'Epic Games Store — https://www.facebook.com/122098313661535169/posts/122119453323535169
- meta_univers/facebook — Une pellicule blanchâtre apparue sur des fresques de la chapelle Sixtine — https://www.facebook.com/122098313661535169/posts/122120895561535169
- meta_univers/facebook — VM Studio · Votre activité en ligne — https://www.facebook.com/122098313661535169/posts/122112997491535169
- meta_univers/facebook — VM · Bilan du 21 novembre — https://www.facebook.com/122098313661535169/posts/122112980025535169
- meta_univers/facebook — Vindictus : Defying Fate lance une bêta ouverte en janvier 2027 — https://www.facebook.com/122098313661535169/posts/122118670311535169
- meta_univers/facebook — XV de France : William Servat, les raisons d’un départ soudain et inattendu - Rugby Scope — https://www.facebook.com/122098313661535169/posts/122118937113535169
- meta_univers/facebook — Yémen : l'ONU redoute une « catastrophe humanitaire » à Taëz, ville assiégée — https://www.facebook.com/122098313661535169/posts/122120356065535169
- meta_univers/facebook — « C'est un match de merde » : Sébastien Tillous-Borde ne mâche pas ses mots après la défaite de Montauban - Rugby Scope — https://www.facebook.com/122098313661535169/posts/122120619471535169
- meta_univers/facebook — « Ne touchez pas à notre frère, il est mi-Géorgien mi-Fidjien » : le Rochelais Watisoni Waqanisaravi raconte son parcours, de l’Australie au Top 14 en passant par la Géorgie - Sud Ouest — https://www.facebook.com/122098313661535169/posts/122116805295535169
- meta_univers/facebook — À Kiev, la précarité gagne du terrain avec les coupures d'électricité — https://www.facebook.com/122098313661535169/posts/122116247007535169
- meta_univers/instagram — 170 auteurs demandent de ne plus appeler « livre » les textes générés par l'IA — https://www.instagram.com/p/Dg78Ra5Gum-/
- meta_univers/instagram — Amadou Fall, 17 ans, poursuit son apprentissage avec Cholet Basket — https://www.instagram.com/p/DhGPgC3D8yK/
- meta_univers/instagram — Basalt : The Cursed Vein, un match-3 roguelite hanté annoncé par Devolver — https://www.instagram.com/p/Dgp6t87j_hr/
- meta_univers/instagram — Bortoleto choisit Hülkenberg et Verstappen pour son équipage idéal en endurance - f1news.fr — https://www.instagram.com/p/DhLZDMppVHG/
- meta_univers/instagram — Call of Duty: Modern Warfare 4 gratuit ce week-end, mode DMZ complet inclus — https://www.instagram.com/p/DhI0Pl-juPF/
- meta_univers/instagram — Coupe de France : Versailles accueille Nantes à Charléty, Pierre Gasly attendu — https://www.instagram.com/p/DhDqrdKG_qB/
- meta_univers/instagram — DNCG : l'OCPAM placé en sursis, encadrements de masse salariale pour plusieurs clubs de N2 — https://www.instagram.com/p/DgvETJ8F-Xn/
- meta_univers/instagram — Des centaines d'opposants tentent de bloquer un banquet du Canon français à Biarritz — https://www.instagram.com/p/DgSvkMAkv65/
- meta_univers/instagram — Florentino Perez voudrait une Liga à 8 clubs, selon Marca — https://www.instagram.com/p/Dg5XeSOjDHo/
- meta_univers/instagram — Gala du Cyclisme UCI: Pogacar, Seixas, Vingegaard, Vollering… présents ce jeudi - Cyclism'Actu — https://www.instagram.com/p/DgsfgzIIGMK/
- meta_univers/instagram — Grand Prix du Portugal de F1 : un carton plein ! - Vivre le Portugal — https://www.instagram.com/p/DhBF4drD9A9/
- meta_univers/instagram — La légende Israel Adesanya : The Last Stylebender - UFC Fans — https://www.instagram.com/p/DgX5JQ_CRT3/
- meta_univers/instagram — Le Barça suivrait Tornike Kvaratskhelia, petit frère de Khvicha, selon Foot Mercato — https://www.instagram.com/p/DhN92nigPiM/
- meta_univers/instagram — Le Kenya se sépare de Benni McCarthy, sept mois avant la CAN 2027 — https://www.instagram.com/p/Dgad762D4il/
- meta_univers/instagram — Le saxophoniste américain Maceo Parker est mort à 83 ans — https://www.instagram.com/p/DgdCux3Gj-6/
- meta_univers/instagram — MaPrimeRénov' amputée de 30 % en 2027, la filière de la rénovation s'inquiète — https://www.instagram.com/p/DgxpGUum6W8/
- meta_univers/instagram — Nintendo privilégierait le numérique : les cartes-clés seraient moins rentables — https://www.instagram.com/p/DgfniOMj1I5/
- meta_univers/instagram — OL : Tyler Morton toujours très populaire à Liverpool malgré sa blessure — https://www.instagram.com/p/DgkxIHjjPJL/
- meta_univers/instagram — RuneScape : Jagex confirme une fuite de données et demande de changer ses mots de passe — https://www.instagram.com/p/DgVUV1HDRew/
- meta_univers/instagram — Savio absent des fêtes de Noël avec Tottenham après une nouvelle blessure — https://www.instagram.com/p/DgQKvykHIVR/
- meta_univers/instagram — Shinji Mikami revient avec Project Sanguis, chez le studio Unbound — https://www.instagram.com/p/Dg0N6b7jNhg/
- meta_univers/instagram — Tomb Raider : Legacy of Atlantis proposera deux époques reliées par le manoir Croft — https://www.instagram.com/p/Dg-hEbqDU5R/
- meta_univers/instagram — Un sprint pour le maillot jaune, puis des terrains vallonnés et des chemins blancs… Le tracé des premières étapes du Tour de France 2028 dévoilé - franceinfo — https://www.instagram.com/p/DgiMXIJEzEP/
- meta_univers/instagram — VM · Bilan du 21 novembre — https://www.instagram.com/p/DgDIei3CcY3/
- meta_univers/instagram — Zelensky en visite surprise au Royaume-Uni pour renforcer la coopération avec Londres — https://www.instagram.com/p/DgnV6tYjzMO/
- meta_univers/instagram — « Je n'ai reçu aucun élément de procédure » : William Servat réagit à son éviction du staff du XV de France - Rugby Scope — https://www.instagram.com/p/Dg2yskvD39T/
