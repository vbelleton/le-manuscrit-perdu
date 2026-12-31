# Ticket 227 : serpent écrasé, animation plus lisible et plus drôle, sans violence.
r(
"function serpents_(sc){const h=sc.h,t=sc.time.now,F_=betes.f,fa=F_==='calme',vi=F_==='vif';",
"""// Un serpent écrasé : il s'aplatit d'un coup, rebondit deux fois comme un ressort, puis s'efface.
// Le dessin 2D et le modèle 3D sont mis en pause et suivent la même échelle.
function ecraser_serpent(sc,o,d=520){
 const sx=o.scaleX,sy=o.scaleY,y0=o.y,a0=o.alpha;
 o.anims?.stop();
 sc.tweens.add({targets:{p:0},p:1,duration:d,ease:'Linear',onUpdate:(_,v)=>{
  const q=v.p,e=1-Math.pow(1-Math.min(1,q/.24),3),u=Math.max(0,Math.min(1,(q-.24)/.46)),reb=Math.abs(Math.sin(u*Math.PI*2))*(1-u),fade=q>.7?(q-.7)/.3:0;
  o.scaleX=sx*(1+.3*e+.05*reb);o.scaleY=sy*(1-.74*e+.22*reb);o.y=y0+11*e-6*reb;o.rotation=.06*Math.sin(u*Math.PI*4)*(1-u);o.alpha=a0*(1-fade)
 },onComplete:()=>o.destroy()})
}
function serpents_(sc){const h=sc.h,t=sc.time.now,F_=betes.f,fa=F_==='calme',vi=F_==='vif';"""
)
r("this.tweens.add({targets:o,scaleY:.06,y:o.y+16,alpha:0,duration:420,onComplete:()=>o.destroy()})","ecraser_serpent(this,o)",3)
r("this.tweens.add({targets:o,scaleY:.05,y:o.y+16,alpha:0,duration:360,onComplete:()=>o.destroy()})","ecraser_serpent(this,o)",1)
r("ph+=dt*.0075*(o.anims?.timeScale??1);m.pose(ph);const s=Math.abs(o.scaleX)*3;","if(!o.mort)ph+=dt*.0075*(o.anims?.timeScale??1);m.pose(ph);const s=Math.abs(o.scaleX)*3;g.visible=(o.alpha??1)>.02;",1)
