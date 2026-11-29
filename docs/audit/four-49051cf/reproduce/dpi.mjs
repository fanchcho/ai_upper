import fs from 'node:fs';
const out='/home/agent/shared_workspace/pc/ai_upper/docs/audit/four-49051cf';
const pages=await(await fetch('http://127.0.0.1:9351/json/list')).json();const ws=new WebSocket(pages.find(p=>p.url.includes('renderer/index')).webSocketDebuggerUrl);await new Promise(r=>ws.onopen=r);let seq=0;const pending=new Map();ws.onmessage=e=>{const m=JSON.parse(e.data);if(m.id){pending.get(m.id)(m);pending.delete(m.id)}};
const call=(method,params={})=>new Promise(r=>{const id=++seq;pending.set(id,r);ws.send(JSON.stringify({id,method,params}))});
const wait=()=>new Promise(r=>setTimeout(r,900));
async function ev(expression){const r=await call('Runtime.evaluate',{expression,awaitPromise:true,returnByValue:true});if(r.result?.exceptionDetails)throw Error(JSON.stringify(r));return r}
async function shot(theme,page){await wait();const name=`${out}/deva-49051cf2e4-${theme}-${page}`;fs.writeFileSync(name+'.json',JSON.stringify(await ev('JSON.stringify({url:location.href,text:document.body.innerText,geometry:[...document.querySelectorAll(".select,.select-menu,.cf-avstack,.cf-setrow,.md")].map(x=>({cls:x.className,rect:x.getBoundingClientRect().toJSON(),color:getComputedStyle(x).color,bg:getComputedStyle(x).backgroundColor,shadow:getComputedStyle(x).boxShadow}))})')));const r=await call('Page.captureScreenshot',{format:'png'});fs.writeFileSync(name+'.png',Buffer.from(r.result.data,'base64'));console.log(name)}
for(const dpi of [1.25,1.5]) {
await call('Emulation.setDeviceMetricsOverride',{width:1280,height:820,deviceScaleFactor:dpi,mobile:false});
await call('Page.enable');
await call('Page.addScriptToEvaluateOnNewDocument',{source:'const NativeDate=Date;globalThis.Date=class extends NativeDate {constructor(...a){super(...(a.length?a:[1795915200000]))}static now(){return 1795915200000}}'});
for(const theme of ['dark','light']){
 await ev(`window.deva.config.set({theme:'${theme}'}).then(()=>location.reload())`);await wait();await wait();
 await call('Input.dispatchMouseEvent',{type:'mouseMoved',x:5,y:5});await shot(theme,'dpi'+dpi);fs.writeFileSync(out+'/time-'+theme+'.json',JSON.stringify(await ev('JSON.stringify({now:Date.now(),text:document.body.innerText.match(/\\d+ hr ago/g)})')));
 fs.writeFileSync(`${out}/deva-dpi${dpi}-${theme}-body-blocks.json`,JSON.stringify(await ev(`JSON.stringify([...document.querySelectorAll('.cf-msgs,.cf-msgs__inner,.cf-msg,.cf-msg__head,.cf-msg__body,.md,.md p,.md table,.md tr,.md th,.md td,.md blockquote,.md hr,.md ul,.md ol,.md li,.md-inline,.md input[type=checkbox]')].map(x=>({tag:x.tagName,text:x.innerText.slice(0,80),rect:x.getBoundingClientRect().toJSON(),style:{border:getComputedStyle(x).border,borderLeft:getComputedStyle(x).borderLeft,padding:getComputedStyle(x).padding,background:getComputedStyle(x).backgroundColor,lineHeight:getComputedStyle(x).lineHeight,font:getComputedStyle(x).font,margin:getComputedStyle(x).margin,borderSpacing:getComputedStyle(x).borderSpacing,radius:getComputedStyle(x).borderRadius,appearance:getComputedStyle(x).appearance,verticalAlign:getComputedStyle(x).verticalAlign}})))`)));
}
}
ws.close();
