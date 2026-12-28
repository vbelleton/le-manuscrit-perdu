# ticket 117 : un vrai niveau à part pour apprendre les rouleaux.
# Hors du voyage : ni étoiles, ni points, ni sauvegarde, ni blessure ; la sphère revient comme avant.
r("scene:[Jerusalem,Desert,Grotte,Mer,Ciel,Bethesda,Pains,Fosse,Vallee,Jericho,Temple]","scene:[Jerusalem,Desert,Grotte,Mer,Ciel,Bethesda,Pains,Fosse,Vallee,Jericho,Temple,Tuto]")
r("class Fosse extends Monde{","""class Tuto extends Monde{
 constructor(){super('tuto')}
 create(){this.n=0;const b0=bouclierAcquis(),d0=doubleAcquis(),v0=souffle.v;let l0;try{l0=localStorage.double}catch{}
  this.pose_({L:3900,sols:[[-80,0,80,1500],[0,1000,3900,500],[3900,-400,80,1900]],relais:[[90,1000]],etoiles:[],rouleau:[3680,1000]});try{if(l0===undefined)delete localStorage.double}catch{}Object.assign(this.p,{double:d0?1:0,bouclier:b0});
  this.events.once('shutdown',()=>{souffle.v=v0;$('consigne').hidden=true});
  const tx=(x,t)=>this.add.text(x,690,t,MOTS).setOrigin(.5).setDepth(22),pas=(x,q,l,o,f)=>{const s=tx(x,q(0)),G=this.blocs(l.map((m,i)=>[m,x+(i-1)*130,850]),o,n=>s.setText(q(n)),f);G.T=0;return G};
  this.d1=this.porte(1250,1000);this.d2=this.porte(2280,1000);this.d3=this.porte(3330,1000);
  this.g1=pas(760,n=>'Je lève mes yeux vers les '+(n?'montagnes':'……')+'\\nPsaume 121.1',['montagnes','maisons','étoiles'],['montagnes'],()=>this.ouvre(this.d1));
  this.g2=pas(1800,n=>'C’est ici la '+(n?'journée':'……')+' que l’Éternel a faite :\\nQu’elle soit pour nous un sujet d’'+(n>1?'allégresse':'……')+' et de joie !\\nPsaume 118.24',['journée','allégresse','maison'],['journée','allégresse'],()=>this.ouvre(this.d2));
  this.g3=pas(2850,n=>'Que tout ce qui '+(n?'respire':'……')+' loue l’Éternel !\\nPsaume 150.6',['respire','brille','dort'],['respire'],()=>this.ouvre(this.d3));
  jeuPts.raz();coeurs(3);window.partie=this;$('hud').hidden=false;this.debut=Date.now();this.va()}
 sauve(){}
 gain(){}
 epreuve(){this.fete_('Bien joué !')}
 blesse(){}
 // une seule consigne à la fois, selon ce que le joueur vient de faire
 consigne_(){const h=this.h,[a,b,c]=[this.g1,this.g2,this.g3],fait=(g,n)=>g.n>=n,pres=g=>Math.abs(h.x-g.x)<330;
  if(!fait(a,1))return!pres(a)?'Avance jusqu’aux rouleaux scellés.':!a.ouvert?'Reste au milieu, sans bouger : le sceau va céder.':'Un mot manque. Saute dessous pour le frapper.';
  if(!fait(b,2))return!pres(b)?'La porte est ouverte. Continue !':!b.ouvert?'Encore au milieu !':b.n?'Un mot trouvé reste ouvert. Cherche le deuxième.':'Deux mots manquent. Frappe-les dans l’ordre du verset.';
  if(!fait(c,1)){if(!c.brise)return pres(c)?'Ouvre ce rouleau.':'Encore une chose à savoir…';if(c.ouvert&&!this.vu3_)return'Maintenant, éloigne-toi sans répondre.';if(!c.ouvert){this.vu3_=1;return'Il s’est refermé, mais le sceau ne revient pas. Retourne au milieu.'}return'À toi : frappe le bon mot.'}
  return'Rejoins le manuscrit.'}
 update(t,dt){if(this.busy)return;this.vie(t,dt);const c=$('consigne'),k=this.consigne_();if(c.hidden)c.hidden=false;if(c.textContent!==k)c.textContent=k;musique.lieu='calme'}
 fragment(){this.stop();$('consigne').hidden=true;try{localStorage.tuto=1}catch{}S.gros();panneau(c=>{tete(c,'Tu sais ouvrir un rouleau !');c.append(el('p','Au milieu, le sceau cède. Ensuite, les mots dans l’ordre.'));const d=el('div',null,'choix'),a=(t,f,k)=>{const b=el('button',t,k);b.type='button';b.onclick=()=>fermer(f);d.append(b)};a('Retour à l’accueil',()=>{ligne.vide();voix.coupe();musique.arrete();jeuPts.raz();$('titre').hidden=false;$('titre').classList.remove('regl');jeu.registry.set('direct',0);this.scene.start('jerusalem');reprise_();apprendre_();($('suite').hidden?$('jouer'):$('suite')).focus()},'go');a('Recommencer',()=>{jeu.registry.set('direct',1);this.scene.restart()});c.append(d)})}
}
class Fosse extends Monde{""")
# l'entrée : sur l'accueil tant qu'on ne l'a pas fini, et toujours dans « Niveaux »
r("$('niveaux').onclick=()=>{if(!window.partie?.h)return;","""const tuto_=()=>{try{partie.debut&&partie.sauve?.()}catch{}voix.coupe();ligne.vide();$('titre').hidden=true;jeu.registry.set('direct',1);musique.joue();partie.scene.start('tuto')};
const apprendre_=()=>{let f=0;try{f=localStorage.tuto}catch{}$('apprendre').hidden=!!f};$('apprendre').onclick=()=>{if(!window.partie?.h)return;$('apprendre').blur();tuto_()};apprendre_();
$('niveaux').onclick=()=>{if(!window.partie?.h)return;""")
r("c.append(d);const f=el('button','Fermer','go');f.onclick=()=>fermer(ret);if(essai)","{const b=el('button','S’entraîner avec les rouleaux');b.type='button';b.onclick=()=>fermer(tuto_);d.append(b)}c.append(d);const f=el('button','Fermer','go');f.onclick=()=>fermer(ret);if(essai)")
i_=s.index('<button id="mespsaumes"');i_=s.index('</button>',i_)+9;s=s[:i_]+'<button id="apprendre" hidden style="background:#fff4dc26">Apprendre les rouleaux</button>'+s[i_:]
r("</style>","""#consigne{position:fixed;left:50%;bottom:18px;transform:translateX(-50%);z-index:2;pointer-events:none;background:linear-gradient(#f8ebc9,#ecd39d);color:#2a1a10;border:3px solid #6b3f22;border-radius:10px;padding:9px 20px;font-size:20px;font-weight:700;line-height:1.3;text-align:center;text-wrap:balance;width:max-content;max-width:min(620px,calc(100% - 32px));box-sizing:border-box;box-shadow:0 6px 18px #0008}
#consigne[hidden],#apprendre[hidden]{display:none!important}
#titre .choix>#apprendre{grid-column:span 3;font-size:15px;border:2px solid #fff4dc33}
@media(pointer:coarse){#titre .choix>#apprendre{grid-column:span 6}}
#apprendre:not([hidden])~#btouches{grid-column:span 3!important}
body:has(#pan:not([hidden])) #consigne{display:none}
@media(pointer:coarse){#consigne{font-size:16px;padding:7px 12px;max-width:calc(100% - 400px)}}
@media(pointer:coarse) and (max-width:700px){#consigne{bottom:182px;max-width:calc(100% - 32px)}}
</style>""")
r('<div id="dit"','<div id="consigne" role="status" hidden></div><div id="dit"')
# le décor : le même désert que le premier niveau
r("musique.lieu='calme'}\n fragment(){","musique.lieu='calme'}\n fragment(){")
r(" repeint('grotte',{},s=>{"," THEMES.tuto=THEMES.desert;LIEUX3.tuto=s=>{for(const[x,y,l,h]of s.sols)if(y>0)roc(x,y,l,h);bords(s,{herbe:[...SEC,.7],terre:['#f0b070','#7a2f48','#5a2038','#e89a60']});peins(s,'tu',{...desertS,gy:[300,1300],long:[0,3900],plans:[...desertP(0).map(p=>({...p,ext:500})),desertA].slice(0,3)});autel(3680,1000)};\n repeint('grotte',{},s=>{")
r("grotte:'cristal',mer:'epique'","tuto:'caravane',grotte:'cristal',mer:'epique'")
