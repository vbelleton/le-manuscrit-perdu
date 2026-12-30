# petits écrans : le parchemin de l'énigme grandit et revient à la ligne selon la largeur, les mots sont écrits plus gros,
# et le cadre se rapproche le temps de l'énigme. Rien ne change pour les sauts, ni sur un grand écran.
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
r("const parchemin_={\n","""const parchemin_={
 petit:s=>(s.zb||9)<1.1,
 // des lignes de longueurs voisines, jamais un mot tout seul à la fin
 lignes(t,x,L){const M=t.replace(/\\s*\\n\\s*/g,' ').split(' '),W=q=>x.measureText(q).width,pose=l=>{const R=[];let a='';for(const m of M){const b=a?a+' '+m:m;if(a&&W(b)>l){R.push(a);a=m}else a=b}R.push(a);return R};
  const n=pose(L).length;let lo=L*.4,hi=L;for(let i=0;i<8;i++){const m=(lo+hi)/2;if(pose(m).length>n||Math.max(...pose(m).map(W))>L)lo=m;else hi=m}return pose(hi)},
 // la taille du texte de la question : au moins 24 points à l'écran, sans dépasser la largeur ; le bas ne bouge pas
 ajuste(s,q,g){if(!q.active)return 0;const o=q.ini_||(q.ini_={f:parseFloat(q.style.fontSize),y:q.y,h:q.height,ls:q.style.wordWrapCallback});const e=q.scaleY;
  if(!this.petit(s)){if(q.pt_){q.pt_=0;q.style.wordWrapCallback=o.ls;q.setFontSize(o.f);q.y=o.y}return 1}
  const w=s.scale.width,X_=g?.b?.map(b=>b.x),z=X_?Math.min(this.zoom(s),w/(Math.max(...X_)-Math.min(...X_)+136)):this.zoom(s),L=Math.min(560,w/z-64),f=Math.max(o.f,Math.min(o.f*1.5,24/z));q.pt_=1;q.style.wordWrapCallback=(t,T)=>{const x=T.context;x.font=T.style._font;return this.lignes(t,x,L).join('\\n')};q.setFontSize(f);q.updateText();const bas=Math.min(o.y+(1-q.originY)*o.h,g?g.y-54:1e9);q.y=bas-(1-q.originY)*q.height;q.scaleY=e;return 1},
 // l'énigme proche, en entier dans l'écran : son milieu et le grossissement qu'il faut
 vise(s){if(!this.petit(s)||!$('titre').hidden)return null;const h=s.h,w=s.scale.width,E=s.en;
  for(const g of s.enigmes_||[]){if(!g.b[0].active)continue;const n=g.n>=g.ordre.length;if(n&&!g.finie_)g.finie_=s.time.now;if(n&&(g.muette_||s.time.now-g.finie_>2500))continue;if(this.zone(h,g))return{x:g.x,z:Math.min(this.zoom(s),w/((g.bord-PARCHEMIN_SEUILS.BORD_MARGE_PX)*2+136),E?.q&&Math.abs(E.x-g.x)<200?w/470:9)}}
  if(E&&!E.fini&&!E.q&&Math.abs(h.x-E.x)<330&&Math.abs(h.y-E.sol)<400)return{x:E.x,z:Math.min(this.zoom(s),w/470)};return null},
 // le grossissement visé pendant une énigme
 zoom:s=>Math.max(s.zb,Math.min(1.1,s.scale.width/390,(s.scale.height-60)/330)),
""")
# la question
r("ro.scaleX=k;const co=this.add.container(x,y,[ro,rb,sc]).setDepth(q.depth+.2);\n  q.setScale(1,.001);","ro.scaleX=k;const co=this.add.container(x,y,[ro,rb,sc]).setDepth(q.depth+.2);{const f=()=>{if(!q.active)return this.scale.off('resize',f);parchemin_.ajuste(this,q,g);const Y=q.y+(.5-q.originY)*q.height;co.y=Y;if(g.s)g.s.y=Y};f();this.scale.on('resize',f);this.events.once('shutdown',()=>this.scale.off('resize',f));y=co.y}\n  q.setScale(1,.001);")
r("y=q.y+(.5-q.originY)*q.height,I=(n,s)=>this.add.image(0,0,n).setScale(s),ro=","y0_=q.y+(.5-q.originY)*q.height,I=(n,s)=>this.add.image(0,0,n).setScale(s),ro=")
r("const co=this.add.container(x,y,[ro,rb,sc])","let y=y0_;const co=this.add.container(x,y,[ro,rb,sc])")
# les mots
r("if(t.width>92)t.setFontSize(21*92/t.width);","if(parchemin_.petit(this))t.setFontSize(27);if(t.width>94)t.setFontSize(parseFloat(t.style.fontSize)*94/t.width);")
# le cadre
r("  const L=this.scale.width/this.zb/2;if(!((this.nt","  const vise=parchemin_.vise(this);if(vise){zf=vise.z/this.zb;this.vise_=vise.x}\n  const L=this.scale.width/this.zb/2;if(!((this.nt")
r("  const dv=Math.min(.12,(this.game.loop.delta||16.7)/1000);","  const dv=Math.min(.12,(this.game.loop.delta||16.7)/1000);{const p=this.pv_=Math.max(0,Math.min(1,(this.pv_||0)+(vise?dv:-dv)/.7));if(p||this.pvo_){const D=Math.max(0,this.scale.width/c.zoom/2-70),k=p*p*(3-2*p);c.followOffset.x=Phaser.Math.Clamp(h.x-this.vise_,-D,D)*k;this.pvo_=p>0}}")
r("this.events.on('update',maj);this.events.once('shutdown',()=>this.events.off('update',maj));return g}","this.events.on('update',maj);this.events.once('shutdown',()=>this.events.off('update',maj));(this.enigmes_=(this.enigmes_||[]).filter(q=>q.b[0].active)).push(g);return g}")
# les touches des consignes ne rétrécissent jamais
r("kbd.t{display:inline-block;min-width:26px;","kbd.t{display:inline-block;flex:none;white-space:nowrap;box-sizing:content-box;min-width:26px;")

