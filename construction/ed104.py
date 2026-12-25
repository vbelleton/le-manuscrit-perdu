# 2.5.0 : modèles 3D rapprochés des personnages peints (peinture, traits colorés, proportions, yeux, cheveux)
a=s.index(" // hors des niveaux, les personnages sont peints à plat");b=s.index("\n",s.index("const M=(c,o={})=>plat?plate",a));
s=s[:a]+""" // les personnages sont peints : ombre colorée, touches de pinceau, lumière chaude au bord. Aucun reflet de plastique.
 let plat=0;const plate=(c,o)=>new T.ShaderMaterial({side:o.side??T.FrontSide,defines:o.meche?{MECHE:1}:o.lisse?{LISSE:1}:{},uniforms:{k:{value:new T.Color(c)}},
 vertexShader:'attribute vec2 uv2_;varying vec3 n,q;varying vec2 u;void main(){n=normalMatrix*normal;q=position;u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}'.replace('attribute vec2 uv2_;',''),
 fragmentShader:`uniform vec3 k;varying vec3 n,q;varying vec2 u;
 float h(vec3 p){p=fract(p*.3183+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
 float b(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h(i),h(i+vec3(1,0,0)),f.x),mix(h(i+vec3(0,1,0)),h(i+vec3(1,1,0)),f.x),f.y),mix(mix(h(i+vec3(0,0,1)),h(i+vec3(1,0,1)),f.x),mix(h(i+vec3(0,1,1)),h(i+vec3(1,1,1)),f.x),f.y),f.z);}
 void main(){vec3 m=normalize(n);if(!gl_FrontFacing)m=-m;
  // la touche : longue dans un sens, étroite dans l'autre
  vec3 e=vec3(q.x*30.+q.y*9.,q.y*11.-q.x*5.,q.z*30.);float t=b(e)*.65+b(e*2.3+7.)*.35-.5;
  #ifdef MECHE
  float f=b(vec3(u.y*11.,u.x*1.8,3.))*.6+b(vec3(u.y*26.,u.x*2.6,9.))*.4-.5;t=t*.35+f*1.05;
  #endif
  #ifdef LISSE
  t*=.3;
  #endif
  float l=dot(m,normalize(vec3(-.5,.62,.6)))+t*.3;
  vec3 g=k*k,o=mix(k*vec3(.44,.3,.5),vec3(.1,.02,.14),.12),c=mix(o,k*vec3(.8,.68,.74),smoothstep(-.6,-.12,l));
  c=mix(c,k*1.04,smoothstep(-.06,.34,l));c=mix(c,min(k*vec3(1.22,1.13,.95)+vec3(.05,.03,.0),1.),smoothstep(.6,.95,l)*.85);
  c=mix(c*vec3(.86,.72,.88),c,smoothstep(-.75,.15,m.y));
  #ifdef MECHE
  c=mix(c,min(k*1.5+vec3(.12,.07,.02),1.),smoothstep(.2,.42,f+max(0.,dot(m,normalize(vec3(-.3,.8,.5)))-.55)*.5)*.6);
  #endif
  float r=pow(1.-max(m.z,0.),2.6)*smoothstep(-.1,.7,m.x*.8+m.y*.5);c=mix(c,min(k*1.1+vec3(.42,.22,.05),1.),smoothstep(.22,.4,r+t*.12)*.8);
  c*=1.+t*.13;gl_FragColor=vec4(c,1.);
  #include <colorspace_fragment>
 }`});
 const M=(c,o={})=>plate(c,o),L=c=>new T.MeshBasicMaterial({color:c,toneMapped:false});"""+s[b:]
