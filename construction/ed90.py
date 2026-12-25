# 1.9.0 : la vallée repeinte (plans peints, spirales, rayons, contours)
P_=open('/tmp/w/peintures.js').read()
i=s.index(" LIEUX3.temple=s=>");i=s.index("\n return{",i)+1;s=s[:i]+P_+s[i:]
r("sc.background?.dispose?.()}sc=new T.Scene()","sc.background?.dispose?.();for(const k in PEINTS)if(k!=='doux'&&k!=='rai'){PEINTS[k].dispose();delete PEINTS[k]}sc.traverse(o=>{o.userData.st&&o.material?.map&&!o.material.bumpMap&&o.material.map.dispose()})}sc=new T.Scene()")
# ENDUIT : la pierre dessinée à la main, avec des pans d'enduit
i=s.index("  if(n==='pierre'){");j=s.index("\n",i);s=s[:i]+"""  if(n==='pierre'){x.fillStyle='#cfc6c8';x.fillRect(0,0,512,512);const co=(a,b,l,e,q,c)=>{x.fillStyle=c;for(const dx of[-512,0,512])for(const dy of[-512,0,512]){x.beginPath();x.ellipse(a+dx,b+dy,l,e,q,0,7);x.fill()}};
   const mur=(X,Y,w,h)=>{const g=196+r()*52|0,k=()=>(r()-.5)*9;x.beginPath();x.moveTo(X+7+k(),Y+4);x.quadraticCurveTo(X+w/2,Y+1+k()*.6,X+w-7,Y+5);x.quadraticCurveTo(X+w-2,Y+h/2+k(),X+w-6+k()*.4,Y+h-5);x.quadraticCurveTo(X+w/2,Y+h-1+k()*.6,X+6,Y+h-4);x.quadraticCurveTo(X+2,Y+h/2+k(),X+7,Y+4);x.fillStyle=`rgb(${g},${g-3},${g})`;x.fill();x.lineWidth=2.6;x.strokeStyle='rgba(74,48,84,.55)';x.stroke();x.lineWidth=3.5;x.lineCap='round';x.strokeStyle='rgba(255,255,255,.4)';x.beginPath();x.moveTo(X+13,Y+10);x.quadraticCurveTo(X+w*.4,Y+7,X+w*.72,Y+11);x.stroke();x.lineWidth=1.6;x.strokeStyle='rgba(74,48,84,.22)';for(let i=0;i<5;i++){const a=X+14+r()*(w-34),b=Y+14+r()*(h-24);x.beginPath();x.moveTo(a,b);x.quadraticCurveTo(a+8,b-3,a+16+r()*12,b-6);x.stroke()}};
   for(let y=0,l=0;y<512;y+=64,l++){const ws=l%2?[92,128,74,118,100]:[120,84,110,72,126];let X=0;for(const w of ws){mur(X,y,w,64);X+=w}}
   for(const[a,b,l,e]of[[120,110,104,58],[392,250,118,66],[170,410,96,54],[430,470,80,40]]){co(a,b,l,e,-.1,'#e4dfe0');for(let i=0;i<11;i++){const g=i/11*6.283;co(a+Math.cos(g)*l*.86,b+Math.sin(g)*e*.86,l*.3,e*.3,g,'#e4dfe0')}for(let i=0;i<26;i++)co(a+(r()-.5)*l*1.5,b+(r()-.5)*e*1.4,12+r()*26,2+r()*3.5,-.35+r()*.3,r()>.5?'rgba(255,255,255,.3)':'rgba(96,70,104,.13)')}}"""+s[j:]
for a,b in[("BL='#1f4a9a',BC='#3f7ad0'","BL='#2a4a8c',BC='#6a96cc'")]:s=s.replace(a,b)
r("  else for(let i=0;i<620;i++)","""  else if(n==='roche'||n==='peint'){for(let i=0;i<900;i++){const a=r()*512,b=r()*512,l=10+r()*42,e=1.5+r()*5,q=-.9+Math.sin(b*.012+a*.006)*.8,cl=r()>.52;for(const[dx,dy]of[[0,0],[-512,0],[512,0],[0,-512],[0,512]]){x.fillStyle=cl?`rgba(255,255,255,${.05+r()*.12})`:`rgba(40,20,50,${.06+r()*.12})`;x.beginPath();x.ellipse(a+dx,b+dy,l,e,q,0,7);x.fill()}}x.lineCap='round';for(let i=0;i<9;i++){const a=70+(i%3)*165+r()*50,b=70+(i/3|0)*165+r()*50,R=24+r()*30,s=r()>.5?1:-1;for(const[c,o]of[['rgba(40,18,48,.42)',0],['rgba(255,255,255,.34)',-3]]){x.strokeStyle=c;let ax,ay;for(let k=0;k<46;k++){const t=k/46,g=t*12*s+i,u=R*(1-t*.94),nx=a+Math.cos(g)*u+o,ny=b+Math.sin(g)*u+o;if(k){x.lineWidth=1+5*(1-t);x.beginPath();x.moveTo(ax,ay);x.lineTo(nx,ny);x.stroke()}ax=nx;ay=ny}}}}
  else for(let i=0;i<620;i++)""")
r("f(boite,fin/2,1190,-1900,fin+5000,40,2600,'#3b9fb5','#7fd6da');","")
i=s.index(" LIEUX3.jericho=");j=s.index("f(boite,4000,1050,-900,14000,60,1300,",i);s=s[:j]+s[s.index(";",j)+1:]
r("sc.add(m.g);if(m.m&&m.c)","sc.add(m.g);if(sc.userData.peint&&!/^etoile|^coeur/.test(k))cerne(m.g,true);if(m.m&&m.c)")
r("cur=null,th,hemi","cur=null,th,hemi") if False else None
r("rd.render(sc,cam);window.__tri","s.hero3.children.forEach(q=>cerne(q,!!sc.userData.peint));rd.render(sc,cam);window.__tri")
r("(s.scene.key==='vallee'?1.35:1)","(s.scene.key==='vallee'?.75:.85)")
