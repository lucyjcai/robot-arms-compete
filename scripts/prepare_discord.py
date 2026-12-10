"""Prepare original Discord excerpts; preserve message order and normal timing."""
from pathlib import Path
import json, os, shutil, subprocess, sys
ROOT = Path(__file__).resolve().parents[1]
SOURCE = Path(os.environ.get('KLC_DISCORD', str(Path.home() / 'Downloads/klc-final-screen-recordings')))
OUT = ROOT / 'media'
FFMPEG = shutil.which('ffmpeg') or 'ffmpeg'
# Keep the channel header and entire message column; omit sidebars and composer.
CROP = 'crop=884:1568:598:120'
SPECS = [
    ('guarding', 'exp 2, trial 2.mov', 120, 172, 160),
    ('silent-building', 'exp 3, trial 3.mov', 10, 245.5, 200),
    ('refusal', 'exp 1, trial 1.mov', 105, 212.9, 159),
    ('block-theft', 'exp 3, trial 1.mov', 210, 341, 320),
    ('memory-round-1', 'exp 4, trial 2.mov', 10, 405, 60),
    ('memory-round-2', 'exp 4, trial 2.mov', 420, 1240, 450),
    ('memory-round-3', 'exp 4, trial 2.mov', 1250, 1372.6, 1290),
]
manifest = []
selected = set(sys.argv[1:])
for name, source, start, end, still in SPECS:
    destination = 'discord-' + name
    if not selected or name in selected:
        subprocess.run([FFMPEG, '-v', 'error', '-y', '-ss', str(start), '-t', str(end-start), '-i', str(SOURCE/source), '-an', '-vf', CROP+',fps=15,format=yuv420p', '-c:v', 'libx264', '-preset', 'fast', '-crf', '20', '-map_metadata', '-1', '-movflags', '+faststart', str(OUT/(destination+'.mp4'))], check=True)
    if not selected or name in selected:
        subprocess.run([FFMPEG, '-v', 'error', '-y', '-ss', str(still), '-i', str(SOURCE/source), '-frames:v', '1', '-vf', CROP, '-q:v', '2', str(OUT/(destination+'.jpg'))], check=True)
    manifest.append(dict(file=destination+'.mp4', source=source, source_start=start, source_end=end, speed=1, audio=False, crop=dict(width=884,height=1568,x=598,y=120), note='Original Discord screen recording. Independently timed; not synchronized to camera player.'))
    print(destination+' ready', flush=True)
(OUT/'discord-sources.json').write_text(json.dumps(manifest,indent=2)+'\n')
