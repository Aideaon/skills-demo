#!/usr/bin/env python3
"""Validate portable resources and the approved default design contract; offline only."""
import argparse,hashlib,json,math,re
from pathlib import Path
from PIL import Image
import yaml
ROOT=Path(__file__).resolve().parents[1]
def contrast(a,b):
 def lum(c):
  v=[x/255 for x in c];v=[x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v];return sum(x*w for x,w in zip(v,[.2126,.7152,.0722]))
 x,y=sorted([lum(a),lum(b)]);return (y+.05)/(x+.05)
def validate(root=ROOT):
 root=Path(root).resolve();errors=[]
 try:
  entry=(root/'SKILL.md').read_text();meta=yaml.safe_load(entry.split('---',2)[1]) if entry.startswith('---\n') else {}
  if meta.get('name')!=root.name or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',meta.get('name','')):errors.append('Skill name must match its directory')
  if not isinstance(meta.get('description'),str) or not meta['description'].strip():errors.append('Description required')
  for doc in [root/'SKILL.md',*sorted((root/'references').glob('*.md'))]:
   for link in re.findall(r'\]\(([^)]+)\)',doc.read_text()):
    if link.startswith(('https://','http://','#')):continue
    target=(doc.parent/link.split('#',1)[0]).resolve()
    if not target.is_relative_to(root) or not target.is_file():errors.append('Broken reference: '+str(doc.relative_to(root))+' -> '+link)
  c=json.loads((root/'assets/brand.json').read_text());cv=c['canvas'];a=c['avatar'];cap=c['caption'];pal=c['palette'];head=c['brand_header']
  if c['background'].get('mode')!='broad_light_ribbons':errors.append('Default background uses broad light ribbons')
  if cap.get('label_visible') is not False or cap.get('label') or cap.get('label_placement')!='none' or cap.get('bubble_tail') is not True:errors.append('Caption needs a dialogue tail and no fixed presenter label')
  if c['voice'].get('preferred')!='project_approved':errors.append('Approved project voice takes priority')
  if c.get('typography',{}).get('family')!='MiSans':errors.append('Default typography is MiSans')
  if c['schema_version']!=2 or c['brand_name']!='觅跃科技':errors.append('Expected current brand schema v2')
  w,h=cv['logical_width'],cv['logical_height'];scale=cv['scale']
  if scale<=0 or not math.isclose(w*scale,cv['width'],abs_tol=.01) or not math.isclose(h*scale,cv['height'],abs_tol=.01):errors.append('Canvas scale mismatch')
  if cv['width']*16!=cv['height']*9 or cv['fps']<=0:errors.append('Expected 9:16 canvas with positive fps')
  def bounds(name,b):
   if len(b)!=4 or not(0<=b[0]<b[2]<=w and 0<=b[1]<b[3]<=h):errors.append(name+' outside canvas')
  for name,b in [('Avatar',a['box']),('Caption',cap['box']),('Brand',head['box']),('FOLLOW ME',head['follow_box'])]:bounds(name,b)
  ax0,ay0,ax1,ay1=a['box'];bx0,by0,bx1,by1=cap['box']
  if ax0<bx1 and ax1>bx0 and ay0<by1 and ay1>by0:errors.append('Avatar overlaps caption')
  if a['clip']!='none' or a['transparent'] is not True:errors.append('Default avatar must be transparent and uncircled')
  def asset(name):
   p=(root/'assets'/name).resolve()
   if not p.is_relative_to(root/'assets') or not p.is_file():raise ValueError('Invalid asset path: '+name)
   return p
  with Image.open(asset(a['path'])) as im:
   if list(im.size)!=a['source_size']:errors.append('Avatar source size mismatch')
   if im.mode!='RGBA' or im.getchannel('A').getextrema()!=(0,255):errors.append('Avatar requires real transparent and opaque pixels')
   x0,y0,x1,y1=a['crop']
   if not(0<=x0<x1<=im.width and 0<=y0<y1<=im.height):errors.append('Avatar source crop outside image')
  with Image.open(asset(head['logo_path'])) as im:
   if im.width<=0 or im.height<=0:errors.append('Invalid logo dimensions')
  if c['theme']!='light' or c['background']['grid'] is not False:errors.append('Approved defaults are light and grid-free')
  if not all(c['narrative'][k] is True for k in ['continuous_scenes','subtitle_timeline_independent','shared_html_video_timing']):errors.append('Narration, scene continuity and shared timing defaults required')
  if c['narrative']['cut_on']!='context_change':errors.append('Scene cuts must follow context changes')
  if not cap['auto_height'] or not cap['word_aware'] or cap['font_size']<16 or cap['line_height']<1.5:errors.append('Caption must be readable, word-aware and auto-height')
  minimum=cap['max_lines']*cap['font_size']*cap['line_height']+2*cap['padding_y']
  if minimum>by1-by0:errors.append('Caption reserve too short for configured maximum lines')
  if not c['audit']['required'] or c['audit']['auxiliary_min_font_size']<12:errors.append('UI audit and readable auxiliary text required')
  for key in ['ink','muted','accent']:
   if contrast(pal[key],pal['white'])<c['audit']['normal_text_min_contrast']:errors.append('Insufficient default text contrast: '+key)
  bg=c['background']
  if bg.get('ribbon_count')!=2 or bg.get('white_inner_streaks') is not False or bg.get('deterministic') is not True:errors.append('Background requires two deterministic colored ribbons without white inset')
  anchor=a.get('mouth_anchor_normalized',[])
  if len(anchor)!=2 or not all(isinstance(x,(int,float)) and math.isfinite(x) and 0<=x<=1 for x in anchor):errors.append('Mouth anchor must contain normalized coordinates')
  wave=cap.get('waveform',{})
  if wave.get('driver')!='voice_energy' or wave.get('pause_with_voice') is not True:errors.append('Waveform must follow voice energy and pause')
  if wave.get('placement')!='above_avatar' or wave.get('horizontal_alignment')!='avatar_center':errors.append('Waveform belongs above the avatar, not above the bubble')
  if cap.get('sentence_periods') is not False or cap.get('width_policy')!='independent_layout_probe_preserve_line_count' or cap.get('hide_invalid_measurement_cache') is not True:errors.append('Caption display and independent measurement defaults required')
  layout=c['layout'];wave_top=ay0-wave['gap_above_avatar']-wave['height']
  if not layout['main_bottom']<layout['caption_lane_top']<=min(wave_top,by0):errors.append('Main content, breathing space, waveform and captions have invalid order')
  if layout['caption_lane_top']-layout['main_bottom']<layout['minimum_visual_gap_reference']:errors.append('Insufficient configured main/caption breathing space')
  chapter=layout['chapter_progress'];bounds('Chapter progress',chapter['box'])
  if chapter.get('width_mode')!='edge_to_edge' or chapter['box'][0]!=0 or chapter['box'][2]!=w:errors.append('Default chapter track must span the full canvas width')
  if not math.isclose(h-chapter['box'][3],chapter.get('bottom',-1),abs_tol=.05):errors.append('Chapter bottom offset disagrees with its box')
  if chapter['box'][1]-by1+.05<chapter.get('caption_gap_reference',0):errors.append('Insufficient configured chapter/caption separation')
  if chapter['box'][1]<=max(ay1,by1) or chapter.get('body_only') is not True:errors.append('Chapters must follow the caption lane and be body-only')
  if c['packaging']['cover_presenter'].get('selection')!='theme_matched_pose_and_expression':errors.append('Cover presenter must match the topic')
  if cap.get('emphasis_font_size',0)<cap['font_size'] or cap.get('number_format')!='arabic':errors.append('Caption emphasis and numeric formatting required')
  packaging=c['packaging']
  if packaging.get('intro_mode')!='spoken_title_then_short_brand' or packaging.get('cta_caption_ownership')!='page_replaces_bubble':errors.append('Separate title voice and nonduplicating CTA required')
  if packaging['fixed_outro'].get('no_body_overlays') is not True:errors.append('Final brand card must be clean')
  asset(packaging['fixed_outro']['reference'])
  profiles=json.loads((root/'assets/content-profiles.json').read_text());ids=[p['id'] for p in profiles['profiles']]
  if len(ids)!=len(set(ids)) or profiles['default'] not in ids or not all(p.get('checklist') and p.get('visual_strategies') for p in profiles['profiles']):errors.append('Content profiles need unique identities, valid default and useful recipes')
  example=json.loads((root/'assets/gemini-4-argon.example.json').read_text())
  if example.get('example_only') is not True or example.get('content_type') not in ids:errors.append('Single-video settings must be explicitly example-only')
  for name,digest in json.loads((root/'assets/checksums.json').read_text()).items():
   if hashlib.sha256(asset(name).read_bytes()).hexdigest()!=digest:errors.append('Resource checksum mismatch: '+name)
 except (KeyError,ValueError,OSError,TypeError,IndexError,yaml.YAMLError) as e:errors.append(str(e))
 return errors
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--skill-root',type=Path,default=ROOT);args=p.parse_args();errors=validate(args.skill_root)
 print(json.dumps({'status':'fail' if errors else 'pass','errors':errors,'scope':'package/default contract; not rendered-video UI acceptance'},ensure_ascii=False,indent=2));raise SystemExit(bool(errors))
