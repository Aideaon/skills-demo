"""Offline diagnostic: synthesized tone, moving image and staged graphics; not a real voice."""
from pathlib import Path
import argparse,math,json,wave,subprocess
import numpy as np
from PIL import Image,ImageDraw
p=Path(__file__).resolve().parents[1]/'examples/demo';p.mkdir(parents=True,exist_ok=True)
a=argparse.ArgumentParser();a.add_argument('--ffmpeg',required=True);args=a.parse_args()
with wave.open(str(p/'voice.wav'),'wb') as w:
 sr=24000;t=np.arange(7*sr)/sr;x=.06*np.sin(2*np.pi*220*t)*(np.sin(2*np.pi*2*t)>-.1);w.setparams((1,2,sr,0,'NONE','not compressed'));w.writeframes((x*32767).astype('<i2').tobytes())
f=p/'motion.mp4'
if not f.exists():
 proc=subprocess.Popen([args.ffmpeg,'-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','640x360','-r','30','-i','-','-an','-c:v','libx264','-pix_fmt','yuv420p',str(f)],stdin=subprocess.PIPE)
 for n in range(120):
  im=Image.new('RGB',(640,360),'#eee9ff');d=ImageDraw.Draw(im);d.rounded_rectangle((30+n*3,110,100+n*3,180),radius=20,fill='#6555d7');d.text((30,30),f'ME render verification / source frame {n}',fill='#18203b');proc.stdin.write(im.tobytes())
 proc.stdin.close();assert proc.wait()==0
c={'id':'demo','title':'制作流程演示','voice':'voice.wav','duration':8,'rate':1.06,'alignment':'diagnostic tone only; no spoken narration','videos':{'demo-motion':{'file':'motion.mp4','duration':4,'source':'locally generated diagnostic moving shape'}},'scenes':[{'id':'cover','start':0,'publisher':'觅跃科技','title':'让讲解带动画面','tagline':'本地渲染验证'},{'id':'story','start':1.5,'kicker':'01 / 制作流程','title':'按讲解，逐步展开','media':{'type':'video','name':'demo-motion'},'nodes':[{'label':'导入素材','icon':'document','at':1.5,'height':50,'y':300},{'label':'连续帧验收','icon':'check','at':3,'height':50,'y':360}]},{'id':'end','start':5.5}],'cues':[{'start':0,'end':1.5,'text':'让讲解带动画面'},{'start':1.5,'end':3,'text':'素材随时间推进'},{'start':3,'end':5.4,'text':'节点按阶段展开'},{'start':5.5,'end':6.4,'text':'FOLLOW ME'},{'start':6.4,'end':7,'text':'我们下期见'}],'chapters':[{'label':'素材','start':1.5,'end':3},{'label':'验收','start':3,'end':5.5}]}
(p/'project.json').write_text(json.dumps(c,ensure_ascii=False,indent=2))
