 // les pains : le lac de Galilée au soir, ses collines et ses barques
 repeint('pains',{mont:-1e-9,nuage:-1e-9},s=>{bords(s,{herbe:['#2f8a3a','#d2ec5a'],terre:['#e8b070','#6a4a5a','#4a3450','#d99a68'],non:(x,y,l,h)=>h<200});
  peins(s,'pn',{long:[-100,8800],soleil:['#ffd88a',.85],rayons:['#fff0c0',.14],grains:'#fff2b0',plans:[
   {p:'F',haut:'#5a9ac0',bas:'#f0c890',clair:'#fff6d0',brume:'#ffe6b0',fl:.6,d:(x,H,q,t)=>{t(()=>{SI.nuee(x,380,190,100);SI.nuee(x,1120,140,80,-1);SI.nuee(x,1700,230,110);for(const[X,l,h]of[[260,820,210],[1050,700,170],[1760,760,230]])SI.mesa(x,X,640,l,h,q)});colline(x,2048,H,630,30,3,1)}},
   {p:'M',haut:'#2f8fb0',bas:'#8fd8cc',clair:'#eafff0',brume:'#bfe8d8',fl:.42,d:(x,H,q,t)=>{for(let i=0;i<5;i++)colline(x,2048,H,640+i*42,7+i*2,5+i,i*.8);}},
   {p:'P',haut:'#2f6f3f',bas:'#7fae4a',clair:'#e0f08a',brume:'#b0cc6a',fl:.32,d:(x,H,q,t)=>{colline(x,2048,H,800,70,3,.6);t(()=>{for(const X of[180,760,1330,1820])SI.olivier(x,X,830,230+q()*90,q);for(const X of[480,1060,1600])vrille(x,X,840,-1.8+q()*.5,230,12,q()>.5?1:-1)});colline(x,2048,H,850,34,3,2)}}]})});
