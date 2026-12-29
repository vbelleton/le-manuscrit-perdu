# iPhone : quand le téléphone annule un appui sur une flèche (touchcancel), le lever du pouce n'est plus signalé. Le héros continue donc jusqu'au toucher suivant sur une flèche, jusqu'à une fenêtre ou 10 s sans toucher ; jamais arrêté dans un saut ni devant un trou (refusé : élan coupé).
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
r("if(k==='g'||k==='d')k=sens(e);e.preventDefault();","if(k==='g'||k==='d'){k=sens(e);doigts.delete('garde')}else if(doigts.has('garde'))garde.t=performance.now();e.preventDefault();")
r("if(!doigts.delete(e.pointerId))return;if(k==='z'","if(!doigts.delete(e.pointerId))return;if(TOUCHE&&e.type==='pointercancel'&&(k==='g'||k==='d')&&![...doigts.values()].some(x=>x==='g'||x==='d'))garde(k);if(k==='z'")
r(" suit=e=>{const k=doigts.get(e.pointerId);",""" finGarde=()=>{if(doigts.delete('garde'))montre()},
 garde=k=>{doigts.set('garde',k);const p=window.partie;garde.t=performance.now();const tour=()=>{if(!doigts.has('garde'))return;if(window.partie!==p||p.busy||!$('titre').hidden||!$('pan').hidden||!$('intro').hidden||performance.now()-garde.t>10000&&(window.partie?.h?.body?.blocked.down||performance.now()-garde.t>13000))return finGarde();requestAnimationFrame(tour)};requestAnimationFrame(tour)},
 suit=e=>{const k=doigts.get(e.pointerId);""")
r("if(typeof id==='string'&&![...e.touches]","if(typeof id==='string'&&id!=='garde'&&![...e.touches]")
r("doigts.keys()])if(typeof id!=='string')doigts.delete(id)","doigts.keys()])if(typeof id!=='string'||id==='garde')doigts.delete(id)")
