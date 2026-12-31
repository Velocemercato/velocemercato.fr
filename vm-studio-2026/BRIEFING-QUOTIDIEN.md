# VM Studio — briefing quotidien

Le script `build_daily_briefing.py` prépare un conducteur de veille à partir des articles déjà publiés dans `articles.json`.

## Lancer

Depuis la racine du dépôt :

```bash
python vm-studio-2026/build_daily_briefing.py
```

Options :

```bash
python vm-studio-2026/build_daily_briefing.py --limit 12 --max-age-hours 36
```

Le résultat est écrit dans `vm-studio-2026/briefing-latest.json`. Chaque sujet conserve son heure de publication, son résumé, sa catégorie, son statut éditorial, son média et son URL source. Les sujets trop anciens, incomplets ou sans URL HTTPS sont écartés.

## Ce que le script ne fait pas

- Il ne crée pas de faits ni de citations.
- Il ne transforme pas une rumeur en information officielle.
- Il ne vérifie pas automatiquement que l'article source est toujours accessible ou que son contenu n'a pas changé.
- Il ne rédige pas les dialogues, ne génère pas les voix et ne publie rien.

Avant d'enregistrer le JT, la rédaction doit ouvrir les sources, confirmer les faits et dates, distinguer officiel / rumeur / analyse, puis écrire les interventions des personnages. Le briefing actuel repose sur les articles du site : il ne remplace pas encore une veille multisport complète.
