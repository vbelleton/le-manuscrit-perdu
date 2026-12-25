# 2.4.0 : les retours de Victor sur la 2.3.0 (jeu, bugs, commandes tactiles)
# ---- un mot se choisit en deux coups : le premier le désigne sans rien révéler, le second le valide
r("""this.tweens.add({targets:[b,t],y:'-=7',duration:90,ease:'Sine.out',yoyo:true});if(b.fait)return;
    if(m===ordre[g.n]){""","""this.tweens.add({targets:[b,t],y:'-=7',duration:90,ease:'Sine.out',yoyo:true});if(b.fait)return;
    if(g.vise!==b||this.time.now-g.tv>12000){g.vise=b;g.tv=this.time.now;b.attend=g.tv+260;g.b.forEach(q=>q.fait||(q===b?q.setTint(0xffd34d):q.clearTint()));son(330,.16,'triangle',.12,1.12);let d=0;try{d=+localStorage.vise||0;localStorage.vise=d+1}catch{}
     g.mq?.destroy();if(d<6){const e=g.mq=this.add.text(x,y+52,'Encore une fois ?',{...POLICE,fontSize:'16px',color:'#ffe2a6',stroke:'#2a2047',strokeThickness:5}).setOrigin(.5).setDepth(24);this.time.delayedCall(2600,()=>e.destroy())}if(!d)dit('Ce mot est choisi. Cogne-le encore pour confirmer, ou choisis-en un autre.',5200);return}
    g.vise=null;g.mq?.destroy();
    if(m===ordre[g.n]){""")
r("else{S.non();g.err=1;jeuPts.err++;g.b.find(q=>q.m===ordre[g.n]).setTint(0xffd08a);faux?.()}","else{S.non();g.err=1;jeuPts.err++;b.setTint(0xff8f7a);this.tweens.add({targets:[b,t],x:'+=5',duration:45,yoyo:true,repeat:3});this.time.delayedCall(900,()=>b.fait||g.vise===b||b.clearTint());faux?.()}")
# ---- les inscriptions barrent la route tant que la langue n'est pas trouvée
for k,x,y in(('pains',600,1000),('bethesda',603,1000),('fosse',6780,420),('vallee',6460,1000),('jericho',605,1000),('temple',592,1000)):
    a=s.index('\n '+k+":{v:'",s.index('const ECRITS={'));b=s.index('\n',a+1);l=s[a:b]
    e='}};' if l.endswith('}};') else '},' if l.endswith('},') else '}'
    assert l.endswith(e) and 'porte:' not in l,(k,l[-20:]);s=s[:a]+l[:-len(e)]+f',porte:[{x},{y}]'+e+s[b:]
