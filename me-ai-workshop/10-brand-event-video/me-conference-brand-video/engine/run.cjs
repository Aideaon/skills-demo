'use strict';
const fs = require('node:fs');
const path = require('node:path');
const os = require('node:os');
const {pathToFileURL} = require('node:url');
const {spawn, spawnSync} = require('node:child_process');
const {once} = require('node:events');
const assert = require('node:assert/strict');
const engine = __dirname;
const cache = path.join(os.homedir(),'.cache','me-video-skill-engine');
const version = '1.62.1';
const chrome = process.env.CHROME_PATH || ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','/usr/bin/google-chrome','/usr/bin/chromium',path.join(process.env.PROGRAMFILES || 'C:\\Program Files','Google','Chrome','Application','chrome.exe')].find(p=>fs.existsSync(p));
function shell(cmd,args,quiet=false) {
  const result=spawnSync(cmd,args,{encoding:'utf8',stdio:quiet?['ignore','pipe','pipe']:'inherit'});
  if(result.error || result.status!==0) throw new Error([cmd,result.error?.message,result.stderr || '命令失败'].filter(Boolean).join(' '));
  return result.stdout;
}
function playwright(setup=false) {
  const cachePackage=path.join(cache,'node_modules/playwright-core');
  let resolved;
  try {resolved=path.dirname(require.resolve('playwright-core/package.json'));}
  catch {try {resolved=path.dirname(require.resolve('playwright-core'));} catch {}}
  const options=[process.env.ME_PLAYWRIGHT,cachePackage,resolved].filter(Boolean);
  let found=options.find(p=>fs.existsSync(path.join(p,'package.json')));
  if(!found && setup) {
    fs.mkdirSync(cache,{recursive:true});
    shell('npm',['install','--prefix',cache,'--no-save','--no-package-lock','playwright-core@'+version]);
    found=cachePackage;
  }
  if(!found) throw new Error('运行 node run.cjs doctor --setup 安装浏览器依赖');
  const driver=require(found);
  if(!chrome && !fs.existsSync(driver.chromium.executablePath()) && setup)
    shell(process.execPath,[path.join(found,'cli.js'),'install','chromium']);
  return driver;
}
async function openBrowser(setup=false) {
  const {chromium}=playwright(setup);
  return chromium.launch({executablePath:chrome, args:['--allow-file-access-from-files']});
}
function projectFile(root,relative) {
  assert.equal(typeof relative,'string');
  assert(!path.isAbsolute(relative), '素材使用项目内相对路径');
  const source=fs.realpathSync(path.resolve(root,relative));
  assert(source.startsWith(root+path.sep) && fs.statSync(source).isFile(),'素材必须位于项目目录内');
  return source;
}
function probe(file) {
  return JSON.parse(shell('ffprobe',['-v','error','-show_streams','-show_format','-of','json',file],true));
}
function load(file) {
  const root=fs.realpathSync(path.dirname(file));
  const data=JSON.parse(fs.readFileSync(file,'utf8'));
  assert(/^[a-z0-9][a-z0-9-]*$/.test(data.id),'项目 ID 使用小写字母、数字和连字符');
  assert(Number.isInteger(data.width)&&data.width>=320&&data.width%2===0);
  assert(Number.isInteger(data.height)&&data.height>=180&&data.height%2===0);
  assert(Number.isInteger(data.fps)&&data.fps>0&&data.fps<=60);
  assert(Number.isInteger(data.frames)&&data.frames>1);
  assert(Array.isArray(data.scenes)&&data.scenes.length&&data.scenes[0].start===0);
  assert(Array.isArray(data.captions));
  const boundary=(frame)=>Number.isInteger(frame)&&frame>=0&&frame<=data.frames;
  for(const [i,s] of data.scenes.entries())
    assert(boundary(s.start)&&s.start<data.frames&&(!i||s.start>data.scenes[i-1].start),'镜头按整数帧递增');
  for(const [i,c] of data.captions.entries())
    assert(boundary(c.start)&&boundary(c.end)&&c.start<c.end&&(!i||c.start>=data.captions[i-1].end),'字幕不可重叠');
  return {root,data};
}
function build(file) {
  const {root,data}=load(file);
  const parent=path.join(root,'build');
  fs.mkdirSync(parent,{recursive:true});
  const out=path.join(parent,data.id);
  assert(!fs.existsSync(out),'构建目录已存在。新版本请更换项目配置的 id');
  const tmp=fs.mkdtempSync(path.join(parent,'.staging-'));
  try {
    const copy=(relative,label)=>{
      const source=projectFile(root,relative);
      const simple=label+path.extname(source).toLowerCase();
      fs.copyFileSync(source,path.join(tmp,simple));
      return simple;
    };
    if(data.audio){
      const source=projectFile(root,data.audio);
      const audio=probe(source);
      assert(audio.streams.some(s=>s.codec_type==='audio')&&Number(audio.format.duration)<=data.frames/data.fps+.05,'混音必须在成片时长内');
      data.audio='mix.wav';
      shell('ffmpeg',['-v','error','-i',source,'-map','0:a:0','-af','apad','-t',String(data.frames/data.fps),'-ar','48000','-ac','2',path.join(tmp,data.audio)]);
    }
    if(data.logo) data.logo=copy(data.logo,'logo');
    if(data.sceneModule) data.sceneModule=copy(data.sceneModule,'project-scenes');
    for(const [i,s] of data.scenes.entries()){
      if(!s.media) continue;
      if(s.media.type==='image'){
        s.media.file=copy(s.media.file,'image-'+i);continue;
      }
      assert.equal(s.media.type,'video');
      const clip=projectFile(root,s.media.file);
      const frames=(data.scenes[i+1]?.start??data.frames)-s.start;
      const offset=s.media.in??0;
      assert(Number.isFinite(offset)&&offset>=0&&offset+frames/data.fps<=Number(probe(clip).format.duration)+.001,'视频片段短于镜头时长');
      const folder='video-'+i;
      fs.mkdirSync(path.join(tmp,folder));
      shell('ffmpeg',['-v','error','-ss',String(offset),'-i',clip,'-vf','fps='+data.fps+',scale='+data.width+':'+data.height+':force_original_aspect_ratio=decrease','-frames:v',String(frames),'-threads','1','-q:v','3','-start_number','0',path.join(tmp,folder,'%06d.jpg')]);
      assert.equal(fs.readdirSync(path.join(tmp,folder)).length,frames,'预解码帧不足');
      s.media={type:'video',folder};
    }
    const config=JSON.stringify(data).replace(/</g,'\\u003c');
    const custom=data.sceneModule?'<script src="'+data.sceneModule+'"></script>':'';
    fs.writeFileSync(path.join(tmp,'preview.html'),`<!doctype html><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>视频预览</title><style>body{margin:0;background:#17162a;display:grid;min-height:100vh;place-items:center}canvas{width:min(100vw,${data.width}px);height:auto;display:block}canvas:focus-visible{outline:3px solid #a591f0;outline-offset:-3px}</style><canvas width="${data.width}" height="${data.height}" tabindex="0" role="button" aria-label="播放或暂停" aria-pressed="false"></canvas><script>window.project=${config}</script>${custom}<script src="preview.js"></script>`);
    fs.copyFileSync(path.join(engine,'preview.js'),path.join(tmp,'preview.js'));
    const stamp=f=>{const ms=Math.round(f*1000/data.fps);return new Date(ms).toISOString().slice(11,23).replace('.',',')};
    fs.writeFileSync(path.join(tmp,'captions.srt'),data.captions.map((c,i)=>[i+1,stamp(c.start)+' --> '+stamp(c.end),c.primary,c.secondary].filter(Boolean).join('\n')).join('\n\n'));
    fs.renameSync(tmp,out);
    return out;
  } finally {fs.rmSync(tmp,{recursive:true,force:true})}
}
async function render(file) {
  const {data}=load(file);
  const out=build(file);
  const browser=await openBrowser();
  const mp4=path.join(out,data.id+'.mp4');
  let encoder;
  try {
    const page=await browser.newPage({viewport:{width:data.width,height:data.height}});
    const errors=[];page.on('pageerror',error=>errors.push(error.message));
    await page.goto(pathToFileURL(path.join(out,'preview.html')).href+'?render');
    await page.evaluate(()=>window.drawFrame(0));
    const hasAudio=fs.existsSync(path.join(out,'mix.wav'));
    encoder=spawn('ffmpeg',['-v','error','-f','image2pipe','-framerate',String(data.fps),'-vcodec','mjpeg','-i','pipe:0',...(hasAudio?['-i',path.join(out,'mix.wav'),'-c:a','aac','-b:a','192k']:['-an']),'-c:v','libx264','-threads','4','-pix_fmt','yuv420p','-movflags','+faststart',mp4],{stdio:['pipe','inherit','inherit']});
    encoder.stdin.on('error',()=>{});
    const closed=once(encoder,'close');
    for(let start=0;start<data.frames;start+=12){
      const batch=await page.evaluate(async ([first,last])=>{
        const result=[];
        for(let i=first;i<last;i++) result.push(await window.drawFrame(i));
        return result;
      },[start,Math.min(start+12,data.frames)]);
      for(const image of batch) await new Promise((resolve,reject)=>encoder.stdin.write(Buffer.from(image.split(',')[1],'base64'),err=>err?reject(err):resolve()));
    }
    encoder.stdin.end();
    assert.equal((await closed)[0],0);
    assert.deepEqual(errors,[]);
    shell('ffmpeg',['-v','error','-xerror','-i',mp4,'-f','null','-']);
    const meta=probe(mp4);
    const video=meta.streams.find(s=>s.codec_type==='video');
    assert.deepEqual([video.width,video.height,Number(video.nb_frames)],[data.width,data.height,data.frames]);
    assert.equal(meta.streams.some(s=>s.codec_type==='audio'),hasAudio);
    assert(Math.abs(Number(meta.format.duration)-data.frames/data.fps)<=.08);
    fs.writeFileSync(path.join(out,'technical-qa.json'),JSON.stringify({duration:Number(meta.format.duration),frames:data.frames,width:video.width,height:video.height,audio:hasAudio,fullDecode:true},null,2)+'\n');
    console.log(mp4);
  } finally {
    if(encoder&&encoder.exitCode===null){encoder.stdin.destroy();encoder.kill()}
    await browser.close();
  }
}
async function main(){
  const [command,arg]=process.argv.slice(2);
  if(command==='doctor'){
    shell('ffmpeg',['-version'],true);shell('ffprobe',['-version'],true);
    const b=await openBrowser(arg==='--setup');await b.close();console.log('Node, FFmpeg, ffprobe, Chromium passed');
  } else if(command==='new'||command==='demo'){
    assert(arg,'请指定新的项目目录');
    const root=path.resolve(arg);
    fs.mkdirSync(root);
    const data=JSON.parse(fs.readFileSync(path.join(engine,'project.template.json'),'utf8'));
    if(data.sceneModule) fs.copyFileSync(projectFile(engine,data.sceneModule),path.join(root,path.basename(data.sceneModule)));
    if(command==='demo'){
      const sample=data.scenes.find(s=>s.layout==='showcase');
      sample.media={type:'video',file:'diagnostic.mp4'};
      data.audio='diagnostic.wav';
      shell('ffmpeg',['-v','error','-f','lavfi','-i','testsrc2=size=640x360:rate=30','-t','3','-c:v','libx264','-threads','2','-pix_fmt','yuv420p',path.join(root,sample.media.file)]);
      shell('ffmpeg',['-v','error','-f','lavfi','-i','sine=frequency=440:sample_rate=48000','-af','volume=0.04,tremolo=f=2:d=1','-t',String(data.frames/data.fps),path.join(root,data.audio)]);
    }
    fs.writeFileSync(path.join(root,'project.json'),JSON.stringify(data,null,2)+'\n');
    if(command==='demo') await render(path.join(root,'project.json'));
    else console.log(path.join(root,'project.json'));
  } else if(command==='build'){
    console.log(path.join(build(arg),'preview.html'));
  } else if(command==='render'){
    await render(arg);
  } else {
    console.log('doctor [--setup] | new <dir> | demo <dir> | build <project.json> | render <project.json>');
    process.exitCode=1;
  }
}
main().catch(error=>{console.error(error.message);process.exitCode=1});
