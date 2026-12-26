# modele.js 2.11 : volume du visage, mains et doigts, appuis au sol, expressions
s=open('modele_2101.js').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("  g.setAttribute('position',new T.BufferAttribute(p,3));g.setAttribute('normal',new T.BufferAttribute(nr,3));","  const si=new Uint8Array(oct(d.si,Uint8Array)),O=d.os,y_=d.yeux;volume(d,n,p,nr,c,u,si,sw);const sem=mains(O,n,p,si,sw);\n  g.setAttribute('position',new T.BufferAttribute(p,3));g.setAttribute('normal',new T.BufferAttribute(nr,3));")
r("new T.BufferAttribute(new Uint8Array(oct(d.si,Uint8Array)),4)","new T.BufferAttribute(si,4)")
r("moules[k]={fo:","const mi=MIMIQUES[k];moules[k]={sem,mi:mi&&{t:tx(mi.i),z:mi.z},fo:")
r(" function moule(k){",""" const lisse_=(a,b,x)=>{x=Math.max(0,Math.min(1,(x-a)/(b-a)));return x*x*(3-2*x)};
 // le dessin de départ est vu de face : le visage sortait plat. On lui rend un front bombé, des joues, un nez et un menton
 function volume(d,n,p,nr,c,u,si,sw){const y=d.yeux;if(!y?.length)return;let su=0,sx=0,suu=0,sux=0,sv=0,sy=0,svv=0,svy=0,m=0;for(let i=0;i<n;i++)if(c[i*4+3]>.8){const a=u[i*2],b=p[i*3],e=u[i*2+1],f=p[i*3+1];m++;su+=a;sx+=b;suu+=a*a;sux+=a*b;sv+=e;sy+=f;svv+=e*e;svy+=e*f}
  const kx=(m*sux-su*sx)/(m*suu-su*su),bx=(sx-kx*su)/m,ky=(m*svy-sv*sy)/(m*svv-sv*sv),by=(sy-ky*sv)/m,X=kx*(y[0][0]+y[1][0])/2+bx,Y=ky*y[0][1]+by,e=Math.max(.12,kx*(y[1][0]-y[0][0])),cou=d.os.cou,cz=cou[2]-.02;
  for(let i=0;i<n;i++){let w=0;for(let j=0;j<4;j++)if(si[i*4+j]===1)w+=sw[i*4+j];if(w<.05)continue;const a=(p[i*3]-X)/e,b=(p[i*3+1]-Y)/e,z=nr[i*3+2],f=lisse_(.02,.45,z)*w,q=(a/1.32)**2+((b+.2)/1.55)**2;let h=0,gx=0,gy=0;
   if(q<1){h=.44*(1-q)*(1-q*.35);const g=-.44*(1.35-.7*q);gx=g*2*a/1.742;gy=g*2*(b+.2)/2.4}
   const nez=.15*Math.exp(-((a/.17)**2+((b+.42)/.2)**2));h+=nez;gx-=nez*2*a/.029;gy-=nez*2*(b+.42)/.04;
   p[i*3+2]+=h*e*f;nr[i*3]-=gx*f*.8;nr[i*3+1]-=gy*f*.8;
   // la lumière tourne autour d'une tête ronde
   const rx=p[i*3]-X,ry=p[i*3+1]-(Y+e*.1),rz=p[i*3+2]-cz,l=Math.hypot(rx,ry,rz)||1,l2=Math.hypot(nr[i*3],nr[i*3+1],nr[i*3+2])||1;for(const[j,v]of[[0,rx],[1,ry],[2,rz]])nr[i*3+j]=nr[i*3+j]/l2*(1-.45*w)+v/l*.45*w}}
 // une main et des doigts à part, et les points des semelles qui touchent le sol
 function mains(O,n,p,si,sw){for(const[c,co,ma,mi,do_]of[[3,'co1','ma1',14,15],[5,'co2','ma2',16,17]]){const a=O[co],b=O[ma],L=Math.hypot(b[0]-a[0],b[1]-a[1],b[2]-a[2]),D=[0,1,2].map(j=>(b[j]-a[j])/L);
   for(let i=0;i<n;i++){let j=0;for(;j<4;j++)if(si[i*4+j]===c&&sw[i*4+j]>.02)break;if(j>3)continue;const s=(p[i*3]-b[0])*D[0]+(p[i*3+1]-b[1])*D[1]+(p[i*3+2]-b[2])*D[2],h=lisse_(-.035,.03,s),f=lisse_(.115,.175,s),w=sw[i*4+j],P=[[c,w*(1-h)],[mi,w*(h-f*h)],[do_,w*f*h]].filter(q=>q[1]>.004);
    const li=[];for(let k=0;k<4;k++)if(k!==j&&sw[i*4+k]>0)li.push([si[i*4+k],sw[i*4+k]]);const A=[...P,...li].sort((x,y)=>y[1]-x[1]).slice(0,4),t=A.reduce((x,y)=>x+y[1],0)||1;for(let k=0;k<4;k++){si[i*4+k]=A[k]?A[k][0]:0;sw[i*4+k]=A[k]?A[k][1]/t:0}}}
  const S=[];S.main=[14,16].map((b,q)=>{const m=O[q?'ma2':'ma1'],A=[0,0,0];let t=0;for(let i=0;i<n;i++)for(let j=0;j<4;j++)if((si[i*4+j]===b||si[i*4+j]===b+1)&&sw[i*4+j]>.5){t++;for(let k=0;k<3;k++)A[k]+=p[i*3+k]-m[k]}return A.map(a=>a/(t||1))});for(const[b,o]of[[12,'pi1'],[13,'pi2']]){const L=[];for(let i=0;i<n;i++){let w=0;for(let j=0;j<4;j++)if(si[i*4+j]===b)w+=sw[i*4+j];if(w>.85)L.push([p[i*3]-O[o][0],p[i*3+1]-O[o][1],p[i*3+2]-O[o][2]])}const Q=new Set();for(let k=0;k<16;k++){const a=k/16*6.283,y=-1.2;for(const f of[.35,1.1]){let m=-1e9,q=null;for(const v of L){const d=Math.cos(a)*v[2]*f+Math.sin(a)*v[0]*f*.5-v[1]*1.2;if(d>m){m=d;q=v}}if(q)Q.add(q)}}S.push([...Q])}return S}
 function moule(k){""")
