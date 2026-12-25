# 1.5.0 : dix instruments, Jéricho, le Temple
import glob as _g
_P=json.load(open('/mnt/project-files/jeu-psaumes/psaumes-lsg1910.json'))['psaumes']
_X={}
for _n in [122,63,4,114,121,30,57,23,47,150]:
    _X[_n]={'v':[t.replace(' :','\u00a0:').replace(' ;','\u00a0;').replace(' !','\u00a0!').replace(' ?','\u00a0?') for t in _P[str(_n)].values()],'t':json.load(open(f'/tmp/w/tts/ps/{_n:03d}.json'))}
r("const ECRITS={","""Object.assign(V,{fuit:{ref:'Psaume 114.3',t:"La mer le vit et s’enfuit,\\nLe Jourdain retourna en arrière."},battez:{ref:'Psaume 47.2',t:"Vous tous, peuples, battez des mains !\\nPoussez vers Dieu des cris de joie !"},
 linteaux:{ref:'Psaume 24.7',t:"Portes, élevez vos linteaux ;\\nElevez-vous, portes éternelles !\\nQue le roi de gloire fasse son entrée !"},zele:{ref:'Psaume 69.10',t:"Car le zèle de ta maison me dévore."},mieux:{ref:'Psaume 84.11',t:"Mieux vaut un jour dans tes parvis\\nque mille ailleurs."},respire:{ref:'Psaume 150.6',t:"Que tout ce qui respire loue l’Éternel !"}});
const ECRITS={""")
r('pour défendre leur troupeau."\n]','pour défendre leur troupeau.",\n "Jéricho est l’une des plus anciennes villes du monde. On y a retrouvé une tour de pierre vieille d’environ dix mille ans.",\n "Selon une ancienne tradition juive, les Lévites chantaient et jouaient sur quinze marches du Temple, autant que les cantiques des degrés : les psaumes 120 à 134."\n]')
r("/* ------------------------------------------------------------------ démarrage */",rd('niv4.js')+"/* ------------------------------------------------------------------ démarrage */")
r("let bravoT;","const PSAUMES="+json.dumps(_X,ensure_ascii=False)+";\n"+rd('instruments.js')+"let bravoT;")
r(" return{rendu,scene:()=>sc,THEMES",rd('niv43.js')+" return{rendu,scene:()=>sc,instrument,THEMES")
r("Bethesda,Fosse,Vallee]","Bethesda,Fosse,Vallee,Jericho,Temple]")
r("['vallee','La vallée']]","['vallee','La vallée'],['jericho','Jéricho'],['temple','Le Temple']]")
r("'bethesda','fosse','vallee']","'bethesda','fosse','vallee','jericho','temple']")
r("ETB,ETF,ETV]","ETB,ETF,ETV,ETH,ETT]")
r("6:{v:[V.verts,V.rocher,V.chars,V.choisit],fin:'Un berger devenu roi, et l’auteur de nombreux psaumes. Le dernier morceau du manuscrit manque toujours. À suivre…'}","6:{suite:'jericho',v:[V.verts,V.rocher,V.chars,V.choisit],fin:'Un berger devenu roi, et l’auteur de nombreux psaumes.'},\n 7:{suite:'temple',v:[V.fuit,V.battez],fin:'Pas une seule épée : des pas, des cors, et un grand cri.'},\n 8:{v:[V.linteaux,V.zele,V.mieux,V.respire],fin:'Des portes, des marches, et tout un orchestre. Le dernier morceau du manuscrit manque toujours. À suivre…'}")
r("vallee:'pature'};","vallee:'pature',jericho:'marche',temple:'degres'};")
r(" source:{bpm:106,",""" marche:{bpm:118,acc:[[38,57,62,66],[36,55,60,64],[43,55,59,62],[38,57,62,66]],air:[[74,0,74,76,78,0,74,0],[79,0,78,76,72,0,76,0],[74,76,79,0,83,0,81,79],[78,0,76,0,74,0,0,0],[81,0,81,83,81,0,78,0],[79,0,76,79,84,0,83,79],[83,0,79,0,76,0,74,76],[78,81,0,76,74,0,0,0]],
  joue(o,m,p,t,a,d){const c=this.acc[m%4],fort=m%16>3;if([0,8].includes(p))o.tambour(t,.42*a.tam);if([4,12,14].includes(p)&&fort)o.claque(t,.13*a.tam);if([2,3,6,7,10,11,15].includes(p))o.claque(t,.045*a.tam);if(p%4===0)o.note(c[0]+(p%8?7:0),t,.2,d*2.4,{type:'triangle',cut:800});if([2,6,10,14].includes(p))c.slice(1).forEach(n=>o.note(n,t,.032,.13,{type:'sawtooth',cut:1700}));
   const n=this.air[m%8][p/2];if(p%2===0&&n&&fort){o.note(n-12,t,.075*a.air,d*2.2,{type:'sawtooth',cut:2100,att:.03,ech:1});if(m%16>9)o.note(n,t,.04*a.air,d*2,{type:'square',cut:3000,att:.02})}}},
 degres:{bpm:108,acc:[[43,59,62,67],[40,59,64,67],[36,60,64,67],[38,57,62,66]],air:[[79,0,83,0,86,0,83,79],[83,0,81,79,76,0,79,0],[76,79,84,0,83,0,79,76],[78,0,81,0,74,0,0,0],[86,0,88,86,83,0,79,0],[83,0,86,0,91,0,88,86],[84,0,83,79,76,0,79,83],[81,0,78,81,79,0,0,0]],
  joue(o,m,p,t,a,d){const c=this.acc[m%4],fort=m%16>3;if([0,6,8].includes(p))o.tambour(t,(p?.16:.3)*a.tam);if([4,12].includes(p)&&fort){o.claque(t,.09*a.tam);o.cymb(t,.05*a.tam,.12)}if(p%2)o.cymb(t,.026*a.tam,.03);if(p%8===0)o.note(c[0],t,.2,d*7,{type:'triangle',cut:700});if(p%2===0)o.note(c[1+[0,1,2,1][p/2%4]]+12+(p>7?12:0),t,.05,.9,{type:'triangle',cut:5000,ech:1});
   const n=this.air[m%8][p/2];if(p%2===0&&n&&fort)o.note(n,t,.08*a.air,.5,{type:'sine',cut:6000,att:.025,ech:1})}},
 source:{bpm:106,""")
