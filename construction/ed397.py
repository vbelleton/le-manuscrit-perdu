# Calmer l'image (demande de Jonathan, 2 janvier 2027, ticket #328) :
# « ça bouge trop l'image », « Ça donne un drôle d'effet pour les yeux ».
# Cause : caméra collée au héros sans zone morte (lissage 0,12/0,10),
# décor qui défile en permanence, image qui monte et redescend à chaque
# saut, cadrage serré sur téléphone (~430 px de monde en portrait).
# Correction : dézoom léger (diviseurs 432/430 -> 520/560, plus de décor
# visible), lissage caméra 0,06/0,04 et zone morte large, surtout
# verticale (160 x 220), pour que les petits sauts ne déplacent plus
# l'image. regarde() continue de gérer les textes au-dessus du héros,
# le menu et le boss : on ne touche ni à ses décalages ni à ses zooms.
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
r("const z=Phaser.Math.Clamp(Math.min((h-34)/432,w/430),.45,2.150);",
  "const z=Phaser.Math.Clamp(Math.min((h-34)/520,w/560),.45,2.150);")
JS = r"""
/* ---- image calme : caméra douce, zone morte, petits sauts sans bouger l'image ---- */
(()=>{setInterval(()=>{try{
 const c=window.partie?.cameras?.main;if(!c||!partie.h)return;
 const menu=!document.getElementById('titre')?.hidden;
 if(menu){if(c._calme){c.setDeadzone(0,0);c._calme=0}return}
 c.setLerp(.06,.04);c.setDeadzone(160,220);c._calme=1;
}catch{}},300)})();
"""
i = s.rindex('</script>')
s = s[:i] + JS + s[i:]
