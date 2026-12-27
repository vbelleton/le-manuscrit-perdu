 // ---- la camarade rousse : tête et chevelure sculptées d'après le dessin de référence
 const bruitG=`float hh(vec2 p){return fract(sin(dot(p,vec2(41.3,289.1)))*43758.5);}float br(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hh(i),hh(i+vec2(1,0)),f.x),mix(hh(i+vec2(0,1)),hh(i+vec2(1,1)),f.x),f.y);}float fb(vec2 p){return br(p)*.55+br(p*2.1+7.)*.3+br(p*4.3+3.)*.15;}`;
 const traitM=(ep,c,vs,U={})=>new T.ShaderMaterial({side:T.BackSide,uniforms:{gon:{value:ep},...U},vertexShader:vs,fragmentShader:`void main(){gl_FragColor=vec4(${c},1.);}`});
 let rousseG=null;function rousseGeo(){if(rousseG)return rousseG;const G=rousseG={};
  // la tête : un vrai crâne, puis front, arcades, orbites creuses, pommettes, joues, nez avec arête et pointe, lèvres, menton
  const A=150,E=116,P=[],D=[],I=[],CR=[],ga=(x,s)=>Math.exp(-x*x/(s*s)),W_=A+1;for(let j=0;j<=E;j++)for(let i=0;i<=A;i++){const ta=i/A*2-1,a=Math.sign(ta)*Math.pow(Math.abs(ta),1.45)*Math.PI,e=(j/E-.5)*Math.PI,c=Math.cos(e),d=[Math.sin(a)*c,Math.sin(e),Math.cos(a)*c],b=Math.abs(a),av=lisse_(1.5,.9,b);
    let x=d[0]*.300,y=d[1]*(d[1]>0?.335:.322),z=d[2]*(d[2]>0?.268:.315),q=0;
    // la mâchoire se resserre en douceur vers le menton
    const m=lisse_(-.25,-1.2,e);x*=1-.03*m;
    // front haut et bombé, arcades, creux à la racine du nez
    q+=.030*ga(b,.75)*ga(e-.92,.36);for(const[ca,ce,h]of[[-.46,.66,.026],[.45,.62,.024]])q+=h*ga(a-ca,.30)*ga(e-ce+.09*((a-ca)/.3)**2,.125);q-=.008*ga(a-.01,.20)*ga(e-.36,.18);
    // tempes et orbites
    x-=Math.sign(a)*.022*ga(b-1.15,.28)*ga(e-.25,.38);
    for(const[ca,ce,l,h]of YR){const w=Math.hypot((a-ca)/l,(e-ce)/h);q-=.060*lisse_(1.10,.55,w)}
    // pommettes, puis joues rondes et le creux dessous
    q+=.028*ga(b-.76,.28)*ga(e+.21+.25*(b-.76),.17);x+=Math.sign(a)*.014*ga(b-.95,.36)*ga(e+.25,.24);q+=.040*ga(b-.62,.30)*ga(e+.48,.24);x+=Math.sign(a)*.030*ga(b-.95,.42)*ga(e+.70,.36);
    // nez : arête qui descend, pointe ronde relevée, ailes
    {const t=lisse_(.34,-.24,e)*lisse_(-.47,-.36,e);q+=(.008+.020*lisse_(.3,-.2,e))*ga(a-.012,.10+.05*lisse_(.1,-.3,e))*t;q+=.038*Math.exp(-Math.pow(((a-.018)/.155)**2+((e+.275)/(e<-.275?.115:.14))**2,1.5));for(const u of[-1,1])q+=.010*ga(a-.018-u*.13,.06)*ga(e+.33,.06)}
    // bouche : le volume autour des dents, deux lèvres, le creux sous la lèvre, puis le menton
    q+=.030*ga(a-.03,.40)*ga(e+.60,.22);const cb=.06*((a-.07)/.3)**2;q+=.014*ga(a-.05,.24)*ga(e+.505-cb,.055);q-=.012*ga(a-.06,.30)*ga(e+.585-cb,.040);q+=.020*ga(a-.06,.20)*ga(e+.69-cb,.070);q-=.014*ga(a-.04,.28)*ga(e+.83,.075);q-=.012*ga(a-.02,.05)*ga(e+.44,.05);
    for(const u of[-1,1])q-=.004*ga(a-.05-u*(.36+.18*(-.42-e)),.07)*ga(e+.50,.13);
    const me=ga(a-.02,.42)*ga(e+.98,.24);q+=.098*me;y-=.010*me;q+=.030*ga(b-.75,.38)*ga(e+.92,.24);
    z+=q*av;x+=d[0]*q*.30*av;P.push(x,y,z);D.push(a,e);CR.push(q*av);if(j<E&&i<A){const k=j*W_+i;I.push(k,k+1,k+W_,k+1,k+W_+1,k+W_)}}
  // creux et bosses, pour que la peinture assombrisse les uns et éclaire les autres
  const C2=new Float32Array(CR.length),flou=(S,R,r)=>{const T_=new Float32Array(S.length);for(let j=0;j<=E;j++)for(let i=0;i<=A;i++){let t=0,n=0;for(let k=-r;k<=r;k++){const u=i+k;if(u>=0&&u<=A){t+=S[j*W_+u];n++}}T_[j*W_+i]=t/n}for(let j=0;j<=E;j++)for(let i=0;i<=A;i++){let t=0,n=0;for(let k=-r;k<=r;k++){const u=j+k;if(u>=0&&u<=E){t+=T_[u*W_+i];n++}}R[j*W_+i]=t/n}return R},B1=flou(flou(CR,new Float32Array(CR.length),4),C2,4);
  const g=G.tete=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('dir',new T.Float32BufferAttribute(D,2));g.setAttribute('cr',new T.Float32BufferAttribute(CR.map((v,i)=>(v-B1[i])*60),1));g.setIndex(I);g.computeVertexNormals();{const n=g.attributes.normal;for(let j=0;j<=E;j++){const a=j*(A+1),b=a+A;for(let k=0;k<3;k++){const v=(n.array[a*3+k]+n.array[b*3+k])/2;n.array[a*3+k]=n.array[b*3+k]=v}}}
  // paupières : une coque de peau autour du globe, dont le bord descend quand l'œil se ferme ; les cils partent de ce bord
  const pau=(haut)=>{const p=[],q=[],nl=26,nv=9;for(let j=0;j<=nv;j++)for(let i=0;i<=nl;i++){p.push((i/nl*2-1)*1.38,j/nv,0);if(j<nv&&i<nl){const k=j*(nl+1)+i;haut?q.push(k,k+1,k+nl+1,k+1,k+nl+2,k+nl+1):q.push(k,k+nl+1,k+1,k+1,k+nl+1,k+nl+2)}}
   if(haut)for(const[l,lo]of[[.80,.44],[.62,.50],[.40,.42]]){const b=p.length/3;for(let i=0;i<=5;i++)for(const u of[-1,1])p.push(l+u*.11*(1-i/5),-1-i/5*lo,u);for(let i=0;i<5;i++){const k=b+i*2;q.push(k,k+1,k+2,k+1,k+3,k+2)}}
   const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setIndex(q);return g};G.pau=[pau(1),pau(0)];G.globe=new T.SphereGeometry(1,40,30);
  // les boucles ondulent aussi d'avant en arrière, pour se lire de profil
  const boucles_=(pt,ph,sous)=>{const c=new T.CatmullRomCurve3(pt.map(p=>new T.Vector3(...p)),false,'centripetal'),R=[];for(let i=0;i<=26;i++){const p=c.getPoint(i/26),k=sous||pt.length<6?0:lisse_(.12,-.25,p.y);p.z+=.075*k*Math.sin(p.y*11.5+ph*7);p.x+=.045*k*Math.sin(p.y*10+ph*11);R.push(p)}return R};
  G.oreille=new T.SphereGeometry(1,20,16);
  // les cheveux, d'après la version peinte : une nappe lisse qui part de la raie, se partage en grandes mèches et finit en pointes ondulées
  // pour chaque côté, quatre mèches guides (du front à la nuque), chacune en sept points de la raie à la pointe
  const NU=[[[.0,.385,-.10],[.0,.365,-.20],[.0,.235,-.335],[.0,.0,-.385],[.0,-.22,-.365],[.0,-.42,-.35],[.0,-.60,-.38]]],
   GA=[[[-.085,.350,.165],[-.165,.300,.190],[-.268,.165,.135],[-.330,.01,-.02],[-.335,-.17,-.09],[-.335,-.34,-.11],[-.40,-.48,-.08]],[[-.075,.388,.07],[-.19,.345,.06],[-.305,.215,.0],[-.358,.0,-.11],[-.345,-.2,-.16],[-.345,-.41,-.17],[-.40,-.58,-.16]],[[-.05,.396,-.04],[-.15,.372,-.09],[-.255,.24,-.20],[-.298,.0,-.28],[-.272,-.22,-.29],[-.255,-.43,-.29],[-.285,-.62,-.31]],NU[0]],
   DR=[[[-.085,.352,.165],[.03,.318,.243],[.205,.215,.245],[.330,.06,.130],[.345,-.14,.035],[.325,-.31,-.01],[.385,-.44,.03]],[[-.075,.390,.07],[.12,.375,.10],[.318,.225,.04],[.366,.0,-.05],[.348,-.2,-.10],[.34,-.41,-.12],[.395,-.56,-.10]],[[-.05,.398,-.04],[.10,.382,-.09],[.258,.24,-.19],[.302,.0,-.27],[.275,-.22,-.28],[.262,-.43,-.28],[.295,-.61,-.30]],NU[0]];
  const cr_=(a,b,c,d,t)=>.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t*t*t),al=(a,b)=>{const x=Math.sin(a*91.7+b*47.3)*4375.5;return x-Math.floor(x)};
  // un point de la nappe : w = 0 au front, 1 au milieu du dos ; t = 0 à la raie, 1 à la pointe
  const nappe=(g,w,t)=>{const K=g?GA:DR,q=k=>{const k0=Math.max(0,k);return k>3?(g?DR:GA)[2]:K[Math.min(3,k0)]},W=w*3,i=Math.min(2,Math.floor(W)),fw=W-i,T_=Math.min(1,t)*6,j=Math.min(5,Math.floor(T_)),ft=T_-j,L=k=>[0,1,2].map(n=>{const c=q(k),e=m=>m<0?2*c[0][n]-c[1][n]:m>6?2*c[6][n]-c[5][n]:c[m][n];return cr_(e(j-1),e(j),e(j+1),e(j+2),ft)});
   const a=L(i-1),b=L(i),c=L(i+1),d=L(i+2);return[0,1,2].map(n=>cr_(i?a[n]:2*b[n]-c[n],b[n],c[n],d[n],fw))};
  const Q=[],S=[],J=[],AV=[],NT=44,NW=100,LB=5,v3=(...a)=>new T.Vector3(...a);
  for(const g of[1,0]){const lob=w=>Math.min(LB-1,Math.floor(w*LB)),bo=w=>Math.pow(Math.abs(Math.sin(Math.PI*LB*Math.pow(w,.92))),.62),li=w=>Math.min(LB-1,Math.floor(Math.pow(w,.92)*LB));
   for(const de of[0,1]){const b=Q.length/3;for(let i=0;i<=NW;i++){const w=i/NW,B=bo(w),h=al(li(w)+1,g+2),bout=1-.20*(1-B)*(1-.4*de)-.11*h;for(let k=0;k<=NT;k++){const s=k/NT,t=s*bout,p=v3(...nappe(g,w,t)),e=.004,du=v3(...nappe(g,Math.min(1,w+e),t)).sub(v3(...nappe(g,Math.max(0,w-e),t))),dt=v3(...nappe(g,w,Math.min(1,t+e))).sub(v3(...nappe(g,w,Math.max(0,t-e)))),n=v3().crossVectors(du,dt).normalize();if(n.dot(v3(p.x,Math.max(0,p.y)+.02,p.z+.05))<0)n.negate();du.normalize();
     const f=lisse_(.35,1,s),ha=lisse_(0,.12,s)*Math.min(1,s*7),am=.014*ha+.060*f,ep=.034*Math.sqrt(Math.max(0,1-Math.pow(s,6)))*Math.min(1,.25+w*8);
     p.addScaledVector(n,am*(B-.35)-(de?ep*(1+.5*f):0));
     // l'ondulation : de côté et d'avant en arrière, d'une seule vague pour que les mèches restent ensemble
     const on=7.2*s+2.6*w+g*1.1;const bt=lisse_(.80,1,s),an=.8+.5*h;p.addScaledVector(du,.046*an*f*Math.sin(on+h*1.2)*(1-w**6));p.addScaledVector(n,.052*an*f*Math.sin(on+1.3+h)+.085*bt*bt*(.5+h));p.y+=.035*bt*bt*h;
     Q.push(p.x,p.y,p.z);S.push(s,Math.pow(w,.92)*LB*Math.PI,.31+g*.4,de?-1.15:1.15);AV.push(K_(g,w));if(i<NW&&k<NT){const q=b+i*(NT+1)+k,c=[q,q+1,q+NT+1,q+1,q+NT+2,q+NT+1];if(!!g===!de)c.reverse();J.push(...c)}}}}
   // les bords : le devant et les pointes ferment l'épaisseur
   const o=Q.length/3-2*(NW+1)*(NT+1),d=(NW+1)*(NT+1),ferme=(a,b)=>{const c=[a,b,a+d,b,b+d,a+d];J.push(...c,...[...c].reverse())};for(let k=0;k<NT;k++)ferme(o+k,o+k+1);for(let i=0;i<NW;i++)ferme(o+i*(NT+1)+NT,o+(i+1)*(NT+1)+NT)}
  function K_(g,w){const K=g?GA:DR,W=w*3,i=Math.min(2,Math.floor(W)),m=k=>K[k].reduce((x,p)=>x+p[2],0)/7;return m(i)+(m(i+1)-m(i))*(W-i)}
  const h=G.cheveux=new T.BufferGeometry();h.setAttribute('position',new T.Float32BufferAttribute(Q,3));h.setAttribute('me',new T.Float32BufferAttribute(S,4));h.setAttribute('av',new T.Float32BufferAttribute(AV,1));h.setIndex(J);h.computeVertexNormals();
  return G}
 const YR=[[-.44,.11,.42,.50],[.425,.085,.385,.45]];
 // toute la chevelure plie ensemble, plus on descend plus elle traîne ; une onde la parcourt en course
 const chevV=`varying vec3 gl;attribute vec4 me;attribute float av;uniform float gon,vent,tt,dec,sau;varying vec3 n;varying vec4 u;varying float hy;
  vec3 plie(vec3 p){float h=1.-exp(-max(.16-p.y,0.)*1.7),ar=smoothstep(.12,-.2,av),v=min(vent,1.25),k=h*mix(.35,1.,ar),on=tt*(2.1+4.2*v)+me.z*1.7;
   float th=v*(.34*k+.36*k*k)+(.02+.1*v)*k*sin(on-h*4.2);vec2 c=vec2(.02,-.06);vec2 q=p.yz-c;p.yz=c+vec2(q.x*cos(th)+q.y*sin(th)*.55,q.y*cos(th*.5)+q.x*sin(th));
   p.x+=(.012+.05*v)*k*sin(on*.83-h*5.+1.3);p.y+=(.006+.06*v)*k*sin(on*1.1-h*6.5)+sau*k*(1.+k)+.10*v*k*k;
   float d=dec*k*(1.+.4*k);p.xz=vec2(p.x*cos(d)+p.z*sin(d),-p.x*sin(d)+p.z*cos(d));return p;}
  void main(){u=me;hy=position.y;gl=normalMatrix*normalize(vec3(position.x*1.25,(position.y+.12)*.95,position.z+.10));vec3 p=plie(position+normal*gon),a=normalize(abs(normal.y)<.9?cross(normal,vec3(0.,1.,0.)):vec3(1.,0.,0.)),b=cross(normal,a),p0=plie(position);n=normalMatrix*normalize(cross(plie(position+a*.01)-p0,plie(position+b*.01)-p0));vec4 o=modelViewMatrix*vec4(p,1.),c=projectionMatrix*o,c2=projectionMatrix*(o-vec4(0.,0.,step(.001,gon)*.6*length(modelViewMatrix[0].xyz),0.));c.z=c2.z/c2.w*c.w;gl_Position=c;}`;
 const chevF=bruitG+`varying vec3 gl;varying vec3 n;varying vec4 u;varying float hy;void main(){vec3 m=normalize(n);if(!gl_FrontFacing)m=-m;vec3 G=normalize(gl),e=normalize(mix(m,G,.5));float s=u.x,a=u.y,L=abs(u.w),sl=s*L;
   float B=abs(sin(a)),pl=clamp(1.3-1.1*fwidth(a),0.,1.),fi=fb(vec2(a*2.6+u.z*9.,s*2.2)),l=dot(e,normalize(vec3(-.42,.66,.58)));
   float q=.46+l*.42+(fi-.5)*.26;q-=.14*smoothstep(-.1,-.75,hy)+.18*smoothstep(.35,-.35,m.z);
   vec3 k=mix(vec3(.47,.105,.075),vec3(.70,.195,.095),smoothstep(.02,.32,q));k=mix(k,vec3(.855,.315,.150),smoothstep(.28,.52,q));k=mix(k,vec3(.930,.430,.215),smoothstep(.56,.84,q));
   // sillons peints : entre deux grandes mèches, puis quelques traits fins dans chacune
   k*=mix(vec3(.62,.46,.50),vec3(1.),smoothstep(.02,.34,B+.10*(fi-.5)));float tr=abs(sin(a*3.+1.6*sin(s*5.+a)));k*=mix(vec3(1.),vec3(.84,.74,.74),pl*smoothstep(.16,.03,tr)*smoothstep(.10,.35,s)*.8);
   // reflets : une couronne de touches claires en haut du crâne, quelques-unes sur les vagues
   float rf=smoothstep(.52,.72,br(vec2(a*2.4+3.,s*3.)))*smoothstep(.10,.17,s)*smoothstep(.36,.26,s)*smoothstep(.15,.6,l);rf+=.55*smoothstep(.60,.80,br(vec2(a*1.9+9.,s*6.)))*smoothstep(.5,.6,s)*smoothstep(.35,.8,l);k=mix(k,vec3(1.,.74,.52),clamp(rf,0.,1.)*.75*(.4+.6*pl));
   if(u.w<0.)k*=vec3(.60,.50,.54);
   float r=pow(1.-abs(G.z),2.6)*smoothstep(0.,.8,G.x*.8+G.y*.6);k=mix(k,min(k*1.12+vec3(.16,.08,.03),1.),smoothstep(.3,.6,r)*.4);gl_FragColor=vec4(k,1.);}`;
 const teteV=`attribute vec2 dir;attribute float cr;uniform float gon;varying vec3 n,q;varying vec2 u;varying float cx;void main(){u=dir;q=position;cx=cr;n=normalMatrix*normal;vec4 o=modelViewMatrix*vec4(position+normal*gon,1.),c=projectionMatrix*o,c2=projectionMatrix*(o-vec4(0.,0.,step(.001,gon)*.075*length(modelViewMatrix[0].xyz),0.));c.z=c2.z/c2.w*c.w;gl_Position=c;}`;
 const peauG=`vec3 peau(vec3 k,vec3 m,float f){float l=dot(m,normalize(vec3(-.46,.62,.58)));
   // lumière chaude d'un côté, ombre brune de l'autre, avec un bord peint entre les deux
   k*=mix(vec3(.76,.57,.56),vec3(1.),smoothstep(-.48,.26,l+.22*(f-.5)));k=mix(k,k*vec3(1.09,1.08,1.05)+vec3(.02,.015,.0),smoothstep(.62,.95,l+.12*(f-.5)));
   float r=pow(1.-abs(m.z),2.6)*smoothstep(0.,.8,m.x*.8+m.y*.5);return mix(k,min(k*1.10+vec3(.16,.07,.02),1.),smoothstep(.3,.6,r)*.35);}`;
 const teteF=bruitG+peauG+`uniform float so,ou,la,joie;varying vec3 n,q;varying vec2 u;varying float cx;const float B=.010;
  void main(){vec3 m=normalize(n);if(!gl_FrontFacing)m=-m;vec2 p=u;float f=fb(p*vec2(6.,8.)),g=br(p*vec2(19.,13.));
   vec3 k=mix(vec3(.945,.690,.550),vec3(.985,.790,.655),smoothstep(.1,.85,f*.42+.32+.2*m.y));
   // rose des joues, du nez et du menton, posé en touches
   k=mix(k,vec3(.90,.42,.30),.72*exp(-(pow((abs(p.x)-.72)/.26,2.)+pow((p.y+.36)/.16,2.)))*(.7+.6*g));k=mix(k,vec3(.90,.44,.32),.42*exp(-(pow((p.x-.02)/.14,2.)+pow((p.y+.29)/.10,2.))));k=mix(k,vec3(.90,.50,.38),.22*exp(-(pow((p.x-.02)/.25,2.)+pow((p.y+1.02)/.16,2.))));
   // creux et bosses
   k*=mix(vec3(1.),vec3(.66,.44,.40),smoothstep(.15,1.,-cx)*.24);k=mix(k,min(k*1.10+vec3(.02),1.),smoothstep(.15,.8,cx)*.5);k*=mix(vec3(1.),vec3(.74,.54,.54),smoothstep(-.95,-1.4,p.y));
   for(int i=0;i<2;i++){float s=i==0?-1.:1.;k=mix(k,vec3(.42,.15,.12),.8*smoothstep(.026,.010,length((p-vec2(.018+s*.055,-.375))*vec2(1.,1.7))));}
   {float x=(p.x+.45)/.30,y=p.y-(.745+.03*joie+so*.10-.11*x*x+.03*x);k=mix(k,vec3(.62,.19,.06),smoothstep(.056,.030,abs(y)*(1.+.7*smoothstep(-.2,-1.,x)))*smoothstep(1.,.86,abs(x))*(.8+.3*g));}
   {float x=(p.x-.44)/.27,y=p.y-(.695+.03*joie+so*.16-.11*x*x-.02*x);k=mix(k,vec3(.62,.19,.06),smoothstep(.053,.028,abs(y)*(1.+.7*smoothstep(.2,1.,x)))*smoothstep(1.,.86,abs(x))*(.8+.3*g));}
   // la bouche suit les lèvres sculptées ; sourire qui tire d'un côté
   {vec2 c=vec2(.065,-.570);float w=la,x=(p.x-c.x)/w,co=.105*joie*x*x+.050*x,yh=c.y+co+.010*sin(x*5.),yb=yh-ou*(1.-x*x)*(1.+.35*x);float dd=smoothstep(1.02,.97,abs(x)),in_=smoothstep(yb-B,yb+B,p.y)*smoothstep(yh+B,yh-B,p.y)*dd*step(.02,ou);
    float ls=smoothstep(.075,.045,p.y-yh+.030*x*x-.012*cos(x*7.))*step(yh,p.y)*smoothstep(1.,.75,abs(x)),li=smoothstep(.095,.060,yb-p.y+.045*x*x)*step(p.y,yb)*smoothstep(.92,.6,abs(x));k=mix(k,k*vec3(.93,.60,.55),ls*.35);k=mix(k,k*vec3(.98,.66,.60)+vec3(.03,.0,.0),li*.55);
    vec3 b=vec3(.36,.05,.07);b=mix(b,vec3(.88,.36,.34),smoothstep(.05,-.02,length((p-vec2(c.x+.03,yb))*vec2(.55,1.))-ou*.42));b=mix(b,vec3(1.,.97,.93),smoothstep(yh-ou*.32-B,yh-ou*.32+B,p.y));k=mix(k,b,in_);
    float le=smoothstep(.024,.008,abs(p.y-yh))*smoothstep(1.06,.95,abs(x));k=mix(k,vec3(.40,.10,.09),le);
    for(int i=0;i<2;i++){float s=i==0?-1.:1.;vec2 e=p-vec2(c.x+s*w*1.05,c.y+.105*joie+.05*s);k=mix(k,k*vec3(.70,.46,.42),.75*smoothstep(.050,.012,length(e*vec2(1.3,.8))));}}
   float hl=1.05-.70*smoothstep(.05,1.25,abs(p.x+.28))-1.6*smoothstep(1.15,1.7,abs(p.x));float hc=smoothstep(-.02,.02,p.y-hl+.02*(g-.5));
   k*=mix(vec3(.74,.55,.52),vec3(1.),smoothstep(.03,-.20,p.y-hl));k=peau(k,m,f);k=mix(k,mix(vec3(.42,.09,.04),vec3(.70,.19,.055),smoothstep(.3,.7,fb(vec2(p.x*14.,p.y*3.)))),hc);gl_FragColor=vec4(k,1.);}`;
 const globeV=`varying vec3 n,q;void main(){q=position;n=normalMatrix*normal;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`;
 const globeF=bruitG+`uniform float gx,gy,sg,cil,pe;varying vec3 n,q;void main(){vec3 m=normalize(n);vec2 g=vec2(gx-sg*.13,gy),i=(q.xy-g)/vec2(.74,.72);float ir=q.z>0.?length(i):9.;
   vec3 k=mix(vec3(.99,.975,.945),vec3(.78,.81,.91),smoothstep(.5,1.02,length(q.xy))*.6);k*=mix(vec3(.74,.70,.80),vec3(1.),smoothstep(pe+.02,pe-.30,q.y));k=mix(k,k*vec3(.92,.88,.93),smoothstep(-.55,-.95,q.y));
   vec3 v=mix(vec3(.47,.70,.33),vec3(.20,.42,.17),smoothstep(.25,.95,ir));v=mix(v,vec3(.70,.86,.45),smoothstep(.75,.2,length(i-vec2(.1,-.42)))*.75);v*=.84+.30*br(vec2(atan(i.y,i.x)*5.,ir*3.));v*=mix(.62,1.,smoothstep(pe+.02,pe-.45,q.y));v=mix(v,vec3(.03,.13,.06),smoothstep(.82,.97,ir));v=mix(v,vec3(.02,.03,.03),smoothstep(.53,.45,length(i/vec2(.92,1.12))));
   v=mix(v,vec3(1.),smoothstep(.27,.2,length(i-vec2(-.30,.34))));v=mix(v,vec3(.85,1.,.85),smoothstep(.13,.08,length(i-vec2(.34,-.32))));k=mix(k,v,smoothstep(1.02,.95,ir));k*=mix(vec3(.72,.66,.76),vec3(1.),smoothstep(-.1,.5,dot(m,normalize(vec3(-.4,.35,.85)))));gl_FragColor=vec4(k,1.);}`;
 const pauV=`uniform float cil,ouv,sg,haut;varying vec3 n;varying float vv,ll;vec3 pt(float l,float f,float r){return vec3(sin(l),cos(l)*sin(f),cos(l)*cos(f))*r;}
  float bord(float l){float x=l*sg;return haut>.5?mix(ouv-.12*x*x-.05*x,-.70,cil):-1.22-.03*x+.16*l*l;}
  void main(){float l=position.x,v=position.y,f=bord(l),L=haut>.5?2.5:-2.5;vv=v;ll=l*sg;vec3 p,a;
   if(v>=0.){float r=v<.01?1.02:(haut>.5?1.085:1.05)+.025*sin(min(v*6.,3.14));f=mix(f,L,v*v*.4+v*.6);p=pt(l,f,r);a=pt(l,f,1.);if(v<.01)a=normalize(a+vec3(0.,haut>.5?-1.2:1.2,0.));}
   else{float t=-v-1.;vec3 b=pt(l*sg,bord(l*sg)-.03,1.075),d=normalize(vec3(sg*(.55+.5*l),.60-.20*l,.55));p=b+d*t+vec3(0.,t*t*.55,0.);p.y+=position.z*.05*(1.-t*2.);a=vec3(0.,0.,1.);}
   n=normalMatrix*a;gl_Position=projectionMatrix*modelViewMatrix*vec4(p,1.);}`;
 const pauF=bruitG+peauG+`uniform float haut,cil;varying vec3 n;varying float vv,ll;void main(){vec3 m=normalize(n);float f=fb(vec2(ll*3.,vv*7.));vec3 k=mix(vec3(.80,.50,.38),vec3(.95,.71,.55),smoothstep(.05,.55,vv));
   if(vv<0.){gl_FragColor=vec4(.10,.04,.04,1.);return;}
   k*=mix(vec3(.80,.60,.56),vec3(1.),smoothstep(.02,.07,abs(vv-.34)));k=peau(k,m,f);float e=haut>.5?mix(.05,.20,smoothstep(-.9,.9,ll)):.018;k=mix(haut>.5?vec3(.10,.04,.04):vec3(.55,.27,.22),k,smoothstep(e,e+.035,vv));gl_FragColor=vec4(k,1.);}`;
 function teteRousse(){const G=rousseGeo(),g=new T.Group(),U={cil:{value:0},so:{value:0},ou:{value:.1},la:{value:.3},gx:{value:0},gy:{value:0},joie:{value:1}},H={vent:{value:0},tt:{value:0},dec:{value:0},sau:{value:0}};g.position.set(0,.338,.005);g.scale.setScalar(.89);
  const aj=(ge,m,t,p=g)=>{const o=new T.Mesh(ge,m);o.frustumCulled=false;o.userData.fin=1;if(t)o.userData.trait=1;p.add(o);return o};
  aj(G.tete,new T.ShaderMaterial({side:T.FrontSide,uniforms:{gon:{value:0},...U},vertexShader:teteV,fragmentShader:teteF}));aj(G.tete,traitM(.0105,'.30,.11,.10',teteV),1);
  // les yeux : deux globes enfoncés dans les orbites, chacun avec ses paupières
  for(const[s,x,y,z,r,yaw,ouv]of[[-1,-.123,.030,.182,[.093,.119,.064],-.31,.90],[1,.119,.022,.184,[.086,.107,.062],.29,.84]]){const o=new T.Group(),V={...U,sg:{value:s},ouv:{value:ouv},pe:{value:Math.sin(ouv)}};o.position.set(x,y,z);o.rotation.set(-.03,yaw,s*-.04);o.scale.set(...r);g.add(o);aj(G.globe,new T.ShaderMaterial({uniforms:V,vertexShader:globeV,fragmentShader:globeF}),0,o);for(const h of[1,0])aj(G.pau[1-h],new T.ShaderMaterial({side:T.DoubleSide,uniforms:{...V,haut:{value:h}},vertexShader:pauV,fragmentShader:pauF}),0,o)}
  for(const s of[-1,1]){const o=new T.Group();o.position.set(s*.300,-.035,-.0);o.rotation.set(0,s*-.35,s*-.14);o.scale.set(.036,.078,.056);g.add(o);aj(G.oreille,peauM({peau:new T.Color('#f0a98a').convertLinearToSRGB()}),0,o)}
  aj(G.cheveux,new T.ShaderMaterial({side:T.FrontSide,uniforms:{gon:{value:0},...H},vertexShader:chevV,fragmentShader:chevF}));aj(G.cheveux,traitM(.0095,'.27,.06,.06',chevV,H),1);
  let ou=.1,la=.3,jo=1,gx=0,gy=0,t0=0;const V={'-1':[.23,.36,1.2],0:[.0,.26,.95],1:[.16,.30,1.05],2:[.12,.13,.25]};
  g.userData.u=H;g.userData.maj=(p,cil)=>{const n=performance.now()/1000,d=p.net?9:Math.min(.1,n-t0);t0=n;const v=V[p.be===undefined?-1:p.be<-.5?-1:Math.round(p.be)]||V[0],k=1-Math.exp(-d*11),s=Math.sin(n*.7),r=p.net?[.09,.04]:[Math.sin(n*.55)>.35?.22:Math.sin(n*.55)<-.8?-.22:.07,.05+.06*s];ou+=(v[0]-ou)*k;la+=(v[1]-la)*k;jo+=(v[2]-jo)*k;gx+=((p.gx??r[0])-gx)*k;gy+=((p.gy??r[1])-gy)*k;U.cil.value=cil;U.so.value=p.so||0;U.ou.value=ou;U.la.value=la;U.joie.value=jo;U.gx.value=gx;U.gy.value=gy};return g}
