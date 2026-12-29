const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:390,height:700},hasTouch:true,isMobile:true});const er=[];p.on('pageerror',e=>er.push(e.message));
await p.goto('file:///tmp/depot/outils/tactile.html');
const ev=(t)=>p.evaluate(t=>{const z=document.querySelector('.z'),q=z.getBoundingClientRect(),T=new Touch({identifier:7,target:z,clientX:q.x+30,clientY:q.y+30,radiusX:20});z.dispatchEvent(new TouchEvent(t,{changedTouches:[T],touches:t==='touchstart'?[T]:[],bubbles:true,cancelable:true}))},t);
await p.evaluate(()=>{duree=.6});
await ev('touchstart');await ev('touchend');console.log(await p.textContent('#s'));
for(let i=0;i<8;i++){await ev('touchstart');if(i%4===1){await p.waitForTimeout(200);await ev('touchcancel')}else await p.waitForTimeout(800)}
console.log(await p.innerText('#t'),er);await p.screenshot({path:'/tmp/kk/pouce.png'});await b.close()})()