# en haut, sur un téléphone tenu droit : tout tient dans la largeur, la pause devient un signe
r("#aide.neuf{background:#ffd34d;","@media(orientation:portrait) and (max-width:480px){#hud #esprit{align-self:center;margin:0 2px}#hud #pause{font-size:0;width:44px;padding:0;position:relative}#hud #pause::before{content:'';position:absolute;left:50%;top:50%;width:5px;height:18px;margin:-9px 0 0 -8px;border-radius:2px;background:#fff4dc;box-shadow:11px 0 #fff4dc}}#aide.neuf{background:#ffd34d;")

r("T=this.hautT-24-52/this.zb;","T=this.hautT-24-(cou||!parchemin_.petit(this)?52:138)/this.zb;")

# cinématiques : plus de trait au bord des bouches (bords fondus) ; la bouche et les paupières reçoivent la même ombre et la même teinte que le reste du dessin
r("const ty=(b,f)=>{X.globalCompositeOperation='source-atop';X.globalAlpha=b;","const teint=X=>{const ty=(b,f)=>{X.globalCompositeOperation='source-atop';X.globalAlpha=b;")
r("ty(l.c??.22,G)}X.globalCompositeOperation='source-over';X.globalAlpha=1;","ty(l.c??.22,G)}X.globalCompositeOperation='source-over';X.globalAlpha=1};teint(X);")
r("const r={c,s,w,h,m,P,k:g.g?-1:1};","const r={c,s,w,h,m,P,k:g.g?-1:1,teint,vi:new Map()};")
r("X.drawImage(A,sx,sy,w*P.ae,h*P.ae,x*e,y*e,w*e,h*e)};if(f!=='X')","const k=sx+'|'+sy;let v=r.vi.get(k);const M=2,bx=Math.floor(x*e)-M,by=Math.floor(y*e)-M;if(!v){v=el('canvas');v.width=Math.ceil(w*e)+2*M+1;v.height=Math.ceil(h*e)+2*M+1;const Y=v.getContext('2d');Y.imageSmoothingQuality='high';Y.drawImage(A,sx,sy,w*P.ae,h*P.ae,x*e-bx,y*e-by,w*e,h*e);{const L=w*e,H=h*e,F=Math.max(3,Math.min(L,H)*.09),X0=x*e-bx,Y0=y*e-by;Y.globalCompositeOperation='destination-out';for(const[a,b,c,d]of[[0,Y0,0,Y0+F],[0,Y0+H,0,Y0+H-F]]){const G=Y.createLinearGradient(a,b,c,d);G.addColorStop(0,'#000');G.addColorStop(.4,'#000');G.addColorStop(1,'#0000');Y.fillStyle=G;Y.fillRect(0,0,v.width,v.height)}Y.globalCompositeOperation='source-over'}if(r.k<0)Y.setTransform(-1,0,0,1,r.w+r.m-bx,-r.m-by);else Y.setTransform(1,0,0,1,-r.m-bx,-r.m-by);r.teint(Y);r.vi.set(k,v)}X.drawImage(v,bx,by)};if(f!=='X')")
# un psaume lancé continue de se lire quand on ferme sa fenêtre ; il laisse parler les personnages, puis reprend
r("// une scène peinte : mêmes entrées que decor()","""const lecteur={a:0,Z:1e9,nom:'',ou:'',
 on(){return!!this.a&&!this.a.paused&&!this.a.muted},
 garde(a,nom,Z=1e9){this.stop();this.a=a;this.nom=nom;this.Z=Z;this.ou=window.partie?.scene.key;if(!voix.on)a.play().catch(()=>{})},
 stop(){const a=this.a;this.a=0;if(a){a.pause();musique.sourdine($('pan').hidden?0:1)}},
 tour(){const a=this.a;if(!a)return;a.muted=!!muet;if(a.ended||a.error||a.currentTime>=this.Z-.12||window.partie?.scene.key!==this.ou)return this.stop();const v=!voix.on&&!document.hidden;if(v&&a.paused){a.currentTime=Math.max(0,a.currentTime-.4);a.play().catch(()=>{})}else if(!v&&!a.paused)a.pause()}};
setInterval(()=>lecteur.tour(),120);
// une scène peinte : mêmes entrées que decor()""")
r("sourdine(x){if(voix.on)x=2;","sourdine(x){if(voix.on||lecteur.on())x=2;")
r("const x=voix.on?2:$('pan').hidden?0:1;","const x=voix.on||lecteur.on()?2:$('pan').hidden?0:1;")
r("let a=0,w=0;const tais=()=>{clearTimeout(w);clearInterval(w);a?.pause?.();a=0};w=setTimeout(()=>{if($('pan').hidden||!vt.isConnected)return;voix.coupe();a=new Audio(","lecteur.stop();let a=0,w=0,lu_=0;const Z=P.t[j+1]??1e9,neuf=()=>{const a=new Audio('ps/'+String(I.ps).padStart(3,'0')+'.mp3');a.volume=Math.min(1,voix.vol*1.7);if(muet)a.muted=true;a.currentTime=Math.max(0,P.t[j]-.05);return a},tais=()=>{clearTimeout(w);clearInterval(w);a?.pause?.();a=0;lu_=1},suivra=()=>{clearTimeout(w);clearInterval(w);if(!lu_){if(a)a.onended=null;lecteur.garde(a||neuf(),'Psaume '+I.ps,Z)}a=0;lu_=1};w=setTimeout(()=>{if($('pan').hidden||!vt.isConnected)return;voix.coupe();a=new Audio(")
r("const A=P.t[j],Z=P.t[j+1]??1e9;a.currentTime","const A=P.t[j];a.currentTime")
r("continuer(c,()=>{tais();suite()})});setTimeout(()=>this.air(I),350)","continuer(c,()=>{suivra();suite()})});setTimeout(()=>this.air(I),350)")
r("let a,on=0,fini=0;this.lit_=1;const stop=()=>{fini=1;this.lit_=0;clearInterval(on);a?.pause();","lecteur.stop();let a,on=0,fini=0;this.lit_=1;const stop=()=>{fini=1;this.lit_=0;clearInterval(on);if(a&&!a.ended&&!a.error&&!(a.paused&&a.currentTime)){a.onended=null;lecteur.garde(a,'Psaume '+I.ps)}else a?.pause();")
r("f.onclick=()=>{voix.coupe();fermer(ret)};d.append(f);if(p.v.length)","f.onclick=()=>fermer(ret);d.append(f);if(p.v.length)")
r("c.append(commandes_.table());{const b=el('button','Choisir les touches'","if(lecteur.a){const b=el('button','Arrêter la lecture du '+lecteur.nom.replace('P','p'),'relire');b.type='button';b.onclick=()=>{lecteur.stop();b.remove()};c.append(b)}c.append(commandes_.table());{const b=el('button','Choisir les touches'")
# le mot « Lumière » tient dans son bouton
r("#aide.neuf{background:#ffd34d;","#tact #tl{font-size:12.5px;padding:0;letter-spacing:-.2px}#aide.neuf{background:#ffd34d;")
# « Psaume gagné » ne cache plus la rangée du haut
r("#aide.neuf{background:#ffd34d;","@media(orientation:portrait) and (max-width:700px){#gagne{position:fixed;top:auto;bottom:178px;transform:translate(-50%,0)!important}}@media(max-height:460px){#gagne{font-size:14px;padding:5px 11px;left:52%}}#aide.neuf{background:#ffd34d;")
