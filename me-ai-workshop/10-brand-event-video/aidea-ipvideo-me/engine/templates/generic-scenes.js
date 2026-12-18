function carbonMediaName(t,s){return s.media?.type==='video'?s.media.name:null;}
function mount(i){
 current=i;const s=DATA.scenes[i];content.className='content '+s.id;frame.classList.toggle('is-cover',s.id==='cover');frame.classList.remove('is-end');let body='';
 if(s.id==='cover')body=`<div class="cover-official-still">${s.media?.type==='image'?`<img src="${s.media.src}" alt="主题主图">`:`<div style="padding:28px;font-size:27px;color:#6555d7;font-weight:900">${escapeHTML(s.tagline||'从信息，到行动')}</div>`}</div>`;
 else if(s.id==='end')body='<img class="end-logo" src="assets/me-logo-alpha.svg" alt="觅跃科技"><div class="detail">FOLLOW ME<br><small>更多跨境与 AI 资讯</small></div><p class="promise">我们下期见</p>';
 else if(s.media)body=s.media.type==='video'?`<div class="official-demo"><video muted playsinline preload="auto" src="${officialMedia.get(s.media.name)}"></video></div>`:`<div class="official-demo"><img style="width:100%;height:100%;object-fit:contain" src="${s.media.src}" alt="对应素材"></div>`;
 const title=s.id==='cover'?`<span class="cover-publisher">${escapeHTML(s.publisher||'觅跃科技')}</span><strong class="carbon-cover-name" style="white-space:normal;font-size:30px">${escapeHTML(s.title)}</strong>`:escapeHTML(s.title||'');
 content.innerHTML=(s.id==='end'?'':`<p class="kicker">${escapeHTML(s.kicker||'')}</p><h1 class="title">${title}</h1>`)+body+'<canvas class="graphic" width="840" height="988"></canvas>';activeVideo=content.querySelector('video');
}
function escapeHTML(s){return String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));}
function drawGraphic(t,s){
 const c=content.querySelector('.graphic').getContext('2d');c.setTransform(2,0,0,2,0,0);c.clearRect(0,0,420,494);let bottom=s.media?382:0;
 const nodes=s.nodes||[];nodes.forEach((n,i)=>{if(t<(n.at??s.start))return;const p=quiet?1:Math.min(1,(t-(n.at??s.start))/.5);const e=1-Math.pow(1-p,3),x=n.x??28,y=n.y??(s.media?305+i*60:95+i*102),w=n.width??364,h=n.height??80;c.save();c.globalAlpha=e;c.translate(0,(1-e)*10);c.fillStyle='#ffffffed';c.beginPath();c.roundRect(x,y,w,h,15);c.fill();c.strokeStyle='#6555d7';c.fillStyle='#6555d7';c.lineWidth=2.5;c.beginPath();
 const ix=x+30,iy=y+29; if(n.icon==='check'){c.arc(ix,iy,13,0,Math.PI*2);c.moveTo(ix-6,iy);c.lineTo(ix-1,iy+5);c.lineTo(ix+7,iy-5);}else if(n.icon==='code'){c.moveTo(ix-5,iy-8);c.lineTo(ix-13,iy);c.lineTo(ix-5,iy+8);c.moveTo(ix+5,iy-8);c.lineTo(ix+13,iy);c.lineTo(ix+5,iy+8);}else{c.roundRect(ix-11,iy-13,22,27,3);c.moveTo(ix-5,iy-4);c.lineTo(ix+5,iy-4);c.moveTo(ix-5,iy+3);c.lineTo(ix+5,iy+3);}c.stroke();
 c.font='900 21px MiSans';c.fillText(n.label,x+57,y+35);if(n.detail){c.font='500 13px MiSans';c.fillStyle='#526581';c.fillText(n.detail,x+18,y+h-12);}c.restore();bottom=Math.max(bottom,101+y+h);});frame.dataset.mainBottom=String(bottom);frame.dataset.semanticIcons=String(nodes.filter(n=>t>=(n.at??s.start)).length);frame.dataset.officialProductIcons='0';
}