# si on reprend plus loin, l'inscription est déjà lue
r("inscrit(k,deja){const E=ECRITS[k],","inscrit(k,deja){const E=ECRITS[k];deja??=this.h.x>(E.porte?.[0]??1e9);const ")
# ---- une fois traduits, les mots se rangent dans l'ordre du français
r("E.lu=1;S.ok();voix.lit([V[E.v]]);","E.lu=1;S.ok();voix.lit([V[E.v]]);if(n===4&&E.droite)for(const m of E.m)this.tweens.add({targets:m.f,x:2*E.x-m.x,duration:650,ease:'Sine.inOut'});")
r("if(deja){E2.fini=1;E2.lu=1;E2.m.forEach(m=>{","if(deja){E2.fini=1;E2.lu=1;E2.m.forEach(m=>{if(n===4&&E.droite)m.f.x=2*E.x-m.x;")
# ---- un pouvoir obtenu ne se perd plus
r("Object.assign(this,{busy:true,p:{},sol:0","Object.assign(this,{busy:true,p:{double:doubleAcquis()?1:0},sol:0")
r("Object.assign(this,{coeur:3,p:{},relais:0","Object.assign(this,{coeur:3,p:{double:doubleAcquis()?1:0},relais:0")
r("p:{lumiere:0,double:0,bouclier:0}","p:{lumiere:0,double:doubleAcquis()?1:0,bouclier:0}")
r("p:{double:doubleAcquis()?1:0},relais:0,busy:true,sol:0,buf:0,vise:1,saute2:0,invu:0,ko:0,garde:false,dits:{},fini:0,serp:[],cd:[],sols:[...sols],trous:[]});","p:{double:1},relais:0,busy:true,sol:0,buf:0,vise:1,saute2:0,invu:0,ko:0,garde:false,dits:{},fini:0,serp:[],cd:[],sols:[...sols],trous:[]});try{localStorage.double=1}catch{}")
# ---- les étoiles ne désignent plus la bonne dalle
r("[2650,955],[2950,900],[3150,790],","[2650,955],[2887,860],[3104,800],")
# ---- enchaîner sert à quelque chose : cinq d'affilée rendent un pain, ou éclairent la sphère
r("<1500&&t>=this.st?","<2200&&t>=this.st?")
r("if(n%5===0){souffle.plus(.04);","if(n%5===0){let d=0;try{d=localStorage.serie5;localStorage.serie5=1}catch{}if(!d)dit('Cinq d’affilée ! À chaque fois, tu regagnes un pain, ou de la lumière pour ta sphère.',5600);if(s.coeur<3)s.soigne();else souffle.plus(.12);")
# ---- caisses de décor que l'on traversait : des jarres et des paniers à la place
r("E.caisse(150,1000,-90,62);","E.pot(150,1000,-90,1.1);")
r("for(const x of[2250,2720,3140])E.caisse(x,1000,-120,54);","for(const x of[2250,2720,3140])E.pot(x,1000,-120,1);")
# ---- plateformes : dessus et dessous suivent la forme de la pierre, plus rien ne dépasse
r("const cap=(d,haut)=>{const nx=Math.max(1,Math.round((l-4)/40)),zs=[z1-2,z1-16,z1-40,0,-50,-120,z0],b0=P.length/3;for(const z of zs)for(let i=0;i<=nx;i++){const X=x+3+(l-6)*i/nx,",
"const cap=(d,haut)=>{const nx=Math.max(1,Math.round((l-4)/40)),re=haut?0:4+(pointe?Math.min(l*.42,l*.4)*pointe:0),zz=z1-re,zs=[zz-2,zz-8,zz-16,zz-40,0,-50,-120,z0].filter((z,i,A)=>z>=z0&&(!i||z<A[i-1])),b0=P.length/3;for(const z of zs)for(let i=0;i<=nx;i++){const rc=Math.min(rr,l/2-re-4),dz=Math.max(0,z-(zz-rc)),co=re+(dz?rc-Math.sqrt(Math.max(0,rc*rc-dz*dz)):0),X=x+3+co+(l-6-2*co)*i/nx,")
# ---- retour de fenêtre : le temps repart tout de suite à la bonne vitesse, sans touche restée enfoncée
r("window.jeu=new Phaser.Game({type:Phaser.AUTO,","window.jeu=new Phaser.Game({fps:{panicMax:3},type:Phaser.AUTO,")
r("addEventListener('blur',()=>{for(const k in T)T[k]=0});","""const relache=()=>{for(const k in T)T[k]=0;try{partie.input.keyboard.resetKeys()}catch{}};addEventListener('blur',relache);
{const re=()=>{if(document.hidden)return;relache();const L=window.jeu?.loop;if(L){L.resetDelta();L._coolDown=0}};addEventListener('focus',re);addEventListener('pageshow',re);document.addEventListener('visibilitychange',re)}
// une grande félicitation se passe avec Saut, un clic ou un toucher
{const passe=()=>{if(window.partie?.gel&&performance.now()-(bravo.t0||0)>350){clearTimeout(bravoT);finBravo();relache();return 1}};addEventListener('keydown',e=>{if(!e.repeat&&['Space','ArrowUp','KeyZ','KeyW','Enter'].includes(e.code)&&passe())e.preventDefault()});addEventListener('pointerdown',passe);bravo.passe=passe}""")
r("if(bravo.gel&&partie.h&&!partie.busy){partie.stop();partie.gel=1}","if(bravo.gel&&partie.h&&!partie.busy){partie.stop();partie.gel=1;bravo.t0=performance.now()}")
r("for(const k in J){const v=J[k]?1:0;if(v!==(av['T'+k]||0)){T[k]=v;","if(neuf('s')&&partie.gel)bravo.passe();for(const k in J){const v=J[k]?1:0;if(v!==(av['T'+k]||0)){T[k]=v;")
# ---- commandes tactiles : grands boutons, le doigt glisse de gauche à droite, toute la moitié droite fait sauter
r("""document.querySelectorAll('#tact button').forEach(b=>{const k=b.dataset.k;
 b.addEventListener('pointerdown',e=>{e.preventDefault();T[k]=1;if(k==='s')T.sj=1;if(k==='l')T.lj=1});
 for(const n of['pointerup','pointercancel','pointerleave'])b.addEventListener(n,()=>T[k]=0)});""","""{const B=k=>document.querySelector('#tact [data-k='+k+']'),doigts=new Map(),montre=()=>{for(const k of'gdslb'){const v=[...doigts.values()].includes(k)?1:0;if(k==='g'||k==='d'||v||T[k]&&B(k).classList.contains('tenu'))T[k]=v;B(k).classList.toggle('tenu',!!v)}},
 sens=e=>{const a=B('g').getBoundingClientRect(),b=B('d').getBoundingClientRect(),m=(a.left+b.right)/2,k=doigts.get(e.pointerId);return e.clientX<m-(k==='d'?8:0)+(k==='g'?8:0)?'g':'d'},
 prend=e=>{if(!window.partie?.h||!$('titre').hidden||!$('pan').hidden||!$('intro').hidden)return;const b=e.target.closest?.('#tact button'),toile=e.target.closest?.('#jeu')&&e.pointerType==='touch';if(!b&&!toile)return;let k=b?.dataset.k;if(toile)k=e.clientX>innerWidth*.5?'s':'g';if(k==='g'||k==='d')k=sens(e);e.preventDefault();doigts.set(e.pointerId,k);if(k==='s')T.sj=1;if(k==='l')T.lj=1;montre()},
 lache=e=>{if(doigts.delete(e.pointerId))montre()};
 addEventListener('pointerdown',prend,{passive:false});addEventListener('pointermove',e=>{const k=doigts.get(e.pointerId);if(k!=='g'&&k!=='d')return;const n=sens(e);if(n!==k){doigts.set(e.pointerId,n);montre()}});
 for(const n of['pointerup','pointercancel'])addEventListener(n,lache);addEventListener('blur',()=>{doigts.clear();montre()});
 document.querySelectorAll('#tact button').forEach(b=>{b.addEventListener('touchstart',e=>e.preventDefault(),{passive:false});b.addEventListener('contextmenu',e=>e.preventDefault())})}""")
