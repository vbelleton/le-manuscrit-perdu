# ---- 1.8.0, suite : sphère que l'on peut arrêter, huit morceaux du manuscrit, visage de plus en plus net, instruments, pierres de la fronde
# --- la sphère : un second appui l'arrête et garde le reste ; on peut repartir dès qu'il en reste un cinquième
r("lance(){if(this.on||!window.partie?.h||partie.busy)return;","arrete(){this.on=0;$('esprit').classList.remove('souffle');$('esprit').classList.toggle('plein',this.v>=1);if(this.a){this.a.destroy();this.a=null}son(523,.35,'sine',.08,.7);this.reprise=1},\n lance(){if(!window.partie?.h||partie.busy)return;if(this.on)return this.arrete();")
r("if(this.v<1){if(!nuit)return;","if(this.v<1){if(!nuit){if(this.v<.2)return son(150,.3,'sine',.1,.6);if(!this.reprise)return}else{")
r("return tenebres.vague(partie)}","return tenebres.vague(partie)}}")
r("this.on=1;this.t=REGL.duree*1000;","this.on=1;this.t=this.v*REGL.duree*1000;")
r("fin(){this.on=0;this.v=0;","fin(){this.on=0;this.v=0;this.reprise=0;")
r("const p=!souffle.on&&(souffle.v>=1||","const p=!souffle.on&&(souffle.v>=1||souffle.reprise&&souffle.v>=.2||")
r("manette.nomme('e'):'Touche V':'';","manette.nomme('e'):'Touche V':souffle.on?'Arrêter : '+(matchMedia('(pointer:coarse)').matches?'touche':manette.active()?manette.nomme('e'):'V'):'';")
r("les chasse. Ailleurs, pleine, elle te donne un grand élan.","les chasse. Ailleurs, pleine, elle te donne un grand élan : appuie encore pour l’arrêter et garder le reste.")
# --- « Continuer » : une fenêtre qui se ferme ne peut plus en bloquer une autre
r("function fermer(suite){if(fermant)return;const p=","function fermer(suite){if(fermant&&performance.now()-fermant<900)return;const p=")
r("caches=[];suite?.();ligne.suit()};","caches=[];try{suite?.()}finally{ligne.suit()}};")
r("return fin();fermant=1;froisse(.4);","return fin();fermant=performance.now();froisse(.4);")
r("setTimeout(()=>{fin();a.cancel();b.cancel()},560)}","setTimeout(()=>{a.cancel();b.cancel();fin()},560)}")
r("const c=$('carte'),p=$('pan'),l=c.parentNode;c.replaceChildren();","const c=$('carte'),p=$('pan'),l=c.parentNode;for(const x of[c,l])x.getAnimations?.().forEach(a=>a.cancel());c.replaceChildren();")
s=s.replace("performance.now()-ouvert<900","performance.now()-ouvert<500")
# --- moins de secousses
r("class Base extends Phaser.Scene{","{const C=Phaser.Cameras.Scene2D.Camera.prototype,K=C.shake;C.shake=function(d,f,...q){return calme.matches?this:K.call(this,d*.6,f*.28,...q)}}\nclass Base extends Phaser.Scene{")
s=s.replace("this.tweens.add({targets:[b,t],y:'-=12',duration:80,yoyo:true})","this.tweens.add({targets:[b,t],y:'-=7',duration:90,ease:'Sine.out',yoyo:true})")
# --- le manuscrit : neuf cases, un morceau par niveau à partir de la grotte ; celle du milieu reste vide
r("this.n>3?this.bilan(this.n):this.fragment(","this.fragment(")
i=s.index("const cv=el('canvas');cv.width=640;cv.height=380;");j=s.index("c.append(cv,el('p',B.fin));",i)
s=s[:i]+"const cv=el('canvas');cv.width=640;cv.height=400;cv.style.cssText='width:min(100%,480px);border-radius:12px;display:block;margin:12px 0';cv.setAttribute('role','img');const dit_n=N+(N>1?' morceaux':' morceau')+' sur 9';cv.setAttribute('aria-label','Le manuscrit : '+dit_n);dessineFragments(this,cv,N);const hm=el('h2','Le manuscrit : '+dit_n);hm.style.fontSize='28px';c.append(hm);"+s[j:]
i=s.index("function dessineFragments(");j=s.index("/* ------",i)
s=s[:i]+"""const CASES=[0,1,2,3,5,6,7,8];
function dessineFragments(sc,cv,n){const c=cv.getContext('2d'),t=document.createElement('canvas');t.width=300;t.height=180;c.fillStyle='#8b6a45';c.fillRect(0,0,cv.width,cv.height);const w=(cv.width-24)/3,h=(cv.height-24)/3;
 for(let i=0;i<9;i++){const x=6+i%3*(w+6),y=6+(i/3|0)*(h+6),k=CASES.indexOf(i)+1;if(k&&k<=n){morceau(sc,t,k);c.drawImage(t,x,y,w,h);if(k===n){c.strokeStyle='#ffc53d';c.lineWidth=5;c.strokeRect(x+2,y+2,w-4,h-4)}}else{c.fillStyle=k?'#d9c08d':'#b98d4e';c.fillRect(x,y,w,h);c.fillStyle='#8b6a45';c.font='46px Lalezar,sans-serif';c.textAlign='center';c.direction='ltr';c.fillText('?',x+w/2,y+h/2+16)}}}
"""+s[j:]
r("her=(x,y,h)=>c.drawImage(sc.textures.get('heros3').getSourceImage(),x,y,h*.95,h);","her=(x,y,h)=>c.drawImage(sc.textures.get('heros3').getSourceImage(),x,y,h*.95,h);if(N>3)return scene_(N,c,W,H,her);")
r("function morceau(sc,cv,N=1){",rd('scenes.js')+"function morceau(sc,cv,N=1){")
r("let o=[2,0,1,5,3,4],","let o=[[2,0,1,5,3,4],[1,0,3,2,5,4],[3,4,5,0,1,2],[5,1,0,3,2,4],[4,2,1,0,5,3],[0,5,2,4,1,3],[3,1,4,0,2,5],[1,2,0,4,5,3]][N-1],")
r("La montagne, le vent, les sept étoiles. Il ne manque plus qu’un seul morceau.","La montagne, le vent, les sept étoiles. Le dessin s’agrandit à chaque lieu.")
r("Tu as porté ceux que personne ne portait. Le dernier morceau du manuscrit, lui, manque toujours.","Tu as porté ceux que personne ne portait. Et quelqu’un l’avait déjà dessiné.")
r("Le dernier morceau du manuscrit manque toujours. À suivre…","Huit morceaux en place. Celui du milieu manque toujours. À suivre…")
# --- le rêve : l'image devient plus nette à chaque morceau retrouvé, jamais l'inverse
r("const f=Math.min(1,.35+n*.1);","const nb=this.vus.filter(k=>REVES[k]).length,net=k=>+(.3+.7*k/(REVES.length-1)).toFixed(3),f=net(nb),f0=net(Math.max(0,nb-1));")
s=s.replace("{d:'reve',f,vus,","{d:'reve',f,f0,vus,")
r("D=decor(li.d,{f:li.f,vus:li.vus})","D=decor(li.d,{f:li.f,f0:li.f0,vus:li.vus})")
r("j.flou=Math.round((1-f)*16);j.sansOmbre=1;j.al=.55+f*.45;","const net=t=>{const a=o.f0??f,k=Math.min(1,Math.max(0,(t-600)/3200));return a+(f-a)*k*k*(3-2*k)},regle=t=>{const q=net(t);j.flou=(1-q)*16;j.al=.55+q*.45;return q};regle(0);j.sansOmbre=1;")
r("vie=(X,t)=>{halo(800,430,300+Math.sin(t/1300)*18,'#fffdf0',.85,X);","vie=(X,t)=>{regle(t);halo(800,430,300+Math.sin(t/1300)*18,'#fffdf0',.85,X);")
r("(1.400-f*.6)","(1.400-net(t)*.6)")
# un flou qui marche partout, même là où le navigateur ne sait pas flouter un dessin
r("if(g.flou)X.filter='blur('+g.flou+'px)';","if(g.flou>.4){const k=1+g.flou*1.1,q=g.p||(g.p=el('canvas')),w=q.width=Math.max(20,432/k|0),h=q.height=Math.max(20,456/k|0),z=q.getContext('2d');z.imageSmoothingQuality='high';z.drawImage(g.s,0,0,w,h);const u=g.u||(g.u=el('canvas'));u.width=432;u.height=456;const y=u.getContext('2d');y.imageSmoothingQuality='high';y.globalAlpha=.25;for(const[a,b]of[[-1,-1],[1,-1],[-1,1],[1,1]])y.drawImage(q,a*g.flou*.7,b*g.flou*.7,432,456);y.globalAlpha=.6;y.drawImage(q,0,0,432,456)}const S_=g.flou>.4?g.u:g.s;")
s=s.replace("X.drawImage(g.s,-g.h*.474","X.drawImage(S_,-g.h*.474").replace("else X.drawImage(g.s,g.x-g.h*.474","else X.drawImage(S_,g.x-g.h*.474")
# --- un instrument trouvé : son air, puis un verset de son psaume, lu aussitôt
r("const instru={vus:","const CLE_PS={122:0,63:2,4:7,114:2,121:1,30:3,57:7,23:0,47:5,150:5};\nconst instru={vus:")
r("const b=el('button','Écouter le psaume '+I.ps);b.onclick=()=>fermer(()=>this.lecture(I,suite));","""const P=PSAUMES[I.ps],j=CLE_PS[I.ps]??0,off=DECALE(I.ps),vt=el('p','« '+P.v[j].replace(/^(Cantique[^.]*\\.( De [^.]*\\.)?|Psaume de [^.]*\\.) /,'')+' »','vers');x.append(vt,el('p','Psaume '+I.ps+'.'+(j+1+off),'ref'));
  // la voix du psaume, juste pour ce verset
  let a=0,w=0;const tais=()=>{clearTimeout(w);clearInterval(w);a?.pause?.();a=0};w=setTimeout(()=>{if($('pan').hidden||!vt.isConnected)return;voix.coupe();a=new Audio('ps/'+String(I.ps).padStart(3,'0')+'.mp3');a.volume=Math.min(1,voix.vol*1.7);if(muet)a.muted=true;const A=P.t[j],Z=P.t[j+1]??1e9;a.currentTime=Math.max(0,A-.05);a.onended=()=>{tais();vt.classList.remove('lu')};musique.sourdine(1);a.play().then(()=>{vt.classList.add('lu');souffle.lecture('inst'+I.ps,REGL.verset/100);w=setInterval(()=>{if(!vt.isConnected||$('pan').hidden||a.currentTime>=Z-.12){tais();vt.classList.remove('lu')}},60)}).catch(()=>{})},350+I.air.reduce((s,q)=>s+q[1]*.46,.7)*1000);
  const b=el('button','Écouter tout le psaume '+I.ps);b.onclick=()=>{tais();fermer(()=>this.lecture(I,suite))};""")
