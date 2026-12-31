#!/usr/bin/env python3
"""Publish the generated VM Journal as a clearly labelled, non-verified preview."""
import json
import os
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
DRAFT_PATH = ROOT / "vm-studio-2026" / "show-draft-latest.json"
BRIEF_PATH = ROOT / "vm-studio-2026" / "briefing-latest.json"
EMISSIONS_PATH = ROOT / "studio" / "emissions.json"
VIDEO_COMMIT = os.environ.get("VM_VIDEO_COMMIT", "").strip()
if not VIDEO_COMMIT or len(VIDEO_COMMIT) != 40:
    raise SystemExit("VM_VIDEO_COMMIT doit contenir le SHA complet du commit qui contient la vidéo.")

draft = json.loads(DRAFT_PATH.read_text(encoding="utf-8"))
brief = json.loads(BRIEF_PATH.read_text(encoding="utf-8"))
if "NON VÉRIFIÉ" not in str(draft.get("status", "")).upper():
    raise SystemExit("Statut éditorial inattendu : publication de l'aperçu bloquée.")
edition = draft.get("edition_date")
if not edition:
    raise SystemExit("Date d'édition absente.")
filename = f"vm-journal-apercu-{edition.replace('-', '')}.mp4"
video_path = ROOT / "studio" / "episodes" / filename
if not video_path.is_file():
    raise SystemExit(f"Vidéo web absente : {video_path}")
if video_path.stat().st_size >= 50_000_000:
    raise SystemExit("Vidéo trop volumineuse pour le CDN jsDelivr (limite de sécurité 50 Mo).")

sources = []
for item in brief.get("items", []):
    title = str(item.get("title", "")).strip()
    url = str(item.get("source_url", "")).strip()
    if not title or not url.startswith("https://"):
        continue
    sources.append({
        "titre": title,
        "references": [{"nom": str(item.get("source_name", "Source")), "url": url}],
    })

emissions = json.loads(EMISSIONS_PATH.read_text(encoding="utf-8"))
episode_id = f"vm-journal-preview-{edition.replace('-', '')}"
emissions = [row for row in emissions if row.get("id") != episode_id]
now = datetime.now(ZoneInfo("Europe/Paris")).isoformat(timespec="minutes")
video_url = f"https://cdn.jsdelivr.net/gh/Velocemercato/velocemercato.fr@{VIDEO_COMMIT}/studio/episodes/{filename}"
record = {
    "id": episode_id,
    "univers": "actus",
    "format": "edition",
    "moment": "soir",
    "label": "APERÇU · JT 19 h",
    "titre": f"VM Journal — édition pilote du {edition}",
    "accroche": "Aperçu de production : les informations et rumeurs de cette édition restent à vérifier.",
    "duree": int(round(float(os.environ.get("VM_VIDEO_DURATION", 488)))),
    "date": now,
    "publie": True,
    "video": video_url,
    "fichier": filename,
    "voix": ["VM Pronos", "Pablo", "Black", "Scorpion", "La créatrice"],
    "editorial_status": "APERÇU — NON VÉRIFIÉ",
    "editorial_warning": "Édition pilote de production. Les sujets, sources et formulations n'ont pas encore reçu la validation éditoriale humaine. Ne pas reprendre comme information confirmée.",
    "sources": sources,
}
emissions.insert(0, record)
EMISSIONS_PATH.write_text(json.dumps(emissions, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"Aperçu ajouté au lecteur VM Studio : {video_url}")
print(f"Sources affichées : {len(sources)}")
