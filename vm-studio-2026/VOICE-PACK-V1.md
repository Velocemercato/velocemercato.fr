# Pack vocal original VéloceMercato — V1

Ce pack définit cinq personnages fictifs et une méthode de voix synthétiques locales, sans API payante et sans imitation d'une personne réelle.

## Casting vocal

| Personnage | Rôle | Direction vocale |
|---|---|---|
| Heineguez / VM Pronos | Présentateur principal | Français standard, grave et posé, rythme clair, énergie de JT sportif |
| Pablo | Chroniqueur comique | Plus rapide, léger, expressif, réactions et petites pauses humoristiques |
| Black | Provocateur | Timbre plus sombre, débit lent, ironie sèche, fins de phrases appuyées |
| Scorpion | Analyste / pronos | Stable, précis, calme, articulation nette, assurance sans surjouer |
| Léa (nom provisoire : « la créatrice ») | Journaliste / interviews | Voix féminine chaleureuse, dynamique, débit fluide, ton professionnel |

## Génération locale

Le script `build_voices.py` utilise Piper avec les modèles français UPMC et SIWIS. Il génère des fichiers WAV depuis `scriptpack.json`, puis produit `voice-manifest.json`.

- Pas d'appel à un service de synthèse distant.
- Aucun clonage de voix réelle ni référence à une célébrité.
- Les modèles vocaux et leurs corpus ont leurs licences propres : conserver les cartes de modèles dans `licenses/` et les crédits lors de toute redistribution.
- Les variations de vitesse / paramètres donnent des couleurs différentes, mais ne garantissent pas cinq timbres réellement indépendants. Une future V2 pourra intégrer d'autres modèles libres compatibles, après vérification des licences et du français.

## Phrase de test commune

« Bonsoir à tous, bienvenue dans le grand débrief VéloceMercato. On revient sur les dernières infos, les surprises du terrain et les débats qui font parler les supporters. »

Utiliser cette phrase pour comparer chaque voix, puis écouter une phrase longue et une phrase humoristique avant validation.

## Utilisation

1. Installer les dépendances décrites dans `README.md`.
2. Placer les modèles Piper dans `voices/` (ou utiliser le pipeline d'assets documenté).
3. Mettre les scripts de test dans `scriptpack.json`.
4. Lancer `python vm-studio-2026/build_voices.py`.
5. Vérifier les WAV, la prononciation des noms propres et les durées ; corriger le texte via `spoken()` si nécessaire.
6. Réutiliser les WAV et le manifeste dans le montage, sans régénérer les répliques déjà présentes.

## Statut de cette V1

Le dépôt contient les profils, la génération locale et les scripts de production. Les voix WAV doivent être générées sur une machine disposant des modèles ; ce commit ne prétend pas avoir produit ni téléversé les fichiers audio. La publication du dépôt ne déclenche pas à elle seule une publication vidéo sur le site ou les réseaux.
