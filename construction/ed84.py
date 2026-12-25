# ---- 1.8.0 : réponses à Jésus, combat spirituel, manette à trois boutons, retour de pause, piscine, double saut, étoiles comptées une par une, panneaux
import re
# --- le rêve : trois réponses
r("const reve={vus:",rd('reponses.js')+"const reve={vus:")
r(" if(nom==='car'){",rd('decor_combat.js')+" if(nom==='car'){")
r("()=>this.tout()&&!deja?this.film(suite):suite())","()=>this.tout()&&!deja?this.film(suite):suite())")
r("{d:'reve',f,vus,q:'jesus',a:'jesus',g:r[1],t:r[2],ms:2600}],","{d:'reve',f,vus,q:'jesus',a:'jesus',g:r[1],t:r[2],ms:1800},{d:'reve',f,vus,c:REPS[n],a:'toi',t:n===7?'Que lui demandes-tu ?':'Que lui réponds-tu ?',choisi:i=>{reponses.garde(n,i);return{d:'reve',f,vus,q:'jesus',a:'jesus',t:REPS[n][i][1],ref:REPS[n][i][2],ms:2400}}}],")
r("const avance=()=>{if(fini)return;","const avance=()=>{if(fini||li?.c&&!li.fait)return;$('intror').replaceChildren();")
r("if(li.t)voix.lit([li.t],{vite:1,qui:li.q});else voix.coupe()}veille(n,t1,","if(li.t&&!li.c&&!li.muet)voix.lit([li.t],{vite:1,qui:li.q});else voix.coupe()}$('introf').textContent=li.ref||'';$('introv').hidden=!!li.c;if(li.c)repond(li);else veille(n,t1,")
r(" // la langue inconnue devient du français, lettre après lettre",""" // trois réponses : un clic, les touches 1 à 3, ou la manette
 const repond=q=>{const d=el('div',null,'reps'),t0=performance.now();q.c.forEach(([x],i)=>{const b=el('button',x);b.type='button';b.onclick=()=>{if(q.fait||performance.now()-t0<450)return;q.fait=1;son(660,.25,'triangle',.1);L.splice(n+1,0,q.choisi(i));avance();$('introv').focus()};d.append(b)});$('intror').replaceChildren(d);d.firstChild.focus()};
 // la langue inconnue devient du français, lettre après lettre""")
