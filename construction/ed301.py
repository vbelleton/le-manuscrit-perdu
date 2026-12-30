# 2.36.0 : psaumes étape 1 (#158) — bibliothèque et rouleaux cachés, sans audio
import json
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
_B=json.load(open('/tmp/w/biblio-lsg.json'))['psaumes']
r("/* ------------------------------------------------------------------ instruments de musique","const BIBLIO_LSG="+json.dumps(_B,ensure_ascii=False)+";\n"+open('/tmp/w/rouleaux.js').read()+"/* ------------------------------------------------------------------ instruments de musique")
r("instru.pose(this);","instru.pose(this);rouleaux.pose(this);",4)
r('<button id="mespsaumes" style="background:#fff4dc26">Psaumes</button>','<button id="mespsaumes" style="background:#fff4dc26">Psaumes</button><button id="biblio" style="background:#fff4dc26">Bibliothèque</button>')
r("$('mespsaumes').onclick=","$('biblio').onclick=()=>{if(!window.partie?.h)return;$('biblio').blur();rouleaux.ouvre()};$('mespsaumes').onclick=")
r("#niveaux,#persos,#mespsaumes{grid-column:span 2}","#niveaux,#persos,#mespsaumes{grid-column:span 2}#biblio{grid-column:1/-1}")
r("#titre .choix>:is(#niveaux,#persos,#mespsaumes)","#titre .choix>:is(#niveaux,#persos,#mespsaumes,#biblio)",2)
r("'psaumes','lieuxvus'","'psaumes','rouleaux','lieuxvus'")
r("psa:[...psautier.vus],","psa:[...psautier.vus],rl:[...rouleaux.vus],")
r("psautier.charge(o.psa);","psautier.charge(o.psa);rouleaux.charge(o.rl);")
r("bt('Mes psaumes',()=>psautier.ouvre(ret));","bt('Mes psaumes',()=>psautier.ouvre(ret));bt('Bibliothèque',()=>rouleaux.ouvre(ret));")
r("{const mp=el('button','Mes psaumes');mp.onclick=()=>fermer(()=>psautier.ouvre(()=>partie.va()));d.append(mp)}","{const mp=el('button','Mes psaumes');mp.onclick=()=>fermer(()=>psautier.ouvre(()=>partie.va()));d.append(mp)}{const bb=el('button','Bibliothèque');bb.onclick=()=>fermer(()=>rouleaux.ouvre(()=>partie.va()));d.append(bb)}")
r("this.une('m',h.x>4690&&h.x<5000,()=>voix.lit([V.mieux]));","this.une('m',h.x>4690&&h.x<5000,()=>{voix.lit([V.mieux]);rouleaux.gagne(84)});")
r(".psautier button.entier{box-shadow:inset 0 0 0 3px #ffb52e}",".psautier button.entier{box-shadow:inset 0 0 0 3px #ffb52e}.psautier button.scelle{background:#c9b48a}")
