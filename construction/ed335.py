# ticket 284 : le boss de fin tient entier dans l'écran, sans perdre son entrée impressionnante.
# La silhouette reste grande, les yeux s'éteignent un par un, l'apparition reste lente, avec le tremblement et le souffle.
# La fumée descend sous le bandeau et s'éclaircit pour laisser voir le héros. Le verset se pose à gauche de la vue.
# La caméra garde le héros et décale le regard vers le boss, sans se battre avec le cadrage habituel.
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
r("B.t=this.add.text(7060,434,'',{...MOTS,fontSize:'18px',wordWrap:{width:640}}).setOrigin(.5).setDepth(22);",
  "B.t=this.add.text(7060,434,'',{...MOTS,fontSize:'15px',wordWrap:{width:240},align:'center'}).setOrigin(.5).setDepth(22);")
r("B.f.forEach((f,i)=>{const z=i/31,l=z>.72?40:112*(1-z)+30,a=t*.0008*(i%2?1:-1)+i*2.4;f.setPosition(X+Math.cos(a)*l*(2-B.k)-(z>.72?30:z*18),660-z*330+Math.sin(a*1.3)*10+p*z).setScale((z>.72?.95:1.34-z*.46)*(2-B.k)).setRotation(a).setAlpha(B.k*.94)});",
  "B.f.forEach((f,i)=>{const z=i/31,l=z>.72?22:58*(1-z)+16,a=t*.0008*(i%2?1:-1)+i*2.4;f.setPosition(X+Math.cos(a)*l*(1.18-.18*B.k)-(z>.72?8:z*6),656-z*188+Math.sin(a*1.3)*7+p*z).setScale((z>.72?.62:.88-z*.24)*(1.12-.12*B.k)).setRotation(a).setAlpha(B.k*.52)});")
r("B.e.forEach((e,i)=>e.setPosition(X-36-[0,-36,32][i],392+[0,78,124][i]+p).setScale([2.05,1.15,.95][i]*(1+.05*Math.sin(t*.0021+i*1.7))).setAlpha(i<B.vie?B.k*(Math.sin(t*.0011+i*2)>.985?.12:.98):0))",
  "B.e.forEach((e,i)=>e.setPosition(X-26-[0,-28,24][i],456+[0,58,102][i]+p).setScale([1.68,1,.84][i]*(1+.05*Math.sin(t*.0021+i*1.7))).setAlpha(i<B.vie?B.k*(Math.sin(t*.0011+i*2)>.985?.12:.98):0));this.cadreBoss(B)")
r("regarde(){const h=this.h,c=this.cameras.main,",
  "regarde(){if(this.bossU&&this.bossU.la&&!this.bossU.fini)return;const h=this.h,c=this.cameras.main,")
r("majBoss(t,dt){const B=this.bossU,c=this.cameras.main;if(!B)return;c.followOffset.x+=((B.la&&!B.fini?-Math.min(170,c.worldView.width*.17):0)-c.followOffset.x)*Math.min(1,dt/500);",
  "cadreBoss(B){const c=this.cameras.main;if(!B||!B.la||B.fini){if(this._zboss){this._zboss=0;this.zf=1}return}this._zboss=1;let x0=1e9,x1=-1e9,y0=1e9;for(const o of[...B.f,...B.e]){if(!o.active||o.alpha<.04)continue;const b=o.getBounds();x0=Math.min(x0,b.x);x1=Math.max(x1,b.right);y0=Math.min(y0,b.y)}if(this.h){x0=Math.min(x0,this.h.x-40);x1=Math.max(x1,this.h.x+28)}const marge=36,need=Math.max(80,x1-x0+marge),z=Phaser.Math.Clamp(this.scale.width/need,.42,this.zb);this.zf=z/this.zb;c.setZoom(z);const mid=(x0+x1)/2;c.followOffset.x=Phaser.Math.Clamp(this.h.x-mid,-c.worldView.width*.42,c.worldView.width*.42);if(B.t){const v=c.worldView;if(B.tt!==B.t.text){B.t.setScale(1);B.tl=B.t.width;B.tt=B.t.text}const cible=this.scale.width<520?Math.min(168,this.scale.width*.42):Math.min(420,this.scale.width*.34);B.t.setScale(cible/Math.max(40,B.tl)/z);const top=v.y+Math.max(46,70/z),half=B.t.displayWidth/2;B.t.setPosition(v.x+half+14/z,top+B.t.displayHeight/2)}}\n majBoss(t,dt){const B=this.bossU,c=this.cameras.main;if(!B)return;")
