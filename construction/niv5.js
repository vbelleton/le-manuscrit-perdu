/* ------------------------------------------------------------------ les pains : un enfant, cinq pains, deux poissons, et une foule assise dans l'herbe */
const PS_=[[-80,-400,80,1900],[0,1000,1500,500],[1640,1000,1500,500],[3140,940,160,560],[3300,880,700,620],[4000,940,160,560],[4160,1000,1400,500],[5560,920,260,580],[5820,840,520,660],[6340,920,260,580],[6600,1000,2100,500],[8700,-400,80,1900]],
 PP=[[760,870,150],[980,770,160],[1760,860,150],[1980,760,170],[2230,860,150],[4420,850,180],[4680,740,200],[4960,850,180],[5960,690,190],[6890,860,150],[7120,760,170],[7400,860,150],[7640,760,160]],
 PR=[[80,1000],[1700,1000],[3200,940],[4210,1000],[6840,1000],[8110,1000]],
 // les cinq pains et les deux poissons tombés du panier, puis la foule, puis les douze paniers
 VIVRES=[[835,810,0],[1060,710,0],[1345,945,1],[1835,800,0],[2065,700,0],[2305,800,0],[2560,945,1]],
 RANGS=[[4330,1000],[4510,850],[4780,740],[5050,850],[5300,1000],[5690,920],[5930,840],[6055,690],[6230,840],[6470,920]],
 RESTES=[[7010,965],[6965,825],[7095,965],[7165,725],[7245,725],[7330,965],[7475,825],[7565,965],[7685,725],[7760,725],[7850,965],[7935,965]],
 ETP=[[300,950],[430,950],[560,950],[800,810],[900,810],[1020,710],[1110,710],[1230,950],[1570,860],[1900,800],[2030,700],[2110,700],[2270,800],[2420,950],[2700,950],[3220,890],[3400,830],[3940,830],[4230,950],[4430,790],[4590,790],[4720,680],[4860,680],[5140,790],[5430,950],[5620,870],[6010,630],[6120,630],[6300,790],[6550,870],[7030,810],[7205,700],[7720,700],[8160,950],[8300,950],[28,950,1],[1060,610,1],[2065,590,1],[4780,580,1],[6060,520,1],[7205,600,1],[8660,950,1]],
 GENS=[{v:'#c8604a',v2:'#8a3a30',z:'#f2d9a0',e:'#8a5630',s:'#6b4a2e',p:'#d9a078',c:'#3a2418',fille:1,cheveux:'#3a2418',iris:'#6a5a2a',voile:'#f0d8a0'},{v:'#4f8a8a',v2:'#2f5f66',z:'#e6d2b0',e:'#8a5630',s:'#6b4a2e',p:'#a8704a',c:'#2a1a16',barbe:'#2a1a16',bandeau:'#e0a83a'},{v:'#e0a040',v2:'#a86a20',z:'#fff0c8',e:'#8a5630',s:'#6b4a2e',p:'#c98a5c',c:'#4a2a18',robe:1,coif:'boucles',iris:'#5a3a20'},
  {v:'#7a5f9a',v2:'#533f70',z:'#e0cdf0',e:'#8a5630',s:'#6b4a2e',p:'#b87a4e',c:'#cfc8bc',barbe:'#e0dacd',bandeau:'#c8b0e0'},{v:'#5f9a5a',v2:'#3a6a3c',z:'#f0e6b0',e:'#8a5630',s:'#6b4a2e',p:'#8a5535',c:'#1c1216',fille:1,cheveux:'#1c1216',iris:'#4a3018',voile:'#e8785a'},{v:'#d98a6a',v2:'#a0553f',z:'#ffe6c8',e:'#8a5630',s:'#6b4a2e',p:'#e9b48c',c:'#7a3a1c',robe:1,fille:1,coif:'couettes',iris:'#3f7a4a'}],
 ENFANT={v:'#f0b84a',v2:'#b87a24',z:'#fff0c0',e:'#8a5630',s:'#6b4a2e',p:'#c98a5c',c:'#3a2016',robe:1,coif:'epis',iris:'#5a3a1e'};
