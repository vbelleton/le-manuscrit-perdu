# 2.12.0 (décor) : arbres, jarres, buissons et herbes peints, bois veiné, falaise plus douce, étoiles mates, ombres au sol
DECOR=json.load(open('/tmp/w/decor.json'))
r(" const PZ={F:["," const DECOR="+json.dumps(DECOR,separators=(',',':'))+""";
 // un dessin peint posé dans la profondeur : n = dessin, (x, y) = pied, h = hauteur ; u0..u1 = morceau du dessin
 const DM={},dessinM=n=>DM[n]||(DM[n]=(()=>{const t=new T.TextureLoader().load('peints/'+n+'.webp');t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;return new T.MeshLambertMaterial({map:t,vertexColors:true,alphaTest:.42,alphaToCoverage:true,side:T.DoubleSide})})()),
  pose_=(n,x,y,z,h,{g=0,t=1,bas=0,u0=0,u1=1,l=0,pen=0,c=[1,1,1]}={})=>{const D=DECOR[n],w=(l||h*D[0]/D[1]*(u1-u0))/2,k='p'+(z<-190?'z':'')+':'+n+':'+Math.floor(x/1200),q=tas[k]||(tas[k]=nt()),b=q.p.length/3;for(const[X,Y,U,V]of[[-w,0,g?u1:u0,0],[w,0,g?u0:u1,0],[w,h,g?u0:u1,1],[-w,h,g?u1:u0,1]]){q.p.push(x+X+pen*Y,-y+(bas?Y-h:Y)-2,z+Y*.02);q.n.push(0,.42,.9);const s=t*(V?1:.86);q.c.push(s*c[0],s*c[1],s*c[2]);q.u.push(U,V)}q.i.push(b,b+1,b+2,b,b+2,b+3)},
  // l'ombre de contact des objets : une tache sombre et douce, écrasée sous leur pied
  om_=(x,y,z,l,p=l*.42,o=1)=>{const k='o:'+Math.floor(x/1200),q=tas[k]||(tas[k]=nt()),b=q.p.length/3;for(const[X,Z]of[[-1,1],[1,1],[1,-1],[-1,-1]]){q.p.push(x+X*l+l*.12,-y+1.6,z+Z*p);q.n.push(0,1,0);q.c.push(o,o,o);q.u.push((X+1)/2,(Z+1)/2)}q.i.push(b,b+1,b+2,b,b+2,b+3)};
 {const v=(x,i)=>hz(x,i,17);Object.assign(E,{
  olivier(x,y,z,s){const g=v(x,1)>.5;om_(x,y,z+6,58*s,20*s);pose_('d_olivier1',x,y,z,(178+v(x,2)*34)*s,{g,pen:(v(x,3)-.5)*.1,t:.94+v(x,4)*.12,c:[[1,1,1],[1.05,1,.9],[.93,1,.98]][Math.floor(v(x,5)*3)]})},
  cypres(x,y,z,s){om_(x,y,z+4,30*s,13*s);pose_('d_cypres1',x,y,z,(196+v(x,2)*66)*s,{g:v(x,1)>.5,pen:(v(x,3)-.5)*.12,t:.92+v(x,4)*.16,c:[[1,1,1],[1.06,1,.88],[.9,.98,1]][Math.floor(v(x,5)*3)]})},
  pot(x,y,z,s,a,b){const n='d_amphore'+(1+Math.floor(v(x,6)*DECOR.n));om_(x,y,z+5,19*s,9*s);pose_(n,x,y,z,(30+DECOR[n][2]*42)*s,{g:v(x,1)>.5,t:.95+v(x,4)*.1,c:a==='#4a2f6a'?[.75,.62,1.05]:[1,1,1]})},
  buisson(x,y,z,s,a,b,fl){const n='d_buisson'+(v(x,6)>.5?2:1);om_(x,y,z+5,s*1.5,s*.5);pose_(n,x,y+2,z,s*(1.7+v(x,2)*.6),{g:v(x,1)>.5})},
  touffe(x,y,z,s){const n='d_herbe'+(1+Math.floor(v(x,6)*3));pose_(n,x,y+2,z,s*(1.25+v(x,2)*.8),{g:v(x,1)>.5,c:s>30?[1.1,.98,.8]:[1,1,1]})},
  frange(x,y,l,ca,cb,de=1){for(let X=x+2,i=0;X<x+l-14;i++){const L=Math.min(x+l-X,90+v(x+i,7)*110),u=.62*L/200,u0=v(x+i,8)*(1-u);if(de<1&&v(x+i,9)>.4+de*.6){X+=30+v(x+i,10)*70;continue}const cr=new T.Color(cb||'#d2f04e');pose_('d_frange',X+L/2,y-3,49+(i%3)*1.6,34+v(x+i,2)*26,{bas:1,g:v(x+i,1)>.5,u0,u1:u0+u,l:L+18,c:[.72+cr.r*.4,.78+cr.g*.3,.86+cr.b*.4]});X+=L*(.72+v(x+i,3)*.3)}for(let X=x+20,i=0;X<x+l-16;i++){pose_('d_herbe'+(1+Math.floor(v(x+i,12)*3)),X,y+2,40+v(x+i,13)*5,13+v(x+i,14)*11,{g:i%2});X+=46+v(x+i,15)*170}},
  // fanions : grandeurs, couleurs et écarts inégaux
  guirlande(x,y,z,l){const N=11+Math.floor(v(x,1)*6),fl=26+v(x,2)*26,P=[];for(let i=0;i<=24;i++){const t=i/24;P.push([x+l*t,y+Math.sin(t*Math.PI)*fl])}tige(P,1.3,1.3,z,'#4a2f28','#6b4a38',{n:30,k:4});for(let i=0;i<N;i++){if(v(x+i,3)<.12)continue;const t=(i+.3+v(x+i,4)*.4)/N,Y=y+Math.sin(t*Math.PI)*fl,h=17+v(x+i,5)*15;f(cone,x+l*t,Y+h*.5,z+1,h*.4,h,2,['#c9553c','#d9a441','#3f9a8c','#b8506e','#e8dcc0','#4f77a8'][Math.floor(v(x+i,6)*6)],undefined,{r:[Math.PI,0,(v(x+i,7)-.5)*.35]})}}});
  // les étals gardent leur forme, avec leur ombre
  const et=E.etal,ca=E.caisse;E.etal=(x,y,z)=>{om_(x,y,z+22,96,34);et(x,y,z)};E.caisse=(x,y,z,s)=>{om_(x,y,z+s*.3,s*.75,s*.4);ca(x,y,z,s)}}
 const PZ={F:[""")
