/* ---- ce que le joueur connaît déjà : un défi entre camarades au début, puis le jeu s'ajuste tout seul */
const savoir=(()=>{let S={};try{S=JSON.parse(localStorage.savoir||'{}')||{}}catch{}
 const Q=[['david','eleve','Facile, le premier. Avant d’être roi, David était…',['berger','pêcheur','charpentier'],0,'Berger. Il gardait les moutons de son père.'],
  ['moise','ami','À moi ! Moïse a fait sortir son peuple…',['de Rome','d’Égypte','de Babylone'],1,'D’Égypte, où ils étaient esclaves.'],
  ['jesus','eleve','Jésus a grandi dans quel village ?',['Jérusalem','Jéricho','Nazareth'],2,'Nazareth, un petit village de Galilée.'],
  ['jerusalem','ami','À Jérusalem, le roi Salomon a construit…',['le Temple','un port','une pyramide'],0,'Le Temple. On va marcher juste à côté !'],
  ['priere','eleve','Et « amen », ça veut dire quoi ?',['Au revoir','C’est vrai, j’y crois','Merci beaucoup'],1,'« C’est vrai, j’y crois. » C’est un mot hébreu.'],
  ['psaumes','ami','Dernière : un psaume, c’est…',['une prière chantée','une loi','une recette'],0,'Une prière chantée. Il y en a cent cinquante dans la Bible.']];
 const garde=()=>{try{localStorage.savoir=JSON.stringify(S)}catch{}},V={eleve:'eleve',ami:'2'};
 const defi=(cle,d,fin)=>{const R=S[cle]={},L=[];Q.forEach(([k,a,t,o,b,oui],n)=>L.push({d,q:V[a],a,t,dit:1,muet0:1,c:[...o,'Je ne sais pas'].map(x=>[x]),choisi:i=>{const j=i===b;R[k]=j?1:0;S.n=S.n||{};if(cle==='avant')S.n[k]=j?2:0;garde();if(j)[659,880].forEach((f,z)=>son(f,.2,'triangle',.08,1,z*.08));return{d,q:V[a],a,t:(j?'Oui ! ':i===3?'':'Raté. ')+oui,muet:1,ms:1700}}}));
  L.push({d,q:'eleve',a:'eleve',t:fin,ms:900});return L};
 return{get S(){return S},fait:()=>!!S.avant,compte:c=>S[c]?Object.values(S[c]).filter(Boolean).length:null,
  // 0 : à découvrir ; 1 : entre deux ; 2 : déjà connu
  niv:k=>S.n?.[k]??1,bouge(k,v){if(!S.n)return;S.n[k]=Math.max(0,Math.min(2,(S.n[k]??1)+v));garde()},
  defi:()=>[{d:'car',q:'eleve',a:'eleve',t:'On arrive bientôt. Un petit défi, avant de descendre ?',ms:700},...defi('avant','car','Bien joué ! Le reste, on va le voir en vrai.')],
  refait(suite){$('introp').textContent='Passer';cinema([{d:'car',q:'eleve',a:'eleve',t:'Tu te souviens de notre défi ? On recommence !',ms:500},...defi('apres','car','Merci d’avoir joué avec nous !')],suite)},
  // la même jarre dit autre chose à qui découvre et à qui sait déjà
  fait_(i){const b=SIMPLE[i];return b&&this.niv(b[0])===0?b[1]:FAITS[i]}}})();
const SIMPLE={0:['psaumes','Il y a deux mille ans, on n’imprimait pas les livres. On copiait la Bible à la main, sur de longs rouleaux de peau, et on les rangeait parfois dans des jarres comme celle-ci.'],
 1:['psaumes','Un psaume est une prière que l’on chante. La Bible en garde cent cinquante : on y trouve de la joie, de la colère, de la peur et des mercis.'],
 3:['jerusalem','Plusieurs fois par an, des familles entières marchaient jusqu’à Jérusalem pour faire la fête avec Dieu. En route, elles chantaient des psaumes.'],
 4:['moise','Dans la Bible, la mer fait souvent peur. Mais elle obéit à Dieu : il l’a ouverte devant Moïse, pour laisser passer son peuple.'],
 6:['jesus','Béthesda était un grand bassin de Jérusalem. Des malades y attendaient d’être guéris, parfois depuis des années.'],
 8:['david','Une fronde, c’est une bande de cuir avec une pierre au milieu. On la fait tourner, on lâche un bout, et la pierre s’envole.'],
 9:['moise','Après la mort de Moïse, c’est Josué qui a conduit le peuple dans son pays. Jéricho était la première grande ville sur la route.'],
 10:['jerusalem','Le Temple de Jérusalem était la maison de Dieu. Des musiciens, les Lévites, y chantaient des psaumes tous les jours.']};
