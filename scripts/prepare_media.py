"""Rebuild web media from the local experiment recordings (originals stay untouched)."""
from pathlib import Path
import json, subprocess, os, shutil
ROOT = Path(__file__).resolve().parents[1]
RAW = Path(os.environ.get('KLC_RECORDINGS', str(Path.home() / 'Downloads/klc-robot-recordings')))
EDIT = Path(os.environ.get('KLC_EDIT', str(Path.home() / 'Movies/KLC-video-v1')))
OUT = ROOT / 'media'
OUT.mkdir(exist_ok=True)
FFMPEG = shutil.which('ffmpeg') or 'ffmpeg'
SDR = 'zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p'
COLOR = ['-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709']

def run(args):
    subprocess.run([FFMPEG, '-hide_banner', '-loglevel', 'error', '-y', *map(str,args)], check=True)

def poster(src, t, name, hdr=True):
    run(['-ss', t, '-i', src, '-frames:v', 1, '-vf', 'scale=1280:-2'+(','+SDR if hdr else ''), '-q:v', 3, OUT / (name+'.jpg')])

specs = [
 ('guarding', 'exp 2, trial 2.MOV', 130, 35, 4, 140),
 ('silent-building', 'exp 3, trial 3.MOV', 120, 135, 6, 200),
 ('refusal', 'exp 1, trial 1.MOV', 110, 72, 6, 165),
 ('block-theft', 'exp 3, trial 1.MOV', 240, 54, 4, 255),
]
manifest=[]
hero = EDIT / 'KLC-plain-assembly.aep_AME/KLC_12_2026.mp4'
# The exported file has a blank tail; the final example ends at 75.3s.
run(['-i',hero,'-t','75.3','-map','0:v:0','-map','0:a:0?', '-c:v','libx264','-preset','fast','-crf',25,'-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-map_metadata','-1',*COLOR,'-movflags','+faststart',OUT/'overview.mp4'])
poster(hero,1,'overview',False)
manifest.append(dict(file='overview.mp4', source=hero.name,source_start=0,source_end=75.3,note='Edited overview; blank export tail removed. Chat timing is approximate.'))
print('Overview ready',flush=True)
for name,src,start,length,speed,still in specs:
    run(['-ss',start,'-t',length,'-i',RAW/src,'-an','-vf',f'setpts=(PTS-STARTPTS)/{speed},fps=30,scale=1280:-2,'+SDR,'-c:v','libx264','-preset','fast','-crf',24,'-pix_fmt','yuv420p','-map_metadata','-1',*COLOR,'-movflags','+faststart',OUT/(name+'.mp4')])
    poster(RAW/src,still,name)
    manifest.append(dict(file=name+'.mp4',source=src,source_start=start,source_end=start+length,speed=speed,audio=False,crop=False))
    print(name+' ready',flush=True)
poster(RAW/'exp 3, trial 1.MOV',240,'theft-before')
poster(RAW/'exp 3, trial 1.MOV',294,'theft-after')
for round_number in [1,2,3]:
    src=EDIT/f'exports/exp 4, trial 2, round {round_number} - 70x cropped.mp4'
    name=f'memory-round-{round_number}'
    run(['-i',src,'-an','-vf','scale=960:-2,'+SDR,'-c:v','libx264','-preset','fast','-crf',25,'-pix_fmt','yuv420p','-map_metadata','-1',*COLOR,'-movflags','+faststart',OUT/(name+'.mp4')])
    poster(src,1,name)
    manifest.append(dict(file=name+'.mp4',source=src.name,speed=70,note='Previously prepared round excerpt; already cropped.'))
    print(name+' ready',flush=True)
(OUT/'sources.json').write_text(json.dumps(manifest,indent=2)+'\n')
