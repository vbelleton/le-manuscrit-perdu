/* ------------------------------------------------------------------ Béthesda : cinq portiques, deux bassins, et un ange de temps en temps (Jean 5) */
const BS=[[-80,0,80,1500],[0,1000,2500,500],[620,940,130,60],[1230,940,90,60],[2500,1045,70,455],[2570,1090,660,410],[3230,1045,70,455],[3300,1000,1260,500],[4060,940,90,60],[4560,1045,70,455],[4630,1090,1130,410],[5760,620,540,880],[6300,760,150,740],[6450,880,150,620],[6600,1000,1850,500],[8450,0,80,1500]],
 BP=[[760,870,180],[1000,770,190],[1980,780,440],[2440,890,90],[3280,890,80],[3380,780,400],[3860,780,360],[4990,790,190],[5860,400,360],[6680,780,320]],
 BPO=[[1980,440,780,1000],[3380,400,780,1000],[3860,360,780,1000],[5860,360,400,620],[6680,320,780,1000]],BE=[[2500,3300],[4560,5760]],
 BR=[[80,1000],[1950,1000],[4400,1000],[5830,620],[6640,1000]],BCO=[[2900,730,0],[4880,690,1],[5650,490,2]],
 ETB=[[300,950],[440,950],[685,890],[850,820],[1060,720],[1130,720],[1275,890],[1420,950],[1780,950],[2060,730],[2200,730],[2340,730],[2120,950],[2700,1000],[2800,1000],[3010,1000],[2900,800],[2900,900],[3120,1000],[3460,730],[3580,730],[3700,730],[3940,730],[4080,730],[4105,890],[4480,950],[4760,1040],[4880,820],[5040,740],[5130,740],[5650,640],[5650,760],[5900,570],[6060,570],[6375,710],[6525,830],[6760,950],[7100,950],[7560,950],[8100,950],[28,950,1],[1100,640,1],[1860,900,1],[2200,640,1],[3820,680,1],[4660,900,1],[5085,650,1],[5950,350,1],[6130,350,1],[6840,730,1]];
