# ticket 277 : retour des lions au sol, comme avant ed338.
# Les rochers reprennent leur hauteur, et le message de l'appui vivant est rétabli.
# Seul changement gardé : des patrouilles plus courtes, pour qu'il reste un passage
# sans se poser sur un lion. Les lions restent dangereux au sol.
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120])
    s=s.replace(a,b)

r("[3900,900,190,100],[5000,900,220,100]","[3900,660,190,340],[5000,650,220,350]")
r("FR=[[80,420],[1950,420],[2790,1000],[4050,900],[5170,900],[6330,420]]",
  "FR=[[80,420],[1950,420],[2790,1000],[4050,660],[5170,650],[6330,420]]")
r("[3965,840],[4030,840]","[3965,600],[4030,600]")
r("[5080,840],[5150,840]","[5080,590],[5150,590]")
r("[5110,820,1]","[5110,470,1]")
r("this.lion_(3440,3680,1000,3560);this.lion_(4350,4520,1000,4400);this.lion_(4640,4790,1000,4740);this.lion_(5440,5610,1000,5450);this.lion_(5760,5960,1000,5950);",
  "this.lion_(3540,3740,1000,3740);this.lion_(4240,4400,1000,4320);this.lion_(4780,4940,1000,4930);this.lion_(5440,5580,1000,5510);this.lion_(5760,5900,1000,5830);")
r("this.bloque('b',h.x>2700&&h.x<5000&&this.tombe_,30,'Un lion calmé, c’est moelleux. On peut rebondir dessus.',dt);",
  "this.une('mur',this.tombe_&&h.x>3780&&h.x<3900&&h.y>880&&this.lions[0].e!==2,()=>dit('Ce rocher est trop haut, même en sautant deux fois. Il faudrait un appui… vivant ?',5600));this.bloque('b',h.x>2700&&h.x<5000&&this.tombe_,30,'Un lion calmé, c’est moelleux. On peut rebondir dessus.',dt);")