r("const tc=e=>{if(e.code==='Escape')","const tc=e=>{const B=[...$('intror').querySelectorAll('button')];if(B.length&&e.code!=='Escape'){e.stopPropagation();const k=/^(?:Digit|Numpad)([1-3])$/.exec(e.code),i=B.indexOf(document.activeElement);if(k)B[k[1]-1].click();else if(/^Arrow/.test(e.code)){e.preventDefault();B[(i+(/Up|Left/.test(e.code)?-1:1)+B.length)%B.length].focus()}return}if(e.code==='Escape')")
r("voix.coupe();musique.lieu=lieu;suite();d.classList.add('part');","voix.coupe();musique.lieu=lieu;$('intror').replaceChildren();$('introf').textContent='';$('introv').hidden=false;suite();d.classList.add('part');")
r('<p id="introt" aria-live="polite"></p>','<p id="introt" aria-live="polite"></p><p id="introf"></p><div id="intror"></div>')
r("x.append(el('b',r[0]),'« '+r[2]+' » '+r[3]);","x.append(el('b',r[0]),'« '+r[2]+' » '+r[3]);{const q=reponses.de(n);if(q)x.append(el('br'),el('b','— '+q[0]),el('br'),'« '+q[1]+' » '+q[2])}")
r("{...b,q:'jesus',a:'jesus',t:r[2],ms:3000})}","{...b,q:'jesus',a:'jesus',t:r[2],ms:3000});const q=reponses.de(n);if(q)l.push({...b,a:'toi',t:q[0],muet:1,ms:1500},{...b,q:'jesus',a:'jesus',t:q[1],ref:q[2],ms:2600})}")
# --- versets nouveaux
r("Object.assign(V,{guerit:","""Object.assign(V,{briller:{ref:'Psaume 18.29',t:"Oui, tu fais briller ma lumière ;\\nL’Éternel, mon Dieu, éclaire mes ténèbres."},source_:{ref:'Psaume 36.10',t:"Car auprès de toi est la source de la vie ;\\nPar ta lumière nous voyons la lumière."},nuit_:{ref:'Psaume 139.12',t:"Même les ténèbres ne sont pas obscures pour toi,\\nLa nuit brille comme le jour."},
 envoie:{ref:'Psaume 43.3',t:"Envoie ta lumière et ta fidélité !\\nQu’elles me guident."},esprit_:{ref:'Psaume 51.13',t:"Ne me rejette pas loin de ta face,\\nNe me retire pas ton esprit saint."},leve_:{ref:'Psaume 112.4',t:"La lumière se lève dans les ténèbres\\npour les hommes droits."},ombre_:{ref:'Psaume 23.4',t:"Quand je marche dans la vallée de l’ombre de la mort,\\nJe ne crains aucun mal, car tu es avec moi."},
 semee:{ref:'Psaume 97.11',t:"La lumière est semée pour le juste,\\nEt la joie pour ceux dont le cœur est droit."},face_:{ref:'Psaume 4.7',t:"Fais lever sur nous\\nla lumière de ta face, ô Éternel !"},
 pitie:{ref:'Psaume 6.3',t:"Aie pitié de moi, Éternel !\\nGuéris-moi, Éternel !"},vivant:{ref:'',t:"Il est le Dieu vivant,\\net il subsiste éternellement."},trompe:{ref:'Psaume 47.6',t:"Dieu monte au milieu des cris de triomphe,\\nL’Éternel s’avance au son de la trompette."},louanges:{ref:'Psaume 100.4',t:"Entrez dans ses portes avec des louanges."}});
Object.assign(V,{guerit:""")
# --- panneaux : cinq inscriptions de plus, sans papyrus, et facultatives (trois étoiles à gagner)
r("porte:[745,1000]}};","""porte:[745,1000]},
 bethesda:{v:'pitie',x:350,sol:1000,police:"Cinzel,'Times New Roman',serif",poids:'700',mots:[['MISERERE MEI','Aie pitié de moi,'],['DOMINE','Éternel !'],['SANA ME','Guéris-moi,'],['DOMINE','Éternel !']],choix:['hébreu','grec','latin'],bon:'latin',indice:'Ces lettres sont celles de notre alphabet. C’était la langue des Romains.',info:'Du latin ! « Miserere », aie pitié : des musiciens l’ont chanté pendant des siècles.'},
 fosse:{v:'vivant',x:6500,sol:420,police:"'Frank Ruhl Libre','Times New Roman',serif",poids:'700',droite:2,mots:[['די הוא','Car il est'],['אלהא חיא','le Dieu vivant,'],['וקים','et il subsiste'],['לעלמין','éternellement.']],choix:['grec','araméen','latin'],bon:'araméen',indice:'Les lettres sont celles de l’hébreu, mais c’est une autre langue : celle que l’on parlait dans ce palais.',info:'De l’araméen, écrit avec les lettres de l’hébreu ! Tout l’empire de Babylone se comprenait dans cette langue.'},
 vallee:{v:'berger',x:6190,sol:1000,police:"'Frank Ruhl Libre','Times New Roman',serif",poids:'700',mots:[['יהוה','L’Éternel'],['רעי','est mon berger :'],['לא אחסר','je ne manquerai de rien.']],choix:['latin','hébreu','grec'],bon:'hébreu',indice:'Elle se lit de droite à gauche. Presque tous les psaumes ont été écrits dans cette langue.',info:'De l’hébreu ! Quatre mots suffisent, là où le français en demande dix.'},
 jericho:{v:'trompe',x:330,sol:1000,police:"'Frank Ruhl Libre','Times New Roman',serif",poids:'700',droite:2,mots:[['עלה אלהים','Dieu monte'],['בתרועה','au milieu des\\ncris de triomphe,'],['יהוה','L’Éternel s’avance'],['בקול שופר','au son de\\nla trompette.']],choix:['hébreu','grec','araméen'],bon:'hébreu',indice:'C’est la langue de presque tous les psaumes. Le dernier mot se lit « shofar ».',info:'De l’hébreu ! Le dernier mot, « shofar », est la corne de bélier que l’on sonnait devant cette ville.'},
 temple:{v:'louanges',x:330,sol:1000,police:"'GFS Didot','Times New Roman',serif",poids:'400',mots:[['Εἰσέλθατε','Entrez'],['εἰς τὰς πύλας αὐτοῦ','dans ses portes'],['ἐν ἐξομολογήσει','avec des louanges.']],choix:['latin','araméen','grec'],bon:'grec',indice:'Alpha α, lambda λ, omicron ο… Ces lettres servent encore en maths.',info:'Du grec ! On a retrouvé une pierre du Temple gravée en grec : elle interdisait l’entrée aux étrangers.'}};""")