/* ---- des scènes dont on est le témoin : on ne joue pas, on écoute, puis on se pose la question */
const TEMOIN={ciel:{nom:'Les veilleurs',theme:'L’amour',l:[
  {d:'anges',q:'ange',a:'ange',t:'Regarde-les dormir. Aujourd’hui encore, ils l’ont oublié.'},
  {d:'anges',q:'ange2',a:'ange2',t:'Et lui, il a veillé sur chacun d’eux.'},
  {d:'anges',q:'ange',a:'ange',t:'« Qu’est-ce que l’homme, pour que tu te souviennes de lui ? »',ref:'Psaume 8.5'},
  {d:'anges',q:'ange2',a:'ange2',t:'Je me suis posé la même question. Alors j’ai regardé.'},
  {d:'anges',q:'ange2',a:'ange2',t:'Un jour, l’un d’eux s’est perdu. Il a tout laissé pour aller le chercher.'},
  {d:'anges',q:'ange',a:'ange',t:'Je m’en souviens. Quand il l’a trouvé, tout le ciel a chanté.'},
  {d:'anges',q:'ange2',a:'ange2',t:'C’est ça, aimer. Ne pas attendre que l’autre revienne : partir le chercher.'},
  {d:'anges',q:'ange',a:'ange',t:'Chut… Il y a quelqu’un, derrière le rocher.',ms:900}],
  q:'Et toi, qui pourrais-tu aller chercher ?',c:[['Quelqu’un qui est tout seul','Dieu donne une famille à ceux qui étaient abandonnés.','Psaume 68.7'],['Quelqu’un avec qui je me suis fâché','Recherche et poursuis la paix.','Psaume 34.15'],['Je ne sais pas encore','Fais-moi connaître le chemin où je dois marcher !','Psaume 143.8']]},
 bethesda:{nom:'Pendant ce temps, à Jérusalem',theme:'Le pardon',l:[
  {d:'cour',q:'eleve',a:'eleve',t:'On devait rester ensemble. C’est ta faute !'},
  {d:'cour',q:'2',a:'ami',t:'Je sais. J’ai couru devant, sans me retourner.'},
  {d:'cour',q:'eleve',a:'eleve',t:'Et maintenant, il manque quelqu’un.'},
  {d:'cour',q:'2',a:'ami',t:'Pardon. Je suis vraiment désolé.'},
  {d:'cour',q:'eleve',a:'eleve',t:'Moi aussi, pardon. J’ai vu la porte se refermer, et je n’ai rien dit.'},
  {d:'cour',q:'0',a:'prof',t:'« Autant l’orient est éloigné de l’occident, autant il éloigne de nous nos transgressions. »',ref:'Psaume 103.12'},
  {d:'cour',q:'2',a:'ami',t:'Ça veut dire quoi ?'},
  {d:'cour',q:'eleve',a:'eleve',t:'Que c’est pardonné. C’est loin, très loin. Viens, on cherche ensemble.'}],
  q:'Et toi, qu’est-ce qui est le plus dur ?',c:[['Demander pardon','Car tu es bon, Seigneur, tu pardonnes.','Psaume 86.5'],['Pardonner','L’Éternel est miséricordieux et compatissant, lent à la colère et riche en bonté.','Psaume 103.8'],['Repartir de zéro','Ô Dieu ! crée en moi un cœur pur, renouvelle en moi un esprit bien disposé.','Psaume 51.12']]},
 fosse:{nom:'Sur la route',theme:'La fidélité',l:[
  {d:'route',q:'noemi',a:'noemi',t:'Rentre chez toi, ma fille. Je n’ai plus rien à te donner.'},
  {d:'route',q:'ruth',a:'ruth',t:'« Où tu iras j’irai, où tu demeureras je demeurerai. »',ref:'Ruth 1.16'},
  {d:'route',q:'noemi',a:'noemi',t:'Là-bas, tu serais une étrangère.'},
  {d:'route',q:'ruth',a:'ruth',t:'« Ton peuple sera mon peuple, et ton Dieu sera mon Dieu. »',ref:'Ruth 1.16'},
  {d:'route',q:'noemi',a:'noemi',t:'Pourquoi fais-tu tout cela pour moi ?'},
  {d:'route',q:'ruth',a:'ruth',t:'Parce que je t’aime. Et on n’abandonne pas ceux qu’on aime.'},
  {d:'route',q:'noemi',a:'noemi',t:'Alors, marchons. Bethléhem est juste derrière la colline.'}],
  q:'Et toi, qui reste à tes côtés ?',c:[['Quelqu’un de ma famille','Sa bonté dure toujours, et sa fidélité de génération en génération.','Psaume 100.5'],['Un ami, une amie','Oh ! qu’il est agréable, qu’il est doux pour des frères de demeurer ensemble !','Psaume 133.1'],['Personne, en ce moment','Car mon père et ma mère m’abandonnent, mais l’Éternel me recueillera.','Psaume 27.10']]}};
const temoin={vus:(()=>{try{const v=JSON.parse(localStorage.temoin||'[]');return Array.isArray(v)?v:[]}catch{return[]}})(),
 montre(k,suite){const T=TEMOIN[k];if(!T||!A3)return suite();if(!this.vus.includes(k)){this.vus.push(k);try{localStorage.temoin=JSON.stringify(this.vus)}catch{}}$('introp').textContent='Passer';const d=T.l[0].d;
  cinema([...T.l.map(x=>({...x})),{d,a:'',c:T.c,t:T.q,choisi:i=>({d,q:'n',a:'',t:T.c[i][1],ref:T.c[i][2],ms:2200})}],suite)},
 ouvre(suite){panneau(c=>{tete(c,'Les scènes que tu as vues');if(!this.vus.length)c.append(el('p','Pas encore. En chemin, ouvre l’œil : il se passe des choses quand on ne s’y attend pas.'));const d=el('div',null,'choix');for(const k of this.vus){const T=TEMOIN[k];if(!T)continue;const b=el('button',T.nom+' : '+T.theme.toLowerCase());b.onclick=()=>fermer(()=>this.montre(k,()=>this.ouvre(suite)));d.append(b)}c.append(d);const f=el('button','Fermer','go');f.onclick=()=>fermer(suite);c.append(f)})}};