r("#tact button{width:72px;height:72px;font-size:15px}","#tact div{gap:12px;align-items:flex-end}#tact button{width:clamp(66px,20vw,92px);height:clamp(66px,20vw,92px);font-size:15px;-webkit-user-select:none;user-select:none;-webkit-touch-callout:none}#tact [data-k=s]{width:clamp(78px,24vw,112px);height:clamp(78px,24vw,112px);font-size:18px}#tact :is([data-k=l],[data-k=b]){width:clamp(58px,16vw,76px);height:clamp(58px,16vw,76px)}#tact .tenu{background:#6d5bd0d0;border-color:#ffd34d}#jeu,#jeu canvas{touch-action:none}")
# ---- la fosse : sans les lions, les deux grands rochers sont trop hauts, même avec un double saut
r("[3900,830,190,170],[5000,810,220,190],","[3900,660,190,340],[5000,650,220,350],")
r("[4480,880,160],[5290,870,110]]","[4400,880,150],[5290,870,110]]")
r("[3995,770],[4060,770],[4330,950],[4560,830],[4700,950],[5080,750],[5150,750],","[3965,600],[4030,600],[4330,950],[4475,820],[4700,950],[5080,590],[5150,590],")
r("[5110,600,1],[6000,860,1]","[5110,470,1],[6000,860,1]")
r("this.bloque('b',h.x>2700&&h.x<5000&&this.tombe_,45,","this.une('mur',this.tombe_&&h.x>3780&&h.x<3900&&h.y>880&&this.lions[0].e!==2,()=>dit('Ce rocher est trop haut, même en sautant deux fois. Il faudrait un appui… vivant ?',5600));this.bloque('b',h.x>2700&&h.x<5000&&this.tombe_,30,")
# ---- Goliath : des lances plus rapides, hautes ou basses, qui coûtent deux pains, et un coup s'il est trop près
r("if(!this.busy&&!l.mort){l.mort=1;l.destroy();this.blesse(l.x)}","if(!this.busy&&!l.mort){l.mort=1;const x=l.x;l.destroy();if(!souffle.on&&this.time.now>=this.invu&&this.coeur>1){this.coeur--;this.eclat(this.h.x,this.h.y,0xff6b4a,20)}this.blesse(x)}")
r("const k=g.c%3600;g.leve=k>1500&&k<3500;","const k=g.c%3000;g.leve=k>1250&&k<2650;")
r("Math.sign(but-g.x)*58:0)","Math.sign(but-g.x)*84:0)")
s=s.replace("k<1300","k<1150") if s.count("k<1300")==2 else 1/0
r("if(k>1900&&g.tour!==(g.c/3600|0)){g.tour=g.c/3600|0;const l=this.lances.create(g.x-60,968,'lance')","if(k>1650&&g.tour!==(g.c/3000|0)){g.tour=g.c/3000|0;const l=this.lances.create(g.x-60,g.tour%3===2?880:968,'lance')")
r("l.body.setVelocityX(-330);","l.body.setVelocityX(-470);")
# ---- les quatre choix de Victor
r("'Lire la Bible remplit ta sphère bleue. Elle montre la place que tu fais à l’Esprit Saint.'","'Lire la Bible remplit ta sphère de lumière.'")
s=s.replace("'Mon avis en QR code'","'Donner mon avis'")
r("  ['jerusalem','ami','À Jérusalem, le roi Salomon a construit…',['le Temple','un port','une pyramide'],0,'Le Temple. On va marcher juste à côté !'],\n","")
r("  ['priere','eleve','Et « amen », ça veut dire quoi ?',['Au revoir','C’est vrai, j’y crois','Merci beaucoup'],1,'« C’est vrai, j’y crois. » C’est un mot hébreu.'],\n","")
r("  ['moise','ami','À moi ! Moïse a fait sortir son peuple…',['de Rome','d’Égypte','de Babylone'],1,'D’Égypte, où ils étaient esclaves.'],\n","  ['jerusalem','ami','À moi ! À Jérusalem, le roi Salomon a construit…',['le Temple','un port','une pyramide'],0,'Le Temple. On va marcher juste à côté !'],\n")
r("  ['jesus','eleve','Jésus a grandi dans quel village ?',['Jérusalem','Jéricho','Nazareth'],2,'Nazareth, un petit village de Galilée.'],\n","")
r("'ami','Dernière : un psaume, c’est…'","'eleve','Dernière : un psaume, c’est…'")
r("Six questions pour le savoir.","Trois questions pour le savoir.")
r("[4170,1000],[5290,1000],[6330,420]]","[4050,660],[5170,650],[6330,420]]")
r("this.tweens.add({targets:[b,t],y:'-=7',duration:90,ease:'Sine.out',yoyo:true});if(b.fait)return;","b.y=y;t.y=y+3;this.tweens.add({targets:[b,t],y:'-=7',duration:90,ease:'Sine.out',yoyo:true,onComplete:()=>{b.y=y;t.y=y+3}});if(b.fait)return;")
# le géant ouvre sa garde seulement à partir du deuxième lancer ; la deuxième lance passe haut
r("g.leve=k>1250&&k<2650;","g.leve=g.c>3000&&k>1250&&k<2650;")
r("g.tour%3===2?880:968","g.tour%3===1?880:968")
r("[[560,860,150],[2540,880,150],[3370","[[650,860,150],[2540,880,150],[3370")
r("ETH=[[300,950],[440,950],[600,800],[670,800],","ETH=[[300,950],[440,950],[690,800],[760,800],")
r("[635,700,1],[2615,720,1]","[725,700,1],[2615,720,1]")
# les commentaires du défi du bus sont dits à voix haute
r("return{d,q:V[a],a,t:(j?'Oui ! ':i===3?'':'Raté. ')+oui,muet:1,ms:1700}","return{d,q:V[a],a,t:(j?'Oui ! ':i===3?'':'Raté. ')+oui,ms:1200}")
