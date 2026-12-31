# ticket 157 : ne jamais couper une phrase juste après les deux-points ou un point-virgule
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)

# « Gâchette R1 : » ne doit pas terminer un morceau : le morceau suivant est recollé,
# même si l’ensemble dépasse la longueur habituelle, jusqu’à 130 signes pour rester lisible sur un téléphone.
r("if(P.length&&(n>0||(P.at(-1)+' '+m).length<=95))P[P.length-1]+=' '+m;else P.push(m);n+=o",
  "if(P.length&&(n>0||/[:;]$/.test(P.at(-1))&&(P.at(-1)+' '+m).length<=130||(P.at(-1)+' '+m).length<=95))P[P.length-1]+=' '+m;else P.push(m);n+=o")
