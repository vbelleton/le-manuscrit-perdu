# ticket 19 : les plantes ne traversent plus rien. Avant de poser une plante, on regarde les portes, les poteaux
# des inscriptions, les marches, les bords et les plateformes : elle se décale un peu, ou n'est pas posée
r("""(x,y,z+s*.3,s*.75,s*.4);ca(x,y,z,s)}}
""","""(x,y,z+s*.3,s*.75,s*.4);ca(x,y,z,s)}}
 // gêne : [x0, y0, x1, y1, genre] ; genre 0 = plein (porte, marche), 1 = plateforme (seulement pour les plantes en volume)
 let gene=null;
 function genes(s){const G=[],A=s.sols||[];for(const[x,y,l,h]of A)if(y>0)G.push([x,y,x+l,y+Math.max(h,34),h<=60?1:0]);for(const[x,y,l,h=34]of s.plats||[])G.push([x,y,x+l,y+h,1]);
  for(const o of s.children.list){const k=o.texture?.key;if(k==='porte')G.push([o.x-46,o.y-190,o.x+46,o.y+190,0]);else if(k==='stele'){const e=216*o.scaleX;for(const a of[-e,e])G.push([o.x+a-20,o.y,o.x+a+20,o.y+250,0]);G.push([o.x-250*o.scaleX,o.y-90,o.x+250*o.scaleX,o.y+90,2])}}
  return{G,sols:A.filter(q=>q[1]>0)}}
 const touche_=(x,y,w,h,t,v,z)=>{ // w, h : demi-largeur et hauteur ; t : demi-largeur du tronc (0 : plante basse)
   const b=t?[[x-t,y-h*.6,x+t,y-5],[x-w,y-h,x+w,y-h*.42]]:[[x-w,y-h,x+w,y-5]];
   for(const[a,c,d,e,g]of gene.G){if(g===1&&!v&&z<-70)continue;for(const[X0,Y0,X1,Y1]of b)if(X1>a&&X0<d&&Y1>c+3&&Y0<e)return 1}return 0},
  pied_=(x,y,b)=>gene.sols.some(([a,c,l])=>Math.abs(c-y)<9&&x-b>=a+6&&x+b<=a+l-6),
  place_=(x,y,z,w,h,t,v)=>{if(!gene||z<-215)return x;const b=t||w*.8;if(!gene.sols.some(([a,c,l])=>Math.abs(c-y)<9&&x>=a-20&&x<=a+l+20))return x; // hors du chemin : rien à gêner
   for(const d of t?[0,40,-40,80,-80,130,-130,190,-190]:[0,24,-24,48,-48,80,-80])if(pied_(x+d,y,b)&&!touche_(x+d,y,w,h,t,v,z))return x+d;return null};
 for(const[k,w,h,t,v]of[['olivier',92,205,20,0],['cypres',30,245,12,0],['arbreB',112,238,24,1],['acacia',122,160,16,1],['palmier',98,250,16,1],['cedre',74,205,16,1],['buisson',1.25,2.1,0,1],['touffe',.8,1.8,0,1],['fleurs',1.75,1.15,0,1],['coquelicot',.6,1.4,0,1],['fronde',.75,1.05,0,1],['pot',21,72,0,1],['tente',62,122,0,1]]){
  const F=E[k];if(F)E[k]=(x,y,z,s=1,...a)=>{const X=place_(x,y,z,w*s,h*s,t*s,v);if(X!==null)F(X,y,z,s,...a)}}
 E.tige=(x,y,z,h,i)=>{const X=place_(x,y,z,24,h*.95,0,1);if(X!==null)spire(X,y+4,z,-1.57-(i%2?.35:-.35),h,6,i%2?1:-1,'#1f6a45','#a9dc3c')};
""")
r("spire(x,y+4,-84,-1.57-(i%2?.35:-.35),96+h*46,6,i%2?1:-1,'#1f6a45','#a9dc3c')","E.tige(x,y,-84,82+h*34,i)")
# les tigelles sous les plateformes de la vallée ressemblaient à des pieds de table
r("for(const a of[.24,.7])spire(x+l*a,y+30,30,1.57,34+hz(x,a,1)*24,3.4,a<.5?1:-1,'#2c7a3a','#b6e23c')","")
# l'herbe du bord ne pousse pas dans une marche ni dans une porte
r("i++){pose_('d_herbe'+(1+Math.floor(v(x+i,12)*3)),X,y+2,40+v(x+i,13)*5,13+v(x+i,14)*11,{g:i%2});","i++){if(!gene||!touche_(X,y,14,22,0,1,40))pose_('d_herbe'+(1+Math.floor(v(x+i,12)*3)),X,y+2,40+v(x+i,13)*5,13+v(x+i,14)*11,{g:i%2});")
# les racines restent sur leur paroi
r("const X=x+40+(l-80)*(i+.2+hz(i,x,2)*.6)/n,q=hz(i,x,3),s=q>.5?1:-1;if(h<130)continue;volute(X,y+22,47,1.57-s*.5,120+q*90,7.5,s,c1,c2);if(q>.3)volute(X+s*30,y+24,46,1.57-s*.2,80+q*60,5,-s,c1,c2)}","const m=Math.min(95,l*.45),X=x+m+(l-2*m)*(i+.2+hz(i,x,2)*.6)/n,q=hz(i,x,3),s=X>x+l/2?-1:1,L=Math.min(120+q*90,(h-50)*.75);if(h<130)continue;volute(X,y+22,47,1.57-s*.3,L,7.5,s,c1,c2);if(q>.3&&l>200)volute(X+s*26,y+24,46,1.57-s*.1,L*.65,5,-s,c1,c2)}")
r("(LIEUX3[s.lieu3||cle]||LIEUX3.desert)(s);th=d0;","gene=genes(s);(LIEUX3[s.lieu3||cle]||LIEUX3.desert)(s);gene=null;th=d0;")
# le lierre du palais s'arrête au-dessus des caisses
r("E.lierre(x,150+h*70,-126,90+h*90,","E.lierre(x,140+h*50,-126,80+h*70,")
# la clôture de la vallée s'arrête avant la porte
r("for(let i=0;i<=5;i++){const x=1820+i*46;","for(let i=0;i<=5;i++){const x=1770+i*46;",2)
r("f(boite,1935,y,-120,236,7,6,'#7a4636'","f(boite,1885,y,-120,236,7,6,'#7a4636'",s.count("f(boite,1935,y,-120,236,7,6,'#7a4636'"))
r("for(const x of[1820,2050])for(const y of[958,980])","for(const x of[1770,2000])for(const y of[958,980])",s.count("for(const x of[1820,2050])for(const y of[958,980])"))
# les poteaux des inscriptions ne touchent plus la porte voisine
r("a*216,-120,-52)","a*172,-120,-52)")
r("const e=216*o.scaleX;","const e=172*o.scaleX;")