class Bethesda extends Monde{
 constructor(){super('bethesda')}
 create(){this.n=4;Object.assign(this,{cy:0,agit:0,porte_:null,rang:0,libre:0});const q=this.pose_({L:8450,sols:BS,plats:BP,relais:BR,serp:[[780,1190,1000],[900,1210,1000],[1340,1590,1000],[3350,3620,1000],[3700,4040,1000],[5900,6280,620],[7120,7680,1000]],etoiles:ETB,jarre:[4500,1000,6],rouleau:[8300,1000]});this.sols.push(...BP.map(([x,y,l])=>[x,y,l,34]));
  toile(this,'malade',72,76,c=>{c.fillStyle='#c9a37a';c.beginPath();c.arc(36,14,11,0,7);c.fill();c.fillStyle='#8a7a9a';c.fillRect(24,24,24,46)});toile(this,'ange',90,120,c=>{c.fillStyle='#fff6d8';c.beginPath();c.ellipse(45,70,16,44,0,0,7);c.fill();c.beginPath();c.ellipse(22,56,10,38,.5,0,7);c.fill();c.beginPath();c.ellipse(68,56,10,38,-.5,0,7);c.fill();c.beginPath();c.arc(45,18,12,0,7);c.fill()});
  JEAU;
  if(!D3)for(const[a,b]of BE)this.add.rectangle((a+b)/2,1067,b-a,54,0x3bb0c0,.6).setDepth(9);
  const po=(x)=>this.porte(x,1000);this.d1=po(1850);this.d2=po(4300);this.d3=po(8060);
  const tx=(x,y,t)=>this.add.text(x,y,t,MOTS).setOrigin(.5).setDepth(22),s1=tx(1610,690,''),e1=n=>s1.setText('C’est lui qui guérit\ntoutes tes '+(n?'maladies. Psaume 103.3':'……'));e1(0);
  this.blocs([['richesses',1480,850],['maladies',1610,850],['victoires',1740,850]],['maladies'],e1,()=>{voix.lit([V.guerit]);this.ouvre(this.d1)});
  tx(2900,560,'Car il ordonnera à ses anges\nDe te garder dans toutes tes voies.\nPsaume 91.11');
  this.s3=tx(4085,660,'');
  const s2=tx(7390,690,''),e2=n=>s2.setText('Il envoya sa '+(n?'parole':'……')+'\net les '+(n>1?'guérit. Psaume 107.20':'……'));e2(0);
  this.b2=this.blocs([['guérit',7260,850],['colère',7390,850],['parole',7520,850]],['parole','guérit'],e2,()=>{voix.lit([V.parole]);this.leve()});
  const s4=tx(7850,690,'Près de cette piscine,\non comptait …… portiques.');this.blocs([['trois',7720,850],['cinq',7850,850],['sept',7980,850]],['cinq'],()=>s4.setText('Près de cette piscine,\non comptait cinq portiques. Jean 5.2'),()=>{this.ouvre(this.d3);dit('À Jérusalem, des archéologues ont retrouvé la piscine de Béthesda : deux grands bassins séparés par une digue.',6500)},()=>dit('Ces grands toits sur colonnes, tu les as tous traversés.',4500));
  this.mal=[[2330,0],[3660,1],[4200,2],[6930,3]].map(([x,i])=>Object.assign(this.add.image(x,966,'malade').setDepth(8),{i,e:0,vx:0,x0:x}));
  this.ange=this.add.image(2900,200,'ange').setDepth(7).setAlpha(0);this.lum=this.add.image(2900,1040,'halo').setBlendMode('ADD').setDepth(21).setAlpha(0).setScale(3,.8);
  this.jets=BCO.map(([x,y,g])=>Object.assign(this.add.tileSprite(x,1090,90,10,'eau').setOrigin(.5,1).setDepth(8).setVisible(false).setAlpha(.9),{g,ht:y,f:0}));
  if(q?.r>=1)this.ouvre(this.d1);if(q?.r>=2){this.ouvre(this.d2);this.mal.forEach(m=>{if(m.i<3)m.e=3});this.rang=3}this.compte();
  window.partie=this;$('hud').hidden=false;this.va();if(!q)dit('Encore Jérusalem ! Mais… il y a très longtemps.',4200,'heros')}
 compte(){this.s3.setText(this.rang?this.rang<3?'Éternel, mon Dieu !\n……':'Éternel, mon Dieu ! J’ai crié à toi,\net tu m’as guéri. Psaume 30.3':'')}
 // l'ange descend, touche l'eau, repart : elle ne bouillonne qu'un moment
 veille(dt){const h=this.h,z=h.x>1900&&h.x<4300?0:h.x>4300&&h.x<6100?1:-1;if(z!==this.zo){this.zo=z;this.cy=z===1?600:0;this.agit=0}if(z<0){this.ange.setAlpha(0);this.agit=0;return}const a=this.cy;this.cy+=dt;const c=this.cy,D=[[2760,2760],[4980,5340]][z],p=Phaser.Math.Clamp((c-900)/2200,0,1),q=Phaser.Math.Clamp((c-3900)/2200,0,1),s=x=>x*x*(3-2*x);
  this.ange.setAlpha(c>900&&c<6100?Math.min(1,p*5,(1-q)*5):0).setPosition(D[0]+(D[1]-D[0])*s(q),(1-s(p))*620+s(p)*905-(905-300)*s(q)*(q>0?1:0)-(1-s(p))*330);
  if(a<900&&c>=900)[1047,1319,1568,2093].forEach((f,i)=>son(f,.9,'sine',.045,1,i*.16));
  if(a<3100&&c>=3100){son(180,1.400,'sine',.12,2.600);froisse(1.200);this.eclat(D[0],1035,0xfff3b8,36)}
  this.agit=c>3100&&c<8600&&!(z===0&&this.pris_)?1:0;if(c>11200){this.cy=0;this.pris_=0}}
 guerit(m){m.e=2;m.t=this.time.now;m.y0=m.y;this.porte_=null;this.pris_=1;this.rang++;S.gros();this.eclat(m.x,m.y-20,0xfff3b8,44);this.gain(m.x,m.y-50,100);for(let i=0;i<2;i++)tresor.plus();this.compte();
  if(this.rang===1)bravo('Il marche !');if(this.rang===3){voix.lit([V.cri]);this.ouvre(this.d2)}}
 leve(){const m=this.mal[3];this.lueur=this.add.image(7100,900,'halo').setBlendMode('ADD').setDepth(21).setAlpha(0).setScale(2);this.tweens.add({targets:this.lueur,alpha:1,scale:4.500,duration:1800});son(196,2.600,'sine',.1,1.500);
  this.time.delayedCall(1500,()=>dit('« Lève-toi, prends ton lit, et marche. »',4600,'jesus'));this.time.delayedCall(4300,()=>{m.e=4;S.gros();this.eclat(m.x,m.y-10,0xfff3b8,50);this.tweens.add({targets:this.lueur,alpha:0,duration:3000});dit('Cet homme était malade depuis trente-huit ans (Jean 5.5).',5000)})}
 update(t,dt){const h=this.h,b=h.body;if(this.busy)return;this.vie(t,dt);this.veille(dt);const s=dt/1000,eau=BE.some(([a,e])=>h.x>a&&h.x<e)&&h.y>985;
  for(const j of this.jets){const on=this.agit&&(j.g===0?this.zo===0:this.zo===1&&(j.g===1?this.cy<7400:this.cy>4300));j.f+=((on?1:0)-j.f)*Math.min(1,dt*.005);const H=j.f*(1090-j.ht+30);j.setVisible(H>14);j.height=Math.max(10,H);if(j.f>.5&&on)this.colonne(j.x,70,j.ht,1100,t,dt)}
  if(eau&&Math.abs(b.velocity.x)>60&&b.blocked.down&&t>(this.cl||0)){this.cl=t+210;this.eclat(h.x,1042,0xd5f4ff,5);son(520+Math.random()*160,.09,'sine',.035,.6)}
  for(const m of this.mal){if(m.e===0&&m.i<3&&!this.porte_&&Math.abs(h.x-m.x)<46&&Math.abs(h.y-m.y)<60&&b.blocked.down){m.e=1;this.porte_=m;son(392,.3,'triangle',.1,1.300);this.une('p',1,()=>dit('Je n’ai personne pour me porter dans la piscine quand l’eau est agitée.',5200,'malade'))}
   if(m.e===1){const k=1-Math.pow(.0008,s);m.x+=(h.x-this.vise*34-m.x)*k;m.y+=(h.y+2-m.y)*Math.min(1,k*1.600);m.sens=this.vise;if(this.agit&&this.zo===0&&h.x>2500&&h.x<3300&&h.y>985)this.guerit(m)}
   else if(m.e===2){const a=(t-m.t)/1000;m.y=1011-Math.abs(Math.sin(a*5))*70*Math.max(0,1-a/2.200);if(a>2.200){m.e=3;m.but=[2620,3150,3420][m.i]}}
   else if(m.e===3){const d=(m.but||[2100,3480,3560][m.i])-m.x;m.va=Math.abs(d)>6;if(m.va){m.x+=Math.sign(d)*Math.min(Math.abs(d),120*s);m.sens=Math.sign(d)}m.y=(m.x>2570&&m.x<3230?1090:m.x>2500&&m.x<3300?1045:1000)-34}
   else if(m.e===4){m.lit=1;const d=Math.min(this.d3.o?8180:7960,Math.max(m.x,h.x+90))-m.x;m.va=d>4;if(m.va){m.x+=Math.min(d,190*s);m.sens=1}}}
  this.lum.setPosition([2900,5160][Math.max(0,this.zo)],1040).setAlpha(this.agit?.5+.2*Math.sin(t*.006):0);
  if(h.y>1330)this.tombe();
  this.une('q',h.x>6700&&h.y>900,()=>dit('Celui-là n’essaie même plus d’aller jusqu’à l’eau.',4500));
  this.bloque('a',h.x>1300&&h.x<1840&&!this.d1.o,24,'De quoi a-t-on besoin d’être guéri ?',dt);this.bloque('b',h.x>1950&&h.x<4290&&this.rang<3,34,this.porte_?'Il faut être dans l’eau au moment où elle bouge.':'Il reste quelqu’un, couché sous un portique.',dt);this.bloque('c',h.x>4600&&h.x<5760&&h.y>700,40,'Quand l’eau bouillonne, elle peut porter.',dt);
  musique.lieu=h.x<500||h.x>6250&&h.x<7100||this.zo===0&&h.x>1950&&!this.porte_?'calme':'ville'}
}
