import fs from 'node:fs';
import {execFileSync} from 'node:child_process';
const head=execFileSync('git',['rev-parse','--short=10','HEAD']).toString().trim();const dpi=process.env.AUDIT_DPI || '1';
const out='/home/agent/shared_workspace/pc/ai_upper/docs/audit/narrow-f447284';
const pages=await(await fetch('http://127.0.0.1:9351/json/list')).json();const ws=new WebSocket(pages.find(p=>p.url.includes('renderer/index')).webSocketDebuggerUrl);await new Promise(r=>ws.onopen=r);let seq=0;const pending=new Map();ws.onmessage=e=>{const m=JSON.parse(e.data);if(m.id){pending.get(m.id)(m);pending.delete(m.id)}};
const call=(method,params={})=>new Promise(r=>{const id=++seq;pending.set(id,r);ws.send(JSON.stringify({id,method,params}))});
const wait=()=>new Promise(r=>setTimeout(r,900));
async function ev(expression){const r=await call('Runtime.evaluate',{expression,awaitPromise:true,returnByValue:true});if(r.result?.exceptionDetails)throw Error(JSON.stringify(r));return r}
async function shot(theme,page){await wait();const name=`${out}/deva-${head}-dpi${dpi}-${theme}-${page}`;fs.writeFileSync(name+'.json',JSON.stringify(await ev('JSON.stringify({url:location.href,text:document.body.innerText,geometry:[...document.querySelectorAll(".select,.select-menu,.cf-avstack,.cf-setrow,.md")].map(x=>({cls:x.className,rect:x.getBoundingClientRect().toJSON(),color:getComputedStyle(x).color,bg:getComputedStyle(x).backgroundColor,shadow:getComputedStyle(x).boxShadow}))})')));const r=await call('Page.captureScreenshot',{format:'png'});fs.writeFileSync(name+'.png',Buffer.from(r.result.data,'base64'));console.log(name)}
await call('Emulation.setDeviceMetricsOverride',{width:1280,height:820,deviceScaleFactor:Number(process.env.AUDIT_DPI || '1'),mobile:false});
await call('Page.enable');await call('DOM.enable');await call('CSS.enable');
await call('Page.addScriptToEvaluateOnNewDocument',{source:'const NativeDate=Date;globalThis.Date=class extends NativeDate {constructor(...a){super(...(a.length?a:[1795915200000]))}static now(){return 1795915200000}}'});

for(const theme of ['dark','light']){
 await ev(`window.deva.config.set({theme:'${theme}'}).then(()=>location.reload())`);await wait();await wait();
 for(const width of [600,90,110]){
  await ev(`document.querySelector('.md').style.width='${width}px'`);await wait();
  const data=await ev(`JSON.stringify({glyphs:[...document.querySelectorAll('.md th,.md td')].map(x=>{const style=getComputedStyle(x),canvas=document.createElement('canvas'),ctx=canvas.getContext('2d');ctx.font=style.font;return {text:x.innerText,font:style.font,glyphs:[...x.innerText].map(c=>[c,ctx.measureText(c).width])}}),rows:[...document.querySelectorAll('.md tr')].map(x=>x.getBoundingClientRect().toJSON()),cells:[...document.querySelectorAll('.md th,.md td')].map(x=>({text:x.innerText,rect:x.getBoundingClientRect().toJSON(),wraps:(()=>{const walker=document.createTreeWalker(x,NodeFilter.SHOW_TEXT);let n;const lines=new Map();while(n=walker.nextNode()){for(let i=0;i<n.length;i++){const r=document.createRange();r.setStart(n,i);r.setEnd(n,i+1);const y=r.getBoundingClientRect().y;lines.set(y,(lines.get(y)||'')+n.data[i]);}}return [...lines.values()]})()})),table:document.querySelector('.md table').getBoundingClientRect().toJSON(),style:{verticalAlign:getComputedStyle(document.querySelector('.md td')).verticalAlign,font:getComputedStyle(document.querySelector('.md td')).font,lineHeight:getComputedStyle(document.querySelector('.md td')).lineHeight,padding:getComputedStyle(document.querySelector('.md td')).padding}})`);
  fs.writeFileSync(`${out}/table-deva-dpi${dpi}-${theme}-${width}.json`,JSON.stringify(data));const r=await call('Page.captureScreenshot',{format:'png'});fs.writeFileSync(`${out}/table-deva-dpi${dpi}-${theme}-${width}.png`,Buffer.from(r.result.data,'base64'));
 }
}
ws.close();
