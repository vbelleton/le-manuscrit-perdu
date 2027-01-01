# reprise du boss : après la victoire, revenir au menu puis reprendre le niveau 11 sans recharger la page
# laissait l'ancien boss vaincu en mémoire. La scène du Temple est réutilisée : on remet donc le boss à zéro à chaque entrée.
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
r("create(){this.n=8;Object.assign(this,{purge:0,marche:0,orch:[],fini_:0});",
  "create(){this.n=8;Object.assign(this,{purge:0,marche:0,orch:[],fini_:0,bossU:null,bossG:null,_zboss:0});")
