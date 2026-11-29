import fs from 'node:fs';import cp from 'node:child_process';
const out=process.cwd()+'/docs/audit/avatar-8e3ea9f',head=cp.execFileSync('git',['rev-parse','--short=10','HEAD']).toString().trim();
const pages=await(await fetch('http://127.0.0.1:9351/json/list')).json();const ws=new WebSocket(pages.find(p=>p.url.includes('renderer/index')).webSocketDebuggerUrl);await new Promise(r=>ws.onopen=r);let seq=0;const pending=new Map();ws.onmessage=e=>{const m=JSON.parse(e.data);if(m.id){pending.get(m.id)(m);pending.delete(m.id)}};
const call=(method,params={})=>new Promise(r=>{const id=++seq;pending.set(id,r);ws.send(JSON.stringify({id,method,params}))});
const wait=()=>new Promise(r=>setTimeout(r,700));
async function ev(expression){const r=await call('Runtime.evaluate',{expression,awaitPromise:true,returnByValue:true});if(r.result?.exceptionDetails)throw Error(JSON.stringify(r));return r.result.result.value}
await call('Emulation.setDeviceMetricsOverride',{width:1280,height:820,deviceScaleFactor:1,mobile:false});
fs.writeFileSync(out+'/browser-version.json',JSON.stringify(await call('Browser.getVersion')));
for(const theme of ['dark','light']) {
 await ev(`window.deva.config.set({theme:'${theme}'}).then(()=>location.reload())`);await wait();await wait();
 await call('Input.dispatchMouseEvent',{type:'mouseMoved',x:5,y:5});await wait();
 const rows=await ev(`(()=>{const box=e=>{let r=e.getBoundingClientRect();return [r.x,r.y,r.width,r.height]};const props=['overflow','borderRadius','backgroundColor','width','height','transform','clipPath'];const style=e=>Object.fromEntries(props.map(p=>[p,getComputedStyle(e)[p]]));return [...document.querySelectorAll('.cf-qcard')].map(c=>{let a=c.querySelector('.cf-ava'),s=c.querySelector('svg.hm-ava');return {name:c.querySelector('.cf-qcard__name').textContent,card:box(c),avatar:box(a),image:box(s),styles:[c,a,a.firstChild,s].map(e=>({tag:e.tagName,cls:e.getAttribute('class'),...style(e)})),svg:s.outerHTML,paintBBox:s.getBBox(),ctm:[s.getScreenCTM().a,s.getScreenCTM().d,s.getScreenCTM().e,s.getScreenCTM().f],paths:[...s.querySelectorAll('path')].map(e=>({d:e.getAttribute('d'),fill:getComputedStyle(e).fill,clip:getComputedStyle(e.parentElement).clipPath}))}})})()`);
 const keys=['analyst','designer','general','reviewer','tester','writer','xiaomajiang'];for(let i=0;i<rows.length;i++){rows[i].id=keys[i];fs.writeFileSync(`${out}/deva-${head}-${theme}-${keys[i]}.svg`,rows[i].svg)}
 fs.writeFileSync(`${out}/deva-${head}-${theme}-quick-seven.json`,JSON.stringify(rows,null,2));
 const shot=await call('Page.captureScreenshot',{format:'png'});fs.writeFileSync(`${out}/deva-${head}-${theme}-quick-seven.png`,Buffer.from(shot.result.data,'base64'));console.log(theme,rows.map(r=>[r.id,r.avatar,r.ctm]));
}
ws.close();
