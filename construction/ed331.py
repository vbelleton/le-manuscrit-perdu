# ticket 283 : au boss de fin, l'ordre des trois questions change à chaque combat.
# Les trois mots proposés étaient déjà mélangés (menteur.melange) ; ici ce sont les questions elles-mêmes
# qui sont tirées dans un ordre aléatoire, une seule fois par combat. Chaque question garde sa manche,
# ses mots et son verset, et les trois restent posées une fois chacune.
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
r(" mancheBoss(){const M=[{f:'marchand',vrai:'berger',autre:'roi',v:V.berger},{f:'soldats',vrai:'anges',autre:'prêtres',v:V.anges},{f:'nuages',vrai:'montagnes',autre:'étoiles',v:V.yeux}][this.bossU.manche];",
  " mancheBoss(){const B_=this.bossU;if(!B_.mel){const q=[{f:'marchand',vrai:'berger',autre:'roi',v:V.berger},{f:'soldats',vrai:'anges',autre:'prêtres',v:V.anges},{f:'nuages',vrai:'montagnes',autre:'étoiles',v:V.yeux}];for(let i=q.length-1;i>0;i--){const j=Math.random()*(i+1)|0;[q[i],q[j]]=[q[j],q[i]]}B_.mel=q}const M=B_.mel[B_.manche];")
