# ticket 284 : le boss de fin tient entier dans l'écran, sans perdre son entrée impressionnante.
# La silhouette reste sombre et haute, les yeux s'éteignent un par un, l'apparition reste lente, avec le tremblement et le souffle.
# La caméra cadre ensemble le héros, les trois mots et le boss, sur ordinateur comme sur téléphone.
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
r("B.t=this.add.text(7060,434,'',{...MOTS,fontSize:'18px',wordWrap:{width:640}}).setOrigin(.5).setDepth(22);",
  "B.t=this.add.text(7095,434,'',{...MOTS,fontSize:'18px',wordWrap:{width:420}}).setOrigin(.5,1).setDepth(22);B.t.prise_=1;")
# en portrait, le boss se rapproche un peu des mots : tout tient dans l'écran sans rapetisser le texte
r("const X=B.x+B.dx,p=Math.sin(t*.0011)*10;","const X=this.bossX_(B)+B.dx,p=Math.sin(t*.0011)*8;")
r("B.f.forEach((f,i)=>{const z=i/31,l=z>.72?40:112*(1-z)+30,a=t*.0008*(i%2?1:-1)+i*2.4;f.setPosition(X+Math.cos(a)*l*(2-B.k)-(z>.72?30:z*18),660-z*330+Math.sin(a*1.3)*10+p*z).setScale((z>.72?.95:1.34-z*.46)*(2-B.k)).setRotation(a).setAlpha(B.k*.94)});",
  "B.f.forEach((f,i)=>{const z=i/31,l=z>.72?30:74*(1-z)+22,a=t*.0008*(i%2?1:-1)+i*2.4;f.setPosition(X+Math.cos(a)*l*(2-B.k)-(z>.72?16:z*10),656-z*226+Math.sin(a*1.3)*8+p*z).setScale((z>.72?.78:1.06-z*.3)*(2-B.k)).setRotation(a).setAlpha(B.k*.94)});")
r("B.e.forEach((e,i)=>e.setPosition(X-36-[0,-36,32][i],392+[0,78,124][i]+p).setScale([2.05,1.15,.95][i]*(1+.05*Math.sin(t*.0021+i*1.7))).setAlpha(i<B.vie?B.k*(Math.sin(t*.0011+i*2)>.985?.12:.98):0))",
  "B.e.forEach((e,i)=>e.setPosition(X-26-[0,-30,26][i],428+[0,66,112][i]+p).setScale([1.9,1.12,.94][i]*(1+.05*Math.sin(t*.0021+i*1.7))).setAlpha(i<B.vie?B.k*(Math.sin(t*.0011+i*2)>.985?.12:.98):0))")
r("regarde(){const h=this.h,c=this.cameras.main,",
  "regarde(){if(this.bossU&&this.bossU.la&&!this.bossU.fini)return;const h=this.h,c=this.cameras.main,")
# Le cadre du combat : le héros, les trois mots (x 6893 à 7297) et le boss entier, sous le bandeau.
# Le verset se pose au-dessus des mots, à gauche du boss ; en portrait, au-dessus du boss.
r("majBoss(t,dt){const B=this.bossU,c=this.cameras.main;if(!B)return;c.followOffset.x+=((B.la&&!B.fini?-Math.min(170,c.worldView.width*.17):0)-c.followOffset.x)*Math.min(1,dt/500);",
  """bossDebout_(){return this.scale.height>this.scale.width},
 bossX_(B){return B.x-(this.bossDebout_()?50:0)},
 cadreBoss(B,dt){const c=this.cameras.main,h=this.h,W=this.scale.width,H=this.scale.height;
  if(!B.la)return;
  if(B.fini){if(!B.rendu){B.rendu=1;this.zf=c.zoom/this.zb}c.followOffset.x*=B.k>0?Math.exp(-dt/350):0;return}
  const debout=this.bossDebout_(),X=this.bossX_(B),hud=$('hud').getBoundingClientRect().bottom-this.game.canvas.getBoundingClientRect().top,
   pieds=debout?.62:.8,g=Math.min(6893,h.x-50);let d=X+(debout?100:140),haut=370;
  for(const o of[...B.f,...B.e]){if(!o.active||o.alpha<.04)continue;const b=o.getBounds();d=Math.max(d,b.right+16);haut=Math.min(haut,b.y)}
  const but=Math.max(.42,Math.min(this.zb,W/(d-g),(pieds*H-hud-6)/(670-haut)));
  B.z=B.z?B.z+(but-B.z)*(1-Math.exp(-dt/300)):c.zoom;if(Math.abs(but-B.z)<.002)B.z=but;const z=B.z;
  c.setZoom(z);this.zf=z/this.zb;this.ciel.setDisplaySize(W/z+4,H/z+4).setPosition(W/2-W/z/2-2,H/2-H/z/2-2);
  const cx=Math.min((g+d)/2,7700-W/z/2),cy=670-(pieds-.5)*H/z;c.followOffset.set(h.x-cx,h.y-cy);
  const T_=B.t,cle=[T_.text,W,H,but.toFixed(2)].join('|');if(T_.text&&B.cle!==cle){B.cle=cle;
   const x0=cx-W/but/2+14/but,y0=670-(pieds*H-hud-8)/but,tx=debout?cx:7095,bas=debout?haut-6:482,l=debout?Math.min(560,W/but-28/but):2*Math.min(7095-x0,X-98-7095);
   let f=Math.min(30,(debout?19:W<900?17:24)/but);for(;;f-=.5){T_.setFontSize(f);T_.setWordWrapWidth(l-26);if(T_.height<=bas-y0&&T_.width<=l||f*but<=13)break}
   T_.setPosition(tx,bas)}},
 majBoss(t,dt){const B=this.bossU,c=this.cameras.main;if(!B)return;this.cadreBoss(B,dt);""".replace('},\n','}\n'))
