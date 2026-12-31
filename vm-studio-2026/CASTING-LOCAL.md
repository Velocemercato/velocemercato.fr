# VM Studio — lancer le casting vocal en local

Cette procédure génère cinq auditions synthétiques en WAV sur ton PC, sans service payant ni upload automatique.

## 1. Prérequis

- Python 3.12+ recommandé
- Piper installé selon le README du studio
- ONNX Runtime
- Les deux modèles français Piper dans le dossier `voices/` à la racine :
  - `fr_FR-upmc-medium.onnx`
  - `fr_FR-siwis-medium.onnx`
- Les fichiers de licence et cartes de modèles conservés dans `licenses/`

Ne pas télécharger de voix d'une personne réelle pour l'imiter. Les modèles pré-entraînés ont leurs propres conditions : les consulter avant redistribution.

## 2. Vérifier avant génération

Depuis le terminal, à la racine du dépôt :

```bash
python vm-studio-2026/run_local.py --check
```

Le script indique les dépendances ou modèles manquants. Il ne les télécharge pas silencieusement.

## 3. Générer les cinq auditions

```bash
python vm-studio-2026/run_local.py --voices
```

Sortie attendue :

```text
vm-studio-2026/audio/casting/heineguez-test.wav
vm-studio-2026/audio/casting/pablo-test.wav
vm-studio-2026/audio/casting/black-test.wav
vm-studio-2026/audio/casting/scorpion-test.wav
vm-studio-2026/audio/casting/lea-test.wav
vm-studio-2026/audio/casting/casting-manifest.json
```

## 4. Écoute et validation

Écouter les cinq fichiers avec un lecteur audio. Vérifier la prononciation de « VéloceMercato », le naturel, le rythme et la durée. Les voix Heineguez, Pablo, Black et Scorpion reposent actuellement sur le même modèle UPMC avec des paramètres différents ; Léa utilise SIWIS. Ce sont des auditions de direction, pas la promesse de cinq timbres totalement indépendants.

## Sécurité de diffusion

Ce runner ne publie rien sur le site ni sur les réseaux. Toute diffusion doit être déclenchée séparément après écoute, validation éditoriale et contrôle des licences.
