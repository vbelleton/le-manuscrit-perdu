# ticket 152 : sur téléphone, le texte qui devait se replier en bas de l'écran cachait le jeu,
# notamment les serpents qu'on doit sauter. Cause : #dit.bas restait ancré en bas (bottom:14px)
# même quand un texte du décor occupait déjà le haut. Sur un écran tactile, le repli reste maintenant
# en haut, sous le bandeau du jeu, comme les autres phrases : la zone de saut reste dégagée.
r("</style>", """@media(pointer:coarse){
body #dit.bas{top:calc(var(--haut,0px) + 66px);bottom:auto;width:max-content;max-width:min(440px,calc(100% - 24px));transform:translateX(-50%)}
body:has(#chrono:not([hidden])) #dit.bas{top:calc(var(--haut,0px) + 102px)}
body:has(#lecon:not([hidden])) #dit.bas{top:calc(var(--haut,0px) + 168px)}
.combat #dit.bas{top:160px}
}
</style>""")
