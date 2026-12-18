"""Build the same approved brand HTML from a portable project, no paid calls."""
import argparse,json,hashlib,math,re,shutil,subprocess,wave
from pathlib import Path
from html import escape
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
def run(a,**kw):return subprocess.run(a,check=True,**kw)
def build(project,ffmpeg,ffprobe):
 project=Path(project).resolve();p=project.parent;c=json.loads(project.read_text());slug=c['id'];assert re.fullmatch(r'[a-z0-9][a-z0-9-]*',slug)
 rate=float(c.get('rate',1));assert .5<=rate<=2
 def local(name):
  f=(p/name).resolve();assert f.is_relative_to(p) and f.is_file(),f'Missing/outside project: {name}';return f
 out=ROOT/'public/projects'/slug;out.mkdir(parents=True,exist_ok=True);shutil.copytree(ROOT/'assets',out/'assets',dirs_exist_ok=True,ignore=shutil.ignore_patterns('me-logo-alpha.svg'))
 voice=local(c['voice']);run([ffmpeg,'-v','error','-i',str(voice),'-ar','24000','-ac','1','-c:a','pcm_s16le','-y',str(out/'narration-original.wav')])
 with wave.open(str(out/'narration-original.wav')) as w:v=np.frombuffer(w.readframes(w.getnframes()),dtype='<i2')/32768
 vd=len(v)/24000;duration=float(c.get('duration',vd+2.4));assert duration>=vd and duration>2
 scenes=c['scenes'];assert scenes[0]['id']=='cover' and scenes[0]['start']==0 and scenes[-1]['id']=='end';assert all(a['start']<b['start'] for a,b in zip(scenes,scenes[1:]));assert scenes[-1]['start']<duration
 d=json.loads((ROOT/'templates/brand-runtime.json').read_text());d['presenter']['actions']=[{'start':s['start'],'pose':'explain','expression':'curious'} for s in scenes]
 # Project identity is independent of the presenter artwork.
 brand=c.get('brand') or {}
 name=(brand.get('name') or scenes[0].get('publisher') or '').strip()
 if name in ('觅跃科技','MEET EXPERIENCE') and not brand.get('name'):
  name=''
 if not name:
  name=c['title'].strip()
 if not name:
  raise ValueError('Provide brand.name or a project title')
 scenes[0]['publisher']=name
 color=brand.get('accent') or '#3054a0'
 if not re.fullmatch('#[0-9a-fA-F]{6}',color):
  raise ValueError('brand.accent must be #RRGGBB')
 house_project=bool(brand.get('name')) and name.lower() in ('觅跃科技','meet experience','觅跃科技 meet experience')
 logo=''
 if brand.get('logo'):
  src=local(brand['logo'])
  if src.suffix.lower() not in ('.png','.jpg','.jpeg','.webp','.svg'):
   raise ValueError('Unsupported brand logo format')
  logo='assets/customer-logo'+src.suffix.lower()
  if not house_project:
   for house in [ROOT/'assets/me-logo-alpha.svg',*list((ROOT.parent/'assets').glob('me-logo*'))]:
    if house.is_file() and src.read_bytes()==house.read_bytes():
     raise ValueError('House logo cannot be used as the customer logo')
  shutil.copy2(src,out/logo)
 d['brand']={'name':name,'logo':logo,'accent':color}
 cues=[]
 for i,item in enumerate(c['cues']):
  assert 0<=item['start']<item['end']<=duration and len(item['text'])<=100
  cues.append({**item,'displayText':item.get('displayText',item['text'].replace('。','').replace('，','').replace(',','').replace('、',' ')),'focusIndex':i,'alignment':c.get('alignment','user supplied timing')})
 for a,b in zip(cues,cues[1:]):assert a['end']<=b['start']+.001,'Overlapping captions'
 rates={};counts={};media_sources={}
 for name,m in c.get('videos',{}).items():
  assert re.fullmatch(r'[a-z0-9-]+',name);src=local(m['file']);target=out/'assets/official'/f'{name}.mp4';target.parent.mkdir(exist_ok=True)
  run([ffmpeg,'-v','error','-ss',str(m.get('in',0)),'-i',str(src),'-t',str(m['duration']),'-an','-vf','scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2,fps=30,setpts=PTS-STARTPTS','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-y',str(target)])
  q=json.loads(subprocess.check_output([ffprobe,'-v','error','-count_frames','-select_streams','v:0','-show_entries','stream=nb_read_frames','-of','json',str(target)]));counts[name]=int(q['streams'][0]['nb_read_frames']);rates[name]=30
  frames=out/'assets/official/frames'/name;shutil.rmtree(frames,ignore_errors=True);frames.mkdir(parents=True);run([ffmpeg,'-v','error','-i',str(target),'-q:v','2','-pix_fmt','yuvj444p','-start_number','0',str(frames/'%05d.jpg')]);media_sources[name]={'input':m['file'],'source':m.get('source','user-provided'),'inputSHA256':hashlib.sha256(src.read_bytes()).hexdigest(),'in':m.get('in',0),'duration':m['duration'],'proxyFrames':counts[name]}
 for s in scenes:
  for n in s.get('nodes',[]):assert len(n['label'])<=16 and len(n.get('detail',''))<=35,'Shorten graphic labels'
  m=s.get('media')
  if m and m['type']=='image':
   src=local(m['file']);dst=out/'assets/project'/src.name;dst.parent.mkdir(exist_ok=True);shutil.copy2(src,dst);m['src']='assets/project/'+src.name
  if m and m['type']=='video':
   assert m['name'] in counts
   end=next((z['start'] for z in scenes if z['start']>s['start']),duration)
   assert counts[m['name']]/30>=end-s['start']-.06,'Video shorter than scene; set explicit source/scene edit'
 d.update(title=c['title'],duration=duration,voiceDuration=vd,rate=rate,musicPlaybackRate=rate,fps=30,durationInFrames=math.ceil(duration/rate*30),playbackDuration=math.ceil(duration/rate*30)/30,voiceFile='narration-original.wav',musicFile='music.wav',effectsFile=None,scenes=scenes,cues=cues,coverDuration=scenes[1]['start'],openingLead=0,brandLines=True,outroStart=scenes[-1]['start'],outroFollowStart=scenes[-1]['start'],outroFarewellStart=scenes[-1]['start']+.6,outroTransitionStart=scenes[-1]["start"],finalBrandStart=scenes[-1]["start"],energy=[round(float(np.sqrt(np.mean(v[i:i+480]**2))),4) for i in range(0,len(v),480)],mediaFrameRates=rates,mediaFrameCounts=counts,captionFocusOverrides={},chapters=c.get('chapters',[]))
 # Exact render receives source seconds. Playback remains governed by approved source audio.
 html=(ROOT/'templates/editorial.html').read_text();html=html.replace('time:e.data.time','time:e.data.time')
 html=html.replace('renderEditorialFrame(e.data.time)','renderEditorialFrame(e.data.time*(DATA.rate||1))')
 js=(local(c['sceneModule']).read_text() if c.get('sceneModule') else (ROOT/'templates/generic-scenes.js').read_text());html=html.replace('__SCENE_FUNCTIONS__',js);html=html.replace('music.volume=.75;', 'music.volume='+str(float(c.get('musicVolume',.12)))+';')
 html=html.replace("return s.id==='swarm'?(u<6?u:u<11?u-6:u-11):u;","return s.media?.type==='video'?u+(s.media.offset||0):s.id==='swarm'?(u<6?u:u<11?u-6:u-11):u;")
 mark=('<img src="'+logo+'" alt="'+escape(name)+'">' if logo else '<span>'+escape(name)+'</span>')
 lines=[escape(brand[k].strip()) for k in ('slogan','website') if brand.get(k,'').strip()]
 # Keep the original artwork untouched. Tint only template decorations.
 rgb=bytes.fromhex(color[1:])
 def tint(amount):
  return '#'+bytes(round(255+(x-255)*amount) for x in rgb).hex()
 for original,amount in [('#b19bff',.46),('#c8b8ff',.31),('#89d9f0',.17),('#e8ddff',.12),('#eafcfd',.05)]:
  html=html.replace(original,tint(amount))
 html=re.sub(r'(?i)#(?:5141b9|6555d7|6254b5|6555d6|604cc8|6048ce)\b',color,html)
 html=html.replace('__CUSTOMER_MARK__',mark).replace('__CUSTOMER_LINES__','<br>'.join(lines)).replace('__VIDEO_TITLE__',escape(c['title']))
 if not house_project:
  audit=html+json.dumps([scenes,cues,brand],ensure_ascii=False)
  if re.search(r'觅跃科技|meet\s+experience|me-logo-alpha|follow\s*(?:<b>)?me\b|让\s*(?:<b>)?AI(?:</b>)?\s*走进真实业务',audit,re.I):
   raise ValueError('Unexpected house branding in customer project. Review scene module, captions and brand settings.')
 d['renderRevision']=hashlib.sha256((html+json.dumps(d,sort_keys=True)).encode()).hexdigest()[:12];html=html.replace('__PROJECT_DATA__',json.dumps(d,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c'))
 (out/'opening-video.html').write_text(html);(out/'timeline.json').write_text(json.dumps(d,ensure_ascii=False,indent=2));(out/'media-provenance.json').write_text(json.dumps(media_sources,ensure_ascii=False,indent=2))
 # Music absent means intentional silence, not missing/failed media.
 if c.get('music'):run([ffmpeg,'-v','error','-i',str(local(c['music'])),'-t',str(duration),'-ar','24000','-ac','2','-y',str(out/'music.wav')])
 else:
  with wave.open(str(out/'music.wav'),'wb') as w:w.setparams((2,2,24000,0,'NONE','not compressed'));w.writeframes(bytes(math.ceil(duration*24000)*4))
 for suffix in ['final','voice-only']:
  args=[ffmpeg,'-v','error','-i',str(out/'narration-original.wav')]
  if suffix=='final' and c.get('music'):
   args+=['-i',str(out/'music.wav'),'-filter_complex',f'[0:a]volume=0.88,pan=stereo|c0=0.707*c0|c1=0.707*c0[v];[1:a]volume={float(c.get("musicVolume",.12))}[m];[v][m]amix=inputs=2:duration=longest:normalize=0,atempo={rate},apad=whole_dur={d["playbackDuration"]}[a]','-map','[a]']
  else:args+=['-af',f'volume=0.88,atempo={rate},apad=whole_dur={d["playbackDuration"]}']
  run(args+['-t',str(d['playbackDuration']),'-ar','24000','-ac','2','-y',str(out/f'{suffix}.wav')])
 # Input manifest prevents async mutation while rendering.
 files=[f for f in out.rglob('*') if f.is_file() and f.name!='manifest.json'];(out/'manifest.json').write_text(json.dumps({str(f.relative_to(out)):hashlib.sha256(f.read_bytes()).hexdigest() for f in files},indent=2))
 print(json.dumps({'project':slug,'revision':d['renderRevision'],'frames':d['durationInFrames'],'output':str(out)},ensure_ascii=False));return out,d
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('project');a.add_argument('--ffmpeg',required=True);a.add_argument('--ffprobe',required=True);o=a.parse_args();build(o.project,o.ffmpeg,o.ffprobe)
