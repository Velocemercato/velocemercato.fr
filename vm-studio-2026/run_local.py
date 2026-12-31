#!/usr/bin/env python3
"""VM Studio local runner: verify assets and generate the voice audition pack.

No paid API, no automatic social posting, and no use of real-person voice cloning.
Run from the repository root:
    python vm-studio-2026/run_local.py --check
    python vm-studio-2026/run_local.py --voices
"""
import argparse
import importlib.util
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(os.environ.get("VM_WORKSPACE_ROOT", Path(__file__).resolve().parents[1]))
STUDIO = ROOT / "vm-studio-2026"
MODELS = ROOT / "voices"
REQUIRED_MODELS = [
    MODELS / "fr_FR-upmc-medium.onnx",
    MODELS / "fr_FR-siwis-medium.onnx",
]
REQUIRED_MODULES = ["onnxruntime", "piper"]


def check():
    missing = []
    for path in REQUIRED_MODELS:
        if not path.exists():
            missing.append(f"Modèle manquant : {path}")
    for module in REQUIRED_MODULES:
        if importlib.util.find_spec(module) is None:
            missing.append(f"Module Python manquant : {module}")
    if missing:
        print("VM Studio — prérequis non satisfaits :")
        for item in missing:
            print(" -", item)
        print("\nConsulte vm-studio-2026/README.md pour installer les dépendances et récupérer les modèles.")
        return False
    print("VM Studio — modèles et modules requis détectés.")
    return True


def generate_voices():
    if not check():
        return 2
    script = STUDIO / "audition_casting.py"
    if not script.exists():
        print(f"Script absent : {script}")
        return 2
    return subprocess.call([sys.executable, str(script)], cwd=ROOT)


def main():
    parser = argparse.ArgumentParser(description="VéloceMercato VM Studio — runner local")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--check", action="store_true", help="vérifier dépendances et modèles")
    group.add_argument("--voices", action="store_true", help="générer les cinq auditions WAV")
    args = parser.parse_args()
    if args.check:
        return 0 if check() else 2
    return generate_voices()


if __name__ == "__main__":
    raise SystemExit(main())
