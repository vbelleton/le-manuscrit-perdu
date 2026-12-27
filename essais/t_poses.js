// tourne l'introduction image par image, à horloge simulée, puis mixe les voix : node v_intro.js sortie.mp4 [secondes max] (env J, F=fille, W, HH, IPS, DE=seconde de départ)
const {chromium}=require('/opt/node22/lib/node_modules/playwright'),fs=require('fs'),{spawn,spawnSync}=require('child_process');const[out,MAX]=process.argv.slice(2),IPS=+(process.env.IPS||25),dt=1000/IPS;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files','--autoplay-policy=no-user-gesture-required']});const H={'access-control-allow-origin':'*'},p=await b.newPage({viewport:{width:+(process.env.W||1280),height:+(process.env.HH||720)}});p.setDefaultTimeout(60000);p.on('pageerror',e=>console.log('ERR',e.stack.slice(0,400)));
await p.route('**/phaser.min.js',r=>r.fulfill({path:'/tmp/npmph/package/dist/phaser.min.js',headers:H}));await p.route('**/three@*/**',r=>r.fulfill({path:'/tmp/npm3/package/build/'+r.request().url().split('/').pop(),headers:H,contentType:'text/javascript'}));
await p.addInitScript(f=>{localStorage.volmus=0;localStorage.moi=localStorage.heros=f?'elle':'toi';
 const P=performance,pn=P.now.bind(P),D=Date.now,rA=requestAnimationFrame.bind(window),cA=cancelAnimationFrame.bind(window),sT=setTimeout.bind(window),cT=clearTimeout.bind(window),sI=setInterval.bind(window),cI=clearInterval.bind(window);
 let G=0,vt=0,d0=0,id=1e7,L=new Map(),F=new Map();const S=window.SONS=[];
 P.now=()=>G?vt:pn();Date.now=()=>G?d0+vt:D();
 window.requestAnimationFrame=f=>{if(!G)return rA(t=>f(t));F.set(++id,f);return id};window.cancelAnimationFrame=i=>{F.delete(i);cA(i)};
 window.setTimeout=(f,ms=0,...a)=>{if(!G)return sT(f,ms,...a);L.set(++id,{f,t:vt+ms,a});return id};window.setInterval=(f,ms,...a)=>{if(!G)return sI(f,ms,...a);L.set(++id,{f,t:vt+ms,a,r:Math.max(4,ms)});return id};
 window.clearTimeout=window.clearInterval=i=>{L.delete(i);cT(i);cI(i)};
 const ct=Object.getOwnPropertyDescriptor(BaseAudioContext.prototype,'currentTime');Object.defineProperty(BaseAudioContext.prototype,'currentTime',{get(){return G?vt/1000:ct.get.call(this)}});
 const VX=new WeakSet(),da=BaseAudioContext.prototype.decodeAudioData;BaseAudioContext.prototype.decodeAudioData=async function(b){const r=await da.call(this,b);VX.add(r);return r};
 const N=AudioBufferSourceNode.prototype,st=N.start,sp=N.stop,oe=AudioScheduledSourceNode.prototype;
 N.start=function(w=0){if(!G)return st.apply(this,arguments);const q=Math.max(w,vt/1000);if(!VX.has(this.buffer))return;this.so={t:q,d:this.buffer.duration,b:this.buffer};S.push(this.so);this.to=setTimeout(()=>this.onended?.(),(q-vt/1000+this.buffer.duration)*1000)};
 N.stop=function(){if(!this.so)return sp.apply(this,arguments);this.so.d=Math.min(this.so.d,Math.max(0,vt/1000-this.so.t));clearTimeout(this.to)};
 window.gele=()=>{vt=pn();d0=D()-vt;G=1;window.V0=vt;return 1};
 window.avance=async ms=>{const fin=vt+ms;for(;;){let m=null,k=0;for(const[i,e]of L)if(e.t<=fin&&(!m||e.t<m.t)){m=e;k=i}if(!m)break;vt=Math.max(vt,m.t);if(m.r)m.t+=m.r;else L.delete(k);try{m.f(...m.a)}catch(e){console.log(e)}await new Promise(r=>sT(r,0))}vt=fin;
  for(const a of document.getAnimations()){a.pause();const e=a.effect.getComputedTiming().endTime;if(a.currentTime+ms>=e&&e<1e7)a.finish();else a.currentTime+=ms}
  const f=[...F.values()];F.clear();for(const g of f)g(vt);await new Promise(r=>sT(r,4))};
 window.pcm=i=>{const c=S[i].b,x=c.getChannelData(0),y=new Int16Array(x.length);for(let k=0;k<x.length;k++)y[k]=Math.max(-1,Math.min(1,x[k]))*32767;let s='';const u=new Uint8Array(y.buffer);for(let k=0;k<u.length;k+=32768)s+=String.fromCharCode(...u.subarray(k,k+32768));return[btoa(s),c.sampleRate]}
},process.env.F==='fille');
await p.route('**/index.html',async r=>{const f=fs.readFileSync(process.env.PAGE||'/tmp/w/jeu/index.html','utf8');if(!f.includes('g.pose=vu;'))console.log('PAS DE CROCHET');r.fulfill({body:f.replace('g.pose=vu;','g.pose=vu;(window.POSES=window.POSES||[]).push([nom+g.cle,vu,t]);'),contentType:'text/html'})});await p.goto('http://localhost:8123/index.html');await p.waitForFunction('window.partie?.m');await p.waitForTimeout(6000);
await p.evaluate(()=>{gele();document.querySelector('#jouer').click()});

const n=(MAX||120)*20;let fini=0;for(let i=0;i<n&&!fini;i+=20)fini=await p.evaluate(async()=>{for(let i=0;i<20;i++){await avance(90);const B=document.querySelectorAll('#intror button');window.att=B.length?(window.att||0)+90:0;if(att>1500){att=0;B[0].click()}const H=document.querySelector('#intro').hidden;if(!H)window.vuI=1;else if(window.vuI)return 1}return 0});
const R=await p.evaluate(()=>window.POSES||[]);const D={};let c=0;for(const[k,q,t]of R){if(D[k]&&t-D[k][1]<350){c++;if(c<9)console.log('SURSAUT',k,D[k][0],'->',q,Math.round(t-D[k][1])+' ms')}D[k]=[q,t]}console.log(out,'changements',R.length,'sursauts',c);await b.close()})().catch(e=>{console.log('ECHEC',e.message.slice(0,400));process.exit(1)})