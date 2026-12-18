function carbonMediaName(t,s){if(['eiffel','platform','store'].includes(s.id))return s.id;if(s.id!=='swarm')return null;const u=t-s.start;return u<6?'swarm':u<11?'swarm-tabs':'swarm-models';}
function mount(i){
 current=i;const s=DATA.scenes[i];content.className='content '+s.id;frame.classList.toggle('is-cover',s.id==='cover');frame.classList.remove('is-end');let body='';
 if(s.id==='cover')body='<div class="cover-official-still"><img src="assets/official/keyvisual.jpg" alt="Gemini 4 Carbon官方发布主图"></div><div class="cover-metrics"><div><b>复杂任务</b><p>推理 · 开发 · 验证</p></div><div><b>多智能体</b><p>规划与协作</p></div></div>';
 if(s.id==='launch')body='<div class="launch-hero"><img src="assets/official/keyvisual.jpg" alt="Gemini 4 Carbon"></div>';
 if(s.id==='swarm')body=`<div class="official-demo"><video muted playsinline preload="auto" src="${officialMedia.get('swarm')}"></video></div>`;
 if(['eiffel','platform','store'].includes(s.id))body=`<div class="official-demo case-image"><video muted playsinline preload="auto" aria-label="${s.title.replace(/<[^>]*>/g,'')} 官方演示录屏" src="${officialMedia.get(s.id)}"></video></div>`;
 if(s.id==='end')body='<img class="end-logo" src="assets/me-logo-alpha.svg" alt="觅跃科技"><div class="detail"><span style="color:#6555d7">FOLLOW ME</span><br><small>更多跨境与 AI 资讯</small></div><p class="promise">我们下期见</p>';
 const title=s.id==='cover'?'<span class="cover-publisher"><img src="assets/gemini-symbol.png" alt=""><span>Google 开放</span></span><strong class="carbon-cover-name">Gemini 4 Carbon</strong>':s.title;
 content.innerHTML=(s.id==='end'?'':`<p class="kicker">${s.kicker}</p><h1 class="title">${s.id==='swarm'?'<img class="product-title-logo" src="assets/brand/antigravity.png" alt="Google Antigravity">':''}${title}</h1>`)+body+'<canvas class="graphic" width="840" height="988"></canvas>';activeVideo=content.querySelector('video');
}
function drawGraphic(t,s){
 const c=content.querySelector('.graphic').getContext('2d');c.setTransform(2,0,0,2,0,0);c.clearRect(0,0,420,494);
 const u=t-s.start,clamp=x=>Math.max(0,Math.min(1,x)),ease=x=>quiet?(x>=0?1:0):1-Math.pow(1-clamp(x),3),P='#6555d7',I='#18203b',M='#526581',T='#11747d';let bottom=0,iconCount=0,brandIconCount=0;
 function text(tx,x,y,size=16,col=I,weight=700,align='left'){c.font=`${weight} ${size}px MiSans`;c.textAlign=align;c.fillStyle=col;c.fillText(tx,x,y);bottom=Math.max(bottom,101+y+4);}
 function box(x,y,w,h,col='#ffffffec',r=15){c.fillStyle=col;c.beginPath();c.roundRect(x,y,w,h,r);c.fill();bottom=Math.max(bottom,101+y+h);}
 function line(x,y,X,Y,col='#b2a8e8'){c.strokeStyle=col;c.lineWidth=2;c.beginPath();c.moveTo(x,y);c.lineTo(X,Y);c.stroke();}
 function arrow(x,y,X,Y){line(x,y,X,Y);c.fillStyle=P;c.beginPath();c.moveTo(X,Y);c.lineTo(X-6,Y-4);c.lineTo(X-6,Y+4);c.fill();}
 function node(tx,x,y,w=102){box(x,y,w,43);text(tx,x+w/2,y+28,16,P,700,'center');}
 function icon(type,x,y,size=34,col=P){
  c.save();c.translate(x,y);c.scale(size/32,size/32);c.strokeStyle=col;c.fillStyle=col;c.lineWidth=2;c.lineCap='round';c.lineJoin='round';c.beginPath();
  if(type==='shield'){c.moveTo(0,-13);c.lineTo(11,-9);c.lineTo(10,3);c.quadraticCurveTo(7,10,0,14);c.quadraticCurveTo(-7,10,-10,3);c.lineTo(-11,-9);c.closePath();c.stroke();c.beginPath();c.moveTo(-5,0);c.lineTo(-1,4);c.lineTo(6,-4);}
  else if(type==='code'){c.roundRect(-14,-11,28,23,5);c.moveTo(-5,-5);c.lineTo(-10,0);c.lineTo(-5,5);c.moveTo(5,-5);c.lineTo(10,0);c.lineTo(5,5);c.moveTo(2,-6);c.lineTo(-2,6);}
  else if(type==='building'){c.roundRect(-11,-13,22,27,3);c.moveTo(-3,14);c.lineTo(-3,7);c.lineTo(3,7);c.lineTo(3,14);for(const a of [-6,3])for(const b of [-7,0])c.rect(a,b,3,3);}
  else if(type==='brain'){c.moveTo(0,-10);c.bezierCurveTo(-6,-18,-16,-9,-11,-3);c.bezierCurveTo(-20,4,-10,16,-4,11);c.quadraticCurveTo(0,16,0,7);c.lineTo(0,-10);c.moveTo(0,-10);c.bezierCurveTo(6,-18,16,-9,11,-3);c.bezierCurveTo(20,4,10,16,4,11);c.quadraticCurveTo(0,16,0,7);c.moveTo(-8,-5);c.lineTo(-4,-1);c.moveTo(4,4);c.lineTo(9,0);}
  else if(type==='search'){c.arc(-3,-3,9,0,Math.PI*2);c.moveTo(4,4);c.lineTo(13,13);}
  else if(type==='check'){c.arc(0,0,13,0,Math.PI*2);c.moveTo(-6,0);c.lineTo(-1,5);c.lineTo(7,-5);}
  else if(type==='plan'){c.roundRect(-10,-12,21,26,3);c.moveTo(-5,-5);c.lineTo(6,-5);c.moveTo(-5,1);c.lineTo(6,1);c.moveTo(-5,7);c.lineTo(2,7);}
  else if(type==='document'){c.moveTo(-10,14);c.lineTo(-10,-13);c.lineTo(3,-13);c.lineTo(11,-5);c.lineTo(11,14);c.closePath();c.moveTo(3,-13);c.lineTo(3,-5);c.lineTo(11,-5);c.moveTo(-5,2);c.lineTo(6,2);c.moveTo(-5,7);c.lineTo(4,7);}
  else if(type==='grid'){c.roundRect(-13,-11,26,23,3);c.moveTo(-13,-3);c.lineTo(13,-3);c.moveTo(-13,5);c.lineTo(13,5);c.moveTo(-4,-11);c.lineTo(-4,12);c.moveTo(5,-11);c.lineTo(5,12);}
  else if(type==='blueprint'){c.rect(-13,-11,26,23);c.moveTo(-6,-11);c.lineTo(-6,4);c.lineTo(2,4);c.lineTo(2,12);c.moveTo(-6,-3);c.lineTo(13,-3);c.moveTo(6,-3);c.lineTo(6,-11);}
  else if(type==='slide'){c.roundRect(-14,-11,28,19,3);c.moveTo(0,8);c.lineTo(0,14);c.moveTo(-6,14);c.lineTo(6,14);c.moveTo(-7,2);c.lineTo(-3,-3);c.lineTo(2,0);c.lineTo(7,-6);}
  else if(type==='image'){c.roundRect(-14,-11,28,23,3);c.moveTo(-12,8);c.lineTo(-4,-1);c.lineTo(1,4);c.lineTo(6,-2);c.lineTo(13,7);c.moveTo(7,-6);c.arc(5,-6,2,0,Math.PI*2);}
  else if(type==='cube'){c.moveTo(0,-14);c.lineTo(13,-7);c.lineTo(13,7);c.lineTo(0,14);c.lineTo(-13,7);c.lineTo(-13,-7);c.closePath();c.moveTo(-13,-7);c.lineTo(0,0);c.lineTo(13,-7);c.moveTo(0,0);c.lineTo(0,14);}
  else if(type==='prompt'){c.roundRect(-14,-12,28,23,5);c.moveTo(-8,11);c.lineTo(-8,16);c.lineTo(-1,11);c.moveTo(-7,-5);c.lineTo(-2,0);c.lineTo(-7,5);c.moveTo(3,5);c.lineTo(8,5);}
  else if(type==='palette'){c.moveTo(10,9);c.bezierCurveTo(18,-1,7,-17,-4,-13);c.bezierCurveTo(-19,-10,-18,10,-4,13);c.bezierCurveTo(4,15,-1,5,5,6);c.lineTo(10,9);c.closePath();for(const [a,b] of [[-7,-5],[0,-8],[7,-3]]){c.moveTo(a+1,b);c.arc(a,b,1,0,Math.PI*2);}}
  else if(type==='globe'){c.arc(0,0,13,0,Math.PI*2);c.moveTo(-13,0);c.lineTo(13,0);c.moveTo(0,-13);c.bezierCurveTo(-9,-5,-9,5,0,13);c.moveTo(0,-13);c.bezierCurveTo(9,-5,9,5,0,13);}
  else if(type==='calendar'){c.roundRect(-12,-10,24,24,3);c.moveTo(-12,-3);c.lineTo(12,-3);c.moveTo(-6,-14);c.lineTo(-6,-7);c.moveTo(6,-14);c.lineTo(6,-7);c.moveTo(-5,4);c.lineTo(0,4);c.moveTo(-5,8);c.lineTo(5,8);}
  else if(type==='in'||type==='out'){c.moveTo(type==='in'?-14:14,0);c.lineTo(type==='in'?8:-8,0);const a=type==='in'?8:-8,k=type==='in'?1:-1;c.moveTo(a-5*k,-5);c.lineTo(a,0);c.lineTo(a-5*k,5);c.moveTo(type==='in'?13:-13,-11);c.lineTo(type==='in'?13:-13,11);}
  c.stroke();c.restore();bottom=Math.max(bottom,101+y+size/2);iconCount++;
 }
 function realIcon(key,x,y,size=34){const im=ASSETS[key];if(!im?.complete||!im.naturalWidth)throw Error('Official product icon not decoded: '+key);const k=Math.min(size/im.naturalWidth,size/im.naturalHeight);c.drawImage(im,x-im.naturalWidth*k/2,y-im.naturalHeight*k/2,im.naturalWidth*k,im.naturalHeight*k);brandIconCount++;bottom=Math.max(bottom,101+y+size/2);}
 function iconNode(type,label,x,y,w=112){box(x,y,w,65);icon(type,x+w/2,y+21,25);text(label,x+w/2,y+55,14,P,700,'center');}
 if(s.id==='launch'){
  const intro=ease((t-9.696)/.7),diagram=ease((t-13.32)/.7),expanded=ease((t-16.96)/.8);
  const hero=content.querySelector('.launch-hero');
  hero.style.opacity=String(1-diagram);hero.style.transform=`translateY(${-8*diagram}px) scale(${quiet?1:1+.025*Math.sin(Math.min(u,11)*.16)})`;hero.style.transformOrigin='center';
  frame.dataset.launchStage=t<9.696?'model':t<13.32?'announcement':t<16.96?'previous':'expanded';
  // The official image hands off to the same model/audience network at the spoken cues.
  c.save();c.globalAlpha=1-diagram;
  if(intro>0){
   const pulse=quiet?0:((t-9.696)*.42)%1;c.strokeStyle='#b4a8ef';c.lineWidth=2;c.globalAlpha=(1-diagram)*(1-pulse)*.5;c.beginPath();c.arc(210,324,34+pulse*39,0,Math.PI*2);c.stroke();c.globalAlpha=1-diagram;
  }
  realIcon('gemini',210,306,39);text(intro>.5?'开放范围扩大':'Gemini 4 Carbon',210,356,intro>.5?23:22,P,900,'center');
  c.restore();
  if(diagram>0){
   c.save();c.globalAlpha=diagram;
   box(28,173,143,116,'#eee9ff');realIcon('gemini',100,214,44);text('Carbon',100,267,23,P,900,'center');
   const sy=220-105*expanded;
   function path(y,p){c.save();c.globalAlpha=diagram*p;c.strokeStyle='#b2a8e8';c.lineWidth=2.5;c.beginPath();c.moveTo(171,232);c.lineTo(201,232);c.lineTo(201,y);c.lineTo(230,y);c.stroke();c.fillStyle=P;c.beginPath();c.moveTo(230,y);c.lineTo(224,y-4);c.lineTo(224,y+4);c.fill();c.restore();}
   path(sy,1);box(237,sy-38,151,76);icon('shield',312,sy-10,30);text('部分网络安全团队',312,sy+24,13,P,700,'center');
   if(expanded>0){
    const targets=[['code','付费开发者',228,0],['building','企业用户',341,.25]];
    for(const [type,label,y,delay] of targets){const appear=ease((t-16.96-delay)/.6);path(y,appear);c.save();c.globalAlpha=diagram*appear;c.translate((1-appear)*14,0);box(237,y-38,151,76);icon(type,312,y-10,30);text(label,312,y+25,16,P,700,'center');c.restore();}
   }
   text(expanded>.5?'现在 · 开放范围扩大':'此前 · 部分团队可用',210,414,17,P,700,'center');
   c.restore();
  }
 }
 if(s.id==='focus'){
  box(28,87,364,83);realIcon('gemini',61,126,38);text('Gemini 4 Argon',95,119,22);text('日常开发 / 知识工作',95,148,14,M,500);
  box(28,185,364,91,'#eae5ff');realIcon('gemini',61,230,39);text('Gemini 4 Carbon',95,220,24,P,900);text('复杂任务 · 深度推理',95,252,16,P,700);
  ['search','brain','check'].forEach((v,i)=>{c.globalAlpha=.65+.35*ease((u-5-i*.5)/.7);iconNode(v,['探索','推理','验证'][i],28+i*125,314,114);if(i<2)arrow(145+i*125,346,151+i*125,346);c.globalAlpha=1;});
 }
 if(s.id==='swarm'){
  const name=carbonMediaName(t,s),url=officialMedia.get(name);if(activeVideo.getAttribute('src')!==url){activeVideo.src=url;activeVideo.load();}
  ['plan','code','check'].forEach((type,i)=>{c.globalAlpha=.65+.35*ease((u-i*1.1)/.6);iconNode(type,['规划','开发','验证'][i],28+i*126,313,112);if(i<2)arrow(143+i*126,345,151+i*126,345);c.globalAlpha=1;});
 }
 if(s.id==='eiffel'){
  icon('image',75,314,28);text('历史照片',125,320,15,P,700,'center');text('+',201,320,18,M,500,'center');icon('blueprint',240,314,28);text('工程图纸',305,320,15,P,700,'center');
  line(45,355,375,355);[1887,1888,1889].forEach((y,i)=>{const x=48+i*161;c.fillStyle=P;c.beginPath();c.arc(x,355,4,0,Math.PI*2);c.fill();text(String(y),x,382,16,M,700,'center');});
 }
 if(s.id==='platform'){
  const data=[['7份','规划PDF'],['206','图纸视图'],['90.6万','三角形']];data.forEach(([v,label],i)=>{c.globalAlpha=.35+.65*ease((u-i*.6)/.6);icon(['document','blueprint','cube'][i],76+i*134,305,27);text(v,76+i*134,353,28,P,900,'center');text(label,76+i*134,381,13,M,500,'center');c.globalAlpha=1;});
 }
 if(s.id==='store'){
  icon('prompt',53,315,27);text('2条提示词',120,322,21,P,900,'center');arrow(183,315,210,315);icon('palette',242,315,27);text('5种方向',321,322,21,P,900,'center');
  box(33,348,354,54);icon('image',58,375,29);text('Carbon + Nano Banana 2.1',95,380,17,I,700);
 }
 if(s.id==='knowledge'){
  const p=ease((t-DATA.knowledgeScoreStart)/.6);
  box(28,86,132,113);icon('blueprint',66,120,35);icon('image',122,120,31);icon('grid',94,164,31);
  arrow(173,142,211,142);
  ['document','grid','slide'].forEach((type,i)=>{const x=247+i*62;icon(type,x,126,31);text(['报告','表格','演示'][i],x,164,13,P,700,'center');});
  box(28,224,364,162,'#eee9ff');text('MKA 多模态知识智能体评测',210,254,15,P,700,'center');
  c.globalAlpha=.65+.35*p;text('54%',133,325,55,P,900,'center');text('第2名',299,317,30,I,900,'center');text('高思考配置 · 高难度要求加权满足率',210,365,12,M,500,'center');c.globalAlpha=1;
 }
 if(s.id==='pricing'){
  text('标准 API · 美元 / 百万 token',210,91,14,M,500,'center');
  box(29,111,362,126,'#fff');icon('calendar',49,137,22);text('首发价 · 至2026年11月30日',71,142,15,P,700);icon('in',49,180,22);text('输入 $2',70,190,27,P,900);icon('out',229,180,22);text('输出 $10',250,190,27,P,900);text('输出价格含思考 token',49,218,13,M,500);
  const p=ease((t-DATA.standardPriceStart)/.5);c.globalAlpha=.35+.65*p;box(29,255,362,119,'#eee9ff');icon('calendar',49,282,22);text('2026年12月1日起',71,287,16,P,700);icon('in',49,326,22);text('输入 $4',70,336,27,I,900);icon('out',229,326,22);text('输出 $20',250,336,27,I,900);c.globalAlpha=1;
 }
 if(s.id==='access'){
  const rows=[['Google AI Studio','Gemini API · 付费开发者'],['Gemini for business','企业用户'],['Google AI Ultra','Gemini / Antigravity / AI Mode']];rows.forEach(([name,sub],i)=>{const y=108+i*105;c.globalAlpha=.35+.65*ease((u-i*2.2)/.6);realIcon(['studio','business','googleAI'][i],53,y-4,34);text(name,86,y,22,I,700);text(sub,86,y+28,i===2?13:14,M,500);if(i===2)text('正在逐步开放',86,y+51,12,P,700);if(i<2)line(36,y+56,383,y+56,'#dce0ee');c.globalAlpha=1;});
 }
 frame.dataset.mainBottom=String(bottom);frame.dataset.semanticIcons=String(iconCount);frame.dataset.officialProductIcons=String(brandIconCount);
}
