#!/usr/bin/env python3
"""Render a review-only animated VM news draft from the local Piper audio clips.

The 3D characters use looping Blender animation and illustrative mouth motion;
there is no phoneme-level lip sync. This output is an editorial draft, not a
verified or automatically published news broadcast.
"""
import json
import os
import shutil
import subprocess
import textwrap
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "vm-studio-2026"
RENDERS = BASE / "renders"
AUDIO = BASE / "audio" / "show"
MANIFEST = AUDIO / "audio-manifest.json"
CACHE = BASE / "video-work"
OUTPUT = ROOT / "output"
PARIS = ZoneInfo("Europe/Paris")
SHOTS = {
    "VM Pronos": "vm",
    "Pablo": "pablo",
    "Black": "black",
    "Scorpion": "scorpion",
    "La créatrice": "creatrice",
}


def run(args, **kwargs):
    subprocess.run(args, check=True, **kwargs)


def stamp(seconds):
    hours = int(seconds // 3600)
    minutes = int(seconds // 60) % 60
    secs = seconds % 60
    return f"{hours}:{minutes:02d}:{secs:05.2f}"


def ass_escape(value):
    return str(value).replace("\\", "").replace("{", "").replace("}", "").replace("\n", r"\N")


def ass_header():
    return """[Script Info]
ScriptType: v4.00+
PlayResX: 1280
PlayResY: 720
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Brand,DejaVu Sans,28,&H00FFFFFF,&H000000FF,&H00101520,&HAA000000,-1,0,0,0,100,100,1,0,1,2,1,8,35,35,20,1
Style: Headline,DejaVu Sans,38,&H00FFFFFF,&H000000FF,&H00101520,&HAA000000,-1,0,0,0,100,100,0,0,1,2,1,8,45,45,90,1
Style: Speaker,DejaVu Sans,25,&H00D7C18A,&H000000FF,&H00101520,&HAA000000,-1,0,0,0,100,100,1,0,1,2,1,2,45,45,75,1
Style: Caption,DejaVu Sans,27,&H00FFFFFF,&H000000FF,&H00101520,&HCC000000,0,0,0,0,100,100,0,0,1,2,1,2,60,60,35,1
Style: Source,DejaVu Sans,16,&H00E6D7B5,&H000000FF,&H00101520,&HAA000000,0,0,0,0,100,100,0,0,1,1,0,2,45,45,18,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""


def main():
    if not MANIFEST.exists():
        raise SystemExit("Manifeste audio absent : lancer synthesize_show_draft.py.")
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe") or not shutil.which("blender"):
        raise SystemExit("Outils requis : Blender et FFmpeg/ffprobe.")
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    clips = data.get("clips", [])
    if not clips:
        raise SystemExit("Aucun clip audio : vidéo non générée.")
    missing = [c["file"] for c in clips if not (AUDIO / c["file"]).exists()]
    if missing:
        raise SystemExit("Clips audio manquants : " + ", ".join(missing[:5]))

    required_shots = sorted(set(SHOTS[c["speaker"]] for c in clips if c["speaker"] in SHOTS) | {"wide"})
    if any(not (RENDERS / f"{shot}.mp4").exists() for shot in required_shots):
        env = os.environ.copy()
        env.update({
            "VM_SHOTS": ",".join(required_shots),
            "VM_RENDER_FRAMES": "48",
            "VM_RENDER_WIDTH": "1280",
            "VM_RENDER_HEIGHT": "720",
            "VM_SKIP_PROJECT_SAVE": "1",
        })
        run(["blender", "-b", "--python", str(BASE / "build_studio.py")], env=env)

    CACHE.mkdir(parents=True, exist_ok=True)
    OUTPUT.mkdir(parents=True, exist_ok=True)
    concat_list = CACHE / "concat.txt"
    segments = []
    for index, clip in enumerate(clips):
        speaker = clip["speaker"]
        shot = SHOTS.get(speaker, "wide")
        background = RENDERS / f"{shot}.mp4"
        audio = AUDIO / clip["file"]
        ass = CACHE / f"{index:03d}.ass"
        segment = CACHE / f"{index:03d}.mp4"
        duration = float(clip["duration_seconds"])
        end = stamp(duration)
        title = textwrap.fill(ass_escape(clip.get("topic") or "Le journal VM"), 48)
        caption = r"\N".join(textwrap.wrap(ass_escape(clip.get("text", "")), 68))
        source = ass_escape(clip.get("source_name") or "Source à vérifier")
        status = ass_escape(clip.get("editorial_status") or "BROUILLON À VÉRIFIER")
        events = [
            f"Dialogue: 0,0:00:00.00,{end},Brand,,0,0,0,,VÉLOCE MERCATO  •  JOURNAL",
            f"Dialogue: 0,0:00:00.00,{end},Headline,,0,0,0,,{title}",
            f"Dialogue: 1,0:00:00.00,{end},Speaker,,0,0,0,,{speaker.upper()}  •  {status}",
            f"Dialogue: 2,0:00:00.00,{end},Caption,,0,0,0,,{caption}",
            f"Dialogue: 0,0:00:00.00,{end},Source,,0,0,0,,SOURCE : {source}  •  BROUILLON NON VÉRIFIÉ",
        ]
        ass.write_text(ass_header() + "\n".join(events) + "\n", encoding="utf-8")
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
        print(f"Plan {index + 1}/{len(clips)} : {speaker} — {clip.get('topic', '')}", flush=True)

    concat_list.write_text("".join(f"file '{p.resolve()}'\n" for p in segments), encoding="utf-8")
    edition = data.get("edition_date") or datetime.now(PARIS).date().isoformat()
    destination = OUTPUT / f"VM-Journal-Brouillon-{edition}.mp4"
    run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-f", "concat", "-safe", "0", "-i", str(concat_list),
        "-c", "copy", "-movflags", "+faststart", str(destination)
    ])
    duration = subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", str(destination)
    ], text=True).strip()
    print(f"VIDÉO BROUILLON CRÉÉE : {destination}", flush=True)
    print(f"Durée : {float(duration):.1f} secondes ; {len(clips)} répliques ; 3D animée en boucle, sans lip-sync phonème.", flush=True)


if __name__ == "__main__":
    main()
