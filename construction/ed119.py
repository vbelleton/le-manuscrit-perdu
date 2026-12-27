# 2.11.0 : même échelle, groupe espacé, pieds posés, bras souples, mains et expressions
import json as _j
r(" let nes=0;\n const PEINTS3="," let nes=0;\n const MIMIQUES="+open('/tmp/w/mimiques.json').read()+";\n const PEINTS3=")
_r="  else{const s=Math.sin(t/560),m=Math.sin(t/2100)"
a=s.index(_r);b_=s.index("\n",a)
s=s[:a]+"""  else w=debout_(b,t);"""+s[b_:]
r("// héros animé en temps réel","""// debout : les deux semelles à plat, le bassin immobile ; seuls le buste, les épaules, la tête et les doigts vivent
const debout_=(b,t,n=0)=>{const s=Math.sin(t/620+n),m=Math.sin(t/2300+n*2),o=Math.sin(t/1700+1+n);return{...b.jambes?.(.985,.03,-.085,.02),y:0,v:0,re:s,b1:.16+s*.02+m*.05,b2:-.05-s*.015+o*.03,c1:.52+s*.03+o*.08,c2:.26-s*.02+m*.05,oa:-.19+s*.008,m1:.5+.14*m,m2:.62-.16*o,po:.04*m,l:.02,q:-1.25,ch:s*.04,t:-.02+s*.012+o*.02,tw:.05,z:.02,ty:.2*Math.max(-.7,Math.min(1,o*1.5)),tz:.02+m*.035,so:Math.max(0,Math.sin(t/3100+n)-.6)*1.6}},
// un membre qu'on relâche retombe, dépasse un peu, puis se pose : ressort amorti
 BRAS_={b1:1,b2:1,c1:1,c2:1,oa:1,tw:1},souple_=(c,V,w,dt,T_,lache,LENT={})=>{for(const n in c){if(lache&&BRAS_[n]){let r=Math.min(dt,60);while(r>0){const d=Math.min(8,r);r-=d;V[n]=(V[n]||0)+(((w[n]||0)-c[n])*.00016-(V[n]||0)*.0142)*d;c[n]+=V[n]*d}}else{const a=c[n];c[n]+=((w[n]||0)-a)*(1-Math.exp(-dt/(T_*(LENT[n]||1))));V[n]=dt>0?Math.max(-.012,Math.min(.012,(c[n]-a)/dt)):0}}},
 LENT_={b1:1.35,b2:1.35,c1:1.7,c2:1.7,ch:2,q:1.8,ty:3,tz:3,tw:1.4,z:1.6,oa:1.6,m1:2,m2:2,so:2.5,re:3,v:.6},CORPS_=()=>({ch:0,e1:0,e2:0,j1:0,p1:0,j2:0,p2:0,b1:0,b2:0,c1:.3,c2:.3,l:0,y:0,v:0,q:-1.2,t:0,tw:0,z:0,ty:0,tz:0,oa:-.19,oj:0,re:0,m1:.5,m2:.5,po:0,so:0}),
// tailles relatives, une fois pour toutes : les élèves ont la même, le professeur les dépasse d'une tête
 STATURE_={0:1,1:1,2:1.01,3:1.14,4:.97},
// l'ombre de contact : une large sous le corps, une plus dense sous chaque semelle, qui s'efface quand le pied se lève
 semelles_=(g,b)=>{const L=[0,1].map(()=>A3.contact(g));for(const m of L){m.renderOrder=4;m.userData.om=1}return(X,Y,Z,yaw,S,haut=0)=>L.forEach((m,n)=>{const p=b.pieds?.[n];if(!p){m.visible=false;return}const h=p.h*S+haut,k=Math.max(0,1-h/34),cy=Math.cos(yaw),sy=Math.sin(yaw);m.visible=k>.02;m.position.set(X+(cy*p.x+sy*p.z)*S,Y,Z+(-sy*p.x+cy*p.z)*S);m.scale.set(S*(.2+.07*(1-k)),1,S*(.13+.05*(1-k)));m.material.opacity=.85*k*k})};
// les camarades : mêmes gestes que le héros, foulée réglée sur le chemin parcouru, donc sans glisser
function marcheur_(m,i,S){const c=CORPS_(),V={};let ph=i*1.7,x0=null,yaw=.7,ch=-9e3,air=0,course0=0;return{get yaw(){return yaw},maj(o,t,dt){const dx=x0===null?0:o.x-x0;x0=o.x;const v=Math.abs(dx)/Math.max(1,dt)*1000,co=v>14;ph+=Math.abs(dx)*6.283/(PAS_*S/TAILLE_);if(co){if(!course0)course0=t}else course0=0;let w;
 if(o.vol){const d=Math.max(-1,Math.min(1,(o.vy||0)*2.2)),a=Math.max(0,-d),e=Math.max(0,d);w={j1:1.1*a+.55*e+.2,p1:1.3*a+.6*e+.2,j2:-.3*a-.15*e,p2:.4*a+.5*e+.2,b1:1.9*a+1.3*e,b2:-.7*a+.9*e,c1:.4,c2:.6,oa:.1*a+.3*e,l:.1,q:-1+e,m1:.15,m2:.15,e1:.3*a,e2:.6*a+.2*e,v:0};m.be=1}
 else if(co){w=course(ph/6.283,Math.min(1,v/200));w.m1=w.m2=.9;m.be=course0&&t-course0>900+i*300?1:0}else{w=debout_(m,t,i*1.9);w.ty+=o.regarde||0;m.be=Math.sin(t/2600+i*2.1)>.72?-1:0}
 if(air&&!o.vol)ch=t;air=o.vol;const u=(t-ch)/300;if(u<1&&!o.vol){const k=Math.sin(Math.min(1,u*1.2+.15)*Math.PI*.98)*(co?.4:1);if(!co)Object.assign(w,m.jambes(.985-.2*k,.03+.06*k,-.085,.1*k));w.l=(w.l||0)+.12*k;w.b1+=.4*k;w.b2+=-.3*k;w.oa+=.4*k}
 souple_(c,V,w,dt,co?28:46,!co&&!o.vol,LENT_);const but=co||o.vol?1.1:.62;yaw+=(but*(dx<-.05?-1:1)-yaw)*(1-Math.exp(-dt/110));m.g.rotation.y=yaw;m.pose({...c,f:t*.009,be:m.be,cil:0})}}}
// héros animé en temps réel""")
r("const c={ch:0,e1:0,e2:0,j1:0,p1:0,j2:0,p2:0,b1:0,b2:0,c1:.4,c2:.4,l:0,y:0,q:-1.200,t:0,tw:0,z:0,ty:0,tz:0,oa:0,oj:0};","const c=CORPS_(),V={};let mim=0,mimT=0,cour=0,chute=0,sem=null;")
# réception : les deux pieds restent plantés, le bassin descend et remonte
r("b2:-.55,c1:.8,c2:.75,oa:.5,l:.24,y:8,q:-.5,ch:-.35,t:.16};for(const n in R)","b2:-.55,c1:.8,c2:.75,oa:.3,l:.2,q:-.5,ch:-.35,t:.16,m1:.2,m2:.2};if(vit<=20&&b.jambes)Object.assign(w,b.jambes(.985-.27*k,.03+.09*k,-.085-.04*k,.2*k));for(const n in R)if(vit>20||!'j1j2p1p2'.includes(n))")
i_=s.index("  const T_=k<1?38:sol&&vit>20?28:52,LENT=");j_=s.index("c.f=t/110;",i_)
s=s[:i_]+"""  if(!sol&&!sc.garde){const d=Math.max(0,Math.min(1,v.y/420));w.m1??=.12+.1*d;w.m2??=.12+.1*d;w.po=.1}else if(vit>20)w.m1??=.92,w.m2??=.92;
  souple_(c,V,w,dt,k<1?38:sol&&vit>20?28:52,sol&&vit<20&&k>=1&&!sc.garde,LENT_);
  // le visage suit l'action : effort en montant, surprise en tombant, sourire après une réussite, calme le reste du temps
  if(vit>20&&sol)cour+=dt;else cour=0;if(!sol){chute+=v.y>250?dt:0}else if(air&&chute>260){mimT=t+900;mim=-1}if(sol)chute=0;
  c.be=t-(this.prise??-9e3)<1100?-1:t<mimT&&sol?mim:!sol?(v.y>240?2:1):cour>1300?1:vit<20&&Math.sin(t/2900)>.86?-1:0;c.so+=((!sol&&v.y>200?.9:!sol?.4:0)-c.so)*(sol?0:.2);"""+s[j_:]