r("porte_:this.porte(...E.porte)}","porte_:E.porte&&this.porte(...E.porte)}")
r("setScale(E.droite?.76:1,1)","setScale(E.droite===1?.76:1,1)")
r("(E.droite?-84:100)","(E.droite===1?-84:E.droite?-114:114)")
r("L=E.droite?158:n===4?196:416","L=E.droite===1?158:n===4?212:416")
r("fontSize:(E.droite?36:n===4?22:30)+'px'","fontSize:(E.droite===1?36:E.droite?32:n===4?22:30)+'px'")
r("this.add.text(x,y,f,{...POLICE,fontSize:'19px'})","this.add.text(x,y,f,{...POLICE,fontFamily:'Rubik, Arial, sans-serif',align:'center',fontSize:'19px'})")
r("m.f.setAlpha(1)});this.ouvre(E2.porte_)","m.f.setAlpha(1)});if(E2.porte_)this.ouvre(E2.porte_)")
r("dit(E.info,6500);this.ouvre(E.porte_)","dit(E.info,6500);if(E.porte_)this.ouvre(E.porte_)")
r("||y.fontFamily?.includes('Lalezar'))","||/Lalezar|Arial|Didot|Cinzel|Syriac|Ruhl/.test(y.fontFamily||''))")
r("""'"Frank Ruhl Libre"','אור')""" if 0 else "document.fonts.load('30px \"GFS Didot\"','ἐνπλοίς')","document.fonts.load('30px \"GFS Didot\"','ἐνπλοίς'),document.fonts.load('30px \"GFS Didot\"','Εἰσέλθατε')")
for k,c in(('bethesda','Bethesda'),('fosse','Fosse'),('vallee','Vallee'),('jericho','Jericho'),('temple','Temple')):
    i=s.index('class %s extends Monde'%c);j=s.index('window.partie=this;',i);s=s[:j]+"this.inscrit('%s');"%k+s[j:]
