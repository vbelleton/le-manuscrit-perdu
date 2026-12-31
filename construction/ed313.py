# ticket #220 : les élèves du niveau 1 se baissent sous une plateforme basse (e.bas) au lieu de la traverser ; pose écrasée à s = 0.85, origine au centre, pieds maintenus au sol
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
# 1) détection : plafond bas au-dessus de la trajectoire de l'élève, ou héros accroupi à proximité
r("const s0=haut_(e.x);if(!e.vol){",
  "const s0=haut_(e.x);const plafond_=(x,y)=>{for(const[X,Y,L,H]of JS)if(Y+H<y-8&&Y+H>y-68&&x>X-14&&x<X+L+14)return 1;return 0};e.bas=!!(plafond_(e.x+20,e.pied)||(Math.abs(h.x-e.x)<90&&h.body.height<60&&plafond_(h.x,e.pied)));if(!e.vol){")
# 2) rendu : échelle 0.85 quand e.bas, origine au centre (inchangée), décalage vertical H*(1-s)/2 pour garder les pieds au sol
r("e.regarde=e.va_?0:Math.max(-.5,Math.min(.5,eh<0?.25:-.35));e.play((e.va_>.02?'court':'repos')+(e.n+1),true)});",
  "e.regarde=e.va_?0:Math.max(-.5,Math.min(.5,eh<0?.25:-.35));e.play((e.va_>.02?'court':'repos')+(e.n+1),true);const bs_=e.z0/(A3?3:1),ks_=e.bas?.85:1;e.setScale(bs_*ks_);e.y+=e.height*bs_*(1-ks_)/2});")
