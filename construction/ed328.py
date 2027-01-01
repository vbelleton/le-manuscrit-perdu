# ticket 205, deuxième essai souris : le clic sur un mot doit le frapper,
# consignes souris, Parler, confirmation de l'intro, barre du bas moins opaque.
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
# le clic vise le mot dans le monde, avec la taille réelle du parchemin
r("touche_(px,py){if(this.busy||this.ko>this.time.now)return 0;const R=$('jeu').getBoundingClientRect(),q=this.cameras.main.getWorldPoint(px-R.left,py-R.top),h=this.h;",
  "touche_(px,py){if(this.busy||this.ko>this.time.now)return 0;const C=this.game.canvas,R=C.getBoundingClientRect(),q=this.cameras.main.getWorldPoint((px-R.left)*C.width/R.width,(py-R.top)*C.height/R.height),h=this.h;")
r("if(!b.active||b.fait||Math.abs(q.x-b.x)>62||Math.abs(q.y-b.y)>44)continue;",
  "if(!b.active||b.fait||Math.abs(q.x-b.x)>78||Math.abs(q.y-b.y)>58)continue;")
# sous le mot, on s'arrête et on saute même si la course est encore rapide
r("if(Math.abs(dx)<11&&Math.abs(v)<40){if(this.auSol_()){this.vers_=0;if(V.b&&V.g.attend<=t){T.sj=1;this.tenuM_=t+300}}return 0}",
  "if(Math.abs(dx)<36){h.body.setVelocityX(0);if(this.auSol_()){this.vers_=0;if(V.b&&V.g.attend<=t){T.sj=1;this.tenuM_=t+300}}return 0}")
r("t-V.t>4500","t-V.t>7000")
# un clic sur Parler parle même si le camarade vient de bouger
r("!tard&&(+e.va_||0)>.02||Math.abs(e.x-h.x)>=(tard?190:110)",
  "!tard&&$('parle').hidden&&(+e.va_||0)>.02||Math.abs(e.x-h.x)>=(tard||!$('parle').hidden?190:110)")
# la bulle écrite s'affiche même quand la voix lit la phrase
r("if(e.qui!=null&&!muet&&!soustitres.on&&voix.vol>.02&&voix.a_(e.t,e.qui)){$('dit').classList.add('off');const c=e.de?.()||(bavarde.dern?.t===e.t?bavarde.dern.e:0);if(c)parlant.montre(window.partie,c)}else if(e.montre)e.montre();",
  "if(e.montre)e.montre();if(e.qui!=null&&!muet&&!soustitres.on&&voix.vol>.02&&voix.a_(e.t,e.qui)){$('dit').classList.add('off');const c=e.de?.()||(bavarde.dern?.t===e.t?bavarde.dern.e:0);if(c)parlant.montre(window.partie,c)}else if(!e.montre){$('dit').textContent=insec(e.t);place_dit(1);const im=e.im&&dessin(e.im,'dessin petit');if(im)$('dit').prepend(im);$('dit').classList.remove('off')}")
r("else{$('dit').textContent=insec(e.t);place_dit(1);const im=e.im&&dessin(e.im,'dessin petit');if(im)$('dit').prepend(im);$('dit').classList.remove('off')}",
  "")
# consignes
r("b.n?'Un mot trouvé reste ouvert. Cherche le deuxième.':'Deux mots manquent. Frappe-les dans l’ordre du verset.'",
  "b.n?'Un mot trouvé reste ouvert. Cherche le deuxième.':matchMedia('(pointer:fine)').matches&&!manette.active()?'Deux mots manquent. Clique-les dans l’ordre du verset.':'Deux mots manquent. Frappe-les dans l’ordre du verset.'")
r("return'À toi : frappe le bon mot.'}",
  "return matchMedia('(pointer:fine)').matches&&!manette.active()?'À toi : clique le bon mot.':'À toi : frappe le bon mot.'}")
r("if(x<1850)return[2,'Baisse-toi et avance sous le rocher.'];",
  "if(x<1850)return[2,matchMedia('(pointer:fine)').matches&&!manette.active()?'Clique ▼ : il reste baissé. Avance avec ▶. Clique encore ▼ pour te relever.':'Baisse-toi et avance sous le rocher.'];")
r("if(x<2990&&vif(2600))return[2,'Un serpent ! Baisse-toi en courant : tu glisses et tu le renverses. Ou saute dessus.'];",
  "if(x<2990&&vif(2600))return[2,matchMedia('(pointer:fine)').matches&&!manette.active()?'Un serpent ! Clique ▼, avance avec ▶ : tu glisses. Ou saute dessus.':'Un serpent ! Baisse-toi en courant : tu glisses et tu le renverses. Ou saute dessus.'];")
r("m==='d'?['Parler']:m==='m'?[].concat(manette.nomme('e')):['Parler',clavier.nomAction('e')]",
  "m==='d'?['Parler']:m==='m'?[].concat(manette.nomme('e')):['Clique','Parler',clavier.nomAction('e')]")
# Passer l'intro : la confirmation reste 10 secondes, et le dit
r("tout_=performance.now()+3500;$('introp').textContent='Tout passer ? Appuie encore';setTimeout(()=>{if(!fini&&performance.now()>=tout_)$('introp').textContent=tout},3600)",
  "tout_=performance.now()+10000;$('introp').textContent='Clique encore pour tout passer';setTimeout(()=>{if(!fini&&performance.now()>=tout_)$('introp').textContent=tout},10200)")
# barre du bas : plus transparente quand le héros ou le sol passent derrière
r("</style>","""@media(pointer:fine){#tact.derriere button{opacity:.38}#tact button{transition:opacity .2s}}
</style>""")
r("this.m?.maj(t,dt);",
  "this.m?.maj(t,dt);if(matchMedia('(pointer:fine)').matches){const c=this.cameras.main,R=this.game.canvas.getBoundingClientRect(),fy=R.top+(Math.max(h.body.bottom,1000)-c.worldView.y)/c.worldView.height*R.height,tb=$('tact').getBoundingClientRect();$('tact').classList.toggle('derriere',fy>tb.top-8)}")
