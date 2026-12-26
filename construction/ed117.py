# 2.10.0 : souplesse en jeu. Repos déhanché qui respire, épaules contre bassin, freinage avant le demi-tour, réception souple, ombre au sol plus nette
r("ch:(y-3)*-.02*f,t:-.03*f}}","ch:(y-3)*-.035*f,t:-.03*f,tw:-s*.2*f,z:Math.sin(k*6.283)*.035*f,oa:-.08*f}}")
r("y:0,q:-1.200,t:0};","y:0,q:-1.200,t:0,tw:0,z:0,ty:0,tz:0,oa:0,oj:0};let choc=-9e3,vy0=0,vx0=0;")
a=s.index("  else{const s=Math.sin(t/420);w={j1:.05");b=s.index("\n",a)
s=s[:a]+"""  else{const s=Math.sin(t/560),m=Math.sin(t/2100),o=Math.sin(t/1350+1),z=.05+m*.045;w={j1:.02,p1:.06,j2:.17,p2:.36,oj:.03,b1:.12+s*.04,b2:-.16-s*.035,c1:.62+s*.05,c2:.85+o*.08,oa:.1+s*.025,l:.015+s*.012,y:1.2+s*1.1,q:-1.250,ch:s*.05,t:-.02+s*.02+o*.02,tw:.1*m,z,ty:.22*Math.max(-.6,Math.min(1,o*1.5)),tz:m*.05}}
  // on freine avant de repartir dans l'autre sens : buste en arrière, talon devant, bras écartés
  if(sol&&!sc.garde&&vit>25&&v.x*sc.vise<0)w={j1:.72,p1:.28,j2:-.05,p2:.85,b1:.95,b2:-.75,c1:.7,c2:.6,oa:.35,l:-.2,y:4.5,q:-.7,e1:.45,ch:.3,t:.12,tw:-.18,z:0};
  // la réception : genoux qui plient et bras qui suivent, puis on se redresse
  if(sol&&air&&vy0>120)choc=t;{const u=(t-choc)/(vit>20?150:260);if(sol&&u<1&&!sc.garde){const k=Math.sin(Math.min(1,u*1.25+.2)*Math.PI*.98)*(vit>20?.45:1)*Math.min(1,.45+vy0/900),R={j1:.78,p1:1.35,j2:.5,p2:1.22,b1:.75,b2:-.55,c1:.8,c2:.75,oa:.5,l:.24,y:8,q:-.5,ch:-.35,t:.16};for(const n in R)w[n]=(w[n]||0)+(R[n]-(w[n]||0))*Math.max(0,k)}}if(!sol)vy0=v.y;"""+s[b:]
r("const a=1-Math.exp(-dt/(k<1?38:sol&&vit>20?28:55));for(const n in c)c[n]+=((w[n]||0)-c[n])*a;","const T_=k<1?38:sol&&vit>20?28:52,LENT={b1:1.35,b2:1.35,c1:1.7,c2:1.7,ch:2,q:1.8,ty:3,tz:3,tw:1.4,z:1.6,oa:1.6};for(const n in c)c[n]+=((w[n]||0)-c[n])*(1-Math.exp(-dt/(T_*(LENT[n]||1))));")
r("yaw+=(but-yaw)*(1-Math.exp(-dt/60));b.g.rotation.y=yaw;b.pose(c);","yaw+=(but-yaw)*(1-Math.exp(-dt/78));b.g.rotation.y=yaw;b.pose({...c,ty:c.ty+Math.max(-.6,Math.min(.6,(but-yaw)*.45))});")
r("tas*.2+eti","tas*.11+eti")
r("o.scale.set(28+16*k,1,16+7*k);o.material.opacity=.3+.55*k*k","o.scale.set(22+21*k,1,12+9*k);o.material.opacity=.32+.66*k*k")
r("+.62*d,p1:1.35*a+1.55*s+.35*d,j2:-.35*a+.35*s-.12*d,p2:.35*a+1.35*s+.5*d,","+(.92+.12*Math.sin(t/95))*d,p1:1.35*a+1.55*s+.8*d,j2:-.35*a+.35*s-.42*d,p2:.35*a+1.35*s+(.75-.15*Math.sin(t/95))*d,")
r("j1:1.25*a+1.15*s+(","oa:.12*a+.2*s+.42*d,tw:.12*a-.1*d,j1:1.25*a+1.15*s+(")
# la scène s'arrête exactement au-dessus de la carte de dialogue, quelle que soit sa hauteur
r("const tour=x=>{if(fini)return;raf=requestAnimationFrame(tour);if(x-der<33||!D)return;der=x;","const tour=x=>{if(fini)return;raf=requestAnimationFrame(tour);if(x-der<33||!D)return;der=x;if(D.peint&&(tour.n=(tour.n||0)+1)%6===1){const h=d.querySelector('.bas').offsetHeight-6+'px';if($('intros').style.bottom!==h)$('intros').style.bottom=h}")