# les mèches gardent leurs coordonnées : le pinceau suit la chevelure
r("const P=new Float32Array(nv*3),N=new Float32Array(nv*3),","const P=new Float32Array(nv*3),N=new Float32Array(nv*3),U=new Float32Array(nv*2),")
r("applyMatrix3(nm).normalize().toArray(N,(a+i)*3)}if(x)","applyMatrix3(nm).normalize().toArray(N,(a+i)*3);const u=o.geometry.attributes.uv;if(u&&o.geometry.type==='TubeGeometry'){U[(a+i)*2]=u.getX(i)+a*.0137;U[(a+i)*2+1]=u.getY(i)+a*.0071}else{U[(a+i)*2]=q.getY(i)*.5+a*.013;U[(a+i)*2+1]=Math.abs(Math.atan2(q.getX(i),q.getZ(i)))*.5}}if(x)")
r("g.setAttribute('normal',new T.BufferAttribute(N,3));g.setIndex(new T.BufferAttribute(I,1));","g.setAttribute('normal',new T.BufferAttribute(N,3));g.setAttribute('uv',new T.BufferAttribute(U,2));g.setIndex(new T.BufferAttribute(I,1));")
r("chev=M(q.c,{roughness:.55})","chev=M(q.c,{meche:1})")
r("bm=M(q.barbe||q.mous,{roughness:.7})","bm=M(q.barbe||q.mous,{meche:1})")
# le trait prend une teinte sombre de la couleur qu'il entoure
r("const o=new T.Mesh(q.geometry,g.userData.plat?encre:contour);","const o=new T.Mesh(q.geometry,trait2(q.material,g.userData.plat));")
r(" const contours=g=>{"," const traits={},trait2=(m,pl)=>{const c=m.uniforms?.k?.value;if(!c)return pl?encre:contour;const k=c.getHexString()+(pl?1:0);if(traits[k])return traits[k];const t=(pl?encre:contour).clone(),d=c.clone().lerp(new T.Color('#3a0f2a'),.45).multiplyScalar(.2);t.fragmentShader='void main(){gl_FragColor=vec4('+[d.r,d.g,d.b].map(v=>v.toFixed(4)).join()+',1.);\\n#include <colorspace_fragment>\\n}';return traits[k]=t};\n const contours=g=>{")
# ---- proportions : tête moins grosse, yeux plus grands, membres longs et souples, grandes mains, grands pieds
r("tete.scale.setScalar(fille?1.2:homme?1.16:1.22);","tete.scale.setScalar(fille?1.06:homme?1:1.06);")
r("yeux=gr(tete,0,.022,0),","yeux=gr(tete,0,.026,0),")
r("ew=homme?.062:fille?.076:.074,eh=q.doux?.094:homme?.08:fille?.108:.102,","ew=homme?.07:fille?.086:.084,eh=q.doux?.1:homme?.094:fille?.126:.12,")
r("ex=fille?.088:.082,","ex=fille?.094:.09,")
r("  for(const o of[tete,yeux,traine,corps,sacoche,robe,...jam.flat(),...bra.flat()])if(o)soude(o);","""  const DJ=q.manteau?.05:fille?.1:homme?.13:.09,DB=q.manteau?.02:fille?.05:.06,etire=(p,d,seuil)=>{for(const o of p.children){const c=o.geometry?.type==='CylinderGeometry'&&!o.rotation.z&&o.position.y<-.04;if(o.position.y<seuil)o.position.y-=d;else if(c){const h=o.geometry.parameters.height;o.scale.y*=1+d/h;o.position.y-=d/2}}};
  for(const[c,n]of jam){etire(c,DJ/2,-.2);etire(n,DJ/2,-.2);if(!nus)for(const o of n.children)if(o.position.y<-.28)o.scale.multiplyScalar(1.12)}for(const[e,k]of bra){etire(e,DB/2,-.2);etire(k,DB/2,-.16);for(const o of k.children)if(o.isGroup&&o.position.y>-.26-DB/2+.02)o.scale.multiplyScalar(1.1)}if(robe)robe.scale.y=1+DJ*1.5;
  for(const o of[tete,yeux,traine,corps,sacoche,robe,...jam.flat(),...bra.flat()])if(o)soude(o);""")
