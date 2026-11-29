import fs from 'node:fs';
const out=process.cwd()+'/docs/audit/avatar-8e3ea9f';
const pages=await(await fetch('http://127.0.0.1:9351/json/list')).json();const ws=new WebSocket(pages.find(p=>p.url.includes('renderer/index')).webSocketDebuggerUrl);await new Promise(r=>ws.onopen=r);let seq=0;const pending=new Map();ws.onmessage=e=>{const m=JSON.parse(e.data);if(m.id){pending.get(m.id)(m);pending.delete(m.id)}};
const call=(method,params={})=>new Promise(r=>{const id=++seq;pending.set(id,r);ws.send(JSON.stringify({id,method,params}))});
async function ev(expression){const r=await call('Runtime.evaluate',{expression,awaitPromise:true,returnByValue:true});if(r.result?.exceptionDetails)throw Error(JSON.stringify(r));return r.result.result.value}
async function capture(file){await ev('new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))');const s=await call('Page.captureScreenshot',{format:'png'});fs.writeFileSync(file,Buffer.from(s.result.data,'base64'))}
let completed=0;
for(const row of JSON.parse(fs.readFileSync(out+'/controls/'+(process.argv[2]||'matrix.json')))) {
 const svg=fs.readFileSync(row.svg,'utf8'),n=80*row.scale,size=(row.avatarSize??48)*row.scale,phase=(row.offset??(16+row.phase))*row.scale,px=(row.offset??(16+(row.phase_x??row.phase)))*row.scale;
 await call('Emulation.setDeviceMetricsOverride',{width:n,height:n,deviceScaleFactor:1,mobile:false});
 await ev(`document.head.innerHTML='<style>html,body{margin:0;padding:0}body>svg{position:absolute;left:${px}px;top:${phase}px;width:${size}px;height:${size}px;overflow:visible}</style>';document.body.style.cssText='background:rgb(${row.bg.join(',')})';document.body.innerHTML=${JSON.stringify(svg)}`);
 await capture(row.browser);completed++;
 // Isolate source equivalence in the SAME browser at the actual 0.75px page phase.
 if(row.phase===0.75 && row.scale===1) {
  const original=fs.readFileSync(`${out}/deva-8e3ea9f20d-${row.theme}-${row.id}.svg`,'utf8');
  await ev(`document.body.innerHTML=${JSON.stringify(original)}`);await capture(`${out}/controls/browser-original-${row.theme}-${row.id}.png`);
 }
}
await call('Emulation.setDeviceMetricsOverride',{width:48,height:48,deviceScaleFactor:1,mobile:false});
const clip=fs.readFileSync(out+'/clip-control.svg','utf8');await ev(`document.head.innerHTML='<style>html,body{margin:0;padding:0}svg{width:48px;height:48px}</style>';document.body.style.cssText='background:white';document.body.innerHTML=${JSON.stringify(clip)}`);await capture(out+'/clip-control-browser.png');
console.log(completed+' browser same-input controls completed; matrix='+ (process.argv[2]||'matrix.json'));ws.close();
