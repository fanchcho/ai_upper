import fs from 'node:fs';
const out='docs/audit/body-6277a2e490';
const pages=await(await fetch('http://127.0.0.1:9346/json/list')).json();const ws=new WebSocket(pages.find(p=>p.url.includes('renderer/index')).webSocketDebuggerUrl);await new Promise(r=>ws.onopen=r);let seq=0;const pending=new Map();ws.onmessage=e=>{const m=JSON.parse(e.data);if(m.id){pending.get(m.id)(m);pending.delete(m.id)}};
const call=(method,params={})=>new Promise(r=>{const id=++seq;pending.set(id,r);ws.send(JSON.stringify({id,method,params}))});
const wait=()=>new Promise(r=>setTimeout(r,900));
async function ev(expression){const r=await call('Runtime.evaluate',{expression,awaitPromise:true,returnByValue:true});if(r.result?.exceptionDetails)throw Error(JSON.stringify(r));return r}
fs.writeFileSync(out+'/electron-version.json',JSON.stringify(await call('Browser.getVersion'),null,2));
for(const offset of [0,.5,1]) {
 await ev(`document.querySelectorAll('.md input[type=checkbox]').forEach(x=>x.style.transform='translate(${offset}px,${offset}px)')`);await wait();
 let r=await call('Page.captureScreenshot',{format:'png'});fs.writeFileSync(`${out}/checkbox-shift-${offset}.png`,Buffer.from(r.result.data,'base64'));
}
await ev("document.querySelectorAll('.md input[type=checkbox]').forEach(x=>x.style.transform='')");ws.close();