# --- la porte ne se franchit pas par-dessus
r("p.c=this.physics.add.collider(this.h,p);return p}","p.c=this.physics.add.collider(this.h,p);p.z=this.add.zone(x,y-760,34,800);this.physics.add.existing(p.z,true);this.physics.add.collider(this.h,p.z);return p}")
r("p.o=o;p.body.enable=!o;","p.o=o;p.body.enable=!o;if(p.z)p.z.body.enable=!o;")
# --- double saut : gardé dans tous les niveaux suivants, plus haut, avec un élan et une pirouette
r("L,RL:relais,coeur:3,p:{},","L,RL:relais,coeur:3,p:{double:doubleAcquis()?1:0},")
r("class Base extends Phaser.Scene{","const doubleAcquis=()=>{try{return!!essai||!!localStorage.double}catch{return false}};\nclass Base extends Phaser.Scene{")
r("pouvoir(n){this.p[n]=1;","pouvoir(n){this.p[n]=1;if(n==='double')try{localStorage.double=1}catch{}")
r("if(t-this.sol<110)","if(t-this.sol<140)");r("if(appui)this.buf=t+130;","if(appui)this.buf=t+150;")
r("b.setVelocityY(-660);this.saute2=1;this.decouvre('double');this.buf=0;this.monte=1;S.saut();this.eclat(h.x,h.y+30,0x9ff5e6,10)","b.setVelocityY(-700);if(d||g)b.velocity.x=(d?1:-1)*Math.max(vm*1.25,Math.abs(b.velocity.x));this.saute2=1;this.salto=t;this.decouvre?.('double');this.buf=0;this.monte=1;son(440,.22,'triangle',.11,2.2);son(880,.2,'sine',.06,1.9,.07);this.eclat(h.x,h.y+34,0x9ff5e6,16);{const c=this.add.ellipse(h.x,h.y+36,34,10).setStrokeStyle(4,0xbff7ee).setDepth(9);this.tweens.add({targets:c,scaleX:3.2,scaleY:2.2,alpha:0,duration:360,ease:'Cubic.out',onComplete:()=>c.destroy()})}")
r("g.position.set(h.x,-(h.y+33),0);","const sa=t-(sc.salto??-9e3),pi=sa<440&&!sol&&!calme.matches?-sc.vise*Math.PI*2*(1-(1-sa/440)**2):0;g.rotation.z=pi;g.position.set(h.x+33*Math.sin(pi),-h.y-33*Math.cos(pi),0);")
# --- après une pause ou un parchemin : deux secondes et demie sans danger
r("va(){this.busy=false;","va(){if(this.debut)this.invu=Math.max(this.invu||0,this.time.now+2500);$('pts').firstChild&&jeuPts.montre();this.busy=false;")
r("if(!this.debut)this.debut=Date.now();","if(!this.debut){this.debut=Date.now();if(this.scene.key!=='jerusalem'){annonceNiveau(this);reponses.donne(this)}}")
r("d<420&&t>e.lueur){e.lueur=t+3800;this.eclat(e.x,e.y,0xfff3b8,2)}","d<(this.yeux?900:420)&&t>e.lueur){e.lueur=t+(this.yeux?1300:3800);this.eclat(e.x,e.y,0xfff3b8,this.yeux?6:2)}")
# --- une étoile vaut une étoile
i=s.index("montre(k){$('pts').innerHTML=");j=s.index("}};",i);s=s[:i]+"""montre(k,m){$('pts').innerHTML=etoile('#ffd34d')+'<span>'+tresor.n+'</span>'+(k||m?'<span class="pl">'+(k?'+'+k:m)+'</span>':'');$('pts').setAttribute('aria-label',tresor.n+(tresor.n>1?' étoiles':' étoile'))},plus(k){souffle.plus(k/REGL.plein);this.n+=k},
 // une étoile gagnée : le compteur avance d'une étoile
 gagne(m){this.ajout=(this.ajout||0)+(m?0:1);this.montre(this.ajout,m);clearTimeout(this.w);this.w=setTimeout(()=>{this.ajout=0;this.montre()},1100);const p=$('pts');p.classList.remove('saute');void p.offsetWidth;p.classList.add('saute')},
 // ramasser ou vaincre vite et à la suite : une série, qui monte la gamme
 serie(s,x,y){const t=s.time.now;this.se=t-(this.st||-9e3)<1500&&t>=this.st?(this.se||0)+1:1;this.st=t;const n=this.se,G=[0,2,4,7,9];son(784*2**((G[(n-1)%5]+12*Math.min(1,(n-1)/5|0))/12),.24,'square',.045,1,.05);if(n>=3){const e=s.add.text(x,y-34,'× '+n,{fontFamily:'Lalezar, sans-serif',fontSize:Math.min(44,22+n*2)+'px',color:'#ffd34d',stroke:'#2a2047',strokeThickness:6,resolution:2}).setOrigin(.5).setDepth(24);s.tweens.add({targets:e,y:y-84,alpha:{from:1,to:0},scale:{from:1.3,to:1},duration:800,onComplete:()=>e.destroy()})}if(n%5===0){souffle.plus(.04);s.eclat(x,y,0xffd34d,24);[523,659,784].forEach((f,i)=>son(f,.3,'triangle',.08,1,i*.06))}"""+s[j:]
