'use strict';
const config=window.project;
const canvas=document.querySelector('canvas');
const context=canvas.getContext('2d',{alpha:false});
const stills=new Map();
const scale=config.height/900;
const W=config.width/scale;
const H=900;
const brand=config.brand||{};
const ink=brand.ink||'#211d36';
const accent=brand.accent||'#5842ab';
const bright=brand.background||'#f4f1ff';
const inset=Math.max(45,W*.055);
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches && !location.search.includes('render');
let revision=0;
function image(src,persist){
  if(stills.has(src)) return stills.get(src);
  const img=new Image();
  img.src=src;
  const ready=img.decode().then(()=>img);
  if(persist) stills.set(src,ready);
  return ready;
}
function text(value,x,y,size,{color=ink,weight=700,align='left',limit=W-inset*2}={}){
  if(!value) return;
  context.font=weight+' '+size+'px system-ui, sans-serif';
  context.textAlign=align;
  context.fillStyle=color;
  if(context.measureText(value).width>limit)
    throw new Error('文字超出安全区，请重新分行：'+value);
  context.fillText(value,x,y);
}
function box(x,y,w,h,r,fill){
  context.beginPath();context.roundRect(x,y,w,h,r);context.fillStyle=fill;context.fill();
}
function picture(img,x,y,w,h){
  const s=Math.min(w/img.naturalWidth,h/img.naturalHeight);
  const iw=img.naturalWidth*s, ih=img.naturalHeight*s;
  context.drawImage(img,x+(w-iw)/2,y+(h-ih)/2,iw,ih);
}
function draw(frame,scene,media,logo){
  context.setTransform(scale,0,0,scale,0,0);
  const wash=context.createLinearGradient(0,0,W,H);
  wash.addColorStop(0,bright);wash.addColorStop(1,'#e8e4f7');
  context.fillStyle=wash;context.fillRect(0,0,W,H);
  const p=reduce?1:Math.min(1,(frame-scene.start+1)/(config.fps*.45));
  const custom=window.drawConferenceScene?.({context,config,scene,frame,media,logo,width:W,height:H,text,box,picture});
  if(!custom){
    if(scene.layout==='close'){
      if(logo) picture(logo,W/2-inset*3,190,inset*6,220);
      else text(brand.name||config.title,W/2,387,73,{align:'center'});
      text(scene.title,W/2,512,54,{align:'center',color:accent});
    }else{
      text(scene.kicker,inset,127,28,{color:accent});
      text(scene.title,inset,213,55);
      if(scene.layout==='showcase' && media){
        box(inset,258,W-inset*2,445,23,'#fff');
        picture(media,inset+12,270,W-inset*2-24,421);
      }else if(scene.items?.length){
        const gap=28, width=(W-inset*2-gap*(scene.items.length-1))/scene.items.length;
        scene.items.forEach((item,i)=>{
          const x=inset+i*(width+gap), y=300+(1-p)*22*(i+1);
          box(x,y,width,244,24,'#fff');
          text(item.title,x+28,y+87,38,{color:accent,limit:width-56});
          text(item.detail,x+28,y+152,26,{weight:500,limit:width-56});
        });
      }else{
        text(scene.detail,inset,380,36,{weight:500});
      }
      if(scene.layout==='showcase') text(scene.detail,inset,745,27,{weight:500});
    }
  }
  const cue=config.captions.find(c=>frame>=c.start&&frame<c.end);
  if(cue){
    box(inset,776,W-inset*2,94,13,'#fff');
    text(cue.primary,W/2,cue.secondary?813:834,32,{align:'center',limit:W-inset*2-40});
    text(cue.secondary,W/2,850,28,{align:'center',weight:500,limit:W-inset*2-40});
  }
}
async function paint(frame,capture=false){
  const token=++revision;
  const scene=config.scenes.findLast(s=>s.start<=frame);
  const info=scene.media;
  const src=info?.type==='video'?info.folder+'/'+String(frame-scene.start).padStart(6,'0')+'.jpg':info?.file;
  const [media,logo]=await Promise.all([src?image(src,info.type!=='video'):null,config.logo?image(config.logo,true):null]);
  if(token!==revision) return;
  draw(frame,scene,media,logo);
  return capture?canvas.toDataURL('image/jpeg',.95):undefined;
}
window.drawFrame=frame=>paint(frame,true);
if(!location.search.includes('render')){
  const audio=config.audio?new Audio(config.audio):null;
  const seek=Number(new URLSearchParams(location.search).get('t'))||0;
  let cursor=Math.max(0,Math.min(config.frames-1,Math.floor(seek*config.fps)));
  let playing=false, wall=0;
  const time=()=>audio?audio.currentTime:(performance.now()-wall)/1000;
  function failure(err){playing=false;canvas.setAttribute('aria-pressed','false');throw err}
  let pending=0;
  let playback=0;
  async function cycle(id){
    if(!playing||id!==playback) return;
    const frame=Math.min(config.frames-1,Math.floor(time()*config.fps));
    if(frame!==cursor){cursor=frame;await paint(cursor)}
    if(!playing||id!==playback) return;
    if(time()>=config.frames/config.fps || audio?.ended){
      playing=false;
      canvas.setAttribute('aria-pressed','false');
    }else pending=requestAnimationFrame(()=>cycle(id).catch(failure));
  }
  async function toggle(){
    if(playing){
      playing=false;playback++;cancelAnimationFrame(pending);audio?.pause();
      canvas.setAttribute('aria-pressed','false');return;
    }
    if(cursor>=config.frames-1) cursor=0;
    if(audio){audio.currentTime=cursor/config.fps;await audio.play()}
    else wall=performance.now()-cursor*1000/config.fps;
    playing=true;
    canvas.setAttribute('aria-pressed','true');
    await cycle(++playback);
  }
  canvas.onclick=()=>toggle().catch(failure);
  canvas.onkeydown=e=>{if(e.key===' '||e.key==='Enter'){e.preventDefault();toggle().catch(failure)}};
  paint(cursor).catch(failure);
}
