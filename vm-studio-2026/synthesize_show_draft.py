#!/usr/bin/env python3
"""Synthesize the approved draft locally with public French Piper models.

No remote TTS API is used. Four character profiles currently share the UPMC
model with different delivery settings; this is not five guaranteed voice
identities. The creator uses the SIWIS model. Human listening is required.
"""
import json
import os
import urllib.request
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "vm-studio-2026"
VOICE_DIR = ROOT / "voices"
DRAFT = BASE / "show-draft-latest.json"
OUT = BASE / "audio" / "show"
VOICE_DIR.mkdir(parents=True, exist_ok=True)
OUT.mkdir(parents=True, exist_ok=True)
os.environ["ORT_DISABLE_TELEMETRY"] = "1"

MODELS = {
    "upmc": "https://huggingface.co/rhasspy/piper-voices/resolve/main/fr/fr_FR/upmc/medium/fr_FR-upmc-medium",
    "siwis": "https://huggingface.co/rhasspy/piper-voices/resolve/main/fr/fr_FR/siwis/medium/fr_FR-siwis-medium",
    "tom": "https://huggingface.co/rhasspy/piper-voices/resolve/main/fr/fr_FR/tom/medium/fr_FR-tom-medium",
    "gilles": "https://huggingface.co/rhasspy/piper-voices/resolve/main/fr/fr_FR/gilles/medium/fr_FR-gilles-medium",
    "mls": "https://huggingface.co/rhasspy/piper-voices/resolve/main/fr/fr_FR/mls/medium/fr_FR-mls-medium",
}

def ensure_model(name):
    model = VOICE_DIR / f"fr_FR-{name}-medium.onnx"
    config = VOICE_DIR / f"fr_FR-{name}-medium.onnx.json"
    for path, suffix in ((model, ".onnx"), (config, ".onnx.json")):
        if not path.exists() or path.stat().st_size == 0:
            url = MODELS[name] + suffix
            print(f"Téléchargement du modèle public {name}: {suffix}", flush=True)
            urllib.request.urlretrieve(url, path)
        if path.stat().st_size == 0:
            raise RuntimeError(f"Fichier de modèle vide: {path}")
    return model

def main():
    if not DRAFT.exists():
        raise SystemExit("Conducteur absent. Lancer build_daily_briefing.py puis build_show_draft.py.")
    data = json.loads(DRAFT.read_text(encoding="utf-8"))
    if not data.get("items"):
        raise SystemExit("Aucun sujet : aucun audio ne sera généré.")
    from piper import PiperVoice, SynthesisConfig
    import onnxruntime
    onnxruntime.disable_telemetry_events()

    # Cinq modèles/identités distincts : UPMC Pierre, Tom, Gilles, MLS
    # (speaker 0) et SIWIS. Les réglages de jeu restent subtils.
    profiles = {
        "VM Pronos": ("upmc", 1, 1.02, 0.55, 0.70),
        "Pablo": ("tom", None, 0.94, 0.62, 0.78),
        "Black": ("gilles", None, 1.08, 0.50, 0.68),
        "Scorpion": ("mls", 0, 1.00, 0.54, 0.72),
        "La créatrice": ("siwis", None, 1.02, 0.56, 0.72),
    }
    models = {name: PiperVoice.load(ensure_model(name)) for name in MODELS}
    manifest = {
        "edition_date": data.get("edition_date"),
        "status": "AUDIO DE BROUILLON — ÉCOUTE ET VALIDATION HUMAINE REQUISES",
        "voice_note": "Cinq modèles français Piper distincts : UPMC Pierre (VM Pronos), Tom (Pablo), Gilles (Black), MLS speaker 0 (Scorpion), SIWIS (La créatrice). Les timbres exacts doivent être écoutés et validés humainement.",
        "clips": []
    }
    index = 0
    for item in data["items"]:
        for line in item.get("dialogue", []):
            role = line.get("character")
            text = str(line.get("text", "")).strip()
            if role not in profiles or not text:
                continue
            model_name, speaker_id, pace, noise, noise_w = profiles[role]
            filename = f"{index:03d}-{role.lower().replace(' ', '-')}.wav"
            target = OUT / filename
            config = SynthesisConfig(
                speaker_id=speaker_id,
                length_scale=pace,
                noise_scale=noise,
                noise_w_scale=noise_w,
            )
            with wave.open(str(target), "wb") as wav:
                models[model_name].synthesize_wav(text, wav, config)
            with wave.open(str(target), "rb") as wav:
                duration = round(wav.getnframes() / wav.getframerate(), 2)
                sample_rate = wav.getframerate()
            manifest["clips"].append({
                "file": filename,
                "speaker": role,
                "topic": item.get("title"),
                "text": text,
                "duration_seconds": duration,
                "sample_rate": sample_rate,
                "model": model_name,
                "source_name": item.get("source_name"),
                "source_url": item.get("source_url"),
                "editorial_status": item.get("editorial_status")
            })
            print(f"{filename}: {duration}s", flush=True)
            index += 1
    manifest["clip_count"] = len(manifest["clips"])
    manifest_path = OUT / "audio-manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Audio de brouillon généré: {len(manifest['clips'])} clips dans {OUT}", flush=True)

if __name__ == "__main__":
    main()
