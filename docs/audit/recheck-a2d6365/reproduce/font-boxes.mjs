import fs from 'node:fs';
const out='docs/audit/recheck-a2d6365';
const pages=await(await fetch('http://127.0.0.1:9347/json/list')).json();const ws=new WebSocket(pages.find(p=>p.url.includes('renderer/index')).webSocketDebuggerUrl);await new Promise(r=>ws.onopen=r);let seq=0;const pending=new Map();ws.onmessage=e=>{const m=JSON.parse(e.data);if(m.id){pending.get(m.id)(m);pending.delete(m.id)}};
const call=(method,params={})=>new Promise(r=>{const id=++seq;pending.set(id,r);ws.send(JSON.stringify({id,method,params}))});
const wait=()=>new Promise(r=>setTimeout(r,900));
async function ev(expression){const r=await call('Runtime.evaluate',{expression,awaitPromise:true,returnByValue:true});if(r.result?.exceptionDetails)throw Error(JSON.stringify(r));return r}
fs.writeFileSync(out+'/font-boxes.json',JSON.stringify(await ev(`JSON.stringify([...document.querySelectorAll('.md,.md td,.md-inline')].slice(0,8).map(el=>{let s=getComputedStyle(el), c=document.createElement('canvas').getContext('2d');c.font=s.font;let m=c.measureText('Hg');return {text:el.innerText.slice(0,20),font:s.font,ascent:m.fontBoundingBoxAscent,descent:m.fontBoundingBoxDescent,actualAscent:m.actualBoundingBoxAscent,actualDescent:m.actualBoundingBoxDescent,width:m.width}}))`)));
ws.close();