r("this.n++;try{localStorage.etoiles=this.n}catch{}","this.n++;jeuPts.gagne();try{localStorage.etoiles=this.n}catch{}")
r("range_(e){e.pris=1;jeuPts.et++;tresor.plus(this.scene.key+this.et.indexOf(e));","range_(e){e.pris=1;jeuPts.et++;if(!tresor.plus(this.scene.key+this.et.indexOf(e)))jeuPts.gagne('déjà à toi');jeuPts.serie(this,e.x,e.y);")
r("son(988,.09,'square',.05);son(1319,.25,'square',.05,1,.08);\n","\n")
r("for(let i=0;i<2;i++)tresor.plus();","for(let i=0;i<2;i++)tresor.plus('mal'+m.i+'-'+i);")
r("lache(x,y){","lache(x,y){jeuPts.serie(this,x,y);")
for a,b in((70,120),(60,100),(50,80),(40,60),(20,30)):r("prix:%d,dit"%a,"prix:%d,dit"%(b))
r("[['Points',jeuPts.n],['Étoiles',","[['Étoiles',")
r('aria-label="Points"','aria-label="Étoiles"')
# --- le niveau
r("const visite=k=>","const NIVEAUX=Object.keys(NOMSCENE),numero=k=>NIVEAUX.indexOf(k)+1;\nconst annonceNiveau=s=>{const n=numero(s.scene.key),e=$('niv');if(!n)return;e.textContent='Niveau '+n;e.classList.remove('vu');void e.offsetWidth;e.classList.add('vu')};\nconst visite=k=>")
r("c.firstChild.style.textAlign='center';const no=","c.firstChild.style.textAlign='center';{const k=numero(this.scene.key),p=el('p',null,'niveau');p.append(el('b','Niveau '+k+' sur '+NIVEAUX.length),' '+NOMSCENE[this.scene.key]);const f=el('span',null,'chemin');f.setAttribute('aria-hidden','true');for(let i=1;i<=NIVEAUX.length;i++)f.append(el('i',null,i<k?'fait':i===k?'ici':''));p.append(f);c.append(p)}const no=")
r("tete(c,'Pause');c.append(el('p','Flèches ou Q et D pour courir, Espace pour sauter.'));","tete(c,'Pause');{const k=numero(partie.scene.key);if(k)c.append(el('p','Niveau '+k+' sur '+NIVEAUX.length+(partie.scene.key==='jerusalem'?'':'. '+NOMSCENE[partie.scene.key]),'info'))}c.append(el('p',manette.active()?'La croix pour courir. '+manette.nomme('s')+' : sauter. '+manette.nomme('e')+' : libérer la lumière de ta sphère.':'Flèches ou Q et D pour courir, Espace pour sauter, V pour libérer la lumière de ta sphère.'));")
r("const nv=el('button','Niveaux');nv.onclick","const lx=el('button','Lexique');lx.onclick=()=>fermer(()=>{partie.va();lexique()});d.append(lx);const nv=el('button','Niveaux');nv.onclick")
r('<div id="nuit" aria-hidden="true"></div>','<div id="nuit" aria-hidden="true"></div><div id="niv" role="status"></div><button id="libere" hidden><b></b> Libère ta lumière</button>')
r("$('esprit').onclick=()=>{$('esprit').blur();souffle.lance()};","$('esprit').onclick=()=>{$('esprit').blur();souffle.lance()};$('libere').onclick=()=>{$('libere').blur();souffle.lance()};")
# --- la sphère : devant les ténèbres elle les chasse toujours, et si elle est pleine elle donne aussi son élan
r("const nuit=tenebres.pres(partie,460);if(this.v<1){","const nuit=tenebres.pres(partie,460);if(nuit&&this.v>=1)tenebres.vague(partie);if(this.v<1){")
r("'Manette : '+manette.nomme('e'):'Touche V'","manette.nomme('e'):'Touche V'")
# --- la manette de Mega Drive à trois boutons
r("b:['b0'],e:['b4','b8'],st:['b9']}","b:['b0'],e:['a1-','a4-','b12','hh'],st:['b9']}")
r("base=[];repos=[];plan=q||","base=[];repos=[];if(q&&sega&&(!q.e||q.e.join()==='b4,b8'))q.e=PLANS.sega.e;plan=q||")
r("const nomme=e=>e[0]==='b'?","let six=0;const SENS={g:'gauche',d:'droite',h:'haut',z:'bas'},nomme=e=>{for(const k in SENS)if((plan[k]||[]).includes(e)&&(e[0]!=='b'||+e.slice(1)>11))return'Croix '+SENS[k];return nomme_(e)},nomme_=e=>e[0]==='b'?")
r("L.length?L.slice(0,2).join(' ou '):'Aucun'","(S=>S.length?S.slice(0,2).join(' ou '):k==='b'?'Croix bas':k==='x'?'Dans Pause':'Aucun')(noms===NOMS.sega&&!six?L.filter(x=>!/^([XYZ]|Mode)$/.test(x)):L)")
r("const neuf=k=>A[k]&&!av[k]","if(!six&&noms===NOMS.sega&&[0,3,4,8].some(i=>p.buttons[i]?.pressed))six=1;const neuf=k=>A[k]&&!av[k]")
r("const zone=()=>!$('pan').hidden","const zone=()=>$('intro').querySelector('.reps')||(!$('pan').hidden")
r(":!$('titre').hidden?$('titre'):null;",":!$('titre').hidden?$('titre'):null);")
r("intro_=!$('intro').hidden;","intro_=!$('intro').hidden&&!z?.classList.contains('reps');")
r("else if(z!==$('titre')&&(neuf('r')||neuf('st')))retour();","else if(z!==$('titre')&&!z.classList.contains('reps')&&(neuf('r')||neuf('st')))retour();")
r("if(z!==$('titre')&&performance.now()-ouvert<900)return;","if(z!==$('titre')&&!z.classList.contains('reps')&&performance.now()-ouvert<900)return;")
# le casse-tête : l'emplacement choisi se voit, et reste choisi après un échange
r("Glisse un éclat sur un autre pour les échanger.'","'+(manette.active()?'Va sur un éclat avec la croix, valide, puis va sur un autre et valide : ils s’échangent.':'Glisse un éclat sur un autre pour les échanger.')")
r("const pose=()=>{g.replaceChildren(","let ou=0;const pose=()=>{const av_=g.contains(document.activeElement);g.replaceChildren(")
r("b.onclick=()=>{if(fini||performance.now()-glisse<120)return;","if(pris===i)b.className='pris';b.onfocus=()=>ou=i;b.onclick=()=>{if(fini||performance.now()-glisse<120)return;ou=i;")
r("pris=i;son(500,.12)}else if(pris===i)pris=-1;else change(i,pris);pose()};return b}));","pris=i;son(500,.12)}else if(pris===i)pris=-1;else change(i,pris);pose()};return b}));if(av_||manette.active())g.children[ou]?.focus({preventScroll:true});")
# en ouvrant une fenêtre à la manette, on voit tout de suite où l'on est
r("souligne(c);p.scrollTop=0;c.focus({preventScroll:true});","souligne(c);p.scrollTop=0;c.focus({preventScroll:true});if(manette.active())(c.querySelector('.eclats button')||c.querySelector('.go:not([disabled])')||c.querySelector('button'))?.focus({preventScroll:true});")
# --- Béthesda : jets plus hauts, malades toujours posés sur le sol
r("BCO=[[2900,730,0],[4880,690,1],[5650,490,2]]","BCO=[[2900,610,0],[4880,540,1],[5650,330,2]],\n solB=(x,d=16)=>Math.min(...BS.filter(q=>q[1]>800&&x+d>q[0]&&x-d<q[0]+q[2]).map(q=>q[1]),1500)-34")
r("m.y+=(h.y+2-m.y)*Math.min(1,k*1.600);","m.y+=(h.y+2-m.y)*Math.min(1,k*1.600);m.y=Math.min(m.y,solB(m.x,24));")
r("m.y=1011-Math.abs(Math.sin(a*5))*70*Math.max(0,1-a/2.200);if(a>2.200)","m.bx??=m.x;const p=Math.min(1,a/.55),X=Phaser.Math.Clamp(m.bx,2650,3150);m.x=m.bx+(X-m.bx)*p;m.y=Math.min(solB(m.x,24),m.y0+(solB(X)-m.y0)*p)-(p<1?Math.sin(p*Math.PI)*90:Math.abs(Math.sin((a-.55)*5))*60*Math.max(0,1-(a-.55)/1.650));if(a>2.200)")
r("m.y=(m.x>2570&&m.x<3230?1090:m.x>2500&&m.x<3300?1045:1000)-34}","const g_=solB(m.x+(m.va?m.sens*26:0),20),s_=Math.min(g_,solB(m.x,16));m.y+=(s_-m.y)*Math.min(1,dt*.02);m.y=Math.min(m.y,solB(m.x,16))}")
r('</style><meta name="robots"',"""#niv{position:absolute;left:50%;top:22%;transform:translateX(-50%);font:64px Lalezar,sans-serif;color:#ffe2a6;-webkit-text-stroke:9px #2a2047;paint-order:stroke fill;opacity:0;pointer-events:none;white-space:nowrap}#niv.vu{animation:niv 3s ease-out}@keyframes niv{0%{opacity:0;transform:translate(-50%,18px) scale(.8)}14%,72%{opacity:1;transform:translateX(-50%)}100%{opacity:0;transform:translate(-50%,-14px)}}
#libere{position:absolute;left:50%;top:104px;transform:translateX(-50%);background:#1b3fd0;color:#fff;border:3px solid #bfeaff;border-radius:26px;padding:9px 20px 9px 10px;font-size:19px;font-weight:700;white-space:nowrap;z-index:3;animation:libere 1.1s infinite}#libere[hidden]{display:none}#libere b{background:#fff;color:#1b3fd0;border-radius:16px;padding:4px 12px;margin-right:8px}@keyframes libere{50%{box-shadow:0 0 0 10px #7fd4ff44}}
#introf{margin:-6px 0 8px;font-size:15px;opacity:.8}#introf:empty{display:none}#intror:empty{display:none}.reps{display:flex;gap:10px;flex-wrap:wrap;margin:0 0 10px}.reps button{flex:1 1 230px;background:#fff6dc;color:#3a2418;border:2px solid #b98d4e;border-radius:14px;padding:12px 14px;font-size:18px;text-align:left;font-weight:500}.reps button:focus,.reps button:hover{background:#ffd34d;border-color:#8a5630;outline:4px solid #2f6fc0;outline-offset:2px}#introv[hidden]{display:none}
.niveau{text-align:center;margin:0 0 6px;font-size:19px}.niveau b{display:block;font-size:22px}.chemin{display:flex;gap:7px;justify-content:center;margin-top:8px}.chemin i{width:14px;height:14px;border-radius:50%;background:#dccba4}.chemin .fait{background:#c98a4e}.chemin .ici{background:#ffc53d;box-shadow:0 0 0 4px #c98a4e66;transform:scale(1.25)}
.eclats button:focus{outline:5px solid #2f6fc0!important;outline-offset:2px;box-shadow:0 0 0 9px #fff,0 8px 18px #0006;position:relative;z-index:4;transform:scale(1.04)}.eclats button.pris{outline:5px solid #ff6b4a!important;position:relative;z-index:5;transform:scale(.94) rotate(-1.5deg)}.eclats button.pris:focus{box-shadow:0 0 0 9px #2f6fc0}
body.manette #carte button:focus,body.manette #titre button:focus{outline:4px solid #2f6fc0;outline-offset:3px}
@media(prefers-reduced-motion:reduce){#libere,#niv.vu{animation-duration:3s}}
</style><meta name="robots\"""")
