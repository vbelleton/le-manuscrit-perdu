# ticket 284 : le boss de fin impressionne davantage, sans nouvelles images ni nouveaux sons.
# On amplifie ce qui existe : une silhouette de fumée plus large et plus haute (32 volutes au lieu de 26),
# des yeux plus grands qui respirent, une apparition plus lente et plus lourde, un tremblement plus long,
# et un souffle grave sous le son d'entrée. Le combat, les questions et les dialogues ne changent pas.
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
r("for(let i=0;i<26;i++)B.f.push(this.add.image(B.x,900,'fumee').setDepth(4).setAlpha(0));",
  "for(let i=0;i<32;i++)B.f.push(this.add.image(B.x,900,'fumee').setDepth(4).setAlpha(0));")
r("this.time.delayedCall(2500,()=>{B.la=1;son(58,1.6,'sawtooth',.09,.7);this.cameras.main.shake(500,.004)});",
  "this.time.delayedCall(2500,()=>{B.la=1;son(58,1.6,'sawtooth',.12,.7);son(36,2.6,'sine',.18,.75);this.cameras.main.shake(1100,.011)});")
r("B.k+(B.fini?-dt/1600:B.la?dt/1500:0)",
  "B.k+(B.fini?-dt/1600:B.la?dt/1900:0)")
r("B.f.forEach((f,i)=>{const z=i/25,l=z>.72?34:92*(1-z)+26,a=t*.0008*(i%2?1:-1)+i*2.4;f.setPosition(X+Math.cos(a)*l*(2-B.k)-(z>.72?26:z*16),650-z*290+Math.sin(a*1.3)*10+p*z).setScale((z>.72?.8:1.15-z*.4)*(2-B.k)).setRotation(a).setAlpha(B.k*.86)});",
  "B.f.forEach((f,i)=>{const z=i/31,l=z>.72?40:112*(1-z)+30,a=t*.0008*(i%2?1:-1)+i*2.4;f.setPosition(X+Math.cos(a)*l*(2-B.k)-(z>.72?30:z*18),660-z*330+Math.sin(a*1.3)*10+p*z).setScale((z>.72?.95:1.34-z*.46)*(2-B.k)).setRotation(a).setAlpha(B.k*.94)});")
r("B.e.forEach((e,i)=>e.setPosition(X-34-[0,-34,30][i],402+[0,74,118][i]+p).setScale([1.5,.8,.7][i]).setAlpha(i<B.vie?B.k*(Math.sin(t*.0011+i*2)>.985?.1:.95):0))",
  "B.e.forEach((e,i)=>e.setPosition(X-36-[0,-36,32][i],392+[0,78,124][i]+p).setScale([2.05,1.15,.95][i]*(1+.05*Math.sin(t*.0021+i*1.7))).setAlpha(i<B.vie?B.k*(Math.sin(t*.0011+i*2)>.985?.12:.98):0))")
