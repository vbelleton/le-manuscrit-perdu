# course et saut refaits, héroïne plus grande, plateformes lisibles
# un appui par jambe : le pied se pose sous le corps, repousse, le talon remonte, le genou passe devant
r("// héros animé en temps réel\nfunction heros3d(sc){","""// une jambe pendant la course, k de 0 à 1 : pose, appui, poussée, talon qui remonte, genou devant
const CLES=[[0,.55,.25,-.2],[.12,.24,.45,0],[.26,-.16,.34,.05],[.38,-.46,.3,.7],[.5,-.22,1.3,1.15],[.64,.55,1.7,.95],[.8,1.2,1.3,.25],[.92,.95,.5,-.2],[1,.55,.25,-.2]];
function foulee(k){k=((k%1)+1)%1;let i=0;while(CLES[i+1][0]<k)i++;const A=CLES[i],B=CLES[i+1],P=CLES[i?i-1:7],S=CLES[i+2>8?1:i+2],u=(k-A[0])/(B[0]-A[0]),h=n=>{const d0=((B[n]-P[n])/2),d1=((S[n]-A[n])/2),u2=u*u,u3=u2*u;return(2*u3-3*u2+1)*A[n]+(u3-2*u2+u)*d0+(3*u2-2*u3)*B[n]+(u3-u2)*d1};return[h(1),Math.max(.05,h(2)),h(3)]}
// l=buste penché : les jambes sont accrochées au bassin, on rattrape l'inclinaison pour que l'appui reste sous le corps
function course(k,f=1,l=.17){const[a,b,e]=foulee(k),[c,d,g]=foulee(k+.5),s=Math.cos(k*6.283),v=Math.cos((k-.44)*12.566);return{j1:(a*f+l*f),p1:.12+(b-.12)*f,j2:(c*f+l*f),p2:.12+(d-.12)*f,b1:(-s*1.05+.12)*f,b2:(s*1.05+.12)*f,c1:1.2+.35*-s*f,c2:1.2+.35*s*f,l:l*f,y:-v*2.6*f,q:-.35,e1:e*f,e2:g*f,ch:v*.12*f,t:-.03*v*f}}
// héros animé en temps réel
function heros3d(sc){""")
r("{const s=Math.sin(ph),k=Math.cos(ph),f=Math.min(1,vit/200);w={j1:s*.95*f,p1:.3+Math.max(0,k)*1.250*f,j2:-s*.95*f,p2:.3+Math.max(0,-k)*1.250*f,b1:-s*.95*f,b2:s*.95*f,c1:1.250,c2:1.250,l:.22*f,y:1-Math.abs(k)*3*f,q:-.12}}","w=course(ph/6.283,Math.min(1,vit/200))")
r("m.pose(cr?{j1:s*.95,p1:.3+Math.max(0,k)*1.250,j2:-s*.95,p2:.3+Math.max(0,-k)*1.250,b1:-s*.95,b2:s*.95,c1:1.250,c2:1.250,l:.2,y:1-Math.abs(k)*3,q:-.12,f:t*.009}","m.pose(cr?{...course(ph/6.283),f:t*.009}")
# saut : départ étiré, genoux ramassés au sommet, jambes tendues vers le sol à la descente
r("w=v.y<0?{j1:1.150,p1:1.500,j2:-.25,p2:.7,b1:2.500,b2:-.7,c1:.3,c2:.5,l:.12,y:0,q:-1.500}:{j1:.55,p1:.6,j2:-.45,p2:.9,b1:2,b2:1.700,c1:.4,c2:.4,l:.05,y:0,q:.5};","{const m=Math.max(-1,Math.min(1,v.y/420)),a=Math.max(0,-m),d=Math.max(0,m),s=1-a-d;w={j1:1.25*a+1.15*s+.62*d,p1:1.35*a+1.55*s+.35*d,j2:-.35*a+.35*s-.12*d,p2:.35*a+1.35*s+.5*d,b1:2.65*a+1.9*s+1.75*d,b2:-.95*a+.6*s+1.5*d,c1:.2*a+.5*s+.35*d,c2:.7*a+.8*s+.35*d,l:.14*a+.1*s+.06*d,y:0,q:-1.2+1.5*d,e1:.9*a+.5*s+.1*d,e2:1.1*a+.8*s+.45*d,ch:-.35*a+.9*d,t:-.18*a+.12*d}}")
r("let ph=0,yaw=.9,tas=0,air=false;const c={","let ph=0,yaw=.9,tas=0,air=false,eti=0,pla=1;const c={ch:0,e1:0,e2:0,")
r("ph+=vit*dt/1000*.058;","ph+=vit*dt/1000*.066;")
r("b.g.scale.set(1+tas*.14,1-tas*.16,1+tas*.14);","""{const but=sol?0:Math.max(-.05,Math.min(.13,-v.y/3600+.02));eti+=(but-eti)*(1-Math.exp(-dt/70));let sy=1-tas*.2+eti;
   // sous une plateforme basse, le personnage se tasse au lieu de la traverser
   if(b.peint&&D3){const E=TAILLE_/39,pied=h.body.bottom,top=h.body.top;let pl=1;for(const L of[[...(sc.physics.world.staticBodies.entries.length?sc.physics.world.staticBodies.entries:sc.physics.world.staticBodies)],[...sc.physics.world.bodies]])for(const o of L){if(!o.enable||o===h.body||!o.checkCollision.down||o.right<h.x-15||o.left>h.x+15||o.bottom>top+6||o.bottom<pied-125)continue;if(!o.immovable&&o.physicsType!==1)continue;pl=Math.min(pl,(pied-o.bottom-1)/(b.haut*TAILLE_*sy))}pla+=(Math.max(.66,pl)-pla)*(pl<pla?1:.18)}
   const sx=1/Math.sqrt(Math.max(.6,sy*pla));b.g.scale.set(sx,sy*pla,sx)}""")
