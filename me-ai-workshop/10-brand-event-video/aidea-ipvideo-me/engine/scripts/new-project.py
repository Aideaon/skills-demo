"""Initialize editable project data from approved text + existing audio. Timing is draft."""
import argparse,json,shutil,subprocess,re
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--id',required=True);p.add_argument('--title',required=True);p.add_argument('--script',type=Path,required=True);p.add_argument('--voice',type=Path,required=True);p.add_argument('--duration',type=float,required=True,help='Measured source voice seconds');p.add_argument('--rate',type=float,default=1);p.add_argument('--directory',type=Path,required=True);p.add_argument('--brand-name');p.add_argument('--logo',type=Path);p.add_argument('--slogan',default='');p.add_argument('--website',default='');p.add_argument('--accent',default='#3054a0');a=p.parse_args()
assert re.fullmatch('[a-z0-9][a-z0-9-]*',a.id);assert not a.directory.exists(),'Refusing to overwrite project';assert a.duration>4
lines=[s.strip() for s in re.split(r'[。！？\n]+',a.script.read_text()) if s.strip()];assert lines
# User-provided timing must be calibrated before final delivery, never called word-accurate.
total=sum(len(s) for s in lines);cues=[];at=0
for line in lines:
 end=at+a.duration*len(line)/total;cues.append({'start':round(at,3),'end':round(end,3),'text':line});at=end
cover=min(2,a.duration*.12);outro=a.duration
c={'id':a.id,'title':a.title,'voice':'voice'+a.voice.suffix,'rate':a.rate,'duration':a.duration+2.4,'alignment':'DRAFT text-weight timing; must calibrate against actual voice before final QA','cues':cues,'videos':{},'scenes':[{'id':'cover','start':0,'title':a.title,'publisher':a.brand_name or a.title},{'id':'story','start':cover,'title':a.title,'kicker':'01 / 正文','nodes':[{'label':'待编排的核心内容','detail':'请按口播替换分镜、图标和官方素材','at':cover}]},{'id':'end','start':outro}]}
a.directory.mkdir(parents=True)
c['brand']={'name':a.brand_name or a.title,'slogan':a.slogan,'website':a.website,'accent':a.accent}
if a.logo:
 c['brand']['logo']='logo'+a.logo.suffix.lower()
 shutil.copy2(a.logo,a.directory/c['brand']['logo'])
shutil.copy2(a.voice,a.directory/c['voice']);shutil.copy2(a.script,a.directory/'approved-script.txt');(a.directory/'project.json').write_text(json.dumps(c,ensure_ascii=False,indent=2));print(a.directory/'project.json');print('字幕当前为草稿；请逐段校准并编排场景/素材，不可直接宣布最终成片验收。')
