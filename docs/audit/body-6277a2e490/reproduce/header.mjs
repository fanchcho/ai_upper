import fs from 'node:fs';
const out='docs/audit/body-6277a2e490';
const pages=await(await fetch('http://127.0.0.1:9346/json/list')).json();const ws=new WebSocket(pages.find(p=>p.url.includes('renderer/index')).webSocketDebuggerUrl);await new Promise(r=>ws.onopen=r);let seq=0;const pending=new Map();ws.onmessage=e=>{const m=JSON.parse(e.data);if(m.id){pending.get(m.id)(m);pending.delete(m.id)}};
const call=(method,params={})=>new Promise(r=>{const id=++seq;pending.set(id,r);ws.send(JSON.stringify({id,method,params}))});
const wait=()=>new Promise(r=>setTimeout(r,900));
async function ev(expression){const r=await call('Runtime.evaluate',{expression,awaitPromise:true,returnByValue:true});if(r.result?.exceptionDetails)throw Error(JSON.stringify(r));return r}
async function shot(theme,page){await wait();const name=`${out}/deva-63e5e18eee-${theme}-${page}`;fs.writeFileSync(name+'.json',JSON.stringify(await ev('JSON.stringify({url:location.href,text:document.body.innerText,geometry:[...document.querySelectorAll(".select,.select-menu,.cf-avstack,.cf-setrow,.md")].map(x=>({cls:x.className,rect:x.getBoundingClientRect().toJSON(),color:getComputedStyle(x).color,bg:getComputedStyle(x).backgroundColor,shadow:getComputedStyle(x).boxShadow}))})')));const r=await call('Page.captureScreenshot',{format:'png'});fs.writeFileSync(name+'.png',Buffer.from(r.result.data,'base64'));console.log(name)}
await call('Emulation.setDeviceMetricsOverride',{width:1280,height:820,deviceScaleFactor:1,mobile:false});
await call('Page.addScriptToEvaluateOnNewDocument',{source:'const NativeDate=Date;globalThis.Date=class extends NativeDate {constructor(...a){super(...(a.length?a:[1795915200000]))}static now(){return 1795915200000}}'});
await wait();
fs.writeFileSync(out+'/header-boxes.json',JSON.stringify(await ev(`JSON.stringify([...document.querySelectorAll('.cf-conv__head,.cf-conv__head *, .cf-composer, .cf-box')].map(x=>({tag:x.tagName,cls:x.className,text:x.innerText?.slice(0,30),rect:x.getBoundingClientRect().toJSON(),height:getComputedStyle(x).height,lineHeight:getComputedStyle(x).lineHeight,padding:getComputedStyle(x).padding,border:getComputedStyle(x).border,margin:getComputedStyle(x).margin})))`)));
ws.close();