r("(sol&&vit<20&&!sc.garde?.62:1.080)","(sol&&vit<20&&!sc.garde?.55:b.peint?.86:1.080)")
r("g.scale.setScalar(39);","g.scale.setScalar(b.peint?TAILLE_:39);")
r("function course(k,","const TAILLE_=46;function course(k,")
r("bag,rab,hanche:0","bag,rab,haut:2.12,hanche:0")
# ombre de contact : posée sur ce qui se trouve sous les pieds, plus petite et plus claire quand on s'élève
r("const sa=t-(sc.salto??-9e3),","""{const o=g.userData.om||(g.userData.om=A3.contact(g)),pied=h.body.bottom;let y=1e9;for(const L of[[...(sc.physics.world.staticBodies.entries.length?sc.physics.world.staticBodies.entries:sc.physics.world.staticBodies)],[...sc.physics.world.bodies]])for(const e of L)if(e.enable&&e!==h.body&&e.checkCollision.up&&(e.immovable||e.physicsType===1)&&e.right>h.x-9&&e.left<h.x+9&&e.top>=pied-7&&e.top<y&&e.width>30)y=e.top;
   const d=y-pied;o.visible=d<330&&(h.alphaV??1)>.5;if(o.visible){const k=1-Math.max(0,d)/330;o.position.set(h.x,-y+1.6,2);o.scale.set(28+16*k,1,16+7*k);o.material.opacity=.3+.55*k*k}}
   const sa=t-(sc.salto??-9e3),""")
r("return{bonhomme,ombre,aspic,brebis,biche,photo,photos,entier}}","""const contact=g=>{const c=document.createElement('canvas');c.width=c.height=64;const x=c.getContext('2d'),q=x.createRadialGradient(32,32,3,32,32,32);q.addColorStop(0,'rgba(38,12,40,.95)');q.addColorStop(.55,'rgba(38,12,40,.62)');q.addColorStop(1,'rgba(38,12,40,0)');x.fillStyle=q;x.fillRect(0,0,64,64);const p=new T.PlaneGeometry(2,2);p.rotateX(-1.571);const m=new T.Mesh(p,new T.MeshBasicMaterial({map:new T.CanvasTexture(c),transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-4,polygonOffsetUnits:-4,fog:false}));m.renderOrder=3;(g.parent||g).add(m);return m};
 return{bonhomme,ombre,aspic,brebis,biche,photo,photos,entier,contact}}""")
# lisibilité : le dessus où l'on marche est clair, la face est plus sombre avec une arête nette, le fond s'efface dans la brume
r(" function batit(s){vide();",""" const lisib=m=>{m.onBeforeCompile=o=>{o.uniforms.br={value:C(th.brume)};o.uniforms.cl={value:C(th.haut?.[0]||'#fff0cc')};
  o.vertexShader=o.vertexShader.replace('#include <common>','#include <common>\\nvarying vec3 mN,mP;').replace('#include <begin_vertex>','#include <begin_vertex>\\nmN=normal;mP=(modelMatrix*vec4(position,1.)).xyz;');
  o.fragmentShader=o.fragmentShader.replace('#include <common>','#include <common>\\nvarying vec3 mN,mP;uniform vec3 br,cl;').replace('#include <opaque_fragment>',`{float a=normalize(mN).y,av=smoothstep(-100.,-62.,mP.z)*(1.-smoothstep(90.,130.,mP.z)),de=smoothstep(.45,.8,a)*av;
   outgoingLight=mix(outgoingLight,outgoingLight*.45+cl*.62,de*.62);outgoingLight*=1.-.2*av*(1.-smoothstep(.0,.4,a));
   float lo=smoothstep(-58.,-150.,mP.z);outgoingLight=mix(outgoingLight,mix(vec3(dot(outgoingLight,vec3(.3,.59,.11))),br,.55)*.86,lo*.42);}
  #include <opaque_fragment>`)};return m};
 function batit(s){vide();""")
r("M={n:new T.MeshStandardMaterial({vertexColors:true,roughness:.85}),t:new T.MeshStandardMaterial({vertexColors:true,roughness:.92,map:p.t,bumpMap:p.b,bumpScale:th.tex==='pierre'?2.500:1.600})","M={n:lisib(new T.MeshStandardMaterial({vertexColors:true,roughness:.85})),t:lisib(new T.MeshStandardMaterial({vertexColors:true,roughness:.92,map:p.t,bumpMap:p.b,bumpScale:th.tex==='pierre'?1.6:1.2}))")
