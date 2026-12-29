# la course ne continue seule qu'après un appui long (1,3 s) : la flèche devient alors un carré ; un appui court avance seulement tant que le pouce est posé
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
r("if(b&&!souris)brefs.add(e.pointerId);","if(b&&!souris)long_(e.pointerId);")
r("course_.arrets++;brefs.delete(e.pointerId);","course_.arrets++;verrou=0;")
r("doigts.set(id,k);montre()},260);return}","doigts.set(id,k);long_(id);montre()},260);return}")
r(" brefs=new Set(),finGarde="," long_=id=>{verrou=0;clearTimeout(att_);att_=setTimeout(()=>{const k=doigts.get(id);if(k!=='g'&&k!=='d')return;verrou=id;son(740,.09,'triangle',.07,1.3);montre()},1300)},finGarde=")
r("let arret=0;const B=k=>","let arret=0,verrou=0,att_=0;const B=k=>")
r("const bref=brefs.delete(e.pointerId)&&performance.now()-nes.get(e.pointerId)<230;","const bref=verrou===e.pointerId;if(bref)verrou=0;")
r("const n=sens(e);if(n!==k){doigts.set(e.pointerId,n);montre()}},\n lache","const n=sens(e);if(n!==k){doigts.set(e.pointerId,n);if(e.target?.closest?.('#tact button'))long_(e.pointerId);montre()}},\n lache")
r("const q=doigts.get('garde')===k;","const q=doigts.get('garde')===k||verrou&&doigts.get(verrou)===k;")
r("d?'Un toucher : il court seul. Un autre : il s’arrête':''","d?'Appui long : il continue seul. Un toucher : il s’arrête':''")
r("return T.d&&document.querySelector('#tact .seul')?[['■'],'Il court tout seul ! Touche encore pour l’arrêter.']:[['▶'],'Touche une fois, sans rester appuyé.']","return document.querySelector('#tact .seul')?[['■'],'Lâche : il court tout seul ! Touche encore pour l’arrêter.']:[['▶'],'Garde le pouce appuyé un moment.']")
r("return'Bravo ! Tu peux aussi garder le pouce appuyé.'","return'Bravo ! Un appui court le fait avancer d’un pas.'")
