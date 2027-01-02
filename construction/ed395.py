# Demande de Jonathan (2 janvier 2027, sans ticket) : supprimer la fenêtre
# « Maintenant, éloigne-toi sans répondre » et toutes les fenêtres du même
# genre dans ce niveau, celles qui s'affichent sans que le joueur clique.
# Ce niveau est le tutoriel du rêve (scène tuto, ed202) : ses consignes
# automatiques du bas (#consigne) ne s'affichent plus du tout.
# consigne_() reste appelée : elle ouvre la porte d0 et remplit la sphère,
# la progression et les voix ne changent pas ; seul l'affichage disparaît.
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
r("const c=$('consigne'),k=this.consigne_(),l=typeof k==='string'?[]:Array.isArray(k[0])?k[0]:commandes_.liste()[k[0]][1],q=l.join()+k;if(c.hidden)c.hidden=false;if(c.cle_!==q){c.cle_=q;c.replaceChildren(...(l.length?[...touche_c(...l),' ']:[]),typeof k==='string'?k:k[1])}",
  "this.consigne_();$('consigne').hidden=true")
