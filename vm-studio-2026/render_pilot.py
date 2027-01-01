#!/usr/bin/env python3
"""Assemble the original VM pilot sketch from Blender character shots and Piper dialogue.

Requires the Blender renders produced by build_studio.py and the pilot audio manifest.
The result is a review draft: synthetic voices, looping character performances, no
phoneme-level lip sync, and no public posting.
"""
import json
import os
import subprocess
import textwrap
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "vm-studio-2026"
RENDERS = BASE / "renders"
AUDIO = BASE / "audio" / "pilot-01"
MANIFEST = AUDIO / "audio-manifest.json"
WORK = BASE / "pilot-work"
OUTPUT = ROOT / "output"
PARIS = ZoneInfo("Europe/Paris")

ROLE_SHOTS = {
    "VM Pronos": "vm",
    "Pablo": "pablo",
    "Black": "black",
    "Scorpion": "scorpion",
    "La créatrice": "creatrice",
}


def run(args):
    subprocess.run(args, check=True)


def ass_time(seconds):
    h = int(seconds // 3600)
    m = int(seconds // 60) % 60
    s = seconds % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def clean_ass(value):
    return str(value).replace("\\", "").replace("{", "").replace("}", "").replace("\n", r"\N")


def main():
    if not MANIFEST.is_file():
        raise SystemExit("Manifeste audio pilote absent : lancer synthesize_pilot.py.")
    if not all(__import__("shutil").which(x) for x in ("ffmpeg", "ffprobe")):
        raise SystemExit("FFmpeg et ffprobe sont requis.")
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    clips = data.get("clips", [])
    if not clips:
        raise SystemExit("Aucune réplique dans le manifeste.")
    missing_audio = [c["file"] for c in clips if not (AUDIO / c["file"]).is_file()]
    if missing_audio:
        raise SystemExit("Audio manquant : " + ", ".join(missing_audio[:5]))

    required = sorted(set(ROLE_SHOTS.values()) | {"wide"})
    missing_video = [s for s in required if not (RENDERS / f"{s}.mp4").is_file() or (RENDERS / f"{s}.mp4").stat().st_size < 10000]
    if missing_video:
        raise SystemExit("Plans Blender 3D absents : " + ", ".join(missing_video))

    WORK.mkdir(parents=True, exist_ok=True)
    OUTPUT.mkdir(parents=True, exist_ok=True)
    segments = []
    for i, clip in enumerate(clips):
        role = clip["speaker"]
        shot = ROLE_SHOTS[role]
        background = RENDERS / f"{shot}.mp4"
        audio = AUDIO / clip["file"]
        duration = float(clip["duration_seconds"])
        end = ass_time(duration)
        caption = r"\N".join(textwrap.wrap(clean_ass(clip["text"]), 64))
        scene = int(clip.get("scene", 1))
        ass = WORK / f"{i:03d}.ass"
        ass.write_text(f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1280
PlayResY: 720
WrapStyle: 0
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Brand,DejaVu Sans,25,&H00FFFFFF,&H000000FF,&H00101520,&HAA000000,-1,0,0,0,100,100,1,0,1,2,1,8,35,35,20,1
Style: Caption,DejaVu Sans,29,&H00FFFFFF,&H000000FF,&H00101520,&HCC000000,0,0,0,0,100,100,0,0,1,3,1,2,75,75,65,1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
Dialogue: 0,0:00:00.00,{end},Brand,,0,0,0,,VM STUDIO  •  PILOTE 01  •  SCÈNE {scene}
Dialogue: 1,0:00:00.00,{end},Caption,,0,0,0,,{caption}
""", encoding="utf-8")
        segment = WORK / f"{i:03d}.mp4"
        run([
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-stream_loop", "-1", "-i", str(background), "-i", str(audio),
            "-vf", f"fps=24,ass={ass}",
            "-af", "aresample=48000,loudnorm=I=-16:TP=-1.8:LRA=10",
            "-shortest", "-t", f"{duration:.3f}",
            "-c:v", "libx264", "-preset", "ultrafast", "-crf", "22",
            "-pix_fmt", "yuv420p", "-r", "24",
            "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2",
            "-movflags", "+faststart", str(segment)
        ])
        segments.append(segment)
        print(f"Réplique {i+1}/{len(clips)} : scène {scene}, {role}", flush=True)

    concat = WORK / "concat.txt"
    concat.write_text("".join(f"file '{p.resolve()}'\n" for p in segments), encoding="utf-8")
    date = datetime.now(PARIS).date().isoformat()
    destination = OUTPUT / f"VM-Pilote-01-Brouillon-{date}.mp4"
    run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-f", "concat",
         "-safe", "0", "-i", str(concat), "-c", "copy", "-movflags", "+faststart",
         str(destination)])
    probe = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries",
        "format=duration,size", "-of", "json", str(destination)], text=True)
    report = {"file": destination.name, "probe": json.loads(probe),
              "status": "BROUILLON À ÉCOUTER ET CONTRÔLER — NON PUBLIÉ",
              "notes": ["Voix Piper synthétiques.", "Plans Blender 3D en boucle par personnage.",
                        "Pas de synchronisation labiale phonème par phonème.",
                        "Montage pilote de prévisualisation, pas animation finale validée."]}
    (OUTPUT / "controle-pilote-01.json").write_text(json.dumps(report, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    if int(report["probe"]["format"].get("size", 0)) < 100000:
        raise SystemExit("Vidéo pilote trop petite : contrôle échoué.")
    print(f"PILOTE VIDÉO CRÉÉ : {destination}", flush=True)
    print(json.dumps(report, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
