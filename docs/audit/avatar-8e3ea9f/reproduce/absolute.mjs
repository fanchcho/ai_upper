import fs from 'node:fs';
const out=process.cwd()+'/docs/audit/avatar-8e3ea9f';
const pages=await(await fetch('http://127.0.0.1:9351/json/list')).json();const ws=new WebSocket(pages.find(p=>p.url.includes('renderer/index')).webSocketDebuggerUrl);await new Promise(r=>ws.onopen=r);let seq=0;const pending=new Map();ws.onmessage=e=>{const m=JSON.parse(e.data);if(m.id){pending.get(m.id)(m);pending.delete(m.id)}};
const call=(method,params={})=>new Promise(r=>{const id=++seq;pending.set(id,r);ws.send(JSON.stringify({id,method,params}))});
async function ev(expression){const r=await call('Runtime.evaluate',{expression,awaitPromise:true,returnByValue:true});if(r.result?.exceptionDetails)throw Error(JSON.stringify(r));return r.result.result.value}
async function capture(file){await ev('new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))');const s=await call('Page.captureScreenshot',{format:'png'});fs.writeFileSync(file,Buffer.from(s.result.data,'base64'))}
await call('Emulation.setDeviceMetricsOverride',{width:1280,height:820,deviceScaleFactor:1,mobile:false});
for(const row of JSON.parse(fs.readFileSync(out+'/controls/matrix-page.json'))) {
 const dom=JSON.parse(fs.readFileSync(`${out}/deva-8e3ea9f20d-${row.theme}-quick-seven.json`)).find(r=>r.id===row.id), [x,y]=dom.avatar;
 for(const mode of ['generated','original']) {
  const svg=fs.readFileSync(mode==='generated'?row.svg:`${out}/deva-8e3ea9f20d-${row.theme}-${row.id}.svg`,'utf8');
  await ev(`document.head.innerHTML='<style>html,body{margin:0;padding:0}body>svg{position:absolute;left:${x}px;top:${y}px;width:48px;height:48px;overflow:visible}</style>';document.body.style.cssText='background:rgb(${row.bg.join(',')})';document.body.innerHTML=${JSON.stringify(svg)}`);
  await ev('new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))');
  const shot=await call('Page.captureScreenshot',{format:'png',clip:{x:x-16,y:Math.floor(y)-16,width:80,height:80,scale:1}});fs.writeFileSync(`${out}/controls/browser-absolute-${mode}-${row.theme}-${row.id}.png`,Buffer.from(shot.result.data,'base64'));
 }
}
console.log('28 absolute-position controls');ws.close();