# aucun enroulement : les tiges et les silhouettes ne font plus qu'une courbe légère
r("function vrille(x,X,Y,a,l,e,s=1,tours=1.5){","function vrille(x,X,Y,a,l,e,s=1,tours=1.5){return[X,Y];")
r("a+=s*(t<.35?.06:.08+(t-.35)*.1);","a+=s*.032;");r("a+=s*(t<.4?.05:.05+(t-.4)*.16);","a+=s*.045;")
# matières : bois veiné, dessins peints, ombres
r("else if(n==='roche'||n==='peint')","else if(n==='bois'){x.fillStyle='#d8cfc6';x.fillRect(0,0,512,512);for(let i=0;i<420;i++){const b=r()*512,a=r()*512,l=60+r()*210,k=(r()-.5)*7;x.strokeStyle=r()>.5?`rgba(255,250,236,${.08+r()*.22})`:`rgba(70,40,48,${.08+r()*.24})`;x.lineWidth=.8+r()*3.4;x.lineCap='round';for(const d of[-512,0]){x.beginPath();x.moveTo(a+d,b);x.bezierCurveTo(a+d+l*.3,b+k,a+d+l*.7,b-k,a+d+l,b+k*.4);x.stroke()}}for(let i=0;i<9;i++){const a=r()*480+16,b=r()*480+16;for(let k=3;k>0;k--){x.fillStyle=k%2?'rgba(80,46,48,.34)':'rgba(214,190,170,.5)';x.beginPath();x.ellipse(a,b,5*k+3,2.2*k+1.5,0,0,7);x.fill()}}}\n  else if(n==='roche'||n==='peint')")
r("o=(lum?'l':tx?'t':'n')+","o=(lum?'l':veine_?'w':tx?'t':'n')+")
r(" // un « tas » fond"," let veine_=0;const enBois=fn=>{veine_=1;try{fn()}finally{veine_=0}};\n // un « tas » fond")
r("th=d0;const p=peinture(th.tex),M={","th=d0;const p=peinture(th.tex),pb_=peinture('bois'),M={w:lisib(new T.MeshStandardMaterial({vertexColors:true,roughness:.95,map:pb_.t,bumpMap:pb_.b,bumpScale:1.4})),o:new T.MeshBasicMaterial({map:doux(),color:'#1d0a24',transparent:true,opacity:.8,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-3,polygonOffsetUnits:-3,fog:false}),")
r("const o=new T.Mesh(g,M[k[0]]);o.castShadow=k[0]!=='l'&&k[1]!=='z';o.receiveShadow=k[1]!=='z';o.userData.st=1;sc.add(o)}","const de=k[0]==='p',o=new T.Mesh(g,de?dessinM(k.split(':')[1]):M[k[0]]);if(k[0]==='o')o.renderOrder=2;o.castShadow=!'lop'.includes(k[0])&&k[1]!=='z';o.receiveShadow=k[1]!=='z'&&k[0]!=='o';o.userData.st=de?0:1;if(de)o.userData.de=1;sc.add(o)}")
r("sc.traverse(o=>{if(o.isMesh&&o.userData.st){o.geometry.dispose()}});","sc.traverse(o=>{if(o.isMesh&&(o.userData.st||o.userData.de)){o.geometry.dispose()}});")
# plateformes de bois : planches de largeur et de teinte inégales, bouts décalés, poteaux ombrés
a=s.index("   for(const[x,y,l]of JP){f(boite,x+l/2,y+8");b_=s.index("\n",a)
s=s[:a]+"""   enBois(()=>{for(const[x,y,l]of JP){f(boite,x+l/2,y+10,-10,l-6,13,88,'#5f3f34','#8d6248',{arr:3});for(let X=x,i=0;X<x+l-3;i++){let L=17+hz(x,i,21)*17;if(x+l-X-L<10)L=x+l-X;const q=hz(x,i,22),c=[['#7d5542','#b98c66'],['#86604a','#c79c74'],['#735044','#a97f62'],['#8d6a50','#d1aa80']][Math.floor(q*4)];f(boite,X+L/2,y+2+(hz(x,i,23)-.5)*1.4,-10+(hz(x,i,24)-.5)*7,L-2.2,8,94+hz(x,i,25)*8,...c,{arr:2.4});X+=L}
    for(const a of[14,l-14]){om_(x+a,1000,-44,17,8);f(cyl,x+a,y+(1000-y)/2+8,-46,5.4,1000-y-8,5.4,'#4d342f','#80594a',{b:1.4,fb:.05});f(boite,x+a,y+34,-30,8,8,44,'#4d342f','#80594a',{r:[.7,0,0]})}}});"""+s[b_:]
