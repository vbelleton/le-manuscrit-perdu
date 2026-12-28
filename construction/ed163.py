# demande de Jonathan (28/12, capture de l'écran titre 2.19.2) : les boutons du menu de
# démarrage doivent être mieux agencés, propre, propre — tous, y compris la roue des
# réglages et le plein écran. Une seule grille régulière, alignements et espacements
# identiques partout : Commencer / Reprendre en principaux, Niveaux / Personnages /
# Psaumes en secondaires, roue + plein écran en paire assortie en haut à droite,
# et les boutons des réglages (Parties, avis, Partager, plein écran, Retour) sur la
# même grille. CSS seulement, aucun bouton ni comportement ne change.
r("</style>", """/* ---- menu de démarrage : grille régulière, tout aligné (ed163) */
#titre{justify-items:center}
#titre>div{width:min(660px,100%);margin-inline:auto}
#titre>div>.choix{display:grid;grid-template-columns:repeat(6,1fr);gap:10px;width:100%;margin:0}
#titre>div>.choix>button{display:flex;align-items:center;justify-content:center;text-align:center;min-height:52px;padding:10px 12px;border-radius:14px;line-height:1.15}
#jouer{grid-column:1/4;font-size:20px}
#suite{grid-column:4/7;font-size:19px;font-weight:700;background:#3a2f68e6!important;border:2px solid #b98d4e;color:#fff4dc}
#titre>div>.choix:has(>#suite[hidden])>#jouer{grid-column:1/7}
#niveaux{grid-column:1/3}
#persos{grid-column:3/5}
#mespsaumes{grid-column:5/7}
#niveaux,#persos,#mespsaumes{min-height:48px;font-size:17px;border:2px solid #fff4dc33}
#reglb,#ecran0{width:52px;height:52px;top:max(14px,env(safe-area-inset-top));border-radius:14px;border:2px solid #fff4dc33;background:#2b2150e6;box-shadow:0 4px 14px #0006}
#ecran0{right:max(14px,env(safe-area-inset-right))}
#reglb{right:calc(max(14px,env(safe-area-inset-right)) + 62px)}
#titre.regl #plus{display:grid;gap:14px;justify-items:stretch;width:min(660px,100%)}
#plus>.choix{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:0}
#plus>.choix>button{display:flex;align-items:center;justify-content:center;text-align:center;min-height:48px;padding:10px 12px;border-radius:14px;border:2px solid #fff4dc33;background:#2b2150e6!important}
#reglr{justify-self:stretch;min-height:52px;border-radius:14px}
@media(max-width:640px){
 #titre>div>.choix{gap:8px}
 #titre>div>.choix>button{min-height:50px;padding:8px 6px}
 #jouer{font-size:17px}
 #suite{font-size:16px}
 #niveaux,#persos,#mespsaumes{min-height:46px;font-size:15px}
 #reglb,#ecran0{width:48px;height:48px;border-radius:12px}
 #reglb{right:calc(max(14px,env(safe-area-inset-right)) + 58px)}
 #plus>.choix{gap:8px}
}
@media(max-height:460px){
 #titre>div>.choix>button{min-height:44px;padding:6px 10px}
 #niveaux,#persos,#mespsaumes{min-height:42px}
}
</style>""")
