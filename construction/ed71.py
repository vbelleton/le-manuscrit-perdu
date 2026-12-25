import re
# ---- parchemins en largeur
r(".rl{width:min(640px,100%)}",".rl{width:min(1000px,96vw)}.deux{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.700fr);gap:8px 34px;align-items:center}.deux>*{min-width:0}@media(max-width:700px){.deux{grid-template-columns:minmax(0,1fr)}}@media(min-width:860px){.recap{columns:2;column-gap:24px}.recap li{break-inside:avoid}}.eclats{width:min(100%,calc((100dvh - 210px)*1.600));margin:0 auto}")
r("const k='Quelque chose est dessiné dessus. Glisse un éclat sur un autre pour les échanger.';c.append(el('p',k));","c.classList.add('deux');const gau=el('div'),k='Quelque chose est dessiné dessus. Glisse un éclat sur un autre pour les échanger.';gau.append(c.firstChild,el('p',k));c.append(gau);")
r("grid-template-columns:repeat(3,minmax(0,1fr));gap:4px;margin:14px 0';","grid-template-columns:repeat(3,minmax(0,1fr));gap:4px';g.className='eclats';")
r("c.replaceChildren();p.classList.toggle('parch',!!de);","c.replaceChildren();c.classList.remove('deux');p.classList.toggle('parch',!!de);")
# ---- la lampe confirme sur place, sans occuper la file des messages
r("dit('Étape sauvegardée',2200)}","const n=this.add.text(l.x,l.y-92,'Sauvegardé',{...POLICE,fontSize:'17px',color:'#ffe2a6',stroke:'#2a2047',strokeThickness:5}).setOrigin(.5).setDepth(22);this.tweens.add({targets:n,y:n.y-26,alpha:{from:1,to:0},delay:700,duration:1300,onComplete:()=>n.destroy()})}")
# ---- Jérusalem étirée : le temps d'entendre chaque phrase avant l'endroit dont elle parle
Zp=lambda x:x+(1400 if x>=350 else 0)+(2060 if x>=1180 else 0)+(700 if x>=2800 else 0)
r("const ETJ=[[","const ZJ=x=>x+(x>=350?1400:0)+(x>=1180?2060:0)+(x>=2800?700:0);\nconst JP=[[720,880,150],[930,770,160],[1190,880,150],[2720,880,150],[2930,770,200],[3230,880,150],[3900,880,150],[4110,770,190],[6360,880,150],[6570,770,190]];\nconst ETJ=[[720,850],[1000,740],[1060,740],[1265,850],[1500,950],[2795,850],[2990,740],[3070,740],[3305,850],[3560,950],[3680,950],[3975,850],[4170,740],[4240,740],[4430,950],[6435,850],[6630,740],[6700,740],[1010,640,1],[3030,640,1],[4205,640,1],...[[")
i=s.index('const ETJ=');j=s.index(']];\n',i);s=s[:j]+']].map(([x,...q])=>[ZJ(x),...q])];\n'+s[j+4:]
r("const JL=4000,JS=[[","const JL=ZJ(4000),JS0=[[");
i=s.index('JS0=[[');j=s.index(']];',i);seg=s[i:j].replace('[JL,','[4000,');s=s[:i]+seg+']],JS=JS0.map(([x,y,l,h])=>[ZJ(x),y,x<0?l:ZJ(x+l)-ZJ(x),h]);'+s[j+3:]
r("3778,728]","ZJ(3778),728]")
i=s.index('const MUR=');j=s.index('\n',i);seg=re.sub(r"(?<!ZJ\()\b(3658|3542|3752|3580)\b",r"ZJ(\1)",s[i:j]);s=s[:i]+seg+s[j:]
# le peintre 2D de secours garde ses repères ; on lui fait répéter la rue dans les parties ajoutées
i=s.index('class Jerusalem extends Base{');j=s.index('/* ------------------------------------------------------------------ le désert',i);c=s[i:j]
def q(a,b,n=1):
    global c
    assert c.count(a)==n,(c.count(a),a[:90]);c=c.replace(a,b)
