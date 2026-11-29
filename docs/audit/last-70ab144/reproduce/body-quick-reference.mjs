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

for (const scale of [1,2]) for (const phase of [0,.5,1]) for (const mode of ['svg','font']) {
 await call('Emulation.setDeviceMetricsOverride',{width:80*scale,height:30*scale,deviceScaleFactor:1,mobile:false});
 const svg=`<svg xmlns="http://www.w3.org/2000/svg" width="${80*scale}" height="${30*scale}" viewBox="0 0 80 30"><g transform="translate(${phase} ${phase})"><path d="M2.5 6.5 L5.3 9.1 L10.5 3" fill="none" stroke="#3b3b3b" stroke-width="2" stroke-linecap="square" stroke-linejoin="bevel"/></g></svg>`;
 await ev(`document.body.innerHTML='';document.body.style.cssText='margin:0;background:white';`);
 if(mode==='svg') await ev(`{let im=new Image();im.style.cssText='position:absolute;top:0;left:0';im.src=${JSON.stringify('data:image/svg+xml,'+encodeURIComponent(svg))};document.body.append(im)}`);
 else await ev(`{let c=document.createElement('canvas');c.width=${80*scale};c.height=${30*scale};c.style.cssText='position:absolute;top:0;left:0';document.body.append(c);let p=c.getContext('2d');p.scale(${scale},${scale});p.translate(${phase},${phase});p.font='13px "DejaVu Sans"';p.fillStyle='#202020';p.fillText('Hg',3,20)}`);
 await wait();const shot=await call('Page.captureScreenshot',{format:'png'});fs.writeFileSync(`${out}/control-browser-${mode}-${scale}-${phase}.png`,Buffer.from(shot.result.data,'base64'));
}

for(const dark of [true,false]) for(const checked of [true,false]) for(const scale of [1,2]) for(const phase of [0,.5,1]) {
 await call('Emulation.setDeviceMetricsOverride',{width:80*scale,height:30*scale,deviceScaleFactor:1,mobile:false});
 await ev(`document.body.innerHTML='<div style="position:absolute;left:0;top:0;transform-origin:0 0;transform:scale(${scale});color-scheme:${dark?'dark':'light'}"><input type="checkbox" disabled ${checked?'checked':''} style="position:absolute;left:${phase}px;top:${phase}px;margin:0;padding:0;width:13px;height:13px;appearance:auto"></div>';document.body.style.cssText='margin:0;background:${dark?'#1e1e20':'white'}'`);await wait();let im=await call('Page.captureScreenshot',{format:'png'});fs.writeFileSync(`${out}/native-${dark}-${checked}-${scale}-${phase}.png`,Buffer.from(im.result.data,'base64'));
}
ws.close();