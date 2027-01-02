# parchemin ouvert : la musique du lieu se tait pour qu'on entende la lyre, puis revient à la fermeture (choix de Victor, 01/01/2027)
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
# seule exception : le court aperçu quand on règle le volume dans Pause
r("libre_(){return!instru.on&&","libre_(){return($('pan').hidden||!$('titre').hidden||Date.now()<(this.apercu_||0))&&!instru.on&&")
r("$('pan').hidden=false;musique.sourdine(1);","$('pan').hidden=false;if(!musique.libre_())musique.arrete();musique.sourdine(1);")
# la harpe d'ambiance du Temple revient toutes les quelques secondes : elle ne joue que si aucune musique ne joue
r("this.at[e]=ac.currentTime+a+Math.random()*(b-a);this.B[e]","this.at[e]=ac.currentTime+a+Math.random()*(b-a);if((e==='lyre'||e==='harpe')&&(musique.on||instru.on||instru.lit_||performance.now()<(musique.reserve_||0)))continue;this.B[e]")
