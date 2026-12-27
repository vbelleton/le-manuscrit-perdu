# ticket 20 : « Reprendre » ramène toujours à la partie en cours. La partie est notée dès l'entrée dans un lieu
# (Jérusalem comprise), à chaque lampe et au retour au menu ; « Commencer » prévient quand une partie existe
r("const garde_=o=>{const{n,et,err,chasse,ca,fa,pc,ep,t0}=jeuPts,g=JSON.stringify({...o,","const garde_=o=>{const{n,et,err,chasse,ca,fa,pc,ep,t0}=jeuPts,g=JSON.stringify({...o,c:Math.max(3,window.partie?.coeur||3),")
r("j:g.j?1:0,t:N(g.t,1e9)};","j:g.j?1:0,c:N(g.c,5),sph:Math.max(0,Math.min(1,+g.sph||0)),t:N(g.t,1e9)};")
r("souffle.entre(this.registry.get('charge'));const K=","const ch_=this.registry.get('charge');souffle.entre(ch_);this.repris=ch_?1:0;if(ch_?.c>3){this.coeur=Math.min(5,ch_.c);coeurs(this.coeur)}const K=")
# Jérusalem garde et retrouve sa lampe
r("  this.coeur=3;this.cd=[];jeuPts.raz();this.seme(ETJ);\n  this.touches();","  this.coeur=3;this.cd=[];jeuPts.raz();const q=this.registry.get('direct')?this.registry.get('charge'):null;if(q)jeuPts.charge(q);this.seme(ETJ,q?.e);\n  this.touches();this.registry.remove('charge');if(q?.r){const l=this.lp;l.on=true;l.f.setVisible(true);l.h.setAlpha(.7);h.body.reset(l.x+10,l.y-50);for(const e of this.classe)e.x=e.but;Object.assign(this.dits,{j:1,c:1})}")
r(" depart(){this.registry.set('direct',1);this.va();"," sauve(){if(this.debut)garde_({sc:'jerusalem',r:this.lp.on?1:0,p:{},f:[],e:this.et.flatMap((e,i)=>e.pris?[i]:[])})}\n depart(){this.registry.set('direct',1);this.va();")
r("{this.allume(this.lp);this.parole(0,","{this.allume(this.lp);this.sauve();this.parole(0,")
# au menu : on garde d'abord où l'on en est
r("mn.onclick=()=>fermer(()=>{voix.coupe();ligne.vide();musique.arrete();","mn.onclick=()=>fermer(()=>{try{partie.sauve?.()}catch{}voix.coupe();ligne.vide();musique.arrete();")
r("$('suite').hidden=true;if(garde&&garde.p&&garde.r<RELAIS.length){$('suite').hidden=false;","$('suite').hidden=true;if(garde&&garde.p&&garde.r>=0&&numero(garde.sc||'grotte')){$('suite').hidden=false;$('suite').textContent='Reprendre au niveau '+numero(garde.sc||'grotte');")
r("jeu.registry.set('charge',garde);partie.scene.start(garde.sc||'grotte')","jeu.registry.set('charge',garde);jeu.registry.set('direct',1);partie.scene.start(garde.sc||'grotte')")
r("if(q){jeu.registry.set('charge',q);partie.scene.start(q.sc)}","if(q){jeu.registry.set('charge',q);jeu.registry.set('direct',1);partie.scene.start(q.sc)}")
r("$('jouer').onclick=()=>{if(!window.partie)return;$('jouer').blur();musique.joue();son(440,.3);const va=","""$('jouer').onclick=()=>{if(!window.partie)return;$('jouer').blur();let g=null;try{g=JSON.parse(localStorage.manuscrit1||'null')}catch{}const k=g?.p?numero(g.sc||'grotte'):0;if($('suite').hidden||!k||k===1&&!g.r&&!g.et)return commencer();
 panneau(c=>{tete(c,'Tu as déjà une partie');c.append(el('p','Elle s’est arrêtée au niveau '+k+'.'),el('p','Si tu recommences l’histoire, tes étoiles, tes personnages et tes psaumes restent à toi. Pour repartir de zéro, choisis une autre partie.','info'));const d=el('div',null,'choix'),b=(t,f,cl)=>{const x=el('button',t,cl);x.type='button';x.onclick=()=>fermer(f);d.append(x)};b('Reprendre au niveau '+k,()=>$('suite').onclick(),'go');b('Recommencer l’histoire',()=>commencer());b('Autre partie',()=>parties.ouvre());b('Fermer',()=>{});c.append(d)})};
const commencer=()=>{musique.joue();son(440,.3);const va=""")
r("if(!this.debut){this.debut=Date.now();if(this.scene.key","if(!this.debut){this.debut=Date.now();try{this.sauve()}catch{}if(this.scene.key")
# ouvrir une partie gardée : rien d'autre ne démarre avant le rechargement, sinon la partie ouverte serait écrasée
r("parties.range(parties.active(),parties.photo());location.reload();return''}","parties.range(parties.active(),parties.photo());setTimeout(()=>location.reload(),200);return'Ta partie s’ouvre…'}")
r("localStorage.partieno=n;location.reload()}","localStorage.partieno=n;setTimeout(()=>location.reload(),200)}")
# téléphone tenu droit : le titre ne passe plus sous la roue dentée
r("#libere,#parle{top:116px}","#libere,#parle{top:116px}")
r("</style>","@media(max-width:520px) and (min-height:461px){#titre h1{margin-top:56px}}</style>",s.count("</style>"))