r("else if(x<ZJ(3200)){const n=Math.round(l/h),a=l>h*1.400?2:1;for(let i=0;i<a;i++)f(boite,x+(i+.5)*l/a,y+h/2,-18,l/a-2,h,86,'#8a5630','#d3985a',{arr:6})","else if(x<ZJ(3200)){const n=Math.round(l/h),a=l>h*1.400?2:1;veine_=1;om_(x+l/2,y+h,20,l*.62,22);for(let i=0;i<a;i++)f(boite,x+(i+.5)*l/a,y+h/2,-18,l/a-2,h,86,'#74503f','#bf946c',{arr:6})")
r("f(boite,x+(i+.5)*l/a,y+7,27,l/a-2,12,8,'#6b3f22','#a86b3a',{arr:3})}}","f(boite,x+(i+.5)*l/a,y+7,27,l/a-2,12,8,'#5f4236','#94694f',{arr:3});veine_=0}}")
r("27,l/a-14,12,6,'#5a3a22','#8a5630',","27,l/a-14,12,6,'#4f372f','#7d5847',")
# murs : plus de joints verticaux, plus de rectangles pâles ; la brume commence plus loin
r("for(let x=-300;x<7500;x+=400)[500,900,1300,3700,4100].includes(x)||f(boite,x,870,-250,402,280,30,'#a98256','#ecd3a4',{arr:4,ech:1});f(boite,1415,870,-250,176,280,30,'#a98256','#ecd3a4',{arr:4,ech:1});","for(let x=-300;x<7500;x+=400)[500,900,1300,3700,4100].includes(x)||f(boite,x,870,-250,430,280,30,'#9c7a5c','#d9bd90',{ech:1});f(boite,1405,870,-250,196,280,30,'#9c7a5c','#d9bd90',{ech:1});")
r("f(boite,(a+b)/2,958,-150,b-a,86,30,'#c49a64','#fbe6ba',{arr:5,ech:1.5});f(boite,(a+b)/2,912,-150,b-a+16,12,44,'#e0c08a','#fff4d6',{arr:4});for(let x=a+40;x<b;x+=170)f(boite,x,940,-140,34,120,46,'#d3ab72','#fff0cc',{arr:5});","f(boite,(a+b)/2,958,-150,b-a,86,30,'#a98058','#dcbc8c',{arr:5,ech:1.5});f(boite,(a+b)/2,912,-150,b-a+16,12,44,'#c09a6c','#e8cd9e',{arr:4,ech:1.5});for(let x=a+40,i=0;x<b;x+=130+hz(a,i++,31)*110)f(boite,x,940+hz(a,i,32)*8,-140,28+hz(a,i,33)*16,112,38,'#a47c56','#d6b686',{arr:5,ech:1.5});")
# fenêtres : jamais deux pareilles côte à côte
_a=s.index("f(boite,X,Y+6,z+1,34,48,12,'#8c6236'");_b=s.index("if(hz(X,Y,3)>.55)for(let k=0;k<4;k++)",_a)
s=s[:_a]+"""const q=hz(X,Y,41),lw=26+hz(X,Y,42)*14,hh=36+hz(X,Y,43)*20,ro=hz(X,Y,44)>.45,vo=['#4f7f8a','#8a5a4a','#6f7a4a','#7a5f86'][Math.floor(hz(X,Y,45)*4)];if(q<.16)continue;f(boite,X,Y+6,z+1,lw+9,hh+9,12,'#80604a','#b8946c',{arr:5,ech:1.5});f(boite,X,Y+8,z+4,lw-2,hh-6,12,'#241a3e',q>.8?'#7a5a4a':'#3b4d7a',{arr:3});if(ro)f(cyl,X,Y-hh*.5+12,z+4,lw*.5-1,12,lw*.44,'#3b4d7a','#3b4d7a',{r:[1.571,0,0]});if(q>.55)for(const o of q>.7?[-1,1]:[1])f(boite,X+o*(lw*.5+7),Y+7,z+10,11,hh-2,5,vo,vo,{arr:2,r:[0,o*.35,0]});else if(q<.36)for(const o of[-1,0,1])f(boite,X+o*lw*.24,Y+8,z+11,2.4,hh-7,3,'#5f4236','#94694f');f(boite,X,Y+hh*.5+8,z+9,lw+12,7,18,'#c9aa7e','#ecd4a8',{arr:3});"""+s[_b:]
# étoiles et jarres : mates, peintes, cernées
r("mat('#ffd23a',{emissive:'#ffa51f',emissiveIntensity:.85,metalness:.2,roughness:.3})","mat('#f6b92e',{emissive:'#b8641a',emissiveIntensity:.42,roughness:1})")
r("mat('#f6b92e',{emissive:'#b8641a',emissiveIntensity:.42,roughness:1}));","mat('#f6b92e',{emissive:'#b8641a',emissiveIntensity:.42,roughness:1}));{const c=new T.Mesh(ge('et',formeEt),MA.etc||(MA.etc=new T.MeshBasicMaterial({color:'#5a2a12',side:T.BackSide})));c.scale.set(1.15,1.15,1.3);c.userData.trait=1;m.add(c)}")
r("sc.fog.near=D+160;sc.fog.far=D+(s.fogl||3000);","sc.fog.near=D+(s.scene.key==='jerusalem'?460:160);sc.fog.far=D+(s.fogl||3000);")
r("  float fo=.34,b0=.66,b1=.92;","""  #ifdef PIERRE
  // la pierre reste dans la gamme des murs peints : moins orangée, grandes taches chaudes et froides
  float g0=dot(base,vec3(.3,.59,.11)),t4=bP(vec3(pW.x*.011,pW.y*.016,pW.z*.011));base=mix(vec3(g0),base,.6)*mix(vec3(.92,.9,1.04),vec3(1.07,1.01,.93),t4);
  #endif
  float fo=.34,b0=.66,b1=.92;""")