s=s.replace("this.touches();","this.touches();instru.pose(this);")
r("reve:reve.vus,souffle","ins:instru.vus,reve:reve.vus,souffle")
r("reve.vus=L(o.reve,40)","instru.vus=L(o.ins,40).filter(n=>INSTR[n]);instru.garde();reve.vus=L(o.reve,40)")
r("const nv=el('button','Niveaux');","if(A3){const mi=el('button','Mes instruments');mi.onclick=()=>fermer(()=>instru.ouvre(()=>partie.va()));d.append(mi)}const nv=el('button','Niveaux');")
i=s.index("['Jean 10.11']") if "['Jean 10.11']" in s else s.index("'Jean 10.11']")+len("'Jean 10.11']")
s=s[:i]+",\n ['Pourquoi est-ce que je comprends toutes ces langues ?','ΤΙ ΣΟΙ ΘΕΛΕΙΣ ΠΟΙΗΣΩ;','Que veux-tu que je te fasse ?','Marc 10.51, à Jéricho'],['Je veux comprendre les psaumes.','ΔΕΙ ΠΛΗΡΩΘΗΝΑΙ ΠΑΝΤΑ ΤΑ ΓΕΓΡΑΜΜΕΝΑ … ΕΝ ΨΑΛΜΟΙΣ ΠΕΡΙ ΕΜΟΥ','Il fallait que s’accomplît tout ce qui est écrit de moi dans la loi de Moïse, dans les prophètes, et dans les psaumes.','Luc 24.44']"+s[i:]
r(" vallee:[['Pâturage'",""" jericho:[['Cor','Une corne d’animal creusée : on souffle dedans et elle sonne.','cors?'],['Jourdain','Le grand fleuve d’Israël, juste à côté de Jéricho.','Jourdain'],['Muraille','Un mur très haut et très épais, autour d’une ville.','muraille'],['Oasis','Un endroit vert, avec de l’eau, au milieu du désert.','oasis']],
 temple:[['Linteau','La poutre posée au-dessus d’une porte.','linteaux?'],['Éternel','Qui n’a pas de fin.','éternelles'],['Parvis','La grande cour devant le Temple.','parvis'],['Zèle','Un amour si fort qu’il pousse à agir.','zèle'],['Dévorer','Ici : brûler à l’intérieur, comme un feu.','dévore'],['Trafic','Ici : du commerce, des affaires pour l’argent.','trafic'],['Chalumeau','Une petite flûte de roseau.','chalumeau'],['Lévite','Un homme chargé du service et de la musique au Temple.','Lévites?']],
 vallee:[['Pâturage'""")
r('</style><meta name="robots"',""".troupe button[disabled]{opacity:.7}.versets{max-height:min(46vh,360px);overflow:auto;text-align:left;padding:4px 14px;margin:6px 0}.versets p{margin:0 0 9px;padding:3px 8px;border-radius:8px;line-height:1.4}.versets sup{font-size:.68em;opacity:.65}.versets .lu{background:#ffd34d66}
</style><meta name="robots\"""")