# expressions : bouche redessinée et sourcils qui se lèvent
r("bo:{value:null},br:{value:new T.Vector4(0,0,0,0)}","bo:{value:M.mi?.t||null},be:{value:0},so:{value:0},br:{value:M.mi?new T.Vector4(...M.mi.z):new T.Vector4(0,0,0,0)}")
r("uniform float cil;uniform vec4 y1","uniform float cil,be,so;uniform vec4 y1")
r("f=texture2D(t,u).rgb;if(br.z>0.){vec2 q=(u-br.xy)/br.zw;if(q.x>0.&&q.x<1.&&q.y>0.&&q.y<1.){vec4 o=texture2D(bo,q);f=mix(f,o.rgb/max(o.a,.01),o.a);}}",
"f;vec2 v=u;if(so!=0.){float s=0.;for(int i=0;i<2;i++){vec4 y=i==0?y1:y2;vec2 q=(u-y.xy-vec2(0.,y.w*1.55))/vec2(y.z*1.35,y.w*.8);s=max(s,smoothstep(1.,.2,dot(q,q)));}v.y-=so*s*y1.w*.42;}f=texture2D(t,v).rgb;if(br.z>0.&&be>=0.){vec2 q=(u-br.xy)/br.zw;if(q.x>0.&&q.x<1.&&q.y>0.&&q.y<1.){vec4 o=texture2D(bo,vec2((q.x+be)/3.,q.y));f=mix(f,o.rgb,o.a);}}")
# squelette : mains, doigts
r("'pied1','pied2'],pere={","'pied1','pied2','mi1','do1','mi2','do2'],pere={mi1:'co1',do1:'mi1',mi2:'co2',do2:'mi2',")
r("lieu=a=>v(a==='cheveux'?'cou':a==='pied1'?'pi1':a==='pied2'?'pi2':a);","lieu=a=>{if(a[0]==='d'){const m=v('ma'+a[2]),c=v('co'+a[2]);return m.add(m.clone().sub(c).setLength(.12))}return v(a==='cheveux'?'cou':a==='pied1'?'pi1':a==='pied2'?'pi2':a==='mi1'?'ma1':a==='mi2'?'ma2':a)};")
r("g.updateMatrixWorld(true);const sk","const tient=q.baton||q.rouleau||q.panier||q.cymbales,Lj=[v('ha1').distanceTo(v('ge1')),v('ge1').distanceTo(v('pi1'))],sem=M.sem.map(L=>L.map(a=>new T.Vector3(...a))),large=q.fille||['heroine','eleve','fille','ruth','anne'].includes(k)?.07:0,ey0={},m0=new T.Matrix4(),v0=new T.Vector3(),pieds=[{x:0,h:0,z:0},{x:0,h:0,z:0}];g.updateMatrixWorld(true);const sk")
r("B[a].quaternion.copy(R(-e,x*(.3+(p.oa||0)))).multiply(A[a]);B[b].quaternion.copy(i(A[a])).multiply(R(-c,0)).multiply(A[b])}",
"""B[a].quaternion.copy(R(-e,x*(.3+(p.oa??-.12)+large))).multiply(A[a]);
    // l'avant-bras et la main tournent : la paume regarde la cuisse, les doigts se replient
    const n=a==='ep1'?'1':'2',t=tient?0:-x*(p.pa??1),f=(tient?1.05:n==='1'?p.m1??.5:p.m2??.5);qa.setFromEuler(ec.set(0,t*.5,0));B[b].quaternion.copy(i(A[a])).multiply(R(-c,0)).multiply(qa).multiply(A[b]);
    if(!tient){qa.setFromEuler(ec.set(.05-f*.14,t*.75,x*(p.po||0)*-1));B['mi'+n].quaternion.copy(i(A[b])).multiply(qa).multiply(A['mi'+n])}qa.setFromEuler(ec.set(-f*1.25,0,0));B['do'+n].quaternion.copy(i(A['mi'+n])).multiply(qa).multiply(A['mi'+n])}
   const re=p.re||0;for(const a of['ep1','ep2','cou']){ey0[a]??=B[a].position.y;B[a].position.y=ey0[a]+re*(a==='cou'?.007:.012)}""")
