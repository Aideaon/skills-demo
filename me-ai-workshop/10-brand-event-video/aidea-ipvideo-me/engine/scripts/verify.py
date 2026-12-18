from pathlib import Path
import argparse,json,subprocess,hashlib,math
import numpy as np
p=argparse.ArgumentParser();p.add_argument('project');p.add_argument('--ffmpeg',required=True);p.add_argument('--ffprobe',required=True);a=p.parse_args();root=Path(__file__).resolve().parents[1];cfg=json.loads(Path(a.project).read_text());folder=root/'public/projects'/cfg['id'];d=json.loads((folder/'timeline.json').read_text());video=root/'output'/f'{cfg["id"]}-final.mp4'
def run(args):return subprocess.check_output(args,stderr=subprocess.PIPE)
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
manifest=json.loads((folder/'manifest.json').read_text());assert all(sha(folder/f)==h for f,h in manifest.items()),'Render inputs changed'
reports=[]
for suffix in ['final','voice-only']:
 f=root/'output'/f'{cfg["id"]}-{suffix}.mp4';run([a.ffmpeg,'-v','error','-i',str(f),'-f','null','-']);meta=json.loads(run([a.ffprobe,'-v','error','-show_streams','-show_format','-of','json',str(f)]));v=next(s for s in meta['streams'] if s['codec_type']=='video');assert (v['width'],v['height'],v['avg_frame_rate'])==(1080,1920,'30/1');assert abs(float(meta['format']['duration'])-d['playbackDuration'])<.1
 def audio(f):return np.frombuffer(run([a.ffmpeg,'-v','error','-i',str(f),'-ar','24000','-ac','2','-f','f32le','-']),dtype='<f4')
 x,y=audio(f),audio(folder/(suffix+'.wav'));n=min(len(x),len(y));corr=float(np.corrcoef(x[:n],y[:n])[0,1]) if np.std(y)>1e-6 else None
 if corr is not None:assert corr>.99,'Audio/reference mismatch'
 assert float(np.max(np.abs(x)))<1,'Audio clipping'
 reports.append({'file':f.name,'sha256':sha(f),'fullDecode':True,'duration':float(meta['format']['duration']),'audioReferenceCorrelation':corr})
segments=[]
for i,s in enumerate(d['scenes']):
 if s.get('media',{}).get('type')!='video':continue
 start=s['start'];end=d['scenes'][i+1]['start'] if i+1<len(d['scenes']) else d['duration'];first=math.ceil((start+.3)*30/d['rate']);last=math.ceil(end*30/d['rate'])-1;name=s['media']['name']
 raw=run([a.ffmpeg,'-v','error','-i',str(video),'-vf',f'select=between(n\\,{first}\\,{last}),crop=952:536:64:447,scale=160:90','-fps_mode','passthrough','-pix_fmt','gray','-f','rawvideo','-']);actual=np.frombuffer(raw,dtype=np.uint8).reshape(-1,90,160).astype(float)
 raw=run([a.ffmpeg,'-v','error','-i',str(folder/'assets/official'/f'{name}.mp4'),'-vf','scale=160:90','-pix_fmt','gray','-f','rawvideo','-']);source=np.frombuffer(raw,dtype=np.uint8).reshape(-1,90,160).astype(float);candidates=[];nearest=[]
 for j,frame in enumerate(actual):
  n=first+j;idx=min(len(source)-2,max(0,math.floor((n/30*d['rate']-start+s['media'].get('offset',0))*30+1e-6)));lo=max(0,idx-5);hi=min(len(source),idx+6);errors=np.mean((source[lo:hi,5:-5,5:-5]-frame[5:-5,5:-5])**2,axis=(1,2));best=int(errors.argmin())+lo;nearest.append(best);ratio=float(errors[idx-lo]/max(errors.min(),.001))
  if abs(best-idx)>=2 and ratio>1.45:candidates.append({'outputFrame':n,'expected':idx,'nearest':best,'ratio':ratio})
 backwards=[first+j for j in range(1,len(nearest)) if nearest[j]<nearest[j-1]-2];segments.append({'name':name,'continuousFrames':len(actual),'candidates':candidates,'nearestBackwardsOver2Frames':backwards})
for i,s in enumerate(d['scenes']):
 t=s['start']+.5;run([a.ffmpeg,'-v','error','-ss',str(t/d['rate']),'-i',str(video),'-frames:v','1','-vf','scale=420:-2','-y',str(root/'output'/f'{cfg["id"]}-scene-{i}.png')])
q={'technicalPass':True,'mediaAutomatedPass':all(not s['candidates'] and not s['nearestBackwardsOver2Frames'] for s in segments),'deliverables':reports,'segments':segments,'humanVisualReview':'required; inspect encoded screenshots and candidate consecutive frames','fullHumanListening':'not performed','publication':'not performed','frozenInputs':True}
(root/'output'/f'{cfg["id"]}-qa.json').write_text(json.dumps(q,ensure_ascii=False,indent=2));print(json.dumps(q,ensure_ascii=False,indent=2))
if not q['mediaAutomatedPass']:raise SystemExit('Continuous-frame candidates require review; report retained, do not claim acceptance')
