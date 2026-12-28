# ticket 79 : dans les réglages, les touches courir / se baisser / sauter prennent
# l'apparence des autres éléments de la page (cartes d'ed163 : même fond violet,
# même bordure, même rayon, même hauteur, même grille de 6 colonnes et mêmes écarts)
# au lieu de trois lignes de texte libre sans fond. Libellés et fonctionnement inchangés ;
# sur écran tactile la liste reste masquée comme avant (pointer:coarse).
r("</style>","""#plus #clav{margin:0;width:100%;grid-template-columns:repeat(6,1fr);gap:10px;font-size:16px}
#plus #clav li{grid-column:span 2;min-height:48px;display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:5px;text-align:center;background:#2b2150e6;border:2px solid #fff4dc33;border-radius:14px;padding:8px 10px;line-height:1.15}
#plus #clav kbd{border-radius:8px}
@media(max-width:640px){#plus #clav{gap:8px}#plus #clav li{grid-column:span 3;padding:8px 4px}#plus #clav li:last-child{grid-column:1/-1}}
</style>""")