# en l'air : jambes qui s'allongent avant de toucher
r("+(.92+.12*Math.sin(t/95))*d,p1:1.35*a+1.55*s+.8*d,","+.5*d,p1:1.35*a+1.55*s+.52*d,")
r("+.35*s-.42*d,p2:.35*a+1.35*s+(.75-.15*Math.sin(t/95))*d,","+.35*s-.12*d,p2:.35*a+1.35*s+.5*d,")
r("ch:-.35*a+.9*d,t:-.18*a+.12*d}}","ch:-.35*a+.9*d,t:-.18*a+.12*d,v:4*s}}")
r("e1:.9*a+.5*s+.1*d,e2:1.1*a+.8*s+.45*d","e1:.9*a+.5*s+.05*d,e2:1.1*a+.8*s+.2*d")
# course : la hauteur ne vient plus d'une table, mais des semelles ; petit envol entre deux appuis
r("l:l*f,y:y*f,q:-.3,","l:l*f,y:0,v:vol_(k)*f,q:-.3,")
r("function course(k,f=1,l=.24)","const vol_=k=>{k=((k%.5)+.5)%.5*40;if(k<11)return 0;const u=(k-11)/9;return 4*u*(1-u)*2.6};function course(k,f=1,l=.24)")
r("oa:-.08*f}}","oa:-.16*f,m1:.92,m2:.92}}")
# le héros est posé sur la surface dessinée, et chaque pied a son ombre
r("o.scale.set(22+21*k,1,12+9*k);o.material.opacity=.32+.66*k*k","o.scale.set(24+12*k,1,12+6*k);o.material.opacity=.3+.3*k*k;(sem||(sem=semelles_(g,b)))(h.x,-y+1.9,0,yaw,TAILLE_,Math.max(0,d))")
r("g.position.set(h.x+33*Math.sin(pi),-h.y-33*Math.cos(pi),0)","{const bas=h.body.bottom-h.y-1;g.position.set(h.x+bas*Math.sin(pi),-h.y-bas*Math.cos(pi),0)}")
# les camarades dans le niveau
a=s.index(" for(let i=0;i<5;i++)OBJ['eleve'+i]=");b_=s.index("\n",a)
s=s[:a]+""" for(let i=0;i<5;i++)OBJ['eleve'+i]=()=>{const m=A3.bonhomme(TENUES[i]),g=new T.Group(),S=TAILLE_*STATURE_[i],M=marcheur_(m,i,S);g.add(m.g);m.g.traverse(q=>{if(q.isMesh)q.castShadow=true});m.g.scale.setScalar(S);const om=A3.contact(g),se=semelles_(g,m);return{g,maj(o,t,dt){M.maj(o,t,dt);const y=o.pied??o.y+34*o.scaleX*3-4,z=o.file??-22,sol=o.sol0??y;g.position.set(o.x,-y+1,z);const h=Math.max(0,sol-y);om.position.set(0,-h+.6,0);om.scale.set(34,1,17);om.material.opacity=.6*Math.max(.25,1-h/200);se(0,-h+.9,0,M.yaw,S,h)}}};"""+s[b_:]
r("S0=U*1.040;","S0=TAILLE_*1.06;")
# le groupe : un ordre de marche, une distance entre chacun, deux files dans la profondeur
r("[[330,1.180,3,ZJ(1290)],[262,1,0,ZJ(1185)],[400,.98,1,ZJ(1385)],[205,1.020,2,ZJ(1235)],","[[405,1.180,3,ZJ(1300)],[320,1,0,ZJ(1214)],[490,.98,1,ZJ(1388)],[236,1.020,2,ZJ(1128)],")
r("Object.assign(e,{n:i,but});return e});","Object.assign(e,{n:i,but,z0:z,va_:0,pied:1000,sol0:1000,vy:0,file:{2:-46,0:-20,3:-46,1:-20,4:-24}[i]});return e});this.rang=[1,3,0,2].map(i=>this.classe.find(e=>e.n===i));")
a=s.index("  this.classe.forEach(e=>{if(e.x<e.but&&t-this.t0>1200)");b_=s.index("\n",a)
s=s[:a]+"""  const haut_=x=>{let y=1000;for(const[X,Y,L]of JS)if(Y>700&&Y<y&&x>X-14&&x<X+L+14)y=Y;return y};
  this.rang.forEach((e,i)=>{const d=Math.min(dt,50),a=this.rang[i-1],reste=e.but-e.x;let v=t-this.t0<1200+i*170||reste<1?0:e.x<h.x-60?.29:e.x<h.x+260?.235:.1;
   // jamais à la même place que le héros : on passe devant ou on le laisse filer
   const eh=e.x-h.x,vh=Math.max(0,h.body.velocity.x)/1000;if(v&&eh<0&&eh>-74&&vh>.06)v*=.5;else if(v&&eh>0&&eh<460&&vh>.06)v=Math.max(v,vh*(eh<84?1.14:eh<130?1.02:.96));
   // jamais à la même place que celui de devant : 78 pixels au moins, on ralentit en douceur à l'approche
   if(a){const ec=a.x-e.x;v=Math.min(v,ec<78?a.va_*.6:ec<120?Math.max(a.va_,.02)+(ec-78)/42*.09:v)}
   v=Math.min(v,Math.max(.03,reste/130));if(reste<1)v=0;e.va_+=(v-e.va_)*(1-Math.exp(-d/130));if(!v&&e.va_<.012)e.va_=0;e.x+=e.va_*d;
   // les caisses sur le chemin : on saute par-dessus au lieu de les traverser
   const s0=haut_(e.x);if(!e.vol){let m=s0;for(let k=20;k<=(s0-haut_(e.x+90))*.45+34;k+=12)m=Math.min(m,haut_(e.x+k));if(e.va_>.03&&m<s0-8){e.vol=1;e.vy=-Math.sqrt(2*.0021*(s0-m+34))}else if(s0>e.pied+6){e.vol=1;e.vy=0}else e.pied=s0}
   if(e.vol){e.vy+=.0021*d;e.pied+=e.vy*d;if(e.pied>=s0&&(e.vy>0||e.pied>s0)){if(e.vy>0){e.vol=0;e.vy=0}e.pied=s0}}
   e.sol0=s0;e.y=e.pied-34*e.z0+4;e.regarde=e.va_?0:Math.max(-.5,Math.min(.5,eh<0?.25:-.35));e.play((e.va_>.02?'court':'repos')+(e.n+1),true)});"""+s[b_:]
