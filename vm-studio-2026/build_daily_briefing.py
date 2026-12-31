#!/usr/bin/env python3
"""Build a source-attributed VM newsroom briefing from the site's own articles.json.

This creates a fact-selection pack, not a finished news script. It does not invent
facts, rewrite claims, or publish anything.
"""
import argparse
import json
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
ARTICLES = ROOT / "articles.json"
OUT = ROOT / "vm-studio-2026" / "briefing-latest.json"
PARIS = ZoneInfo("Europe/Paris")


def parse_date(value):
    if not value:
        return None
    try:
        dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt.astimezone(PARIS)
    except (TypeError, ValueError):
        return None


def main():
    parser = argparse.ArgumentParser(description="Préparer le conducteur de veille VM depuis les articles du site.")
    parser.add_argument("--limit", type=int, default=12)
    parser.add_argument("--max-age-hours", type=int, default=36)
    args = parser.parse_args()
    if args.limit < 1 or args.limit > 30:
        parser.error("--limit doit être compris entre 1 et 30")
    if args.max_age_hours < 1 or args.max_age_hours > 168:
        parser.error("--max-age-hours doit être compris entre 1 et 168")
    if not ARTICLES.exists():
        raise SystemExit("articles.json introuvable : lance d'abord la mise à jour des actualités du site.")

    rows = json.loads(ARTICLES.read_text(encoding="utf-8"))
    now = datetime.now(PARIS)
    selected = []
    skipped = 0
    for article in rows:
        published = parse_date(article.get("publishedAt") or article.get("createdAt"))
        title = str(article.get("titre") or "").strip()
        summary = str(article.get("resume") or "").strip()
        sources = article.get("sources") or []
        if not published or not title or not summary or not sources:
            skipped += 1
            continue
        age = (now - published).total_seconds() / 3600
        if age < -1 or age > args.max_age_hours:
            skipped += 1
            continue
        source = next((s for s in sources if isinstance(s, dict) and
                       str(s.get("url", "")).startswith("https://") and s.get("nom")), None)
        if not source:
            skipped += 1
            continue
        selected.append({
            "published_at": published.isoformat(timespec="minutes"),
            "age_hours": round(max(0, age), 1),
            "title": title,
            "summary": summary,
            "zone": article.get("zone", "NON CLASSEE"),
            "category": article.get("categorie", "ACTUALITES"),
            "tag": article.get("tag", ""),
            "source_name": source["nom"],
            "source_url": source["url"],
            "article_url": "https://velocemercato.fr/a/" + str(article.get("id", "")) + "/"
        })

    selected.sort(key=lambda item: item["published_at"], reverse=True)
    selected = selected[:args.limit]
    payload = {
        "edition_date": now.date().isoformat(),
        "generated_at": now.isoformat(timespec="seconds"),
        "timezone": "Europe/Paris",
        "status": "BRIEFING DE VEILLE — À VÉRIFIER AVANT DIFFUSION",
        "input": "articles.json",
        "eligible_articles": len(selected),
        "skipped_articles": skipped,
        "editorial_note": "Les résumés sont repris du site. Vérifier chaque source, actualiser les informations et distinguer officiel, rumeur et analyse avant toute prise de parole.",
        "items": selected
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Briefing créé : {OUT.relative_to(ROOT)}")
    print(f"{len(selected)} sujet(s) retenu(s), {skipped} écarté(s), édition {payload['edition_date']}.")
    for item in selected:
        print(f"- [{item['zone']}/{item['tag']}] {item['title']} — {item['source_name']} ({item['age_hours']} h)")
    if not selected:
        print("Aucun sujet assez récent et correctement sourcé : ne pas inventer de contenu.")


if __name__ == "__main__":
    main()
