#!/usr/bin/env python3
"""Synthesize the original VM pilot sketch into reusable, ordered Piper clips.

Run from any directory:
  python vm-studio-2026/synthesize_pilot.py
Output is review-only audio; listen to all five voices before any publication.
"""
import json
import wave
from pathlib import Path

from synthesize_show_draft import MODELS, ensure_model

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "vm-studio-2026"
PILOT = BASE / "pilots" / "pilote-01.json"
OUT = BASE / "audio" / "pilot-01"

PROFILES = {
    "VM Pronos": ("upmc", 1, 1.02, 0.55, 0.70),
    "Pablo": ("tom", None, 0.94, 0.62, 0.78),
    "Black": ("gilles", None, 1.08, 0.50, 0.68),
    "Scorpion": ("mls", 0, 1.00, 0.54, 0.72),
    "La créatrice": ("siwis", None, 1.02, 0.56, 0.72),
}


def main():
    if not PILOT.is_file():
        raise SystemExit(f"Scénario pilote absent : {PILOT}")
    data = json.loads(PILOT.read_text(encoding="utf-8"))
    scenes = data.get("scenes")
    if not isinstance(scenes, list) or not scenes:
        raise SystemExit("Scénario invalide : aucune scène.")
    lines = []
    for scene_index, scene in enumerate(scenes, 1):
        for line in scene.get("lines", []):
            role = line.get("speaker")
            phrase = str(line.get("text", "")).strip()
            if role not in PROFILES:
                raise SystemExit(f"Personnage sans profil vocal : {role}")
            if phrase:
                lines.append((scene_index, scene, role, phrase))
    if not lines:
        raise SystemExit("Aucun dialogue exploitable dans le pilote.")

    from piper import PiperVoice, SynthesisConfig
    import onnxruntime
    onnxruntime.disable_telemetry_events()

    models = {name: PiperVoice.load(ensure_model(name)) for name in MODELS}
    OUT.mkdir(parents=True, exist_ok=True)
    clips = []
    for index, (scene_index, scene, role, phrase) in enumerate(lines):
        model_name, speaker_id, pace, noise, noise_w = PROFILES[role]
        filename = f"{index:03d}-scene-{scene_index:02d}-{role.lower().replace(' ', '-')}.wav"
        target = OUT / filename
        config = SynthesisConfig(
            speaker_id=speaker_id,
            length_scale=pace,
            noise_scale=noise,
            noise_w_scale=noise_w,
        )
        with wave.open(str(target), "wb") as wav:
            models[model_name].synthesize_wav(phrase, wav, config)
        with wave.open(str(target), "rb") as wav:
            duration = round(wav.getnframes() / wav.getframerate(), 2)
            sample_rate = wav.getframerate()
        clips.append({
            "file": filename,
            "speaker": role,
            "topic": data.get("title", "Pilote VM"),
            "text": phrase,
            "duration_seconds": duration,
            "sample_rate": sample_rate,
            "model": model_name,
            "scene": scene_index,
            "scene_start_seconds": scene.get("start"),
            "scene_end_seconds": scene.get("end"),
            "shot": scene.get("shot"),
            "fiction": True,
            "editorial_status": "FICTION — SKETCH ORIGINAL — BROUILLON AUDIO",
        })
        print(f"{filename}: {duration}s", flush=True)

    manifest = {
        "pilot_id": data.get("id"),
        "title": data.get("title"),
        "status": "BROUILLON AUDIO — ÉCOUTE HUMAINE REQUISE",
        "voice_note": "Cinq modèles Piper distincts attribués aux cinq personnages. Les voix synthétiques doivent être écoutées et validées ; elles ne constituent pas des comédiens enregistrés.",
        "clip_count": len(clips),
        "clips": clips,
    }
    manifest_path = OUT / "audio-manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Manifeste pilote créé : {manifest_path} ({len(clips)} répliques)", flush=True)


if __name__ == "__main__":
    main()