r("y=q.y-46,P=","y=q.y-(D3?84:46),P=")
# une seule matière peinte pour tout le niveau : plus de reflet, ombre colorée, touche de pinceau, contour peint sur les bords ronds
r(" const cam=new T.PerspectiveCamera(30,1,40,6000)",""" if(!T.ShaderChunk.peint_){T.ShaderChunk.peint_=1;T.ShaderChunk.common+=`
#ifdef STANDARD
float hP(vec3 p){p=fract(p*.3183+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float bP(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(hP(i),hP(i+vec3(1,0,0)),f.x),mix(hP(i+vec3(0,1,0)),hP(i+vec3(1,1,0)),f.x),f.y),mix(mix(hP(i+vec3(0,0,1)),hP(i+vec3(1,0,1)),f.x),mix(hP(i+vec3(0,1,1)),hP(i+vec3(1,1,1)),f.x),f.y),f.z);}
#endif
`;T.ShaderChunk.peinture_fragment=`#ifdef STANDARD
 if(diffuseColor.a>.93){vec3 base=diffuseColor.rgb,li=(reflectedLight.directDiffuse+reflectedLight.indirectDiffuse)/max(base,vec3(.004));mat3 vP=transpose(mat3(viewMatrix));vec3 nW=vP*normal,pW=cameraPosition+vP*(-vViewPosition);
  float t=bP(vec3(pW.x*.045+pW.y*.09,pW.y*.05-pW.x*.03,pW.z*.05))*.7+bP(vec3(pW.x*.16+pW.y*.06,pW.y*.19,pW.z*.16))*.3-.5;
  float fo=.34,b0=.66,b1=.92;
  #ifndef USE_MAP
  // les objets unis reçoivent de vraies touches : longues traînées, taches claires et sombres, contour plus franc
  float t2=bP(vec3(pW.x*.33+pW.y*.05,pW.y*.05-pW.x*.04,pW.z*.33)),t3=bP(vec3(pW.x*.09+7.,pW.y*.13,pW.z*.09));float pr=1.-smoothstep(.45,1.1,length(fwidth(pW))*.33);t2=mix(.5,t2,pr);t=t*.6+(t2-.5)*.75;fo=.55;b0=.5;b1=.84;
  base*=1.+(t2-.5)*.34+(t3-.5)*.26;base=mix(base,base*vec3(1.12,.94,.86),smoothstep(.55,.8,t3)*.7);
  #endif
  float L=dot(li,vec3(.3,.5,.2)),l2=L*(1.+t*fo),q=mix(l2,mix(.42,1.06,smoothstep(.34,.72,l2))+max(0.,l2-1.)*.55,.5);
  vec3 te=li/max(L,.001);outgoingLight=base*mix(te,vec3(1.),.25)*q;outgoingLight*=mix(vec3(.93,.78,1.06),vec3(1.03,1.,.95),smoothstep(.3,.85,q));
  float bord=1.-abs(dot(normal,normalize(vViewPosition)));bord=smoothstep(b0,b1,bord+t*.12)*(1.-smoothstep(.45,.8,abs(nW.y)));outgoingLight=mix(outgoingLight,base*vec3(.2,.1,.2)+vec3(.012,.003,.012),bord*.72);
  outgoingLight+=totalEmissiveRadiance*(1.+t*.35)*(1.-bord*.55);}
#endif
`;for(const n of['standard','physical'])T.ShaderLib[n].fragmentShader=T.ShaderLib[n].fragmentShader.replace('#include <opaque_fragment>','#include <peinture_fragment>\\n#include <opaque_fragment>')}
 const cam=new T.PerspectiveCamera(30,1,40,6000)""")
