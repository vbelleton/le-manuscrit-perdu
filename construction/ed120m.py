# mèches 2.12 : elles suivent le crâne puis tombent en se resserrant ; leur couleur vient du dessin peint de dos, donc continue d'une mèche à l'autre
s=open('/tmp/w/modele_2110.js').read()
a=s.index(' const mecheV=`');b=s.index(' function bonhommeP(')
s=s[:a]+''' const mecheV=`attribute vec4 m1,m2;attribute vec2 st;uniform float vent,tt,gon,dec,sau;uniform vec4 c0;uniform vec2 px;varying vec3 n,z;varying vec2 u,uv2;const float TS=.4;
  vec3 chemin(float t){float f=m1.x,L=m1.z,sg=m2.w,co=min(m2.z,1.),lv=max(m2.z-1.,0.),ve=min(vent,1.2),k=min(t/TS,1.),th=mix(m1.y,1.6-m2.x,1.-(1.-k)*(1.-k*.35)),s=max(t-TS,0.)/(1.-TS),c=abs(sin(f));vec3 o=vec3(sin(f),0.,-cos(f));
   vec3 p=vec3(0.,c0.x,c0.y)+vec3(o.x*c0.z*sin(th),.385*cos(th),o.z*c0.w*sin(th))*(1.+.035*co*sin(min(k*2.6,1.57))+lv*smoothstep(0.,.7,k));
   float A=.04+ve*(.5+.34*sg),q=sin(A),l=L*s,on=tt*(2.+3.4*ve)+sg*9.-s*3.1;
   p+=vec3(0.,-cos(A)*l-q*L*.3*s*s,-q*l*(1.-.2*s));p.z-=.24*c*smoothstep(-.1,.55,s);p.x*=1.-.2*s*(1.-.3*ve);
   float bo=step(1.001,m2.z);p+=o*bo*(.05*sin(s*7.+sg*6.)*smoothstep(.2,.7,s)+.2*L*s*s*s*s);p.y+=bo*.13*L*s*s*s*s*s;p.x+=bo*sign(sg-.45)*.15*L*s*s*s;p+=o*((.045-.03*c)*sin(s*6.+sg*5.)*smoothstep(.2,.7,s)*(.35+.65*co)+.03*s+lv*.5*smoothstep(0.,.35,s)-(1.-co)*(.06*smoothstep(.05,.3,t)+.09*smoothstep(0.,.3,s)));
   p.x+=m2.y*sin(s*5.2+sg*6.)*smoothstep(0.,.4,s)+(.012+.05*ve)*s*s*sin(on*.8+1.);
   p.y+=(.008+.055*ve)*s*s*sin(on)+sau*s*(1.+s);p.z+=(.006+.03*ve)*s*sin(on+1.3);
   float d=dec*s*(1.+.5*s);vec2 r=p.xz-vec2(0.,c0.y);p.xz=vec2(0.,c0.y)+vec2(r.x*cos(d)+r.y*sin(d),-r.x*sin(d)+r.y*cos(d));return p;}
  void main(){float t=st.x,a=st.y,f=m1.x,w=m1.w,s=max(t-TS,0.)/(1.-TS);vec3 g=vec3(cos(f),0.,sin(f)),p=chemin(t),d=normalize(chemin(t+.012)-chemin(t-.012));
   float k=w*.5*(.3+.7*smoothstep(0.,.36,t))*(1.-.3*smoothstep(0.,.6,s))*(1.+.09*sin(s*6.+m2.w*7.))*pow(max(0.,1.-pow(s,2.6)),.62)+gon*smoothstep(1.,.93,t)*(.45+.55*smoothstep(.1,.45,t));
   vec3 R=-normalize(cross(d,g)),T=normalize(cross(R,d));if(dot(T,g)<0.)T=-T;float e=mix(.13,.5,smoothstep(.22,.8,t));
   p+=T*cos(a)*k+R*sin(a)*(k*e+gon*smoothstep(1.,.93,t)*(1.-e));n=normalMatrix*normalize(T*cos(a)*mix(.35,.75,smoothstep(.2,.7,t))+R*sin(a));u=vec2(t,a);z=vec3(m2.w,m2.z,s);
   float la=mix(.115,.14,t);uv2=vec2(px.y-px.x*(clamp(f,-1.75,1.75)/1.75*la+cos(a)*w*.3*(1.-.25*s)),1.-mix(.035,.585,t+.03*(m2.w-.5)));
   gl_Position=projectionMatrix*(modelViewMatrix*vec4(p,1.)+vec4(0.,0.,-gon*2.6*length(modelViewMatrix[0].xyz),0.));}`;
 function meches(M,tb){const N=30,K=12,l=M.l,g=new T.BufferGeometry(),P=[],a1=[],a2=[],s=[],I=[],C=M.c;l.forEach(([ph,h,L,w,ev,on,co],i)=>{const f=ph*Math.PI/180,b=P.length/3,sg=(i*.618+.13)%1;for(let j=0;j<=N;j++)for(let k=0;k<=K;k++){const t=j/N,a=k/K*6.2832;P.push(C[0]+Math.sin(f)*C[2],.3-L*t,C[1]-Math.cos(f)*C[3]);a1.push(f,h,L,w);a2.push(ev,on,co,sg);s.push(t,a);if(j<N&&k<K){const q=b+j*(K+1)+k;I.push(q,q+1,q+K+1,q+1,q+K+2,q+K+1)}}});
  const F=(a,n)=>new T.Float32BufferAttribute(a,n);g.setAttribute('position',F(P,3));g.setAttribute('m1',F(a1,4));g.setAttribute('m2',F(a2,4));g.setAttribute('st',F(s,2));g.setIndex(I);const U={vent:{value:0},tt:{value:0},dec:{value:0},sau:{value:0},px:{value:new T.Vector2(...M.x)},c0:{value:new T.Vector4(...C)}},H=M.t.map(c=>new T.Color(c).convertLinearToSRGB()),G=new T.Group();
  const a=new T.Mesh(g,new T.ShaderMaterial({side:T.DoubleSide,uniforms:{...U,gon:{value:0},h:{value:H},tb:{value:tb}},vertexShader:mecheV,fragmentShader:`uniform vec3 h[4];uniform sampler2D tb;varying vec3 n,z;varying vec2 u,uv2;void main(){vec3 m=normalize(n),k=texture2D(tb,uv2).rgb;float t=u.x,g=dot(k,vec3(.3,.59,.11)),c=abs(cos(u.y)),l=dot(m,normalize(vec3(-.45,.55,.62)));
   // chaque mèche a sa nuance : brune, rousse ou cuivrée ; les reflets et les traits viennent de la peinture
   k=mix(k,mix(h[0],mix(h[1],mix(h[2],h[3],smoothstep(.45,.85,g)),smoothstep(.2,.5,g)),smoothstep(.06,.3,g)),.35);
   k*=mix(vec3(.88,.8,.82),vec3(1.1,1.12,1.04),fract(z.x*3.7));
   k*=mix(vec3(.84,.72,.74),vec3(1.),smoothstep(-.35,.5,l+.12*(g-.4)));k*=mix(vec3(1.),mix(vec3(.5,.34,.38),vec3(1.),smoothstep(1.02,.62,c+.1*(.4-g))),smoothstep(.12,.55,t)*.75+.25);k*=mix(vec3(.84,.72,.72),vec3(1.),max(z.y,smoothstep(.45,.2,t)));
   float r=pow(1.-abs(m.z),2.4)*smoothstep(0.,.8,m.x*.8+m.y*.6);k=mix(k,min(k*1.15+vec3(.25,.12,.03),1.),smoothstep(.25,.5,r)*.5);gl_FragColor=vec4(k,1.);}`})),b=new T.Mesh(g,new T.ShaderMaterial({side:T.DoubleSide,uniforms:{...U,gon:{value:.013},h:{value:H}},vertexShader:mecheV,fragmentShader:'uniform vec3 h[4];void main(){gl_FragColor=vec4(h[0]*vec3(.5,.38,.55),1.);}'}));
  b.userData.trait=1;G.scale.setScalar(M.e||1);for(const m of[a,b]){m.frustumCulled=false;m.userData.fin=1;G.add(m)}G.userData.u=U;return G}
'''+s[b:]
def q(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
q("M.me?meches(M.me):null;let vt=0,tm=0;","M.me?meches(M.me,M.tb):null;let vt=0,tm=0,yl=null,hl=0;")
# les pointes arrivent après la tête : retard au demi-tour et à chaque foulée
q("vt=n-tm>.5||p.net?w:vt+(w-vt)*Math.min(1,(n-tm)*9);","vt=n-tm>.5||p.net?w:vt+(w-vt)*Math.min(1,(n-tm)*6);{const f=n-tm>.5||p.net||yl===null,d=Math.min(.1,n-tm),yg=g.rotation.y,h=corps.position.y;yl=f?yg:yl+(yg-yl)*(1-Math.exp(-d*7));hl=f?h:hl+(h-hl)*(1-Math.exp(-d*9));const u=me.userData.u;u.dec.value=Math.max(-.8,Math.min(.8,yl-yg));u.sau.value=Math.max(-.12,Math.min(.12,(hl-h)*1.6))}")
# la camarade : bras un peu en avant du corps, dégagés de la tunique
a_="R(-e,x*(.3+(p.oa??-.12)+large))";print('bras',s.count(a_));s=s.replace(a_,"R(-e-(k==='eleve'?.14:0),x*(.3+(p.oa??-.12)+large))")
open('/tmp/w/modele_2101.js','w').write(s)