r("  tas={};s.hero3=new T.Group()","  M.t.defines.PIERRE='';M.t.needsUpdate=true;tas={};s.hero3=new T.Group()")
r("lu.scale.setScalar(82)","lu.scale.setScalar(70)")
r("jarre:()=>{const g=new T.Group(),m=new T.MeshStandardMaterial({color:'#d9824e',roughness:.6});const pr=[[8,-29],[14,-25],[21,-8],[20,6],[12,18],[9,22],[13,27],[10,29]]","jarre:o_=>{const V_=Math.floor(hz(o_?.x||0,3,51)*4),g=new T.Group(),m=new T.MeshStandardMaterial({color:'#c98058',roughness:1});const pr=[[[8,-29],[14,-25],[21,-8],[20,6],[12,18],[9,22],[13,27],[10,29]],[[6,-29],[10,-24],[17,-6],[19,8],[13,19],[8,23],[11,28],[9,30]],[[11,-29],[19,-22],[23,-8],[21,5],[15,14],[12,18],[15,24],[12,26]],[[7,-29],[13,-20],[18,-2],[22,9],[15,20],[7,24],[10,30],[8,32]]][V_]")
r("ms(g,ge('ja',()","ms(g,ge('ja'+V_,()");r("mat('#fff0cf'),0,y,0).rotation.x=1.571;for(const a of[-1,1])ms(g,ge('jan'","mat('#e8d3a8',{roughness:1}),0,y,0).rotation.x=1.571;for(const a of V_===2?[]:[-1,1])ms(g,ge('jan'")
r("return{g,m,c:'#d9824e',maj:suit}}","const om=A3.contact(g);om.position.y=-28;om.scale.set(30,1,14);om.material.opacity=.85;return{g,m,c:'#c98058',maj:suit}}")
# falaise : moins saturée, elle s'assombrit vers le violet en descendant
r("roc:['#dcb57c','#a87849'],soleil:['#fff0cf',3.300],amb:['#dff1ff','#c99f6a',1.900],tex:'pierre'","roc:['#d2b48e','#6f5564'],soleil:['#fff0cf',3.300],amb:['#dff1ff','#c99f6a',1.900],tex:'pierre'")
r("const t=Math.min(1,d/Math.min(h,520))","const t=Math.min(1,d/Math.min(h,330))")
# ombres de contact des personnages : nettes sous l'appui, elles disparaissent vite quand le pied se lève
r("om.scale.set(34,1,17);om.material.opacity=.6*Math.max(.25,1-h/200)","om.scale.set(36,1,16);om.material.opacity=.82*Math.max(.25,1-h/200)")
r("k=Math.max(0,1-h/34),cy","k=Math.max(0,1-h/20),cy");r("m.material.opacity=.85*k*k})","m.material.opacity=k})")
r("o.material.opacity=.3+.3*k*k;","o.material.opacity=.3+.5*k*k;")

