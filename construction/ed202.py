# ticket 117 : un vrai niveau pour tout apprendre, joué pendant le rêve de l'introduction (la première fois, on ne peut pas le sauter).
# Hors du voyage : ni étoiles, ni points, ni sauvegarde, ni blessure ; la sphère revient comme avant.
r("scene:[Jerusalem,Desert,Grotte,Mer,Ciel,Bethesda,Pains,Fosse,Vallee,Jericho,Temple]","scene:[Jerusalem,Desert,Grotte,Mer,Ciel,Bethesda,Pains,Fosse,Vallee,Jericho,Temple,Tuto]")
r("class Fosse extends Monde{","""class Tuto extends Monde{
 constructor(){super('tuto')}
 create(){this.n=0;const b0=bouclierAcquis(),d0=doubleAcquis(),v0=souffle.v;let l0;try{l0=localStorage.double}catch{}
  this.pose_({L:7400,sols:[[-80,0,80,1500],[0,1000,2350,500],[2510,1000,4890,500],[700,940,170,60],[1060,885,190,115],[1660,600,180,350],[7400,-400,80,1900]],relais:[[90,1000],[2120,1000]],serp:[[2700,2930,1000],[3180,3380,1000]],etoiles:[[1340,950],[1420,900],[1500,950],[2430,870],[5020,950]],rouleau:[7180,1000]});this.trous=[[2350,2510]];try{if(l0===undefined)delete localStorage.double}catch{}Object.assign(this.p,{double:d0?1:0,bouclier:b0});
  this.events.once('shutdown',()=>{souffle.v=v0;$('consigne').hidden=true});
  const tx=(x,t)=>this.add.text(x,690,t,MOTS).setOrigin(.5).setDepth(22),pas=(x,q,l,o,f)=>{const s=tx(x,q(0)),G=this.blocs(l.map((m,i)=>[m,x+(i-1)*130,850]),o,n=>s.setText(q(n)),f);G.T=0;return G};
  this.d0=this.porte(3560,1000);this.d1=this.porte(4750,1000);this.d2=this.porte(5780,1000);this.d3=this.porte(6830,1000);
  this.g1=pas(4260,n=>'Je lève mes yeux vers les '+(n?'montagnes':'……')+'\\nPsaume 121.1',['montagnes','maisons','étoiles'],['montagnes'],()=>this.ouvre(this.d1));
  this.g2=pas(5300,n=>'C’est ici la '+(n?'journée':'……')+' que l’Éternel a faite :\\nQu’elle soit pour nous un sujet d’'+(n>1?'allégresse':'……')+' et de joie !\\nPsaume 118.24',['journée','allégresse','maison'],['journée','allégresse'],()=>this.ouvre(this.d2));
  this.g3=pas(6350,n=>'Que tout ce qui '+(n?'respire':'……')+' loue l’Éternel !\\nPsaume 150.6',['respire','brille','dort'],['respire'],()=>this.ouvre(this.d3));
  jeuPts.raz();coeurs(3);window.partie=this;$('hud').hidden=false;this.debut=Date.now();this.va()}
 sauve(){}
 gain(){}
 epreuve(){this.fete_('Bien joué !')}
 blesse(){}
 // une étoile d'entraînement ne remplit pas le sac du voyage
 range_(e){const p=tresor.plus;tresor.plus=()=>{jeuPts.gagne('attrapée !');return true};try{super.range_(e)}finally{tresor.plus=p}}
 // une seule consigne à la fois, selon ce que le joueur vient de faire ; un nombre devant désigne la commande à montrer
 consigne_(){const h=this.h,x=h.x,vif=k=>this.serp.some(o=>!o.mort&&o.a>k&&o.a<k+400);
  if(x<520)return[0,'Cours vers la droite.'];
  if(x<900)return[1,'Saute par-dessus la marche.'];
  if(x<1250)return[1,'Plus haut : reste appuyé en sautant.'];
  if(x<1520&&!jeuPts.et)return'Attrape les étoiles en passant dessus. Certaines sont cachées dans les niveaux.';
  if(x<1850)return[2,'Baisse-toi et avance sous le rocher.'];
  if(x<2060)return'Va jusqu’à la lampe.';
  if(x<2230)return'Lampe allumée ! Si tu tombes, tu repars d’ici.';
  if(x<2520)return[1,'Saute par-dessus le trou.'];
  if(x<2990&&vif(2600))return[1,'Un serpent ! Saute dessus, ou par-dessus.'];
  if(!this.d0.o){if(souffle.on||!vif(3100))this.ouvre(this.d0);else{if(!this.plein_&&x>2900){this.plein_=1;souffle.plus(1)}return x>2900?[3,'Ta sphère est pleine. Près d’un danger, libère sa lumière.']:'Continue !'}}
  if(x<3700)return'Bravo ! Chaque mot juste remplit la sphère. Avance.';
  const[a,b,c]=[this.g1,this.g2,this.g3],fait=(g,n)=>g.n>=n,pres=g=>Math.abs(h.x-g.x)<330;
  if(!fait(a,1))return!pres(a)?'Avance jusqu’aux rouleaux scellés.':!a.ouvert?'Reste au milieu, sans bouger : le sceau va céder.':'Un mot manque. Saute dessous pour le frapper.';
  if(!fait(b,2))return!pres(b)?'La porte est ouverte. Continue !':!b.ouvert?'Encore au milieu !':b.n?'Un mot trouvé reste ouvert. Cherche le deuxième.':'Deux mots manquent. Frappe-les dans l’ordre du verset.';
  if(!fait(c,1)){if(!c.brise)return pres(c)?'Ouvre ce rouleau.':'Encore une chose à savoir…';if(c.ouvert&&!this.vu3_)return'Maintenant, éloigne-toi sans répondre.';if(!c.ouvert){this.vu3_=1;return'Il s’est refermé, mais le sceau ne revient pas. Retourne au milieu.'}return'À toi : frappe le bon mot.'}
  return'Rejoins le manuscrit.'}
 update(t,dt){if(this.busy)return;this.vie(t,dt);if(this.h.y>1330)this.tombe();const c=$('consigne'),k=this.consigne_(),l=typeof k==='string'?[]:commandes_.liste()[k[0]][1],q=l.join()+k;if(c.hidden)c.hidden=false;if(c.cle_!==q){c.cle_=q;c.replaceChildren(...(l.length?[...touche_c(...l),' ']:[]),typeof k==='string'?k:k[1])}musique.lieu='calme'}
 fragment(){this.stop();$('consigne').hidden=true;try{localStorage.appris=1}catch{}S.gros();const suite=reveil_;reveil_=null;panneau(c=>{tete(c,voixelle_()?'Tu es prête !':'Tu es prêt !');c.append(el('p','Tu sais courir, sauter, te baisser et ouvrir un rouleau. Les commandes restent dans le menu Pause.'));const d=el('div',null,'choix'),a=(t,f,k)=>{const b=el('button',t,k);b.type='button';b.onclick=()=>fermer(f);d.append(b)};if(suite)a('Continuer',()=>{ligne.vide();voix.coupe();souffle.v=0;jeuPts.raz();suite()},'go');else a('Retour à l’accueil',()=>{ligne.vide();voix.coupe();musique.arrete();jeuPts.raz();$('titre').hidden=false;$('titre').classList.remove('regl');jeu.registry.set('direct',0);this.scene.start('jerusalem');reprise_();($('suite').hidden?$('jouer'):$('suite')).focus()},'go');a('Recommencer',()=>{reveil_=suite;jeu.registry.set('direct',1);this.scene.restart()});c.append(d)})}
}
class Fosse extends Monde{""")
# l'entrée : dans l'introduction, quand le héros s'endort ; ensuite, dans « Niveaux »
r("$('niveaux').onclick=()=>{if(!window.partie?.h)return;","""const tuto_=()=>{try{partie.debut&&partie.sauve?.()}catch{}voix.coupe();ligne.vide();$('titre').hidden=true;jeu.registry.set('direct',1);musique.joue();partie.scene.start('tuto')};
$('niveaux').onclick=()=>{if(!window.partie?.h)return;""")
r("c.append(d);const f=el('button','Fermer','go');f.onclick=()=>fermer(ret);if(essai)","{const b=el('button','Réapprendre les commandes');b.type='button';b.onclick=()=>fermer(()=>{reveil_=null;tuto_()});d.append(b)}c.append(d);const f=el('button','Fermer','go');f.onclick=()=>fermer(ret);if(essai)")
r("cinema(savoir.fait()?INTRO:[...INTRO.slice(0,i),...savoir.defi(),...INTRO.slice(i)],suite)};","""const L=[...INTRO.slice(0,i),...savoir.defi(),...INTRO.slice(i)],k=INTRO.findIndex(x=>x.d==='reve');let vu=0;try{vue_=localStorage.appris}catch{}
 // le héros s'endort, apprend tout en rêve, puis entend la voix ; qui a déjà appris garde l'introduction d'un seul tenant
 if(vue_)return cinema(L,suite);cinema(L.slice(0,k),()=>{reveil_=()=>{$('introp').textContent='Passer l’intro';cinema(L.slice(k),suite)};tuto_()})};let reveil_=null,vue_=0;""".replace("let vu=0;",""))
