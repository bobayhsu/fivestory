/* Voice control V1: explicit opt-in, exact wake phrase, existing controls. */
(function(){
'use strict';
if(document.getElementById('fsVoice')||window.__TIMER)return;
const R=window.SpeechRecognition||window.webkitSpeechRecognition;
const b=document.createElement('button');b.id='fsVoice';b.type='button';
b.style.cssText='position:fixed;right:12px;bottom:76px;z-index:2147483647;width:48px;height:48px;border:1px solid #fff;border-radius:50%;background:#333;color:#fff;cursor:pointer;display:grid;place-items:center;box-shadow:0 2px 8px #0005';
b.innerHTML='<svg viewBox="0 0 24 24" width="25" height="25" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><rect x="9" y="2" width="6" height="13" rx="3"/><path d="M5 10v2a7 7 0 0 0 14 0v-2M12 19v3m-4 0h8"/></svg>';
const status=document.createElement('div');status.setAttribute('role','status');status.style.cssText='position:fixed;right:68px;bottom:86px;z-index:2147483647;max-width:65vw;padding:5px 9px;border-radius:8px;background:#222;color:white;font:13px system-ui;pointer-events:none;display:none';
document.body.append(b,status);
let enabled=false,rec=null,timer=null,restart=null,last=0;
function note(s){status.textContent=s;status.style.display='block';clearTimeout(timer);timer=setTimeout(()=>status.style.display='none',4500);}
function paint(){b.style.background=enabled?'#16844c':'#333';b.title=enabled?'停止語音監聽':'啟動語音監聽：故事老師，下一頁';b.setAttribute('aria-label',b.title);b.setAttribute('aria-pressed',String(enabled));}
function stop(){enabled=false;clearTimeout(restart);try{rec?.abort()}catch(_){}paint();}
function visible(e){return !!e&&e.getClientRects().length>0&&getComputedStyle(e).visibility!=='hidden';}
function click(e){if(!visible(e))return false;e.click();return true;}
function flip(cmd){
 if(typeof slides==='undefined'||typeof cur==='undefined'||typeof show!=='function'||document.body.classList.contains('reader')||document.querySelector('#pv.open,.ovPage.open,#endPage.open,#drill.open,#fsQrModal.open')||visible(document.querySelector('#fivestoryVideoPanel'))||visible(document.querySelector('#syncExternalFrame')))return false;
 const a=document.querySelector('#stage>.slide.active');const i=Array.from(slides).indexOf(a);if(i<0)return false;cur=i;
 if(cmd==='回總覽'){jumpId('types');return true;}
 if(cmd==='下一頁'){next();return true;}if(cmd==='上一頁'){prev();return true;}return false;
}
function run(cmd){
 if(['下一頁','上一頁','回總覽'].includes(cmd))return flip(cmd);
 if(cmd==='播放影片'||cmd==='暫停影片'){const p=document.querySelector('#fivestoryVideoPanel');if(visible(p))return click(p.querySelector(cmd==='播放影片'?'#fsvPlay':'#fsvPause'));return false;}
 if(cmd==='隨機抽卡'){if(click(document.querySelector('#random-btn')))return true;for(const f of document.querySelectorAll('iframe')){if(!visible(f))continue;try{const e=f.contentDocument?.querySelector('#random-btn');if(e&&e.getClientRects().length){e.click();return true;}}catch(_){}}return false;}return false;
}
function listen(){if(!enabled)return;try{rec.start()}catch(_){stop();note('無法啟動，請再點麥克風');}}
b.addEventListener('click',e=>{e.preventDefault();e.stopImmediatePropagation();if(enabled){stop();note('語音已關閉');return;}if(!R){note('此瀏覽器不支援，請用 Chrome');return;}rec=new R();rec.lang='zh-TW';rec.continuous=true;rec.interimResults=false;rec.onresult=e=>{if(!enabled)return;for(let i=e.resultIndex;i<e.results.length;i++){if(!e.results[i].isFinal)continue;const t=e.results[i][0].transcript.replace(/[\\s，。！？、,.!?：:]/g,'').replace(/故事老师/g,'故事老師').replace(/总览/g,'總覽').replace(/暂停/g,'暫停').replace(/随机/g,'隨機');const m=t.match(/^故事老師(下一頁|下一页|上一頁|上一页|回總覽|播放影片|暫停影片|隨機抽卡)$/);if(!m||Date.now()-last<900)continue;last=Date.now();const cmd=m[1].replace(/页/g,'頁');try{note(run(cmd)?'已執行：'+cmd:'目前畫面不適用：'+cmd);}catch(_){note('指令未完成：'+cmd);}}};rec.onerror=e=>{if(e.error==='no-speech'||e.error==='aborted')return;stop();note('語音已停止：'+e.error);};rec.onend=()=>{if(enabled)restart=setTimeout(listen,350);};enabled=true;paint();note('請說：故事老師，下一頁');listen();});
window.addEventListener('pagehide',stop);paint();
})();