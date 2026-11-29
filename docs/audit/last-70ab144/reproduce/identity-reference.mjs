import fs from 'node:fs';
const out='/home/agent/shared_workspace/pc/ai_upper/docs/audit/last-70ab144';
const pages=await(await fetch('http://127.0.0.1:9347/json/list')).json();const ws=new WebSocket(pages.find(p=>p.url.includes('renderer/index')).webSocketDebuggerUrl);await new Promise(r=>ws.onopen=r);let seq=0;const pending=new Map();ws.onmessage=e=>{const m=JSON.parse(e.data);if(m.id){pending.get(m.id)(m);pending.delete(m.id)}};
const call=(method,params={})=>new Promise(r=>{const id=++seq;pending.set(id,r);ws.send(JSON.stringify({id,method,params}))});
const wait=()=>new Promise(r=>setTimeout(r,900));
async function ev(expression){const r=await call('Runtime.evaluate',{expression,awaitPromise:true,returnByValue:true});if(r.result?.exceptionDetails)throw Error(JSON.stringify(r));return r}
async function shot(theme,page){await wait();const name=`${out}/deva-reference-a2d6365-${theme}-${page}`;fs.writeFileSync(name+'.json',JSON.stringify(await ev('JSON.stringify({url:location.href,text:document.body.innerText,geometry:[...document.querySelectorAll(".select,.select-menu,.cf-avstack,.cf-setrow,.md")].map(x=>({cls:x.className,rect:x.getBoundingClientRect().toJSON(),color:getComputedStyle(x).color,bg:getComputedStyle(x).backgroundColor,shadow:getComputedStyle(x).boxShadow}))})')));const r=await call('Page.captureScreenshot',{format:'png'});fs.writeFileSync(name+'.png',Buffer.from(r.result.data,'base64'));console.log(name)}
await call('Emulation.setDeviceMetricsOverride',{width:1280,height:820,deviceScaleFactor:1,mobile:false});
await call('Page.addScriptToEvaluateOnNewDocument',{source:'const NativeDate=Date;globalThis.Date=class extends NativeDate {constructor(...a){super(...(a.length?a:[1795915200000]))}static now(){return 1795915200000}}'});
for(const theme of ['dark','light']) {
 await ev(`window.deva.config.set({theme:'${theme}'}).then(()=>location.reload())`);await wait();await wait();
 await call('Input.dispatchMouseEvent',{type:'mouseMoved',x:5,y:5});await wait();
 await shot(theme,'quick-seven');
 fs.writeFileSync(`${out}/deva-${theme}-quick-seven.json`,JSON.stringify(await ev(`JSON.stringify([...document.querySelectorAll('.cf-quick,.cf-quick__inner,.cf-quick__title,.cf-quick__hint,.cf-quick__grid,.cf-qcard')].map(x=>({cls:x.className,text:x.innerText,rect:x.getBoundingClientRect().toJSON(),style:{padding:getComputedStyle(x).padding,gap:getComputedStyle(x).gap,justify:getComputedStyle(x).justifyContent}})))`)));
}



await ev(`document.body.innerHTML='<span id="latin" style="font:14px DejaVu Sans">Hg</span><span id="cjk" style="font:14px Noto Sans CJK SC">中文</span>'`);await call('DOM.enable');await call('CSS.enable');const root=await call('DOM.getDocument');let rows=[];
for(const selector of ['#latin','#cjk']){let id=(await call('DOM.querySelector',{nodeId:root.result.root.nodeId,selector})).result.nodeId;rows.push({selector,...await call('CSS.getPlatformFontsForNode',{nodeId:id})})}fs.writeFileSync(out+'/browser-font-identity.json',JSON.stringify(rows,null,2));ws.close();