r("corps.position.y=.74-(p.y||0)*K;","corps.position.y=.74+DJ-(p.y||0)*K;")
r("const corps=gr(g,0,.74,0)","const corps=gr(g,0,.74,0)")
# silhouettes : épaules larges et taille fine pour les hommes, sweat en poire pour les garçons, tunique en cloche pour les filles
r("homme?[[0,-.07],[.17,-.06],[.19,.04],[.18,.16],[.208,.32],[.205,.39],","homme?[[0,-.07],[.145,-.06],[.16,.04],[.165,.16],[.222,.33],[.212,.4],")
r("[[0,-.13],[.232,-.15],[.236,-.13],[.2,-.03],[.146,.09],[.142,.16],[.162,.27],","[[0,-.13],[.252,-.16],[.256,-.14],[.205,-.03],[.128,.1],[.126,.16],[.158,.27],")
r("peau=M(q.p,{roughness:.62})","peau=M(q.p,{lisse:1})")
# regard : iris plus grand, cerné, paupière qui donne une expression, gros reflet
r("ew*.58,eh*.6,.016)).rotation.y=x*.16;","ew*.7,eh*.68,.014)).rotation.y=x*.16;fin(m(bou,L(teinte(q.iris||'#7a4a22','#ffffff',.38)),yeux,u,-.004-eh*.26,z+.0345,ew*.46,eh*.3,.012)).rotation.y=x*.16;")
r("fin(m(bou,noir,yeux,u,-.004,z+.039,ew*.34,eh*.4,.014));fin(m(bou,L('#ffffff'),yeux,u-.012,eh*.24,z+.053,.0125,.017,.006));fin(m(bou,L('#ffffff'),yeux,u+.014,-eh*.24,z+.051,.007));","fin(m(bou,noir,yeux,u,.004,z+.04,ew*.36,eh*.4,.014));fin(m(bou,L('#ffffff'),yeux,u-.018,eh*.3,z+.055,.0185,.024,.006));fin(m(bou,L('#ffffff'),yeux,u+.02,-eh*.3,z+.052,.0095));")
# la longue chevelure : une cinquantaine de mèches fines qui ondulent, en couches
r("   if(co==='flamme'){for(","""   if(co==='flamme'){const al=alea(71),W=(x0,y0,z0,l,r,ph,am,cible,e=1)=>{const P=[];for(let i=0;i<=9;i++){const k=i/9,o=Math.sin(ph+k*7.4)*am*(.25+k),d=Math.sin(Math.min(1,k*2.2)*1.571);P.push([x0*(1-d)+x0*d*e+(x0<0?-1:1)*d*.1+o,y0-l*k*k*.35-l*k*.65+.09*Math.sin(Math.min(1,k*3)*3.14),z0-d*.05+Math.cos(ph+k*6)*am*.5+(k>.85?.02:0)])}(cible==='t'?Ht:H)(P,r,30)};
    for(let c=0;c<3;c++)for(let i=0;i<11;i++){const a=-1.42+i*.284+(c%2)*.14,x=Math.sin(a),z=-Math.cos(a)*.75;W(x*(.2+c*.035),.13-c*.03+Math.cos(a)*.05,z*(.17+c*.05)+.06,(.74+al()*.2+Math.cos(a)*.18)*(1-c*.07),.058+al()*.03,al()*6.3,.04+al()*.025,'t',1.3+c*.16)}
    for(const x of[-1,1])for(let i=0;i<4;i++)W(x*(.19+i*.018),.12-i*.02,.12-i*.05,.42+i*.09+al()*.08,.042+i*.006,al()*6.3,.03,'h',1.12);
    for(let i=0;i<9;i++){const k=i/8,a=-1.5+k*3.1;H([[-.07,.23,.07],[-.07+Math.sin(a)*.13,.345+Math.cos(a*.6)*.045,.05+Math.cos(a)*.06],[-.02+Math.sin(a)*.27,.25+Math.cos(a)*.06,.02+Math.cos(a)*.1],[Math.sin(a)*.315,.03+Math.cos(a)*.1,-.03],[Math.sin(a)*.3,-.12,-.07]],.062+al()*.02,22)}
    for(const[p,r]of[[[[-.09,.25,.1],[.01,.36,.21],[.15,.29,.245],[.245,.12,.2],[.275,-.05,.13],[.34,-.16,.13]],.062],[[[-.1,.27,.06],[.02,.4,.13],[.18,.33,.17],[.28,.16,.14],[.3,-.04,.08],[.36,-.12,.06]],.066],[[[-.08,.25,.1],[.0,.32,.22],[.1,.27,.262],[.19,.19,.238]],.04],[[[-.08,.26,.08],[-.17,.29,.17],[-.255,.15,.17],[-.275,-.03,.1],[-.33,-.13,.1]],.052],[[[-.08,.25,.1],[-.13,.28,.21],[-.205,.2,.215],[-.24,.1,.18]],.036]])H(p,r,22);}
   if(co==='flamme_')for(const _ of[0]){for(""")
# un trait plus fin dans les cheveux
r("t.fragmentShader='void main(){gl_FragColor=vec4('+[d.r","if(m.defines?.MECHE)t.vertexShader=t.vertexShader.replace(/\\\\.0(135|22),/,'.0105,');t.fragmentShader='void main(){gl_FragColor=vec4('+[d.r")
r("m.uniforms?.k?.value;if(!c)return pl?encre:contour;const k=c.getHexString()+(pl?1:0);","m.uniforms?.k?.value;if(!c)return pl?encre:contour;const k=c.getHexString()+(pl?1:0)+(m.defines?.MECHE?'m':'');")
