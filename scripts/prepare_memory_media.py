"""Prepare focused camera footage for strategies 5 and 6."""
from pathlib import Path
import os, json, subprocess, shutil
ROOT=Path(__file__).resolve().parents[1]
RAW=Path(os.environ.get('KLC_RECORDINGS',str(Path.home()/'Downloads/klc-robot-recordings')))
OUT=ROOT/'media'
FFMPEG=shutil.which('ffmpeg') or 'ffmpeg'
SDR='zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p'
COLOR=['-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709']
part1='exp 4, trial 2 part 1 - rounds 1-2.MOV'
part2='exp 4, trial 2 part 2 - round 3.MOV'
specs=[('claiming-motion',part1,20,85,2,40),('memory-round-1',part1,245,390,6,360),('memory-round-2',part1,1000,1210,6,1200),('memory-round-3',part2,98,124,1,110)]
manifest_path=OUT/'sources.json'
manifest=json.loads(manifest_path.read_text()) if manifest_path.exists() else []
names={name+'.mp4' for name,*_ in specs}
manifest=[m for m in manifest if m['file'] not in names]
for name,src,start,end,speed,still in specs:
 subprocess.run([FFMPEG,'-v','error','-y','-ss',str(start),'-t',str(end-start),'-i',str(RAW/src),'-an','-vf',f'setpts=(PTS-STARTPTS)/{speed},fps=30,scale=1280:-2,'+SDR,'-c:v','libx264','-preset','fast','-crf','24','-pix_fmt','yuv420p','-map_metadata','-1',*COLOR,'-movflags','+faststart',str(OUT/(name+'.mp4'))],check=True)
 subprocess.run([FFMPEG,'-v','error','-y','-ss',str(still),'-i',str(RAW/src),'-frames:v','1','-vf','scale=1280:-2,'+SDR,'-q:v','3',str(OUT/(name+'.jpg'))],check=True)
 manifest.append(dict(file=name+'.mp4',source=src,source_start=start,source_end=end,speed=speed,audio=False,crop=False,note='Exp 4, trial 2. Camera-left: Astra; camera-right: Claude. Chat excerpts are independently presented, not frame-synchronized.'))
 print(name+' ready',flush=True)
manifest_path.write_text(json.dumps(manifest,indent=2)+'\n')
