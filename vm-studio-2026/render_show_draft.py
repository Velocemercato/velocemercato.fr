#!/usr/bin/env python3
"""Render a review-only animated VM news draft from local Piper audio clips.

The five speaker looks are original geometric cartoon treatments with simple
looping mouth motion. They are not 3D and do not use phoneme-level lip sync.
This output is an editorial draft, not a verified or published broadcast.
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
Style: Headline,DejaVu Sans,34,&H00FFFFFF,&H000000FF,&H00101520,&HAA000000,-1,0,0,0,100,100,0,0,1,2,1,8,45,45,132,1
Style: Speaker,DejaVu Sans,25,&H00D7C18A,&H000000FF,&H00101520,&HAA000000,-1,0,0,0,100,100,1,0,1,2,1,7,60,45,155,1
Style: Caption,DejaVu Sans,25,&H00FFFFFF,&H000000FF,&H00101520,&HCC000000,0,0,0,0,100,100,0,0,1,2,1,2,70,70,78,1
Style: Source,DejaVu Sans,16,&H00E6D7B5,&H000000FF,&H00101520,&HAA000000,0,0,0,0,100,100,0,0,1,1,0,2,45,45,18,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""


def main():
    if not MANIFEST.exists():
        raise SystemExit("Manifeste audio absent : lancer synthesize_show_draft.py.")
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        raise SystemExit("Outils requis : FFmpeg et ffprobe.")
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    clips = data.get("clips", [])
    if not clips:
        raise SystemExit("Aucun clip audio : vidéo non générée.")
    missing = [c["file"] for c in clips if not (AUDIO / c["file"]).exists()]
    if missing:
        raise SystemExit("Clips audio manquants : " + ", ".join(missing[:5]))

    # Le workflow officiel doit fournir les sept plans réellement rendus par Blender.
    # En mode strict, refuser tout remplacement par un décor 2D de secours.
    RENDERS.mkdir(parents=True, exist_ok=True)
    if os.getenv("VM_REQUIRE_BLENDER_3D") == "1":
        required = sorted(set(SHOTS.get(c["speaker"], "wide") for c in clips) | {"wide"})
        missing_3d = [shot for shot in required if not (RENDERS / f"{shot}.mp4").is_file() or (RENDERS / f"{shot}.mp4").stat().st_size < 10000]
        if missing_3d:
            raise SystemExit("Plans Blender 3D absents ou incomplets : " + ", ".join(missing_3d))
        print("MODE STRICT : plans Blender 3D vérifiés pour " + ", ".join(required), flush=True)
    palettes = {
        "vm": ("07162e", "d8ad55", "174b82"),
        "pablo": ("182033", "f0c66b", "7b3d58"),
        "black": ("080d18", "36c6d3", "173e62"),
        "scorpion": ("151326", "e5b34d", "5a2a3e"),
        "creatrice": ("10232d", "55d5c4", "315d75"),
        "wide": ("07162e", "d8ad55", "174b82"),
    }
    required_shots = sorted(set(SHOTS.get(c["speaker"], "wide") for c in clips) | {"wide"})
    for shot in required_shots:
        background = RENDERS / f"{shot}.mp4"
        if background.exists() and background.stat().st_size > 10000:
            continue
        base, accent, secondary = palettes.get(shot, palettes["wide"])
        vf = (
            "drawgrid=width=96:height=96:thickness=1:color=0x" + secondary + "@0.30,"
            "drawbox=x='mod(t*100\\,1280)':y=0:w=5:h=720:color=0x" + accent + "@0.70:t=fill,"
            "drawbox=x=0:y=70:w=1280:h=3:color=0x" + accent + "@0.65:t=fill,"
            "drawbox=x=0:y=647:w=1280:h=3:color=0x" + accent + "@0.65:t=fill,"
            "drawbox=x='mod(t*55\\,1500)-220':y=150:w=220:h=420:color=0x" + secondary + "@0.16:t=fill,"
            "drawbox=x=78:y=174:w=330:h=420:color=0x" + secondary + "@0.42:t=fill,"
            "drawbox=x=150:y=222:w=190:h=190:color=0x" + accent + "@0.95:t=fill,"
            "drawbox=x=118:y=398:w=254:h=170:color=0x" + secondary + "@0.95:t=fill,"
            "drawbox=x=192:y=286:w=22:h=22:color=0x07111f:t=fill,"
            "drawbox=x=274:y=286:w=22:h=22:color=0x07111f:t=fill,"
            "drawbox=x=222:y=348:w=70:h='8+10*abs(sin(t*8))':color=0x07111f:t=fill"
        )
        # Signatures graphiques distinctes pour reconnaître le casting.
        signatures = {
            "vm": ",drawbox=x=180:y=266:w=120:h=9:color=0x07111f:t=fill,drawbox=x=252:y=266:w=90:h=9:color=0x07111f:t=fill",
            "pablo": ",drawbox=x=174:y=278:w=58:h=48:color=0x07111f@0.95:t=5,drawbox=x=256:y=278:w=58:h=48:color=0x07111f@0.95:t=5,drawbox=x=232:y=296:w=24:h=6:color=0x07111f:t=fill",
            "black": ",drawbox=x=172:y=278:w=145:h=42:color=0x07111f@0.95:t=fill,drawbox=x=184:y=289:w=120:h=8:color=0x36c6d3@0.95:t=fill",
            "scorpion": ",drawbox=x=166:y=266:w=150:h=18:color=0x07111f@0.95:t=fill,drawbox=x=192:y=296:w=104:h=12:color=0xe5b34d@0.95:t=fill",
            "creatrice": ",drawbox=x=166:y=248:w=22:h=100:color=0x07111f@0.95:t=fill,drawbox=x=304:y=248:w=22:h=100:color=0x07111f@0.95:t=fill,drawbox=x=154:y=340:w=12:h=12:color=0x55d5c4:t=fill,drawbox=x=326:y=340:w=12:h=12:color=0x55d5c4:t=fill",
            "wide": "",
        }
        vf += signatures.get(shot, "")
        run([
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-f", "lavfi", "-i", f"color=c=0x{base}:s=1280x720:r=24:d=8",
            "-vf", vf, "-an", "-c:v", "libx264", "-preset", "ultrafast",
            "-crf", "25", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
            str(background)
        ])
        print(f"Décor animé prêt : {shot}", flush=True)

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
    print(f"Durée : {float(duration):.1f} secondes ; {len(clips)} répliques ; avatars cartoon géométriques avec bouche animée, sans lip-sync phonème.", flush=True)


if __name__ == "__main__":
    main()
