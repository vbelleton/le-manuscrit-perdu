# tickets 42, 44, 46, 47, 48 et demandes 43, 45 du 27/12, 23 h
# 44 : une erreur ne referme plus rien ; dès qu'un mot juste est trouvé, tout reste ouvert et le temps ne presse plus
r("b.teinte();if(difficulte.k==='difficile'&&!fini())scelle()","b.teinte()")
r("const vu=g.ouvert&&!fini();g.j.forEach","const vu=g.ouvert&&!fini()&&g.n<=(g.n0||0);g.j.forEach")
r("dt:0;if(g.loin>350)scelle();return}","dt:0;if(g.loin>350&&g.n<=(g.n0||0))scelle();return}")
r("if(difficulte.k==='facile'&&ordre.length>1){g.n=ordre.length-1;","if(difficulte.k==='facile'&&ordre.length>1){g.n0=g.n=ordre.length-1;")
# 42 : le bouclier reçu dans la grotte se garde partout, comme le double saut
r("const doubleAcquis=()=>","const bouclierAcquis=()=>{try{if(essai||localStorage.bouclier)return 1;const g=JSON.parse(localStorage.manuscrit1||'null');if(g?.p?.bouclier||['mer','ciel','bethesda','pains','fosse','vallee','jericho','temple'].some(k=>JSON.parse(localStorage.lieuxvus||'[]').includes(k))){localStorage.bouclier=1;return 1}}catch{}return 0};\nconst doubleAcquis=()=>")
r("if(n==='double')try{localStorage.double=1}catch{}","if(n==='double'||n==='bouclier')try{localStorage[n]=1}catch{}")
r("double:doubleAcquis()?1:0,bouclier:0}","double:doubleAcquis()?1:0,bouclier:bouclierAcquis()}")
r("coeur:3,p:{double:1},","coeur:3,p:{double:1,bouclier:bouclierAcquis()},")
r("coeur:3,p:{double:doubleAcquis()?1:0},relais:0","coeur:3,p:{double:doubleAcquis()?1:0,bouclier:bouclierAcquis()},relais:0")
s=s.replace("$('tb').hidden=$('tl').hidden=true;coeurs(3);","$('tb').hidden=!this.p.bouclier;$('tl').hidden=true;coeurs(3);")
r("coeurs(3);$('pouv').replaceChildren();$('tb').hidden=$('tl').hidden=true;$('combat')","coeurs(3);$('pouv').replaceChildren();$('tb').hidden=!this.p.bouclier;$('tl').hidden=true;$('combat')")
r("this.bulle?.setVisible(this.garde)","if(this.garde&&!this.bulle?.active){if(!this.textures.exists('bulle'))toile(this,'bulle',90,90,c=>{const g=c.createRadialGradient(45,45,24,45,45,44);g.addColorStop(0,'rgba(120,240,225,.05)');g.addColorStop(.85,'rgba(120,240,225,.45)');g.addColorStop(1,'rgba(220,255,250,.95)');c.fillStyle=g;c.beginPath();c.arc(45,45,44,0,7);c.fill()});this.bulle=this.add.image(0,0,'bulle').setDepth(12)}if(this.bulle?.active)this.bulle.setVisible(this.garde)")
s=s.replace(" blesse(x){if(souffle.on||this.time.now<this.invu)return;"," blesse(x){if(souffle.on||this.time.now<this.invu)return;if(this.garde){this.invu=this.time.now+500;S.pare();this.eclat(this.h.x+this.vise*30,this.h.y,0x9ff5e6,6);return}")
r(",'bouclier','don'",",'bouclier','don'",0) if 0 else r("'reponses','don','double',","'reponses','don','double','bouclier',")
# 46 : Jésus au centre du rêve, dans la lumière
r("toi:{x:300,y:706,h:360,a:'36',p:'34'},jesus:{x:700,y:628,","toi:{x:250,y:706,h:360,a:'36',p:'34'},jesus:{x:640,y:628,")
r("halo_(X,700,410,330+","halo_(X,640,410,330+")
# 47 : au moment de choisir sa réponse, on relit les mots de Jésus, pas une question neutre
r("t:n===7?'Que lui demandes-tu ?':'Que lui réponds-tu ?',choisi","t:'« '+r[2]+' »',muet:1,choisi")
# 43 (demande de fusion) : « Reste avec moi » reçoit la promesse de présence
r("['Reste avec moi.','Je vous laisse la paix, je vous donne ma paix.','Jean 14.27','c']","['Reste avec moi.','Je suis avec vous tous les jours.','Matthieu 28.20','c']")
# 48 : de petites vibrations aux moments forts, au téléphone et à la manette, réglables
r("const S={saut:","""const vibre={on:(()=>{try{return localStorage.vibre!=='0'}catch{return true}})(),F:{mal:[45],sceau:[25],juste:[18,40,18],alarme:[90,70,90,70,220],noir:[60,50,120],chasse:[30,30,60,30,160],pouvoir:[30,60,90]},
 va(k){if(!this.on)return;const t=performance.now();if(t<(this.t||0)&&k!=='alarme')return;const f=this.F[k];this.t=t+350;try{if(manette.active())return manette.secoue(Math.min(420,f.reduce((a,b)=>a+b)),k);if(matchMedia('(pointer:coarse)').matches)navigator.vibrate?.(f)}catch{}},
 choix(){const d=el('div',null,'choix styles');d.append(el('span','Vibrations'));for(const[v,n]of[[true,'Oui'],[false,'Non']]){const b=el('button',n);b.type='button';b.setAttribute('aria-pressed',v===this.on);b.onclick=()=>{this.on=v;try{localStorage.vibre=v?'1':'0'}catch{}[...d.querySelectorAll('button')].forEach(x=>x.setAttribute('aria-pressed',x===b));this.t=0;this.va('juste');b.blur()};d.append(b)}return d}};
const S={saut:""")
r("mal:()=>{manette.secoue();try{if(matchMedia('(pointer:coarse)').matches)navigator.vibrate?.(45)}catch{}","mal:()=>{vibre.va('mal');")
r("M.secoue=()=>{if(!actif)return;","M.secoue=(d=180,k='mal')=>{if(!actif)return;const doux=k==='juste'||k==='sceau';")
r("{duration:180,strongMagnitude:.6,weakMagnitude:.4}","{duration:d,strongMagnitude:doux?.15:.6,weakMagnitude:doux?.4:.45}")
r("definition.choix(),difficulte.choix()","definition.choix(),difficulte.choix(),vibre.choix()",2)
r("const deroule=()=>{","const deroule=()=>{vibre.va('sceau');")
r("if(m===ordre[g.n]){g.n++;","if(m===ordre[g.n]){vibre.va('juste');g.n++;")
r(" alarme_(){"," alarme_(){vibre.va('alarme');")
r("&&!o.dit&&!s.fini){o.dit=1;","&&!o.dit&&!s.fini){o.dit=1;vibre.va('noir');")
r(" chasse(s,o){o.v=0;"," chasse(s,o){vibre.va('chasse');o.v=0;")
r(" pouvoir(n){this.p[n]=1;"," pouvoir(n){if(!this.muette&&!this.p[n])vibre.va('pouvoir');this.p[n]=1;")
