"""Génère un casting de test de cinq voix VM avec les modèles Piper locaux.

Les personnages sont fictifs. Ce script n'imite aucune personnalité publique ni voix réelle.
Les paramètres produisent des variations de rythme et de texture, pas cinq identités vocales garanties.
"""
import json
import os
import sys
import wave
from pathlib import Path

ROOT = Path(os.environ.get("VM_WORKSPACE_ROOT", Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(ROOT / "tts-runtime"))
os.environ["ORT_DISABLE_TELEMETRY"] = "1"

import onnxruntime
onnxruntime.disable_telemetry_events()
from piper import PiperVoice, SynthesisConfig

BASE = ROOT / "vm-studio-2026"
OUT = BASE / "audio" / "casting"
OUT.mkdir(parents=True, exist_ok=True)
MODEL_DIR = ROOT / "voices"

# Modèles français Piper documentés dans le README. Les modèles doivent être
# téléchargés séparément et leur licence/carte conservée dans licenses/.
models = {
    "upmc": PiperVoice.load(MODEL_DIR / "fr_FR-upmc-medium.onnx"),
    "siwis": PiperVoice.load(MODEL_DIR / "fr_FR-siwis-medium.onnx"),
}

TEST_LINE = (
    "Bonsoir à tous, bienvenue dans le grand débrief VéloceMercato. "
    "On revient sur les dernières infos, les surprises du terrain "
    "et les débats qui font parler les supporters."
)

# Rythmes de jeu distincts ; à écouter et ajuster à l'oreille.
# Piper ne permet pas de garantir une identité vocale différente avec ces seuls réglages.
CAST = {
    "heineguez": {"model": "upmc", "speaker_id": 1, "length_scale": 1.04, "noise_scale": 0.55, "noise_w_scale": 0.70, "direction": "présentateur posé et énergique"},
    "pablo": {"model": "upmc", "speaker_id": 1, "length_scale": 0.91, "noise_scale": 0.62, "noise_w_scale": 0.78, "direction": "chroniqueur rapide et expressif"},
    "black": {"model": "upmc", "speaker_id": 1, "length_scale": 1.12, "noise_scale": 0.50, "noise_w_scale": 0.68, "direction": "provocateur lent et ironique"},
    "scorpion": {"model": "upmc", "speaker_id": 1, "length_scale": 1.00, "noise_scale": 0.54, "noise_w_scale": 0.72, "direction": "analyste clair et maîtrisé"},
    "lea": {"model": "siwis", "speaker_id": None, "length_scale": 1.02, "noise_scale": 0.56, "noise_w_scale": 0.72, "direction": "journaliste chaleureuse et dynamique"},
}

manifest = {
    "version": 1,
    "note": "Auditions de synthèse locales. Variations de paramètres, pas cinq voix distinctes garanties.",
    "text": TEST_LINE,
    "voices": [],
}

for name, cfg in CAST.items():
    output = OUT / f"{name}-test.wav"
    voice = models[cfg["model"]]
    synth_cfg = SynthesisConfig(
        speaker_id=cfg["speaker_id"],
        length_scale=cfg["length_scale"],
        noise_scale=cfg["noise_scale"],
        noise_w_scale=cfg["noise_w_scale"],
    )
    with wave.open(str(output), "wb") as wav:
        voice.synthesize_wav(TEST_LINE, wav, synth_cfg)
    with wave.open(str(output), "rb") as wav:
        duration = wav.getnframes() / wav.getframerate()
    manifest["voices"].append({
        "name": name,
        "model": cfg["model"],
        "direction": cfg["direction"],
        "file": output.name,
        "duration_seconds": round(duration, 2),
        "sample_rate": wav.getframerate(),
    })
    print(f"{name}: {output} ({duration:.1f}s)", flush=True)

manifest_path = OUT / "casting-manifest.json"
manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"Auditions générées. Manifeste : {manifest_path}", flush=True)
