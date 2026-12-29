# tactile : un doigt resté posé commande encore après une félicitation ou un retour dans le jeu ; aucun doigt « fantôme » si le téléphone oublie de dire qu'il s'est levé
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
r("window.releve_=()=>{T.zv=0;montre()};","window.releve_=()=>{T.zv=0;montre()};window.doigts_=montre;for(const n of['touchend','touchcancel'])addEventListener(n,e=>{const q=performance.now();if(!e.touches.length&&doigts.size)setTimeout(()=>{if(der_<q&&doigts.size){doigts.clear();montre()}},60)});")
r("prend=e=>{if(!window.partie?.h","prend=e=>{if(e.pointerType==='touch')der_=performance.now();if(!window.partie?.h")
r(",doigts=new Map(),montre=",",doigts=new Map(),montre=")
r("{const B=k=>document.querySelector('#tact [data-k='+k+']'),","{let der_=0;const B=k=>document.querySelector('#tact [data-k='+k+']'),")
r("const relache=()=>{for(const k in T)T[k]=0;","const relache=()=>{for(const k in T)T[k]=0;window.doigts_?.();")