r("x.append(z);c.append(d);continuer(c,suite)});setTimeout(()=>this.air(I),350)}","x.append(z);c.append(d);continuer(c,()=>{tais();suite()})});setTimeout(()=>this.air(I),350)}")
# --- les cinq pierres : un compteur, et un signal quand la fronde peut servir
r("arme(vite){this.fronde=1;","sac_(){let e=$('pierres');if(!e){e=el('div');e.id='pierres';$('hud').append(e)}const t=manette.active()?manette.nomme('l'):matchMedia('(pointer:coarse)').matches?'Fronde':'X';e.hidden=!this.pris;e.replaceChildren(...Array.from({length:5},(_,i)=>el('i',null,i<this.pris?'on':'')),el('span',this.fronde?'Fronde : '+t:this.pris+' sur 5'));e.classList.remove('saute');void e.offsetWidth;e.classList.add('saute');this.events.once('shutdown',()=>e.hidden=true)}\n // la fronde sert contre les lions, les serpents et le géant : une cible au-dessus de celui que l'on peut toucher\n cible(t){const h=this.h,s=this.vise,C=[...this.lions.filter(o=>!o.e).map(o=>[o.x,o.y-54]),...this.serp.map(o=>[o.x,o.y-44]),...(this.g.e===1&&this.g.leve?[[this.g.x-10,this.g.y-150]]:[])].filter(([x,y])=>(x-h.x)*s>0&&Math.hypot(x-h.x,y+50-h.y)<560).sort((a,b)=>Math.abs(a[0]-h.x)-Math.abs(b[0]-h.x))[0];if(!this.mi)this.mi=this.add.text(0,0,'',{fontFamily:'Rubik, Arial, sans-serif',fontStyle:'700',fontSize:'20px',color:'#2a2047',backgroundColor:'#ffd34d',padding:{x:10,y:5},resolution:2}).setOrigin(.5).setDepth(24);this.mi.setVisible(!!(this.fronde&&C));if(this.fronde&&C){const k='Lance : '+(manette.active()?manette.nomme('l'):matchMedia('(pointer:coarse)').matches?'Fronde':'X');if(this.mi.text!==k)this.mi.setText(k);this.mi.setPosition(C[0],C[1]+Math.sin(t*.008)*4)}}\n arme(vite){this.fronde=1;")
r("$('tl').hidden=false;if(!vite){S.gros();bravo('Cinq pierres !');dit('Touche X : lancer une pierre.',5000)}}","$('tl').hidden=false;this.sac_();if(!vite){S.gros();bravo('Cinq pierres !');dit('Ta fronde est prête. Elle sert contre tout ce qui menace le troupeau.',5000)}}")
r("this.gain(p.x,p.y-30,25);if(this.pris===5)this.arme()}","this.gain(p.x,p.y-30,25);this.sac_();const n=this.add.text(p.x,p.y-50,this.pris+' sur 5',{fontFamily:'Lalezar, sans-serif',fontSize:'30px',color:'#d5f4ff',stroke:'#2a2047',strokeThickness:6,resolution:2}).setOrigin(.5).setDepth(24);this.tweens.add({targets:n,y:n.y-54,alpha:0,delay:350,duration:800,onComplete:()=>n.destroy()});if(this.pris===5)this.arme()}")
r("this.vie(t,dt);this.fauves(dt);this.geant(t,dt);const s=dt/1000;","this.vie(t,dt);this.fauves(dt);this.geant(t,dt);this.cible(t);const s=dt/1000;")
r('</style><meta name="robots"',"""#pierres{position:absolute;left:14px;top:104px;display:flex;align-items:center;gap:6px;background:#211a3acc;border-radius:16px;padding:6px 12px;font-weight:700}#pierres[hidden]{display:none}#pierres i{width:15px;height:12px;border-radius:50%;border:2px solid #cfd6de88}#pierres i.on{background:radial-gradient(circle at 35% 30%,#fff,#9fb0c0);border-color:#fff}#pierres span{margin-left:4px}#pierres.saute{animation:pierres .4s}@keyframes pierres{40%{transform:scale(1.15)}}
.revele .vers.lu{background:#ffe9a8;border-radius:8px}
</style><meta name="robots\"""")