r("</style>","""#consigne{position:fixed;left:50%;bottom:18px;transform:translateX(-50%);z-index:2;pointer-events:none;background:linear-gradient(#f8ebc9,#ecd39d);color:#2a1a10;border:3px solid #6b3f22;border-radius:10px;padding:9px 20px;font-size:20px;font-weight:700;line-height:1.3;text-align:center;text-wrap:balance;width:max-content;max-width:min(620px,calc(100% - 32px));box-sizing:border-box;box-shadow:0 6px 18px #0008}
#consigne[hidden]{display:none!important}
body:has(#pan:not([hidden])) #consigne{display:none}
@media(pointer:coarse){#consigne{font-size:16px;padding:7px 12px;max-width:calc(100% - 400px)}}
@media(pointer:coarse) and (max-width:700px){#consigne{bottom:182px;max-width:calc(100% - 32px)}}
</style>""")
r('<div id="dit"','<div id="consigne" role="status" hidden></div><div id="dit"')
# le décor : le même désert que le premier niveau
r("musique.lieu='calme'}\n fragment(){","musique.lieu='calme'}\n fragment(){")
r(" repeint('grotte',{},s=>{"," THEMES.tuto=THEMES.desert;LIEUX3.tuto=s=>{for(const[x,y,l,h]of s.sols)if(y>0)roc(x,y,l,h);bords(s,{herbe:[...SEC,.7],terre:['#f0b070','#7a2f48','#5a2038','#e89a60']});peins(s,'tu',{...desertS,gy:[300,1300],long:[0,7400],plans:[...desertP(0).map(p=>({...p,ext:500})),desertA].slice(0,3)});for(const x of[1672,1828])E.colonne(x,930,1000,-46,13);autel(7180,1000)};\n repeint('grotte',{},s=>{")
r("grotte:'cristal',mer:'epique'","tuto:'caravane',grotte:'cristal',mer:'epique'")
