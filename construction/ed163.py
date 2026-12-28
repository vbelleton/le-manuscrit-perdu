# demande 70 : écran titre et réglages en grille régulière, mêmes largeurs, hauteurs et écarts
r("</style>","""#titre div:has(>#jouer){width:min(660px,100%)}
#titre>div>.choix:has(>#jouer),#plus>.choix{display:grid;grid-template-columns:repeat(6,1fr);gap:10px;width:100%}
#titre.regl .version{display:none}
#titre .choix>button{text-align:center;border-radius:14px;line-height:1.15}
#titre>div>.choix>button{min-height:52px;padding:8px 10px}
#jouer{grid-column:span 3}#suite{grid-column:span 3;font-weight:700;border:2px solid #b98d4e}
.choix:has(>#suite[hidden])>#jouer{grid-column:1/-1}
#niveaux,#persos,#mespsaumes{grid-column:span 2}
#titre .choix>:is(#niveaux,#persos,#mespsaumes),#plus>.choix>button{border:2px solid #fff4dc33}
#titre.regl #plus{justify-items:stretch;width:min(660px,100%)}
#plus>.choix>button{grid-column:span 3;min-height:48px;padding:8px 10px}#plus>.choix>button:last-child:nth-child(odd){grid-column:1/-1}
#titre #reglb,#ecran0{width:50px;height:50px;min-height:50px!important;border-radius:14px;border:2px solid #fff4dc33;background:#2b2150e6;box-shadow:0 4px 14px #0006}
#reglb{right:calc(max(12px,env(safe-area-inset-right)) + 60px)}
@media(max-width:640px){#titre .choix{gap:8px!important}#titre>div>.choix>button{padding:8px 4px}#titre #jouer{font-size:18px}#titre #suite{font-size:16px}#titre .choix>:is(#niveaux,#persos,#mespsaumes){font-size:15px}}
@media(max-height:460px){#titre>div>.choix>button{min-height:44px}}
</style>""")
