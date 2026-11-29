import fs from 'node:fs';
import {execFileSync} from 'node:child_process';
const head=execFileSync('git',['rev-parse','--short=10','HEAD']).toString().trim();const dpi=process.env.AUDIT_DPI || '1';
const out='/home/agent/shared_workspace/pc/ai_upper/docs/audit/narrow-f447284';
const pages=await(await fetch('http://127.0.0.1:9351/json/list')).json();const ws=new WebSocket(pages.find(p=>p.url.includes('renderer/index')).webSocketDebuggerUrl);await new Promise(r=>ws.onopen=r);let seq=0;const pending=new Map();let layers=[];ws.onmessage=e=>{const m=JSON.parse(e.data);if(m.method==="LayerTree.layerTreeDidChange")layers=m.params.layers||[];if(m.id){pending.get(m.id)(m);pending.delete(m.id)}};
const call=(method,params={})=>new Promise(r=>{const id=++seq;pending.set(id,r);ws.send(JSON.stringify({id,method,params}))});
const wait=()=>new Promise(r=>setTimeout(r,900));
async function ev(expression){const r=await call('Runtime.evaluate',{expression,awaitPromise:true,returnByValue:true});if(r.result?.exceptionDetails)throw Error(JSON.stringify(r));return r}
async function shot(theme,page){await wait();const name=`${out}/deva-${head}-dpi${dpi}-${theme}-${page}`;fs.writeFileSync(name+'.json',JSON.stringify(await ev('JSON.stringify({url:location.href,text:document.body.innerText,geometry:[...document.querySelectorAll(".select,.select-menu,.cf-avstack,.cf-setrow,.md")].map(x=>({cls:x.className,rect:x.getBoundingClientRect().toJSON(),color:getComputedStyle(x).color,bg:getComputedStyle(x).backgroundColor,shadow:getComputedStyle(x).boxShadow}))})')));const r=await call('Page.captureScreenshot',{format:'png'});fs.writeFileSync(name+'.png',Buffer.from(r.result.data,'base64'));console.log(name)}
await call('Emulation.setDeviceMetricsOverride',{width:1280,height:820,deviceScaleFactor:Number(process.env.AUDIT_DPI || '1'),mobile:false});
await call('Page.enable');await call('LayerTree.enable');await call('DOM.enable');await call('CSS.enable');
await call('Page.addScriptToEvaluateOnNewDocument',{source:'const NativeDate=Date;globalThis.Date=class extends NativeDate {constructor(...a){super(...(a.length?a:[1795915200000]))}static now(){return 1795915200000}}'});

for(const theme of ['dark','light']){
 await ev(`window.deva.config.set({theme:'${theme}'}).then(()=>location.reload())`);await wait();await wait();
 for(const mode of ['auto','transform']){
  await ev(`document.querySelector('.cf-msgs__inner').style.willChange='${mode}'`);await wait();
  const before=layers;
  const r=await call('Page.captureScreenshot',{format:'png'});
  fs.writeFileSync(`${out}/control-layer-${dpi}-${theme}-${mode}.png`,Buffer.from(r.result.data,'base64'));
  fs.writeFileSync(`${out}/control-layer-${dpi}-${theme}-${mode}.json`,JSON.stringify({before,after:layers,geometry:await ev(`JSON.stringify([...document.querySelectorAll('.md tr')].map(x=>x.getBoundingClientRect().toJSON()))`)}));
  await ev(`document.querySelectorAll('.md td,.md th').forEach(x=>x.style.borderColor='transparent')`);await wait();
  const transparent=await call('Page.captureScreenshot',{format:'png'});fs.writeFileSync(`${out}/control-layer-${dpi}-${theme}-${mode}-borderless.png`,Buffer.from(transparent.result.data,'base64'));
  await ev(`document.querySelectorAll('.md td,.md th').forEach(x=>x.style.borderColor='')`);await wait();

 }
}
ws.close();
