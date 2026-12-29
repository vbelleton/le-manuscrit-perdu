# 2.33.0 : élan (une seconde de course, puis un saut plus long) ; lierre et guirlandes seulement où le mur est libre ; étal caché derrière des caisses retiré
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
# --- élan
r("souffle.on?REGL.vitesse:275;","souffle.on?REGL.vitesse:this.elanVol?355:275;\n  this.elan_(t,dt,auSol,g,d);")
r(" // un saut un peu court : il attrape le bord, puis se hisse",""" // l'élan : une seconde de course sans s'arrêter, et le prochain saut va plus loin
 elan_(t,dt,auSol,g,d){const b=this.h.body,v=b.velocity.x,c=Math.sign(v),dir=(d?1:0)-(g?1:0);
  if(auSol){if(!(t-(this.tsaut||0)<90))this.elanVol=0;if(Math.abs(v)>240&&dir===c&&!this.bas&&!this.garde&&!(this.ko>t))this.course_=(this.course_||0)+dt;else this.course_=0;
   this.elan=this.course_>900;if(this.elan&&t-(this.pous_||0)>110){this.pous_=t;this.eclat(this.h.x-c*16,b.bottom-3,0xf0dcae,2)}}
  else if(this.elanVol&&dir!==this.elanVol)this.elanVol=0}
 // un saut un peu court : il attrape le bord, puis se hisse""")
r("this.sol=-1e9;this.monte=1;this.tsaut=t;S.saut()}","this.sol=-1e9;this.monte=1;this.tsaut=t;if(this.elan&&(d||g)&&!souffle.on){this.elanVol=d?1:-1;son(520,.26,'sine',.06,1.8);this.eclat(h.x,b.bottom,0xfff0c8,9)}this.elan=this.course_=0;S.saut()}")
r("releve_();this.accro=0;","releve_();this.accro=this.elan=this.elanVol=this.course_=0;")
r("  if(t<this.geste){w.b1=1.650;w.c1=.05}","  if(sc.elan&&sol)w.l=(w.l||0)+.12;if(sc.elanVol&&!sol&&!sc.accro)w.l=(w.l||0)+.2;\n  if(t<this.geste){w.b1=1.650;w.c1=.05}")
# --- ce qui occupe déjà les murs
r("function batit(s){vide();cur=s;","const OCC=[],occupe=(x0,y0,x1,y1)=>{OCC.push([x0,y0,x1,y1])},libre=(x0,y0,x1,y1)=>!OCC.some(o=>x0<o[2]&&x1>o[0]&&y0<o[3]&&y1>o[1]);\n function batit(s){OCC.length=0;vide();cur=s;")
r("if(q<.16)continue;f(boite,X,Y+6,z+1,lw+9","if(q<.16)continue;if(z>-260)occupe(X-lw/2-(q>.55?20:8),Y-hh/2-4,X+lw/2+(q>.55?20:8),Y+hh/2+30);f(boite,X,Y+6,z+1,lw+9")
r("[Math.floor(hz(x,l,1)*4)];f(boite,x,y-44,z+2,62,96,14","[Math.floor(hz(x,l,1)*4)];if(z>-260)occupe(x-34,y-110,x+34,y);f(boite,x,y-44,z+2,62,96,14")
r(" auvent(x,y,z,l,c,sol=1000){"," auvent(x,y,z,l,c,sol=1000){occupe(x-l/2-8,y-32,x+l/2+8,sol);")
r("  // vigne qui grimpe ou retombe le long d'un mur\n","""  // la même, mais seulement où le mur est libre : elle se décale, raccourcit, ou ne pousse pas
  lierreLibre(x,y,z,h,...c){for(const H of[h,h*.75,Math.max(84,h*.55)])for(const d of[0,24,-24,48,-48,72,-72,98,-98,126,-126])if(libre(x+d-34,y-6,x+d+34,y+H+8)){occupe(x+d-50,y-6,x+d+50,y+H+8);this.lierre(x+d,y,z,H,...c);return}},
  // vigne qui grimpe ou retombe le long d'un mur
""")
r("E.lierre(x,640+h*150,-90,110+h*130)});","E.lierreLibre(x,772+h*36,-90,110+h*80)});")
r("E.lierre(x,680+h*120,-240,130+h*120)","E.lierreLibre(x,680+h*120,-240,130+h*120)")
r("semer(120,ZJ(2900),520,(x,i)=>E.guirlande(x,690,-70,400));","""{let fin=0;const H=JP.filter(p=>p[1]<800);for(const[x,y,l]of JP)occupe(x-14,y-112,x+l+14,y>800?1000:y+90);for(const[x,y,l,h]of JS)if(y>0&&h<500)occupe(x-12,y-8,x+l+12,y+h);
   semer(120,ZJ(2900),520,x=>{x=Math.max(x,fin+24);for(let k=0;k<4;k++){const p=H.find(p=>x<p[0]+p[2]+20&&x+400>p[0]-20);if(p)x=p[0]+p[2]+24}fin=x+400;if(fin<ZJ(3150))E.guirlande(x,690,-70,400)})}""")
r("for(const x of[3560,4470,6260])E.etal","for(const x of[3560,4470])E.etal")
r("E.auvent(ZJ(1850),806","E.auvent(ZJ(1850)-50,806")
r("{let fin=0;const H=JP.filter","{occupe(5330,770,5790,930);occupe(5850,600,5925,1000);let fin=0;const H=JP.filter")
r("  const sur=(x,y)=>F.some(","  if(this.scene.key==='jerusalem')for(const x of[ZJ(585),3560,4470])F.push([x-75,926,150,74]);\n  const sur=(x,y)=>F.some(")
