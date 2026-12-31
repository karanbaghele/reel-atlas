"""Local helpers for saved reels. Run with Python 3 and a fresh output path."""
import sys, subprocess, re, csv, json, math
from pathlib import Path
from urllib.parse import urlparse,parse_qs,urlencode
cmd,*args=sys.argv[1:]
def timestamp(t):
 s,ms=divmod(round(t*1000),1000)
 m,s=divmod(s,60)
 return f'{m//60:02}:{m%60:02}:{s:02},{ms:03}'
if cmd=='drive':
 u=urlparse(args[0])
 m=re.fullmatch(r'/file/d/([a-zA-Z0-9_-]+)(?:/view)?/?',u.path)
 if not (m and u.scheme=='https' and u.hostname=='drive.google.com'):sys.exit('Expected a Drive file link')
 q=dict(export='download',id=m[1])
 if 'resourcekey' in parse_qs(u.query):q['resourcekey']=parse_qs(u.query)['resourcekey'][0]
 print('https://drive.google.com/uc?'+urlencode(q))
elif cmd=='proxy':
 src,dst=args
 subprocess.run(['ffmpeg','-v','error','-n','-i',str(Path(src).resolve(strict=True)),'-map','0:v:0','-map','0:a?','-vf',"scale='min(960,iw)':-2:force_original_aspect_ratio=decrease:force_divisible_by=2",'-c:v','libx264','-preset','veryfast','-crf','24','-c:a','aac',str(Path(dst).resolve())],check=True)
elif cmd=='cut':
 src,dst=args
 rows=json.loads(Path(src).read_text())
 lines=[];clock=last=0
 for i,x in enumerate(rows,1):
  a,b=float(x['in']),float(x['out'])
  if not (last<=a<b and math.isfinite(b)):sys.exit(f'Check row {i}')
  text=x['text'].strip()
  if not text:sys.exit(f'Check row {i}')
  last=b
  if x['keep'] is not True:continue
  end=clock+b-a
  lines.append((a,b,round(clock,3),round(end,3),text,x.get('cue','')))
  clock=end
 if not lines:sys.exit('No selections')
 p=Path(dst);p.mkdir()
 with (p/'cuts.csv').open('x',newline='') as f:
  writer=csv.writer(f);writer.writerow(['source_in','source_out','edit_in','edit_out','words','cue']);writer.writerows(lines)
 (p/'captions.srt').write_text(''.join(f'{i}\n{timestamp(a)} --> {timestamp(b)}\n{t}\n\n' for i,(_,__,a,b,t,_) in enumerate(lines,1)))
elif cmd=='find':
 for f in sorted((Path(args[0])/'References').rglob('*.md')):
  if args[1].casefold() in f.read_text().casefold():print(f)
else:sys.exit('Use drive URL | proxy INPUT OUTPUT.mp4 | cut SEGMENTS.json NEW_DIR | find ATLAS_DIR TERM')
