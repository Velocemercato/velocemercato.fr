# Pack vocal original VéloceMercato — V1

Ce pack définit cinq personnages fictifs et une méthode de voix synthétiques locales, sans API payante et sans imitation d'une personne réelle.

## Casting vocal

| Personnage | Rôle | Direction vocale |
|---|---|---|
| Heineguez / VM Pronos | Présentateur principal | UPMC Pierre : français standard, grave et posé |
| Pablo | Chroniqueur comique | Tom : débit plus rapide, léger et expressif |
| Black | Provocateur | Gilles : débit lent, ironie sèche, fins de phrases appuyées |
| Scorpion | Analyste / pronos | MLS (speaker 0) : stable, précis, calme |
| Léa (nom provisoire : « la créatrice ») | Journaliste / interviews | SIWIS : voix féminine chaleureuse et dynamique |

## Génération locale

Le script `synthesize_show_draft.py` utilise cinq modèles français Piper distincts : UPMC Pierre, Tom, Gilles, MLS (speaker 0) et SIWIS. Il génère les WAV et un manifeste de voix pour le conducteur du JT.

- Pas d'appel à un service de synthèse distant.
- Aucun clonage de voix réelle ni référence à une célébrité.
- Les modèles vocaux et leurs corpus ont leurs licences propres : conserver les cartes de modèles dans `licenses/` et les crédits lors de toute redistribution.
- Les cinq modèles sont distincts, mais leur rendu doit encore être écouté et validé par l'équipe avant diffusion. Vérifier la licence de chaque modèle et conserver les crédits correspondants.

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
