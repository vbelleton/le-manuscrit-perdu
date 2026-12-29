# ticket 152 : à Jérusalem, les planches ne flottent plus. Contre une maison : deux équerres de bois, et deux cordes tenues au mur pour les planches basses.
# Devant les belvédères, où il n'y a pas de mur derrière : une tourelle de pierre porte la planche, comme un balcon.
# Rien ne descend devant le joueur jusqu'au sol : les anciens poteaux ressemblaient à des obstacles (ticket 3).
r("   semer(60,ZJ(3100),330,(x,i,h)=>","""   for(const[x,y,l]of JP){const c=x+l/2,tour=vue(c,20),zm=tour?-66:-100;
    if(tour){const w=l*.62;f(boite,c,(y+1000)/2-14,-108,w,1000-y+28,84,'#a47c56','#e6c896',{arr:8,ech:1.5});f(boite,c,y-32,-108,w+18,13,98,'#c09a6c','#f3dcae',{arr:4,ech:1.5});for(let i=0,n=Math.floor(w/30);i<n;i++)f(boite,c+(i-(n-1)/2)*30,y-47,-72,18,19,20,'#b08a60','#f0d6a6',{arr:4});f(boite,c,988,-104,w+20,26,98,'#93704e','#cfae7e',{arr:5,ech:1.5});
     f(boite,c,y+58,-66,25,42,8,'#80604a','#b8946c',{arr:5});f(boite,c,y+60,-62,15,32,8,'#241a3e','#3b4d7a',{arr:3})}
    enBois(()=>{for(const a of[24,l-24]){const X=x+a,d=(o,Y,z,Y2,z2,e,...k)=>{const h=Math.hypot(Y2-Y,z-z2);f(o,X,(Y+Y2)/2,(z+z2)/2,e,h,e,...k,{r:[Math.atan2(z-z2,Y2-Y),0,0],...(o===boite?{arr:3}:{})})};
     f(boite,X,y+50,zm+5,15,78,11,'#5f3f34','#a5764f',{arr:3});d(boite,y+18,6,y+78,zm+8,12,'#6b4636','#b98c66');f(boite,X,y+21,-26,14,10,74,'#5f3f34','#94694b',{arr:3})}});
    if(!tour&&y>800)for(const a of[9,l-9]){const X=x+a,Y=y-104,h=Math.hypot(104,zm+30);f(cyl,X,(y+Y)/2,(zm-30)/2+4,2.6,h,2.6,'#8a6a3e','#e0c188',{r:[-Math.atan2(-30-zm,104),0,0]});f(boite,X,Y,zm+5,20,24,9,'#5f3f34','#a5764f',{arr:3});f(tore,X,Y+4,zm+12,7,7,12,'#3a3344','#8a8298')}}
   semer(60,ZJ(3100),330,(x,i,h)=>""")
