# 1.9.0 : la vallée repeinte (plans peints, spirales, rayons, contours)
exec('''
P_=open('/tmp/w/peint.js').read()
i=s.index(" const fauve=()=>{const g=new T.Group()");s=s[:i]+P_+s[i:]
r("  else for(let i=0;i<620;i++)","""  else if(n==='peint'){for(let i=0;i<900;i++){const a=r()*512,b=r()*512,l=10+r()*42,e=1.5+r()*5,q=-.9+Math.sin(b*.012+a*.006)*.8,cl=r()>.52;for(const[dx,dy]of[[0,0],[-512,0],[512,0],[0,-512],[0,512]]){x.fillStyle=cl?`rgba(255,255,255,${.05+r()*.12})`:`rgba(40,20,50,${.06+r()*.12})`;x.beginPath();x.ellipse(a+dx,b+dy,l,e,q,0,7);x.fill()}}x.lineCap='round';for(let i=0;i<9;i++){const a=70+(i%3)*165+r()*50,b=70+(i/3|0)*165+r()*50,R=24+r()*30,s=r()>.5?1:-1;for(const[c,o]of[['rgba(40,18,48,.42)',0],['rgba(255,255,255,.34)',-3]]){x.strokeStyle=c;let ax,ay;for(let k=0;k<46;k++){const t=k/46,g=t*12*s+i,u=R*(1-t*.94),nx=a+Math.cos(g)*u+o,ny=b+Math.sin(g)*u+o;if(k){x.lineWidth=1+5*(1-t);x.beginPath();x.moveTo(ax,ay);x.lineTo(nx,ny);x.stroke()}ax=nx;ay=ny}}}}
  else for(let i=0;i<620;i++)""")
r("sc.add(m.g);if(m.m&&m.c)","sc.add(m.g);if(sc.userData.peint&&!/^etoile|^coeur/.test(k))cerne(m.g,true);if(m.m&&m.c)")
r("cur=null,th,hemi","cur=null,th,hemi") if False else None
r("rd.render(sc,cam);window.__tri","s.hero3.children.forEach(q=>cerne(q,!!sc.userData.peint));rd.render(sc,cam);window.__tri")
r("(s.scene.key==='vallee'?1.35:1)","(s.scene.key==='vallee'?.75:1)")
''')