r("devant(-100,ZJ(3150),(x,h)=>{f(ico[1],x,1250,210,120+h*70,90,60,'#3d5a38','#7fa05a',{b:20,fb:.03})})}","}")

# bras plus souples en course : le coude suit le balancement avec du retard, le poignet aussi, les coudes s'écartent un peu
r("b1:(-s*.98-.12)*f,b2:(s*.98-.12)*f,c1:1.35-.25*s*f,c2:1.35+.25*s*f,","b1:(-s*.94-.10)*f,b2:(s*.94-.10)*f,c1:1.16-.50*Math.cos(k*6.283-.75)*f,c2:1.16+.50*Math.cos(k*6.283-.75)*f,")
r("oa:-.16*f,m1:.92,m2:.92}}","oa:(-.10+.07*Math.cos(k*12.566))*f,po:.22*Math.cos(k*6.283-1.4)*f,m1:.68+.16*Math.cos(k*6.283-1.4),m2:.68-.16*Math.cos(k*6.283-1.4)}}")
# la rousse a des jambes plus courtes : sa foulée aussi, sinon elle glisse
r("ph+=Math.abs(dx)*6.283/(PAS_*S/TAILLE_);","ph+=Math.abs(dx)*6.283/(PAS_*S/TAILLE_*(i===1?.97:1));")
r("w=course(ph/6.283,Math.min(1,v/200));w.m1=w.m2=.9;","w=course(ph/6.283,Math.min(1,v/200));")
