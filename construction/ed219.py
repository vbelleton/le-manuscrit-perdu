# téléphone : les fenêtres sont centrées avec leurs deux bâtons entiers ; l'accueil ne parle plus du clavier
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
r("#aide.neuf{background:#ffd34d;","@media(max-width:1060px){#pan .rl{width:100%;max-width:1000px}.parch#pan,#pan.parch{overflow-x:hidden}#pan .baton{margin:0 -6px}#pan .baton::before{left:-9px}#pan .baton::after{right:-9px}}@media(max-height:460px){#gagne{left:56%!important}}#aide.neuf{background:#ffd34d;")
r("aucune:'Manette non détectée : appuie sur un de ses boutons pour la connecter. Gauche","aucune:matchMedia('(hover:none) and (pointer:coarse)').matches?'Tu as une manette ? Appuie sur un de ses boutons pour la connecter.':'Manette non détectée : appuie sur un de ses boutons pour la connecter. Gauche")