q("if(!D3)for(let k=0;k<7;k++)toile(this,'jrue'+k,600,HAUT,c=>{c.translate(-k*600,0);const r=alea(9);","if(!D3)for(let k=0;k<14;k++)toile(this,'jrue'+k,600,HAUT,c=>{c.translate(-k*600,0);const M=[[-80,350,0],[1750,2580,1400],[4640,6260,3460],[6960,8300,4160]];for(const[a,b]of[[350,1750],[2580,4640],[6260,6960]])for(let x=a;x<b;x+=700)M.push([x,Math.min(b,x+700),x-1660]);for(const[a,b,dx]of M){if(b<k*600||a>k*600+600)continue;c.save();c.beginPath();c.rect(a,0,b-a,HAUT);c.clip();c.translate(dx,0);const r=alea(9);")
q("c.fillRect(0,1000,JL,500);pierre(0,1010,JL,490,","c.fillRect(0,1000,4000,500);pierre(0,1010,4000,490,")
q("of JS.slice(3,8)","of JS0.slice(3,8)")
q("c.fillRect(x,1000,68,12)}\n  });","c.fillRect(x,1000,68,12)}\n  c.restore()}});")
q("for(let k=0;k<7;k++)this.add.image(k*600,0,'jrue'+k).setOrigin(0);","for(let k=0;k<14;k++)this.add.image(k*600,0,'jrue'+k).setOrigin(0);")
q("trous:[[1480,1640]]","trous:[[ZJ(1480),ZJ(1640)]]")
q("A.add.collider(h,this.murs);\n","A.add.collider(h,this.murs);this.pass=A.add.staticGroup();for(const[x,y,l]of JP){const z=this.zone(this.pass,x,y,l,34),k=z.body.checkCollision;k.left=k.right=k.down=false;if(!D3)this.add.rectangle(x+l/2,y+8,l,16,0xa8683a).setDepth(5)}A.add.collider(h,this.pass);\n")
q("[[330,1.180,3,1290],[262,1,0,1180],[400,.98,1,1385],[205,1.020,2,1235],[1730,1.120,4,1730]]","[[330,1.180,3,ZJ(1290)],[262,1,0,ZJ(1185)],[400,.98,1,ZJ(1385)],[205,1.020,2,ZJ(1235)],[ZJ(1800),1.120,4,ZJ(1800)]]")
q("e.x+=dt*.125","e.x+=dt*(e.x<h.x-60?.29:e.x<h.x+260?.235:.1)")
q("this.relais_(1340,1000,false)","this.relais_(ZJ(1340),1000,false)")
q("this.add.text(2090,764","this.add.text(ZJ(2090),764")
q("this.porte(2400,1000)","this.porte(ZJ(2400),1000)")
q("[['rues',1960],['portes',2090],['murs',2220]]","[['rues',ZJ(1960)],['portes',ZJ(2090)],['murs',ZJ(2220)]]")
for a in("this.add.text(3660,712","this.add.text(3660,768","this.add.image(3660,904","this.add.image(3660,890","this.add.image(3200,850","this.add.text(3350,772"):q(a,re.sub(r"\((\d+),",r"(ZJ(\1),",a))
q("[['latin',3300],['grec',3420],['hébreu',3540]]","[['latin',ZJ(3300)],['grec',ZJ(3420)],['hébreu',ZJ(3540)]]")
q("this.eclat(3660,890","this.eclat(ZJ(3660),890");q("explode(60,3660,900)","explode(60,ZJ(3660),900)")
q("h.x>3200?D3","h.x>ZJ(3200)?D3");q("h.x>3200?'salle'","h.x>ZJ(3200)?'salle':h.x>2560&&h.x<4900||h.x>6150?'calme'");q("h.x>3200?-150","h.x>ZJ(3200)?-150")
q("Phaser.Math.Clamp(this.qui.x,Math.min(this.qui.x+40,v.x+145),Math.max(this.qui.x-40,v.right-145))","Phaser.Math.Clamp(this.qui.x,v.x+145,v.right-145)")
q("this.parole(2,'Il fait trop chaud… On mange quand ?',4800,3000)}","}")
q("U('j',400,()=>dit('Appuie plus longtemps sur Saut pour sauter plus haut.',4500));","U('j',1270,()=>dit('Appuie plus longtemps sur Saut pour sauter plus haut.',4500));U('c',2620,()=>this.parole(2,'Il fait trop chaud… On mange quand ?',0,3000));")
q("U('l',1130,","U('l',3480,");q("U('m',1660,","U('m',ZJ(1660),")
q("Math.abs(h.x-1340)","Math.abs(h.x-ZJ(1340))");q("this.lp.on?1330:1200","ZJ(this.lp.on?1330:1200)")
q("h.x>2800&&h.x<3180","h.x>ZJ(2800)&&h.x<ZJ(3180)");q("if(h.x>3290)this.dechiffre(Math.min(1,(h.x-3290)/290))","if(h.x>ZJ(3290))this.dechiffre(Math.min(1,(h.x-ZJ(3290))/290))")
q("h.x>3625&&h.x<3705","h.x>ZJ(3625)&&h.x<ZJ(3705)")
s=s[:i]+c+s[j:]
# décor 3D
i=s.index("  jerusalem(s){\n");j=s.index("  desert(s){",i);c=s[i:j]
q("else if(x<3200){","else if(x<ZJ(3200)){")
q("R.forEach(([x,h,t],i)=>E.maison(x,1000,","const HA=[300,360,250,400,320,280,380],TO=['plat','dome','plat'];R.forEach(q=>q[0]=ZJ(q[0]));for(const[a,b]of[[330,1720],[2560,4640],[6200,6900]])for(let x=a+110,k=0;x<b;x+=242,k++)R.push([x,HA[(k*3+a)%7],TO[(k+a)%3]]);\n   for(const[x,y,l]of JP){f(boite,x+l/2,y+8,-10,l,16,92,'#8a5630','#d3985a',{arr:4});for(let i=0;i<l/24-1;i++)f(boite,x+14+i*24,y+2,-10,21,8,96,'#a86b3a','#e0ac6a',{arr:3});for(const a of[14,l-14]){f(cyl,x+a,y+(1000-y)/2+8,-46,5,1000-y-8,5,...bois);f(boite,x+a,y+34,-30,8,8,44,...bois,{r:[.7,0,0]})}}\n   R.forEach(([x,h,t],i)=>E.maison(x,1000,")
q("semer(-200,4300,210,","semer(-200,8500,210,");q("semer(-500,4700,300,","semer(-500,8900,300,")
q("f(demi,1900,420,","f(demi,3900,420,");q("f(cyl,1900,500,","f(cyl,3900,500,");q("f(boite,1900,700,","f(boite,3900,700,")
q("semer(60,3100,330,(x,i,h)=>{","semer(60,ZJ(3100),330,(x,i,h)=>{if(x>ZJ(1420)&&x<ZJ(1690))return;")
q("semer(40,3150,200,(x,i,h)=>{if(x>1440&&x<1680||x>2360&&x<2440)return;","semer(40,ZJ(3150),200,(x,i,h)=>{if(x>ZJ(1440)&&x<ZJ(1680)||x>ZJ(2360)&&x<ZJ(2440))return;")
q("semer(120,2900,520,","semer(120,ZJ(2900),520,")
q("semer(150,3120,430,(x,i,h)=>{if(x>1420&&x<1700||x>2360&&x<2440)return;","semer(150,ZJ(3120),430,(x,i,h)=>{if(x>ZJ(1420)&&x<ZJ(1700)||x>ZJ(2360)&&x<ZJ(2440))return;")
k=c.index("   E.etal(585");L=c[k:]
L=L.replace("E.etal(585,","for(const x of[3560,4470,6260])E.etal(x,1000,-62),E.auvent(x,846,-56,170,x%4?'#2f7fb5':'#d8432f');E.etal(ZJ(585),")
L=re.sub(r"E\.auvent\((\d+),",r"E.auvent(ZJ(\1),",L).replace("[1466,1654]","[ZJ(1466),ZJ(1654)]")
L=re.sub(r"\b(1560|3440|3600|3196|3212|3210|3660|3290|3440|3900|3920|3260|3500|3820)(?=,)(?!,\d+\]\))",lambda m:"ZJ("+m.group(1)+")",L).replace("ZJ(3900)]","3900]").replace(",3900]",",ZJ(3900)]").replace("3820])","ZJ(3820)])").replace("ZJ(ZJ(3820))","ZJ(3820)").replace("semer(ZJ(3260),3980,","semer(ZJ(3260),ZJ(3980),").replace("semer(-300,4600,900,","semer(-300,8800,900,").replace("devant(-100,3150,","devant(-100,ZJ(3150),")
L=L.replace('of[3500,','of[ZJ(3500),');c=c[:k]+L
c=c.replace("roc(ZJ(3196),560,804,90","roc(ZJ(3196),560,804,90")
0 and print(c[c.index('   E.etal') if '   E.etal' in c else c.index('E.etal(ZJ(585)')-150:][:3300])
s=s[:i]+c+s[j:]
# ---- félicitations en plein écran, un peu plus d'une seconde, sans arrêter le jeu
i=s.index('#bravo{');j=s.index('@keyframes bravo{',i);j=s.index('}}',j)+2
s=s[:i]+"""#bravo{position:fixed;inset:0;z-index:4;display:grid;place-content:center;justify-items:center;gap:1.500vh;overflow:hidden;pointer-events:none;opacity:0;visibility:hidden}#bravo b{position:relative;font:400 clamp(44px,11.500vw,176px)/1 Lalezar,sans-serif;color:#ffd34d;-webkit-text-stroke:clamp(9px,1.700vw,24px) #211a3a;paint-order:stroke fill;white-space:nowrap}#bravo i{position:relative;display:flex;gap:2vw}#bravo i svg{width:clamp(44px,9vw,130px);height:auto}#bravo::before{content:'';position:absolute;inset:-60vmax;background:repeating-conic-gradient(#ffd34d66 0 9deg,#ff9f4322 9deg 18deg);-webkit-mask:radial-gradient(circle,#000 8%,#0008 28%,#0000 62%);mask:radial-gradient(circle,#000 8%,#0008 28%,#0000 62%)}#bravo.on{visibility:visible;animation:fete 1.250s both}#bravo.on::before{animation:tourne 1.250s linear both}#bravo.on b{animation:bravo 1.250s both}#bravo.on i svg{animation:etoile .4s both}@keyframes tourne{to{transform:rotate(24deg)}}@keyframes fete{0%{opacity:0}10%,78%{opacity:1}100%{opacity:0}}@keyframes bravo{0%{transform:scale(.2) rotate(-9deg)}20%{transform:scale(1.120) rotate(-3deg)}32%,78%{transform:scale(1) rotate(-3deg)}100%{transform:scale(1.150) rotate(-3deg)}}"""+s[j:]
r("#dit,#bravo{bottom:104px}","#dit{bottom:104px}")
r("#bravo.on{animation:none;opacity:1}","#bravo.on{animation:none;opacity:1}#bravo.on b,#bravo.on::before,#bravo.on i svg{animation:none}")
i=s.index("b.textContent=t;haut_();");j=s.index("}\n",i)
s=s[:i]+"""finBravo();b.replaceChildren(el('b',t));if(t==='Du premier coup !'){const e=el('i');e.innerHTML=etoile('#ffd34d').repeat(3);[...e.children].forEach((q,n)=>q.style.animationDelay=.12+n*.11+'s');b.append(e)}
 // le temps de la fête, les textes du décor s'effacent : rien ne se superpose
 for(const o of partie.children.list)if(o.type==='Text'&&o.visible){o.setVisible(false);fetes.push(o)}void b.offsetWidth;b.classList.add('on');clearTimeout(bravoT);bravoT=setTimeout(finBravo,1250)}
const fetes=[];function finBravo(){$('bravo').classList.remove('on');for(const o of fetes.splice(0))if(o.active)o.setVisible(true)"""+s[j:]
r("ligne.pause();$('bravo').classList.remove('on');","ligne.pause();finBravo();")
i=s.index("// la félicitation se place au-dessus");j=s.index("function dit(",i);s=s[:i]+s[j:]
r("$('dit').classList.remove('off');haut_()}","$('dit').classList.remove('off')}")
# ---- inscriptions : panneau plus grand, à la hauteur du texte, et mots toujours contenus dedans
r("toile(sc,'stele',420,116,c=>{c.fillStyle='#5a4a86';c.beginPath();c.roundRect(2,2,416,112,14)","toile(sc,'stele',470,146,c=>{c.fillStyle='#5a4a86';c.beginPath();c.roundRect(2,2,466,142,14)")
r("ge('st',()=>arrondi(420,116,40,14)),mat('#5a4a86',{map:peinture('roche').t}),0,0,-70)","ge('st',()=>arrondi(470,146,40,14)),mat('#5a4a86',{map:peinture('roche').t}),0,0,-32)")
r("ge('st2',()=>arrondi(444,16,56,6)),mat('#a48ce8'),0,61,-70)","ge('st2',()=>arrondi(494,16,56,6)),mat('#a48ce8'),0,76,-34)")
r("ge('st3',()=>arrondi(444,16,56,6)),mat('#a48ce8'),0,-61,-70)","ge('st3',()=>arrondi(494,16,56,6)),mat('#a48ce8'),0,-76,-34)")
r("mat('#8a74cc'),a*196,-120,-76)","mat('#8a74cc'),a*216,-120,-52)")
r("this.add.image(E.x,g-234,'stele')","this.add.image(E.x,g-250,'stele')")
r("y=g-234+(n===4?(l-.5)*48:(l-1)*35);return{","y=g-250+(n===4?(l-.5)*56:(l-1)*40),cale=t=>{const L=n===4?196:416,H=n===4?54:39,k=Math.min(1,L/t.width,H/(t.height*.86));if(k<1)t.setFontSize(parseFloat(t.style.fontSize)*k);return t};return{")
r("h:this.add.text(x,y,a,{...HF,fontSize:(E.droite?36:n===4?19:27)+'px'}).setOrigin(.5).setDepth(22),f:this.add.text(x,y,f,{...POLICE,fontSize:'18px'}).setOrigin(.5).setDepth(22).setAlpha(0),","h:cale(this.add.text(x,y,a,{...HF,fontSize:(E.droite?36:n===4?22:30)+'px'}).setOrigin(.5).setDepth(22)),f:cale(this.add.text(x,y,f,{...POLICE,fontSize:'19px'}).setOrigin(.5).setDepth(22).setAlpha(0)),")
# désert : la place est comptée entre la falaise et la porte, le panneau y est plus étroit
r("this.add.image(E.x,g-250,'stele')","this.add.image(E.x,g-250,'stele').setScale(E.droite?.76:1,1)")
r("a*216,-120,-52);return{g,maj:suit}}","a*216,-120,-52);return{g,maj(o){suit(g,o);g.scale.x=o.scaleX}}}")
r("(E.droite?-1:1)*100","(E.droite?-84:100)");r("const L=n===4?196:416","const L=E.droite?158:n===4?196:416")
r("desert:{v:'seul',x:6590,","desert:{v:'seul',x:6597,")
