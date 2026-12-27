# tickets 2 et 4 : au double saut, le personnage se met un peu en boule, puis se déplie avant de retomber.
# Rien ne change dans la hauteur ni la durée du saut
r("  if(t<this.geste){w.b1=1.650;w.c1=.05}","""  const sb=t-(sc.salto??-9e3),boule=!sol&&!sc.garde&&!(sc.porte_?.e===1&&sc.porte_.i!=null)&&sb<470?Math.sin(Math.PI*Math.min(1,sb/470)**.72)**.7:0;
  if(boule>.01){const R={j1:1.75,j2:1.5,p1:2.05,p2:1.95,b1:1.05,b2:.85,c1:1.25,c2:1.35,oa:.16,l:.42,q:-.5,e1:.2,e2:.2,ch:.3,t:.34,tw:0,v:0};for(const n in R)w[n]=(w[n]||0)+(R[n]-(w[n]||0))*boule*.88}
  if(t<this.geste){w.b1=1.650;w.c1=.05}""")
r("souple_(c,V,w,dt,k<1?38:sol&&vit>20?28:52,","souple_(c,V,w,dt,boule>.01?26:k<1?38:sol&&vit>20?28:52,")
r("const but=sol?0:Math.max(-.05,Math.min(.13,-v.y/3600+.02));","const but=sol?0:boule>.01?.02-.06*boule:Math.max(-.05,Math.min(.13,-v.y/3600+.02));")
