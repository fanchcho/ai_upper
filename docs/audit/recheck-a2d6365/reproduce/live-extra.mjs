import fs from 'node:fs';
const out='docs/audit/recheck-a2d6365';
const pages=await(await fetch('http://127.0.0.1:9347/json/list')).json();const ws=new WebSocket(pages.find(p=>p.url.includes('renderer/index')).webSocketDebuggerUrl);await new Promise(r=>ws.onopen=r);let seq=0;const pending=new Map();ws.onmessage=e=>{const m=JSON.parse(e.data);if(m.id){pending.get(m.id)(m);pending.delete(m.id)}};
const call=(method,params={})=>new Promise(r=>{const id=++seq;pending.set(id,r);ws.send(JSON.stringify({id,method,params}))});
const wait=()=>new Promise(r=>setTimeout(r,900));
async function ev(expression){const r=await call('Runtime.evaluate',{expression,awaitPromise:true,returnByValue:true});if(r.result?.exceptionDetails)throw Error(JSON.stringify(r));return r}
async function shot(theme,page){await call('Input.dispatchMouseEvent',{type:'mouseMoved',x:5,y:5});await wait();const name=`${out}/deva-reference-a2d6365-${theme}-${page}`;fs.writeFileSync(name+'.json',JSON.stringify(await ev('JSON.stringify({url:location.href,text:document.body.innerText,geometry:[...document.querySelectorAll(".select,.select-menu,.cf-avstack,.cf-setrow,.md")].map(x=>({cls:x.className,rect:x.getBoundingClientRect().toJSON(),color:getComputedStyle(x).color,bg:getComputedStyle(x).backgroundColor,shadow:getComputedStyle(x).boxShadow}))})')));const r=await call('Page.captureScreenshot',{format:'png'});fs.writeFileSync(name+'.png',Buffer.from(r.result.data,'base64'));console.log(name)}
await call('Emulation.setDeviceMetricsOverride',{width:1280,height:820,deviceScaleFactor:1,mobile:false});
await ev('document.querySelector("button[title=Settings]").click()');
await ev('[...document.querySelectorAll("button")].find(x=>x.textContent.trim()==="Extensions").click()');await wait();
await ev('[...document.querySelectorAll(".cf-setrow__open")].find(x=>x.textContent.includes("alpha")).click()');await wait();
await ev('document.querySelector(".select").click()');await wait();
fs.writeFileSync(out+'/roles-live-geometry.json',JSON.stringify(await ev(`JSON.stringify([...document.querySelectorAll('.select,.select-menu,.select-option,.select-menu *')].map(x=>({cls:x.className,text:x.innerText,rect:x.getBoundingClientRect().toJSON(),style:{padding:getComputedStyle(x).padding,radius:getComputedStyle(x).borderRadius,border:getComputedStyle(x).border,font:getComputedStyle(x).font,bg:getComputedStyle(x).backgroundColor}})))`)));
await ev('[...document.querySelectorAll("button")].find(x=>x.textContent.trim()==="About").click()');await wait();
ws.close();