r("const contre=new T.Quaternion()","for(const n of[0,1])A['mi'+(n+1)]=new T.Quaternion().setFromUnitVectors(new T.Vector3(...M.sem.main[n]).normalize(),BAS);const qa=new T.Quaternion(),contre=new T.Quaternion()")
r("corps.position.y=y0-(p.y||0)*K;","""corps.position.y=y0;
   // le bassin se règle sur les pieds : la semelle la plus basse est toujours posée au sol (ou à la hauteur « v » en l'air)
   {corps.updateMatrix();const H=[1e9,1e9];for(let n=0;n<2;n++){m0.copy(corps.matrix);for(const a of['ha','ge','pied']){const b=B[a+(n+1)];b.updateMatrix();m0.multiply(b.matrix)}let X=0,Z=0;for(const s of sem[n]){v0.copy(s).applyMatrix4(m0);if(v0.y<H[n])H[n]=v0.y;X+=v0.x;Z+=v0.z}pieds[n].x=X/(sem[n].length||1);pieds[n].z=Z/(sem[n].length||1)}const b=Math.min(H[0],H[1]);if(b<1e8&&!((p.y||0)>=12)){corps.position.y=y0-b+(p.v||0)*K;for(const n of[0,1])pieds[n].h=H[n]-b+(p.v||0)*K}else corps.position.y=y0-(p.y||0)*K}""")
r("mp.uniforms.cil.value=ferme?1:p.f>15&&cl<190?Math.sin(cl/190*Math.PI):0};","mp.uniforms.cil.value=ferme?1:p.f>15&&cl<190?Math.sin(cl/190*Math.PI):p.cil||0;mp.uniforms.be.value=p.be===undefined?0:p.be<-.5?-1:Math.round(p.be);mp.uniforms.so.value=p.so||0};")
r("return{g,pose,corps,tete,mat:mp,","return{g,pose,corps,tete,mat:mp,pieds,jambes(D,z1,z2,l=0){const[a,b]=Lj,F=z=>{const y=D*(a+b),r=Math.min(a+b-.001,Math.hypot(z,y)),p=Math.acos(Math.max(-1,Math.min(1,(r*r-a*a-b*b)/(2*a*b))));return[Math.atan2(z,y)+Math.atan2(b*Math.sin(p),a+b*Math.cos(p))+l,p]},[j1,p1]=F(z1),[j2,p2]=F(z2);return{j1,p1,j2,p2,e1:0,e2:0}},")
s=s.replace("const y_=d.yeux;","").replace(",y_=d.yeux;",";")
open('modele.js','w').write(s)
