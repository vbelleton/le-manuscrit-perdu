# ticket 289 (pistes validées par Victor) : la lueur dorée des parchemins à ramasser du niveau de la grotte pulse doucement ;
# une jarre touchée se brise (bruit de poterie, éclats) et libère deux étoiles, et une jarre intacte scintille de temps en temps.
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120])
    s=s.replace(a,b)
r("s.hal=g;this.roul[id]=s};",
  "s.hal=g;this.tweens.add({targets:g,alpha:.45,scale:1.25,duration:900,yoyo:true,repeat:-1,ease:'Sine.inOut'});this.roul[id]=s};")
r("const vibre={on:",
"""function poterie_(){if(muet)return;try{ac=ac||new (window.AudioContext||webkitAudioContext)();const t=ac.currentTime,b=ac.createBuffer(1,ac.sampleRate*.3|0,ac.sampleRate),d=b.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=(Math.random()*2-1)*Math.exp(-i/d.length*7);
 for(const[q,f,v]of[[0,1900,.34],[.07,3100,.2],[.13,2500,.13]]){const o=ac.createBufferSource(),p=ac.createBiquadFilter(),g=ac.createGain();o.buffer=b;p.type='bandpass';p.frequency.value=f;p.Q.value=.8;g.gain.value=v;o.connect(p).connect(g).connect(ac.destination);o.start(t+q)}
 [[1240,0],[1710,.05],[980,.1],[2150,.16],[1480,.22]].forEach(([f,q])=>son(f,.09,'triangle',.07,.8,q))}catch{}}
const vibre={on:""")
r(" auSol_(){const b=this.h.body;",
""" // une jarre intacte scintille quand le héros approche
 attire_(j){this.time.addEvent({delay:1900,loop:true,callback:()=>{if(!j.pris&&!this.busy&&Math.abs(this.h.x-j.x)<520)this.eclat(j.x+(Math.random()-.5)*26,j.y-22,0xffe2a6,4)}})}
 // elle se brise : des morceaux, deux étoiles pour le sac (une seule fois), puis ce qu'elle contenait
 brise_(j,f){const x=j.x,y=j.y,h=this.h;j.setVisible(false);if(j.body)j.body.enable=false;poterie_();this.eclat(x,y,0xd98a52,26);
  toile(this,'tesson',22,18,c=>{c.fillStyle='#d98a52';c.strokeStyle='#5a2c1a';c.lineWidth=2;c.beginPath();c.moveTo(2,5);c.lineTo(13,1);c.lineTo(20,10);c.lineTo(8,16);c.closePath();c.fill();c.stroke()});
  for(let i=0;i<7;i++){const a=(i-3)*.42,t=this.add.image(x+(i-3)*5,y+(i%3-1)*12,'tesson').setDepth(12).setScale(.7+i%3*.25).setAngle(i*50);this.tweens.add({targets:t,x:x+Math.sin(a)*95,angle:t.angle+(i-3)*130,duration:720});this.tweens.add({targets:t,y:y-46-Math.cos(a)*18,duration:240,ease:'Quad.out',onComplete:()=>this.tweens.add({targets:t,y:y+26,duration:430,ease:'Quad.in',onComplete:()=>this.tweens.add({targets:t,alpha:0,delay:250,duration:350,onComplete:()=>t.destroy()})})})}
  for(let i=0;i<2;i++)if(tresor.plus('jarre-'+this.scene.key+Math.round(x)+'-'+i)){const e=this.add.image(x,y,'etoile').setDepth(12).setScale(.4);son(784+i*196,.3,'triangle',.1,1,.18+i*.12);this.tweens.add({targets:e,x:x+(i?28:-28),y:y-62,scale:1.1,duration:330,ease:'Back.out',onComplete:()=>{const x0=e.x,y0=e.y;this.tweens.add({targets:{p:0},p:1,delay:160,duration:430,ease:'Sine.in',onUpdate:(_,o)=>e.setPosition(x0+(h.x-x0)*o.p,y0+(h.y-y0)*o.p).setScale(1.1-.8*o.p),onComplete:()=>e.destroy()})}})}
  const suite=()=>this.time.delayedCall(950,()=>this.busy?suite():this.atterrit_(()=>this.busy?suite():f()));suite()}
 auSol_(){const b=this.h.body;""")
J="if(this.busy||j.pris)return;j.pris=1;j.setTint(0x776699);"
assert s.count(J)==3,s.count(J)
s=s.replace(J,"if(this.busy||j.pris)return;j.pris=1;")
r("this.gain(x,y-40,100,'tr');this.eclat(x,y,0xffd08a);this.atterrit_(()=>{this.stop();\n   jarre(","this.gain(x,y-40,100,'tr');this.brise_(j,()=>{this.stop();\n   jarre(")
r("this.jarres[i]=j;A.add.existing(j,true);","this.jarres[i]=j;A.add.existing(j,true);this.attire_(j);")
r("this.gain(jx,600,100,'tr');this.atterrit_(()=>{","this.gain(jx,600,100,'tr');this.brise_(j,()=>{")
r("j=this.jarre=this.add.image(jx,631,'jarre').setDepth(6);A.add.existing(j,true);","j=this.jarre=this.add.image(jx,631,'jarre').setDepth(6);A.add.existing(j,true);this.attire_(j);")
r("this.gain(x,y-60,100,'tr');this.atterrit_(()=>{","this.gain(x,y-60,100,'tr');this.brise_(j,()=>{")
r("j=this.jarre=this.add.image(x,y-29,'jarre').setDepth(6);A.add.existing(j,true);","j=this.jarre=this.add.image(x,y-29,'jarre').setDepth(6);A.add.existing(j,true);this.attire_(j);")
# partie reprise : une jarre déjà brisée ne revient pas
r("this.jarres[i].pris=1;this.jarres[i].setTint(0x776699)","this.jarres[i].pris=1;this.jarres[i].setVisible(false).body.enable=false")
T_="this.jarre.pris=1;this.jarre.setTint(0x776699)"
assert s.count(T_)>0
s=s.replace(T_,"this.jarre.pris=1;this.jarre.setVisible(false).body.enable=false")
r("if(q.j){j.pris=1;j.setTint(0x776699)}","if(q.j){j.pris=1;j.setVisible(false).body.enable=false}")
