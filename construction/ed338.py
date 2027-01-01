# tickets 281, 263, 264, 275, 274, 261, 277
# Numéros à partir de ed338 : ed333 à ed337 sont déjà pris par les PR ouvertes #288, #290, #291 et #292.
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120])
    s=s.replace(a,b)

# #281 : le clic, le toucher ou Saut ferment la félicitation avant d'armer le saut.
# Le pointeur peut déjà être en capture si la PR #290 est appliquée avant celle-ci.
r("addEventListener('keydown',e=>{if(!e.repeat&&['Space','ArrowUp','KeyZ','KeyW','Enter'].includes(e.code)&&passe())e.preventDefault()});",
  "addEventListener('keydown',e=>{if(!e.repeat&&['Space','ArrowUp','KeyZ','KeyW','Enter'].includes(e.code))passe()},true);")
if s.count("addEventListener('pointerdown',passe);bravo.passe=passe")==1:
    s=s.replace("addEventListener('pointerdown',passe);bravo.passe=passe","addEventListener('pointerdown',passe,true);bravo.passe=passe")
elif s.count("addEventListener('pointerdown',passe,true);bravo.passe=passe")!=1:
    raise SystemExit('félicitation : écoute du pointeur introuvable')

# #263 : le minuteur est annoncé à l'ouverture, et la fin du temps dit pourquoi les mots s'effacent.
r("g.q?.vers(1,620,'Back.out');for(const b of g.b)b.vers(1,560,'Back.out')},",
  "g.q?.vers(1,620,'Back.out');for(const b of g.b)b.vers(1,560,'Back.out');if(g.T)dit('Les mots s’effacent dans '+Math.round(g.T/1000)+' s.',4200)},")
r("indice('Trop tard ! Reviens au milieu')",
  "indice('Temps écoulé : les mots s’effacent.')")

# #264 : si l'on s'éloigne, ou si l'on revient de loin après une chute, la fermeture est dite.
r("if(g.loin>PARCHEMIN_SEUILS.DELAI_REENROULEMENT_MS&&g.n<=(g.n0||0))scelle();return}",
  "if(g.loin>PARCHEMIN_SEUILS.DELAI_REENROULEMENT_MS&&g.n<=(g.n0||0)){scelle();dit('Tu t’es éloigné : l’énigme se referme.',3600)}return}")

# #275 : un mur invisible tient tant que la première épreuve n'est pas finie.
r("apaise(vite){this.calme=1;this.pluie.stop();",
  "apaise(vite){this.calme=1;if(this.murEpreuve?.body)this.murEpreuve.body.enable=false;this.pluie.stop();")
r("this.inscrit('mer',q?.r>=1);if(q?.r>=3){this.apaise(1);e1(2)}",
  "this.murEpreuve=this.zone(this.murs,3840,-200,48,1700);this.physics.add.collider(this.h,this.murEpreuve,()=>this.une('ep1',1,()=>dit('Termine d’abord cette épreuve.',3600)));this.inscrit('mer',q?.r>=1);if(q?.r>=3){this.apaise(1);e1(2);if(this.murEpreuve.body)this.murEpreuve.body.enable=false}")

# #274 : le dessin 3D dépasse la boîte. Des bords invisibles, sans dessus, arrêtent le héros avant la caisse.
r("this.inscrit('bethesda');window.partie=this;",
  "for(const[x,y,l,hh]of BS){if(hh!==60)continue;for(const zx of[x-44,x+l]){const z=this.zone(this.murs,zx,y,44,hh);z.body.checkCollision.up=false;z.body.checkCollision.down=false}}this.inscrit('bethesda');window.partie=this;")

# #277 : les lions restent dans la fosse, sur les plateformes. Le sol reste libre.
# Les rochers baissent pour qu'un saut suffise, sans monter sur un lion.
r("[3900,660,190,340],[5000,650,220,350]","[3900,900,190,100],[5000,900,220,100]")
r("FP=[[770,290,180],[1000,190,190],[3180,880,150],[4400,880,150],[5290,870,110]]",
  "FP=[[770,290,180],[1000,190,190],[3180,880,150],[3560,820,130],[4400,880,150],[4680,820,130],[5520,820,130]]")
r("FR=[[80,420],[1950,420],[2790,1000],[4050,660],[5170,650],[6330,420]]",
  "FR=[[80,420],[1950,420],[2790,1000],[4050,900],[5170,900],[6330,420]]")
r("[3965,600],[4030,600]","[3965,840],[4030,840]")
r("[5080,590],[5150,590]","[5080,840],[5150,840]")
r("[5110,470,1]","[5110,820,1]")
r("this.lion_(3440,3840,1000,3830);this.lion_(4260,4560,1000,4300);this.lion_(4560,4920,1000,4930);this.lion_(5400,5650,1000,5420);this.lion_(5700,5960,1000,5930);",
  "this.lion_(3192,3318,880,3250);this.lion_(3572,3678,820,3625);this.lion_(4414,4536,880,4475);this.lion_(4692,4798,820,4745);this.lion_(5532,5638,820,5585);")
r("this.une('mur',this.tombe_&&h.x>3780&&h.x<3900&&h.y>880&&this.lions[0].e!==2,()=>dit('Ce rocher est trop haut, même en sautant deux fois. Il faudrait un appui… vivant ?',5600));","")

# #261 : un appui suffit ; le maintien n'est pas la commande réelle. Textes courts, selon clavier, manette, souris et toucher.
r("dit(p?'Les ténèbres te barrent la route. Libère ta lumière !':'Les ténèbres te barrent la route. Le rouleau scellé te donnera la lumière qu’il faut.',4200)",
  "dit(p?'Les ténèbres te barrent la route. Un appui libère ta lumière.':'Les ténèbres te barrent la route. Le rouleau scellé te donnera la lumière qu’il faut.',4200)")
r("$('touche2').textContent=p?manette.active()?manette.nomme('e'):matchMedia('(pointer:coarse)').matches?'Touche la sphère':'Clique ou '+clavier.nomAction('e'):'';",
  "$('touche2').textContent=p?manette.active()?manette.nomme('e')+' : un appui':matchMedia('(pointer:coarse)').matches?'Touche : un appui':'Clic ou '+clavier.nomAction('e')+' : un appui':'';")
r("if(p){L.firstChild.textContent=manette.active()?manette.nomme('e'):matchMedia('(pointer:coarse)').matches?'Touche ici':'Clique ou '+clavier.nomAction('e');son(988,.5,'sine',.07,1.2)",
  "if(p){L.firstChild.textContent=manette.active()?manette.nomme('e')+' : un appui':matchMedia('(pointer:coarse)').matches?'Touche : un appui':'Clic ou '+clavier.nomAction('e')+' : un appui';son(988,.5,'sine',.07,1.2)")