// des personnages dessinés une fois pour toutes : assis, debout, les mains levées
const POSES={assis:{j1:1.45,p1:.35,j2:1.3,p2:.5,b1:.5,b2:.45,c1:.9,c2:.9,y:20},joie:{j1:1.45,p1:.35,j2:1.3,p2:.5,b1:2.5,b2:1.5,c1:.5,c2:1.5,y:20},debout:{j1:.08,p1:.08,j2:-.08,p2:.08,b1:.5,b2:.4,c1:.6,c2:.6},leve:{j1:.08,p1:.08,j2:-.08,p2:.08,b1:2.35,b2:2.35,c1:.35,c2:.35}},
 pose_=(x,q,p,ry,X,Y,h)=>{if(!A3)return;const m=A3.bonhomme(q),c=el('canvas');c.width=288;c.height=304;m.sansSac();m.g.rotation.y=ry;m.pose({q:-1.2,f:X,...POSES[p]});A3.photo(m.g,72,76,4,c.getContext('2d'));m.g.traverse(o=>o.isMesh&&o.geometry.dispose());x.drawImage(c,X-h*.474,Y-h*.948,h*.948,h)};
class Pains extends Monde{
 constructor(){super('pains')}
 create(){this.n=9;Object.assign(this,{pris:0,servis:0,restes:0,panier:0,vu_:0});const q=this.pose_({L:8700,sols:PS_,plats:PP,relais:PR,serp:[[1130,1400,1000],[2620,2840,1000],[7010,7300,1000],[7480,7820,1000]],etoiles:ETP,jarre:[8430,1000,11],rouleau:[8580,1000]});this.sols.push(...PP.map(p=>[...p,34]));this.trous=[[1500,1640]];
  for(let k=0;k<3;k++)for(const e of['assis','joie'])toile(this,'foule'+k+e,720,330,x=>[0,1,2].forEach(i=>pose_(x,GENS[(k*3+i*2+(k>1))%6],e,[.7,0,-.7][i],130+i*230,322,[330,340,300][i])));
  toile(this,'gamin',230,300,x=>pose_(x,ENFANT,'debout',.6,115,292,290));for(const e of['debout','leve'])toile(this,'maitre'+e,330,400,x=>pose_(x,FAMILLE.jesus,e,-.55,165,386,384));
  const base=(cle,l,h,f)=>toile(this,cle,l,h,c=>{c.fillStyle='#e0a050';c.beginPath();c.ellipse(l/2,h/2,l*.42,h*.36,0,0,7);c.fill()});base('pain',46,34);base('poisson',56,30);base('panier',64,54);
  const tx=(x,y,t)=>this.add.text(x,y,t,MOTS).setOrigin(.5).setDepth(22);this.d1=this.porte(2920,1000);this.d2=this.porte(4085,940);this.d3=this.porte(6730,1000);this.d4=this.porte(8040,1000);
  this.enfant=this.add.image(620,1000,'gamin').setOrigin(.5,.97).setScale(.3).setDepth(8);this.maitre=this.add.image(3885,880,'maitredebout').setOrigin(.5,.965).setScale(.3).setDepth(8);this.lum=this.add.image(3885,820,'halo').setBlendMode('ADD').setDepth(7).setScale(2.4).setAlpha(.35);
  this.vv=VIVRES.map(([x,y,p],i)=>{const o=this.add.image(x,y,p?'poisson':'pain').setDepth(9);this.tweens.add({targets:o,y:y-7,duration:900+i*60,yoyo:true,repeat:-1,ease:'Sine.inOut'});return o});this.tv=tx(800,660,'');
  // la foule derrière le héros : assise, elle lève les mains quand elle reçoit
  for(const[x,y]of[[3420,880],[3700,880]])this.add.image(x,y+4,'foule'+(x%3)+'assis').setOrigin(.5,1).setScale(.24).setDepth(4).setAlpha(.96);
  this.rangs=RANGS.map(([x,y],i)=>Object.assign(this.add.image(x,y+4,'foule'+i%3+'assis').setOrigin(.5,1).setScale(.29).setDepth(7),{i,e:0,k:i%3}));this.tr=tx(4330,740,'');
  const s1=tx(3600,560,''),e1=n=>s1.setText('Les yeux de tous espèrent en toi,\nEt tu leur donnes la '+(n?'nourriture':'……')+' en son temps.\nTu ouvres ta '+(n>1?'main':'……')+'.\nPsaume 145.15-16');e1(0);this.b1=this.blocs([['main',3470,730],['fatigue',3600,730],['nourriture',3730,730]],['nourriture','main'],e1,()=>{voix.lit([V.ouvres]);this.benit()});
  this.ps=RESTES.map(([x,y],i)=>Object.assign(this.add.image(x,y,'panier').setDepth(8).setVisible(false),{i}));this.tp=tx(6640,760,'');
  tx(8290,660,'Il fit pleuvoir sur eux la manne pour nourriture,\nIl leur donna le blé du ciel.\nPsaume 78.24');
  this.main_=this.add.image(0,0,'panier').setDepth(11).setScale(.62).setVisible(false);
  if(q){if(q.r>=2){this.pris=7;this.vv.forEach(o=>o.setVisible(false));this.ouvre(this.d1);this.enfant.setPosition(3800,880)}if(q.r>=3){this.vu_=1;this.panier=1;this.maitre.setTexture('maitreleve');this.ouvre(this.d2)}if(q.r>=4){this.servis=10;this.rangs.forEach(o=>this.sert(o,1));this.ouvre(this.d3);this.ps.forEach(o=>o.setVisible(true))}if(q.r>=5){this.restes=12;this.ps.forEach(o=>{o.pris=1;o.setVisible(false)});this.ouvre(this.d4)}}
  this.compte();this.inscrit('pains');window.partie=this;$('hud').hidden=false;this.va();if(!q)dit('Toute cette foule, si loin de tout… et rien à manger.',4400,'heros')}
 compte(){const p=this.vv.filter((o,i)=>o.pris&&!VIVRES[i][2]).length,f=this.vv.filter((o,i)=>o.pris&&VIVRES[i][2]).length;this.tv.setText(this.pris<7?'Pains : '+p+' / 5\nPoissons : '+f+' / 2':'');this.tr.setText(this.servis<10?'Groupes servis : '+this.servis+' / 10':'');this.tp.setText(this.servis<10||this.restes>11?'':'Paniers : '+this.restes+' / 12')}
 // la rencontre : une courte scène, avec les mots mêmes de l'Évangile
 rencontre(){this.vu_=1;if(!A3)return;this.stop();$('introp').textContent='Passer';cinema([{d:'pains',q:'jesus',a:'jesus',t:'Donnez-leur vous-mêmes à manger.',ref:'Matthieu 14.16'},{d:'pains',q:'heros',a:'toi',t:'« Nous n’avons ici que cinq pains et deux poissons. »',ref:'Matthieu 14.17'},{d:'pains',q:'jesus',a:'jesus',t:'Apportez-les-moi.',ref:'Matthieu 14.18'},{d:'pains',q:'enfant',a:'enfant',t:'Tenez. C’est tout ce que j’ai.',ms:1400}],()=>this.va())}
 benit(){this.maitre.setTexture('maitreleve');this.tweens.add({targets:this.lum,scale:6,alpha:.95,duration:1800,yoyo:true,hold:900});son(196,2.6,'sine',.1,1.5);this.panier=1;this.time.delayedCall(1500,()=>{this.eclat(this.h.x,this.h.y-40,0xffe2a6,30);S.gros();this.ouvre(this.d2)});this.time.delayedCall(2600,()=>dit('Le panier est à toi. Donne du pain à chaque groupe.',4600))}
 sert(o,vite){o.e=1;if(vite){o.setTexture('foule'+o.k+'joie');return}this.servis++;const h=this.h;for(let i=0;i<4;i++){const p=this.add.image(h.x,h.y-20,'pain').setDepth(12).setScale(.8),X=o.x-48+i*32,Y=o.y-46;this.tweens.add({targets:{p:0},p:1,delay:i*90,duration:460,ease:'Sine.inOut',onUpdate:(_,k)=>p.setPosition(h.x+(X-h.x)*k.p,h.y-20+(Y-h.y+20)*k.p-Math.sin(k.p*Math.PI)*70),onComplete:()=>{p.destroy();if(i===3)o.setTexture('foule'+o.k+'joie')}})}
  [523,659,784,1047].forEach((f,i)=>son(f*(1+(this.servis%3)*.12),.35,'triangle',.08,1,i*.08));this.eclat(o.x,o.y-50,0xffe2a6,12);this.gain(o.x,o.y-96,40);this.tweens.add({targets:o,scaleY:.31,duration:160,yoyo:true,repeat:2});this.compte();
  if(this.servis===3)dit('Cinq pains… et j’en ai déjà donné douze. Le panier est encore plein !',5200,'heros');
  if(this.servis===10){S.gros();jeuPts.plus(200);bravo('Tous ont mangé !');this.time.delayedCall(2600,()=>dit('« Ramassez les morceaux qui restent, afin que rien ne se perde. »',5600,'jesus'));this.ps.forEach(p=>p.setVisible(true));this.ouvre(this.d3)}}
 // le sol sous un point, pour l'enfant qui suit
 bas_(x){return Math.min(...PS_.filter(s=>s[1]>0&&x>=s[0]&&x<s[0]+s[2]).map(s=>s[1]),1000)}
 update(t,dt){const h=this.h;if(this.busy)return;this.vie(t,dt);const s=dt/1000;
  this.vv.forEach((o,i)=>{if(o.pris||!o.visible||Math.abs(h.x-o.x)>42||Math.abs(h.y-o.y)>54)return;o.pris=1;o.setVisible(false);this.pris++;son(480+this.pris*70,.3,'triangle',.1,1.4);this.eclat(o.x,o.y,0xffd98a,14);this.gain(o.x,o.y-30,40);this.compte();if(this.pris===7){S.gros();bravo('Cinq pains et deux poissons !');this.ouvre(this.d1)}});
  this.une('a',h.x>500&&this.pris<7,()=>dit('Mon panier s’est renversé ! Cinq pains et deux poissons, ils ont roulé partout.',5600,'enfant'));
  // l'enfant accourt avec son panier dès que tout est retrouvé
  if(this.pris===7&&this.enfant.x<3800){const e=this.enfant,x=Math.min(3800,Math.max(e.x,h.x-620)+Math.max(0,Math.min(330,h.x+70-e.x))*s);e.x=x;const y=this.bas_(x);e.y+=(y-e.y)*Math.min(1,dt*.02);e.setAngle(Math.sin(t*.014)*4)}else this.enfant.setAngle(0);
  if(!this.vu_&&this.pris===7&&h.x>3400&&h.body.blocked.down)return this.rencontre();
  this.main_.setVisible(!!this.panier&&!this.fini).setPosition(h.x-this.vise*4,h.y-66+Math.sin(t*.005)*3);
  if(this.panier)for(const o of this.rangs)if(!o.e&&Math.abs(h.x-o.x)<78&&Math.abs(h.y-(o.y-36))<64)this.sert(o);
  for(const o of this.ps)if(o.visible&&!o.pris&&Math.abs(h.x-o.x)<44&&Math.abs(h.y-o.y)<56){o.pris=1;o.setVisible(false);this.restes++;son(523+this.restes*45,.3,'triangle',.1,1.4);this.eclat(o.x,o.y,0xffd98a,12);this.gain(o.x,o.y-30,30);this.compte();if(this.restes===12){S.gros();bravo('Douze paniers !');this.ouvre(this.d4);this.time.delayedCall(2300,()=>dit('Il en reste plus qu’au départ.',3600,'heros'))}}
  // le blé du ciel
  if(h.x>8060&&t>(this.ble||0)){this.ble=t+110;const o=this.add.image(8080+Math.random()*560,380,'grain').setTint(0xffe2a6).setDepth(20).setScale(1.4);this.tweens.add({targets:o,y:990,x:o.x-40+Math.random()*80,angle:300,duration:2400+Math.random()*900,onComplete:()=>o.destroy()})}
  if(h.y>1330)this.tombe();
  this.bloque('a',h.x>2500&&h.x<2915&&this.pris<7,14,'Il manque quelque chose dans le panier. Regarde aussi en hauteur.',dt);this.bloque('b',h.x>3340&&h.x<4080&&this.vu_&&!this.panier,24,'Que donne Dieu, et avec quoi le donne-t-il ?',dt);this.bloque('c',h.x>6350&&h.x<6725&&this.servis<10,12,'Quelqu’un n’a pas encore mangé. Regarde aussi sur les hauteurs.',dt);this.bloque('d',h.x>7750&&h.x<8035&&this.restes<12,14,'Il reste des paniers derrière toi.',dt);
  musique.lieu=h.x<560||h.x>3300&&h.x<4100||h.x>8060?'calme':'course'}
}
