import React,{useEffect,useMemo,useRef,useState} from 'react';
import {registerRoot,AbsoluteFill,Composition,IFrame,useCurrentFrame,useVideoConfig,useDelayRender,staticFile} from 'remotion';
const Video:React.FC<{page:string;revision:string}>=({page,revision})=>{
 const frame=useCurrentFrame(),{fps}=useVideoConfig(),iframe=useRef<HTMLIFrameElement>(null),[ready,setReady]=useState(false);
 const {delayRender,continueRender,cancelRender}=useDelayRender();
 const [loadHandle]=useState(()=>delayRender('ME iframe load'));
 const frameHandle=useMemo(()=>ready?delayRender(`ME frame ${frame}`):null,[ready,frame,delayRender]);
 useEffect(()=>{if(!ready||frameHandle===null)return;const handle=frameHandle,requestId=String(handle)+':'+frame;let done=false;const listener=(e:MessageEvent)=>{if(e.origin!==location.origin||e.source!==iframe.current?.contentWindow)return;if(e.data?.type==='me-frame-error')cancelRender(new Error(e.data.message));if(e.data?.type==='me-frame-ready'&&e.data.frame===frame&&e.data.requestId===requestId&&!done){done=true;continueRender(handle);}};window.addEventListener('message',listener);iframe.current?.contentWindow?.postMessage({type:'me-frame',frame,requestId,time:frame/fps},location.origin);return()=>{window.removeEventListener('message',listener);if(!done)continueRender(handle);};},[ready,frame,fps,frameHandle,continueRender,cancelRender]);
 return <AbsoluteFill><IFrame ref={iframe} onLoad={()=>{setReady(true);continueRender(loadHandle);}} src={staticFile(page)+`?render=1&revision=${revision}`} style={{width:1080,height:1920,border:0}} title="ME Video"/></AbsoluteFill>;
};
registerRoot(()=> <Composition id="ME-Video" component={Video} width={1080} height={1920} fps={30} durationInFrames={300} defaultProps={{page:'',revision:''}} calculateMetadata={({props})=>({durationInFrames:(props as typeof props & {frames?:number}).frames||300})}/>);
