# ticket 128 : le compteur d'étoiles (#pts, dans le HUD) ne doit pas ressembler
# à une touche de clavier ni à un bouton de manette. Les touches du jeu sont
# des cases claires à bordure épaisse et bord bas renforcé (kbd.t, ed138 ;
# #rappel kbd / #clav kbd, ed121/ed174) ; le compteur, lui, est une collecte :
# étoile dorée bien visible et nombre à côté, sans case, sans fond de touche,
# sans ombre de touche. CSS seulement, aucun comportement touché : le contenu
# reste etoile('#ffd34d') + nombre (+ « +n » éphémère) posé par tresor.montre()
# (ed84), avec son aria-label « n étoiles ».
r("</style>","""#hud #pts{display:flex;align-items:center;gap:6px;background:none;border:none;box-shadow:none;padding:0 4px;color:#fff6e0;font-weight:800;cursor:default}
#hud #pts svg{width:30px;height:30px;flex:none;filter:drop-shadow(0 2px 6px #ffd34d88)}
#hud #pts .pl{color:#ffd34d;font-size:.85em}
@media(max-width:480px){#hud #pts svg{width:25px;height:25px}}
</style>""")
