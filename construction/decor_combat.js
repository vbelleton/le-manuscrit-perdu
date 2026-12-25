 if(nom==='combat'){const f=o.f??0;o.sansSac=1;fond('#0a0620','#241348','#4a2a58');for(let i=0;i<90;i++){c.fillStyle='#fff6d8';c.globalAlpha=r()*.5*(.35+f*.65);c.beginPath();c.arc(r()*W,r()*330,.7+r()*1.6,0,7);c.fill()}c.globalAlpha=1;c.fillStyle='#2a1840';c.beginPath();c.moveTo(0,520);c.quadraticCurveTo(320,420,660,520);c.quadraticCurveTo(960,600,W,480);c.lineTo(W,H);c.lineTo(0,H);c.fill();c.fillStyle='#1a0e2c';c.beginPath();c.moveTo(0,620);c.quadraticCurveTo(420,560,W,640);c.lineTo(W,H);c.lineTo(0,H);c.fill();
   const h=perso('toi',TENUE,360,676,360,.95,{b1:.4+f*1.3,c1:.7-f*.5});h.sansOmbre=1;
   // les esprits mauvais : de la fumée avec un regard, qui recule quand la lumière grandit
   const E=[[760,500,1],[980,410,1.25],[1130,540,.9],[900,610,.7],[1180,330,.75]].map(([x,y,s])=>[x+f*f*260,y,s*(1-f*.35),r()*6]);
   vie=(X,t)=>{halo(360,470,150+f*430+Math.sin(t/900)*12,'#7fd4ff',.25+f*.6,X);halo(360,470,70+f*240,'#fff6dc',.25+f*.6,X)};
   vie.apres=(X,t)=>{for(const[x,y,s,p]of E){for(let i=0;i<9;i++){const a=t*.0006*(i%2?1:-1)+i*.7+p;halo(x+Math.cos(a)*52*s,y+Math.sin(a*1.3)*74*s+i*9*s-20,96*s,'#07030f',(.72-f*.3),X)}const c2=Math.sin(t*.0011+p)>.97?.1:1;for(const k of[-1,1]){X.save();X.translate(x+k*24*s-8,y-22*s+Math.sin(t*.0014+p)*7);X.rotate(k*.35);X.scale(1,.55*c2);halo(0,0,24*s,'#c79bff',.95-f*.5,X);halo(0,0,10*s,'#ffffff',1-f*.4,X);X.restore()}}
    // la sphère, dans la main du héros
    const y=430-f*70+Math.sin(t/700)*6,x=452;halo(x,y,60+f*90,'#7fd4ff',.5+f*.5,X);halo(x,y,20+f*16,'#ffffff',.6+f*.4,X)}}
