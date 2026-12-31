#!/usr/bin/env python3
"""Editorial safety gate for VM Studio scriptpack.json.

Checks freshness, required fields, speaker names and source references.
It never edits scripts and never publishes anything.
"""
import argparse
import json
import re
import sys
from datetime import date, datetime
from zoneinfo import ZoneInfo
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACK = ROOT / "vm-studio-2026" / "scriptpack.json"
ALLOWED = {"VM Pronos", "Pablo", "Black", "Scorpion", "La créatrice"}
DATE_RE = re.compile(r"\b(20\d{2}-\d{2}-\d{2})\b")


def fail(errors, message):
    errors.append(message)


def main():
    parser = argparse.ArgumentParser(description="Contrôle éditorial avant montage VM")
    parser.add_argument("--max-age", type=int, default=1, help="âge maximal de l'édition en jours (défaut : 1)")
    parser.add_argument("--today", help="date ISO de référence pour test (YYYY-MM-DD)")
    args = parser.parse_args()
    today = date.fromisoformat(args.today) if args.today else datetime.now(ZoneInfo('Europe/Paris')).date()
    errors, warnings = [], []

    if not PACK.exists():
        print(f"ERREUR : fichier introuvable : {PACK}")
        return 2
    try:
        data = json.loads(PACK.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERREUR : scriptpack illisible : {exc}")
        return 2

    edition = data.get("date")
    try:
        edition_date = date.fromisoformat(edition)
        age = (today - edition_date).days
        if age < 0:
            fail(errors, f"Date d'édition dans le futur : {edition}")
        elif age > args.max_age:
            fail(errors, f"Édition périmée : {edition} ({age} jours). Actualiser les faits avant montage.")
    except (TypeError, ValueError):
        fail(errors, f"Date d'édition absente ou invalide : {edition!r}")

    timezone = data.get("timezone")
    if timezone != "Europe/Paris":
        fail(errors, f"Fuseau attendu Europe/Paris, reçu : {timezone!r}")

    source_rows = data.get("sources", [])
    source_ids = set()
    if not isinstance(source_rows, list) or not source_rows:
        fail(errors, "Références sources absentes.")
        source_rows = []
    for i, source in enumerate(source_rows, 1):
        if not isinstance(source, list) or len(source) != 4:
            fail(errors, f"Source {i}: format attendu [ID, média, titre, URL].")
            continue
        sid, outlet, label, url = source
        if not all(isinstance(x, str) and x.strip() for x in (sid, outlet, label, url)):
            fail(errors, f"Source {i}: champ vide.")
            continue
        if sid in source_ids:
            fail(errors, f"Identifiant de source dupliqué : {sid}.")
        source_ids.add(sid)
        if not url.startswith("https://"):
            fail(errors, f"Source {sid}: URL HTTPS requise.")

    total = 0
    used_source_ids = set()
    jt = data.get("jt", [])
    if not isinstance(jt, list) or not jt:
        fail(errors, "Rubrique JT absente ou vide.")
    for section_no, section in enumerate(jt, 1):
        if not isinstance(section, list) or len(section) != 5:
            fail(errors, f"Rubrique JT {section_no}: structure invalide.")
            continue
        title, plan, screen, sources, lines = section
        if not str(title).strip() or not str(plan).strip() or not str(screen).strip():
            fail(errors, f"Rubrique JT {section_no}: titre, plan ou carton vide.")
        ids = re.findall(r"\bS[0-9]+\b", str(sources))
        if not ids:
            fail(errors, f"Rubrique JT {section_no} ({title}): aucune référence de source.")
        for sid in ids:
            used_source_ids.add(sid)
            if sid not in source_ids:
                fail(errors, f"Rubrique JT {section_no} ({title}): source inconnue {sid}.")
        if not isinstance(lines, list) or not lines:
            fail(errors, f"Rubrique JT {section_no} ({title}): aucun dialogue.")
            continue
        for line_no, line in enumerate(lines, 1):
            total += 1
            if not isinstance(line, list) or len(line) != 2:
                fail(errors, f"JT {section_no}, réplique {line_no}: format invalide.")
                continue
            speaker, spoken = line
            if speaker not in ALLOWED:
                fail(errors, f"Intervenant inconnu : {speaker!r} (JT {section_no}).")
            if not isinstance(spoken, str) or len(spoken.strip()) < 12:
                fail(errors, f"Réplique trop courte ou vide (JT {section_no}, {speaker}).")

    unused = sorted(source_ids - used_source_ids)
    if unused:
        warnings.append("Sources non rattachées à une rubrique JT : " + ", ".join(unused))

    for key in ("pastille", "reel"):
        rows = data.get(key, [])
        if not isinstance(rows, list) or not rows:
            fail(errors, f"Format {key} absent ou vide.")
            continue
        for i, line in enumerate(rows, 1):
            total += 1
            if not isinstance(line, list) or len(line) != 2:
                fail(errors, f"{key} {i}: structure invalide.")
                continue
            speaker, spoken = line
            if speaker not in ALLOWED:
                fail(errors, f"{key} {i}: intervenant inconnu {speaker!r}.")
            if not isinstance(spoken, str) or len(spoken.strip()) < 12:
                fail(errors, f"{key} {i}: texte vide ou trop court.")

    # Repérer les dates explicites dans les dialogues/cartons qui ne correspondent pas à l'édition.
    def walk(value, path="scriptpack"):
        if isinstance(value, str):
            for found in DATE_RE.findall(value):
                try:
                    d = date.fromisoformat(found)
                    if abs((d - today).days) > 370:
                        warnings.append(f"Date éloignée de la date du jour dans {path}: {found}")
                except ValueError:
                    pass
        elif isinstance(value, list):
            for i, item in enumerate(value):
                walk(item, f"{path}[{i}]")
        elif isinstance(value, dict):
            for k, item in value.items():
                walk(item, f"{path}.{k}")
    walk(data)

    print(f"VM Studio — contrôle éditorial | référence : {today.isoformat()}")
    print(f"Répliques/segments examinés : {total}")
    print(f"Date de l'édition : {edition!r}")
    for warning in warnings:
        print("AVERTISSEMENT :", warning)
    if errors:
        print(f"\nBLOCAGE : {len(errors)} problème(s)")
        for error in errors:
            print(" -", error)
        print("\nAucun montage ni aucune publication ne doivent être lancés.")
        return 1
    print("\nOK : structure, fraîcheur et attribution des répliques validées.")
    print("Rappel : ce contrôle ne vérifie pas la véracité des faits ni les droits des médias.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except ValueError as exc:
        print(f"Paramètre invalide : {exc}")
        raise SystemExit(2)
