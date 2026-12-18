#!/usr/bin/env python3
"""Render current grid-free brand/caption layout; static preview, not animation or lip sync."""
import argparse,json,re
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
from validate import ROOT,validate
DEFAULT_TEXT='主体留在画面里，内容跟随讲解逐步展开。'
def wrap(text,font,width,draw):
 lines=['']
 for token in re.findall(r'[$¥￥€£]?[-+]?\d+(?:[.,]\d+)*(?:%|美元|小时|万\+?|亿\+?)?|[A-Za-z]+(?:[-\'][A-Za-z]+)*|\s+|.',text):
  if draw.textlength(token,font=font)>width:raise ValueError('A word exceeds caption width; adjust the text rather than splitting it')
  if lines[-1] and draw.textlength(lines[-1]+token,font=font)>width:lines.append('')
  lines[-1]+=token
 return [x.strip() for x in lines if x.strip()]
def render(font_path,output,root=ROOT,caption=DEFAULT_TEXT):
 root=Path(root).resolve();errors=validate(root)
 if errors:raise ValueError('; '.join(errors))
 c=json.loads((root/'assets/brand.json').read_text());cv=c['canvas'];a=c['avatar'];cap=c['caption'];head=c['brand_header'];pal=c['palette'];s=cv['scale']
 font=lambda size:ImageFont.truetype(str(font_path),round(size*s))
 coords=lambda v:tuple(round(x*s) for x in v)
 im=Image.new('RGBA',(cv['width'],cv['height']),tuple(pal['paper'])+(255,))
 # Static sample of the two broad ribbons; motion requires timeline preview.
 ribbons=Image.new('RGBA',im.size);rd=ImageDraw.Draw(ribbons)
 curves=[((390,-90),(230,160),(520,310),(375,820)),((-40,90),(150,300),(-180,490),(55,830))]
 for curve,color,width in zip(curves,c['background']['colors'],[92,72]):
  points=[]
  for n in range(161):
   t=n/160;u=1-t
   points.append(tuple(round((u**3*curve[0][k]+3*u*u*t*curve[1][k]+3*u*t*t*curve[2][k]+t**3*curve[3][k])*s) for k in [0,1]))
  rd.line(points,fill=tuple(color)+(110,),width=round(width*s),joint='curve')
 ribbons=ribbons.filter(ImageFilter.GaussianBlur(c['background']['feather_px']*s));im=Image.alpha_composite(im,ribbons);d=ImageDraw.Draw(im)
 x0,y0,x1,y1=head['box'];logo=Image.open(root/'assets'/head['logo_path']).convert('RGBA');logo.thumbnail((round((x1-x0)*s),round((y1-y0)*s)),Image.Resampling.LANCZOS);im.alpha_composite(logo,(round(x0*s),round(y0*s)))
 fx,fy,_,_=head['follow_box'];d.text(coords((fx,fy)),'FOLLOW',font=font(12),fill=tuple(pal['ink']));width=d.textlength('FOLLOW ',font=font(12));d.text((round(fx*s)+width,round(fy*s)),'ME',font=font(12),fill=tuple(pal['accent']))
 d.text(coords((27,102)),'连续场景 · 口播驱动',font=font(25),fill=tuple(pal['ink']))
 d.rounded_rectangle(coords((27,180,393,400)),radius=round(18*s),fill=tuple(pal['white']),outline=tuple(pal['line']),width=2)
 d.text(coords((45,203)),'保留关键主体',font=font(21),fill=tuple(pal['ink']))
 for n,t in enumerate(['按讲解补充信息','沿路径关联数据','聚焦当前分析步骤']):d.text(coords((45,260+n*40)),t,font=font(16),fill=tuple(pal['muted']))
 caption=re.sub(r'[.．]\s*$','',caption.replace('。','').replace('，','').replace(',','').replace('、',' '))
 bx0,min_top,bx1,bottom=cap['box'];text_font=font(cap['font_size']);lines=wrap(caption,text_font,(bx1-bx0-2*cap['padding_x'])*s,d)
 bx1=bx0+min(bx1-bx0,max(cap['min_width'],max(d.textlength(line,font=text_font) for line in lines)/s+2*cap['padding_x']))
 if len(lines)>cap['max_lines']:raise ValueError('Caption exceeds reserve; split narration cues rather than shrinking/cropping text')
 height=max(54,len(lines)*cap['font_size']*cap['line_height']+2*cap['padding_y']);top=bottom-height
 if top<min_top:raise ValueError('Caption reserve exceeded')
 d.rounded_rectangle(coords((bx0,top,bx1,bottom)),radius=round(16*s),fill=tuple(pal['white']),outline=tuple(pal['line']),width=2)
 ax0,ay0,ax1,ay1=a['box'];mouth=ay0+(ay1-ay0)*a['mouth_anchor_normalized'][1]
 tail_y=max(top+12,min(bottom-12,mouth))
 d.polygon(coords((bx0+1,tail_y-6,bx0-12,tail_y,bx0+1,tail_y+6)),fill=tuple(pal['white']))
 wave=cap['waveform'];base=ay0-wave['gap_above_avatar'];step=wave['width']/wave['bars'];wave_left=(ax0+ax1-wave['width'])/2
 for n in range(wave['bars']):
  bar_h=[3,6,10,12,8,5,3][n%7]
  d.rounded_rectangle(coords((wave_left+n*step,base-bar_h,wave_left+n*step+2,base)),radius=max(1,round(s)),fill=tuple(pal['accent']))
 for n,line in enumerate(lines):d.text(coords((bx0+cap['padding_x'],top+cap['padding_y']+n*cap['font_size']*cap['line_height'])),line,font=text_font,fill=tuple(pal['ink']),anchor='lt')
 ax0,ay0,ax1,ay1=a['box'];avatar=Image.open(root/'assets'/a['path']).convert('RGBA').crop(tuple(a['crop']));avatar=ImageOps.contain(avatar,(round((ax1-ax0)*s),round((ay1-ay0)*s)),Image.Resampling.LANCZOS);im.alpha_composite(avatar,(round(ax0*s),round(ay1*s)-avatar.height))
 chapter=c['layout']['chapter_progress'];px0,py0,px1,py1=chapter['box'];labels=['\u7247\u5934','\u8981\u70b9','\u6848\u4f8b','\u603b\u7ed3'];part=(px1-px0)/len(labels)
 for n,label in enumerate(labels):
  left=px0+n*part;right=px0+(n+1)*part;d.text(coords(((left+right)/2,py0)),label,font=font(chapter['font_size']),fill=tuple(pal['accent'] if n==0 else pal['muted']),anchor='mt')
  d.rounded_rectangle(coords((left,py1-3,right-(3 if n<len(labels)-1 else 0),py1)),radius=max(1,round(s)),fill=tuple(pal['accent'] if n==0 else pal['line']))
 output=Path(output);output.parent.mkdir(parents=True,exist_ok=True);im.convert('RGB').save(output);return output
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--font',type=Path,required=True);p.add_argument('--output',type=Path,required=True);p.add_argument('--skill-root',type=Path,default=ROOT);p.add_argument('--caption',default=DEFAULT_TEXT);args=p.parse_args()
 try:print(render(args.font,args.output,args.skill_root,args.caption))
 except (ValueError,OSError) as e:p.exit(2,str(e)+'\n')
