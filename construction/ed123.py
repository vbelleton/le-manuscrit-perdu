# Béthesda : le malade est porté sur le dos du héros jusqu'à la piscine
r("const S0=TAILLE_*1.06;pi.rotation.z=c*1.480;pi.position.set(c*1.050,c*.24,0);","""const S0=TAILLE_*1.06,H_=A3.heros,sur=o.e===1&&D3&&H_?.corps;
   // sur le dos : accroché au buste de celui qui le porte, il penche, saute et se baisse avec lui
   if(sur){if(pi.parent!==H_.corps){H_.corps.add(pi)}pi.rotation.set(0,0,0);pi.scale.setScalar(.92);pi.position.set(0,0,0);m.g.rotation.y=0;m.pose({j1:1.35+k*.05,p1:1.25,j2:1.35-k*.05,p2:1.25,b1:1.12-.3*(H_.bas||0),b2:1.12-.3*(H_.bas||0),c1:.5,c2:.5,l:-.04,q:-1.2,ch:-.1+k*.03,e1:.3,e2:.3});
    pi.updateWorldMatrix(true,true);const V=pi.position.clone();V.setFromMatrixPosition(m.corps.matrixWorld);H_.corps.worldToLocal(V);pi.position.set(-V.x,PORT_[0]-.17*(H_.bas||0)-V.y,PORT_[1]-V.z);g.scale.setScalar(S0);return}
   if(pi.parent!==g){g.add(pi);pi.scale.setScalar(1);pi.rotation.set(0,0,0)}
   pi.rotation.z=c*1.480;pi.position.set(c*1.050,c*.24,0);""")
r(" OBJ.malade=o=>{"," const PORT_=[.21,-.50];OBJ.malade=o=>{")
r("m.x+=(h.x-this.vise*34-m.x)*k;m.y+=(h.y+2-m.y)*Math.min(1,k*1.600);m.y=Math.min(m.y,solB(m.x,24));","m.x=h.x-this.vise*10;m.y=h.y;")
r("const B=baisse_(b,sty,1,phb,","const B=baisse_(b,porte?'moise':sty,1,phb,")
r("let reste_=1;if(b.peint","const porte=sc.porte_?.e===1&&sc.porte_.i!=null;b.bag.visible=!porte;b.bas=bas_;let reste_=1;if(b.peint")
r("const H=b.haut*TAILLE_,pied","const H=b.haut*TAILLE_*(porte?1.12:1),pied")
r("  souple_(c,V,w,dt,k<1?38:sol","  if(porte){w.b1=w.b2=-.62;w.c1=w.c2=1.25;w.m1=w.m2=.5;w.oa=.12;w.l=(w.l||0)+.16*(1-bas_)}\n  souple_(c,V,w,dt,k<1?38:sol")
