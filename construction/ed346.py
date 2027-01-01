# ticket 295 (suite de la PR 238) : le serpent écrasé reste posé sur le sol, plus large et plus épais, le temps de bien le voir.
# Il s'enfonçait parce que son dessin 3D est placé d'après sa taille ; il garde maintenant la ligne du sol (o.sol_).
# S'il touche presque une marche, il glisse vers le milieu de son chemin pour ne pas passer derrière.
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)

r("function ecraser_serpent(sc,o,d=520){\n const sx=o.scaleX,sy=o.scaleY,y0=o.y,a0=o.alpha;",
  "function ecraser_serpent(sc,o,d=900){\n const sx=o.scaleX,sy=o.scaleY,y0=o.y,a0=o.alpha,x0=o.x,x1=o.b-o.a>120?Math.max(o.a+45,Math.min(o.b-45,x0)):x0;o.sol_=y0+19*Math.abs(sx)*3;o.saut_=0;")
r("const q=v.p,e=1-Math.pow(1-Math.min(1,q/.24),3),u=Math.max(0,Math.min(1,(q-.24)/.46)),reb=Math.abs(Math.sin(u*Math.PI*2))*(1-u),fade=q>.7?(q-.7)/.3:0;",
  "const q=v.p,e=1-Math.pow(1-Math.min(1,q/.12),3),u=Math.max(0,Math.min(1,(q-.42)/.4)),reb=Math.abs(Math.sin(u*Math.PI*2))*(1-u),fade=q>.84?(q-.84)/.16:0;o.x=x0+(x1-x0)*e;o.saut_=12*reb;o.fin_=1-fade;")
r("o.scaleX=sx*(1+.3*e+.05*reb);o.scaleY=sy*(1-.74*e+.22*reb);",
  "o.scaleX=sx*(1+.38*e);o.scaleY=sy*(1-.56*e+.2*reb);")
r("g.position.set(o.x,-(o.y+(o.originY>.8?0:(hu/2-4)*s)),0);g.scale.set(U*s,U*Math.abs(o.scaleY)*3,U*s);",
  "g.position.set(o.x,o.mort&&o.sol_?-(o.sol_-o.saut_):-(o.y+(o.originY>.8?0:(hu/2-4)*s)),0);g.scale.set(U*s,U*Math.abs(o.scaleY)*3*(o.fin_??1),U*s);")
