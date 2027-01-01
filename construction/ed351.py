# Le Temple : le boss se fait d'abord passer pour un bon ange, puis son masque tombe (2 Corinthiens 11.14).
# 1. Plus aucun autre démon avant lui : la fumée qui attendait au fond du Temple est retirée, le combat s'ouvre dès l'arrivée.
# 2. Trois voix, une par étape : « lumiere » (douce), « froid » (la même, assombrie), puis « menteur » (le dragon).
# Les étoiles que l'on gagnait en répondant à cette fumée du premier coup se gagnent maintenant face au boss.
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
r(',"temple":[[7130,670,6970]]','')
# son arrivée : une lumière et quelques notes claires, ni grondement ni secousse
r("B.la=1;son(58,1.6,'sawtooth',.12,.7);son(36,2.6,'sine',.18,.75);this.cameras.main.shake(1100,.011)})",
  "B.la=1;[392,494,587,784,988].forEach((f,i)=>son(f,2.2,'triangle',.07,1,i*.16))})")
r("dit('Je connais les paroles, moi aussi. Je vais juste en changer un mot.',4200,'menteur');this.mancheBoss()",
  "dit('N’aie pas peur. Quel beau chemin tu as fait !',3600,'lumiere');dit('Je suis un ange de lumière, et je connais les psaumes par cœur. Écoute, et répète après moi.',6200,'lumiere');this.mancheBoss()")
# ce qu'il dit à chaque étape : q la voix, d avant le verset, non après une erreur
r(" mancheBoss(){const B_=this.bossU;",
  """ tonBoss(){return[{q:'lumiere',non:'Ce n’est rien. Fais-moi confiance, je ne te veux que du bien.'},
  {q:'froid',d:'Tu me corriges, moi ? Tu as mal entendu. Écoute encore.',non:'Tu vois ? Sans moi, tu te perds.'},
  {q:'menteur',d:'Assez ! Regarde qui je suis vraiment.',non:'Même toi, tu ne sais plus.'}][Math.min(2,this.bossU.manche)]}
 mancheBoss(){const B_=this.bossU;B_.faute=0;""")
r("' sur 3. Écoute : un mot a changé…');dit(F_,4600,'menteur');",
  "' sur 3. '+(this.bossU.manche?'Écoute : un mot a changé…':'Écoute bien…'));{const q=this.tonBoss();if(q.d)dit(q.d,3000,q.q);dit(F_,4600,q.q)}")
r("dit('Même toi, tu ne sais plus.',2600,'menteur');this.blesse(7400)","const q=this.tonBoss();this.bossU.faute=1;dit(q.non,2600,q.q);this.blesse(7400)")
r("bossTouche(M){const B=this.bossU;","bossTouche(M){const B=this.bossU;if(!B.faute)tresor.plus('temple-mensonge-'+B.manche);")
# tant qu'il joue les bons anges, aucune ombre autour de lui
r("setAlpha(L*(.12+.5*G.fis+.33*m))","setAlpha(L*(.62*G.fis+.33*m))")
