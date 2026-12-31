#!/usr/bin/env python3
"""Create a cautious, source-attributed VM show draft from briefing-latest.json.

This is an editorial draft, not verified news, finished dialogue, generated audio,
or a publication. It deliberately adds no facts beyond the briefing.
"""
import argparse
import json
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "vm-studio-2026"
INPUT = BASE / "briefing-latest.json"
OUTPUT_JSON = BASE / "show-draft-latest.json"
OUTPUT_MD = BASE / "show-draft-latest.md"
PARIS = ZoneInfo("Europe/Paris")


def build_item(item, index):
    title = item["title"].strip()
    summary = item["summary"].strip()
    source = item["source_name"].strip()
    url = item["source_url"].strip()
    tag = str(item.get("tag", "")).strip().lower()
    category = str(item.get("category", "Actualités")).strip()
    zone = str(item.get("zone", "À classer")).strip()
    caution = any(word in tag for word in ("rumeur", "mercato", "à confirmer", "non officiel"))
    intro = f"On ouvre ce sujet : {title}."
    attribution = f"Selon {source}, {summary}"
    if caution:
        attribution = f"Attention, sujet à confirmer. {source} rapporte : {summary} Nous le présentons comme une information non confirmée, pas comme un fait officiel."
    return {
        "order": index,
        "title": title,
        "category": category,
        "zone": zone,
        "editorial_status": "RUMEUR À CONFIRMER" if caution else "À VÉRIFIER AVANT DIFFUSION",
        "source_name": source,
        "source_url": url,
        "published_at": item.get("published_at"),
        "dialogue": [
            {"character": "VM Pronos", "text": intro},
            {"character": "Scorpion", "text": attribution},
            {"character": "La créatrice", "text": "Avant de passer à la suite, quel point doit encore être confirmé sur ce sujet ?"},
            {"character": "Black", "text": "Notre analyse de plateau reste à compléter après vérification indépendante des faits et du contexte. Nous séparons clairement les faits rapportés de notre opinion."},
            {"character": "Pablo", "text": "Je vérifie mes notes avant de vérifier mon micro. Priorités de rédaction !"}
        ],
        "editorial_checks": [
            "Ouvrir l'URL source et vérifier qu'elle correspond bien au sujet.",
            "Contrôler la date, les noms, les chiffres et le contexte.",
            "Ajouter une seconde source indépendante lorsque le sujet le nécessite.",
            "Remplacer les passages d'analyse génériques par une analyse humaine sourcée.",
            "Retirer le sujet si la source ne confirme pas le résumé."
        ]
    }


def main():
    parser = argparse.ArgumentParser(description="Générer une première trame de JT VM depuis le briefing sourcé.")
    parser.add_argument("--input", type=Path, default=INPUT)
    parser.add_argument("--max-items", type=int, default=12)
    args = parser.parse_args()
    if not 1 <= args.max_items <= 30:
        parser.error("--max-items doit être compris entre 1 et 30")
    if not args.input.exists():
        raise SystemExit("Briefing absent : lancer build_daily_briefing.py avant ce script.")
    briefing = json.loads(args.input.read_text(encoding="utf-8"))
    items = briefing.get("items")
    if not isinstance(items, list):
        raise SystemExit("Format de briefing invalide : champ items absent.")
    show_items = []
    for item in items[:args.max_items]:
        if not all(str(item.get(k, "")).strip() for k in ("title", "summary", "source_name", "source_url")):
            continue
        if not str(item["source_url"]).startswith("https://"):
            continue
        show_items.append(build_item(item, len(show_items) + 1))
    now = datetime.now(PARIS)
    payload = {
        "edition_date": briefing.get("edition_date", now.date().isoformat()),
        "generated_at": now.isoformat(timespec="seconds"),
        "timezone": "Europe/Paris",
        "status": "BROUILLON ÉDITORIAL — NON VÉRIFIÉ — NE PAS DIFFUSER TEL QUEL",
        "source_briefing": str(args.input.name),
        "items_count": len(show_items),
        "editorial_notice": "Les répliques sont des gabarits de travail. Aucun fait nouveau n'est ajouté. Vérification humaine obligatoire avant enregistrement ou diffusion.",
        "items": show_items
    }
    OUTPUT_JSON.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lines = [
        "# VM Studio — conducteur provisoire",
        "",
        f"**Édition :** {payload['edition_date']} · **Généré :** {payload['generated_at']}",
        "",
        "> BROUILLON NON VÉRIFIÉ — ne pas diffuser tel quel. Les interventions d'analyse et les vérifications restent à compléter.",
        ""
    ]
    for item in show_items:
        lines += [
            f"## {item['order']}. {item['title']}",
            f"**{item['category']} · {item['zone']} · {item['editorial_status']}**",
            f"Source : [{item['source_name']}]({item['source_url']})",
            ""
        ]
        for line in item["dialogue"]:
            lines.append(f"**{line['character']} :** {line['text']}")
            lines.append("")
        lines += ["**Contrôles avant diffusion :**"] + [f"- [ ] {check}" for check in item["editorial_checks"]] + [""]
    OUTPUT_MD.write_text("\n".join(lines), encoding="utf-8")
    print(f"Conducteur provisoire créé : {OUTPUT_JSON.relative_to(ROOT)}")
    print(f"Version lisible créée : {OUTPUT_MD.relative_to(ROOT)}")
    print(f"{len(show_items)} sujet(s) inclus. Vérification humaine obligatoire.")


if __name__ == "__main__":
    main()
