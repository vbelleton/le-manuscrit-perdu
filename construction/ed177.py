# ticket 86 : pendant l'apprentissage des touches au début de Jérusalem, le bandeau
# de la leçon (#lecon, ed138, top:84px centré) et les phrases (#dit, remontées en haut
# par ed164, top:66px centré) se recouvrent ; le bouton « Parler » (#parle, top:116px)
# est dans la même zone. place_dit() ne teste que les textes Phaser du décor, jamais
# #lecon : le recouvrement n'est donc pas évité, et ed172 (ticket 78) le rendra plus
# fréquent en gardant les phrases en haut. Ici, quand la leçon est visible, les phrases
# et les boutons descendent sous son bandeau ; rien d'autre ne change.
r("</style>","""body:has(#lecon:not([hidden])) #dit:not(.bas){top:calc(var(--haut,0px) + 168px)}
body:has(#lecon:not([hidden])) :is(#parle,#libere){top:168px}
@media(max-width:520px){#lecon{top:76px;font-size:17px;padding:8px 14px}#lecon kbd.t{font-size:19px}}
</style>""")
