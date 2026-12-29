# ticket 164 : les démons reculent pendant la prière en langues, puis fuient.
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)

# Pendant la prière, la fumée tremble et s'écarte sans encore disparaître.
r("const k=o.v?1:Math.max(0,o.m/900);",
  "const k=o.v?1:Math.max(0,o.m/900),p=o.priere?Math.min(.9,(t-o.priere.t)/1300):0,dir=Math.sign(o.x-h.x)||1;")
r("f.setPosition(o.x+Math.cos(a)*(16+i%4*9)*(2-k),o.y0-26-z*470+Math.sin(a*1.3)*22).setAlpha(k*(z>.8?(1-z)*4.500:1)*(.72+.22*Math.sin(t*.002+i))).setRotation(a)",
  "f.setPosition(o.x+Math.cos(a)*(16+i%4*9)*(2-k)+dir*p*(10+i%5*4)+Math.sin(t*.022+i)*p*2,o.y0-26-z*470+Math.sin(a*1.3)*22-p*(i%6*5)).setAlpha(k*(z>.8?(1-z)*4.500:1)*(.72+.22*Math.sin(t*.002+i))*(1-p*.28)).setRotation(a+Math.sin(t*.03+i)*p*.08)")
r("o.e.forEach((e,i)=>e.setPosition(o.x+Math.sign(h.x-o.x)*(7+i*3)+[0,-24,22,-14,26,-26][i],o.y0-[64,138,196,262,322,384][i]+Math.sin(t*.0013+i*2)*12).setAlpha(k*(Math.sin(t*.0009+o.x+i*2)>.985?.1:[.95,.8,.75,.7,.62,.55][i])));",
  "o.e.forEach((e,i)=>e.setPosition(o.x+Math.sign(h.x-o.x)*(7+i*3)+[0,-24,22,-14,26,-26][i]+dir*p*22+Math.sin(t*.034+i*2)*p*3,o.y0-[64,138,196,262,322,384][i]+Math.sin(t*.0013+i*2)*12-p*25).setAlpha(k*(Math.sin(t*.0009+o.x+i*2)>.985?.1:[.95,.8,.75,.7,.62,.55][i])*(1-p*.28)));")
r("if(souffle.on&&A<200&&bas&&souffle.v-souffle.du>=this.cout(o)-.001){this.chasse(s,o);continue}",
  "if(souffle.on&&A<200&&bas&&souffle.v-souffle.du>=this.cout(o)-.001&&!o.priere){this.chasse(s,o);continue}")

# Track the exact queued recording. Missing, interrupted, or stalled speech falls back to an immediate wave.
r("if(this.du<=1e-4&&(this.calme+=dt)>250)return this.arrete();",
  "if(this.priere){const p=this.priere,v=voix.e===p.e||voix.q.includes(p.e);if(!v||performance.now()-(p.debut||p.demande)>7000)this.terminePriere(p)}if(this.du<=1e-4&&!this.priere&&(this.calme+=dt)>250)return this.arrete();")
r("if(assez)tenebres.vague(partie);if(M.n)this.doit(this.part(M.n),M.n);{const l=!!M.nuit?.men&&assez;if(M.nuit&&priere.va(partie,l)&&l)return}",
  "{const l=!!M.nuit?.men&&assez;if(l){const p=this.priere={s:partie,o:M.nuit,e:null,n:M.n,demande:performance.now()},ok=priere.va(partie,true);if(ok&&this.attendPriere(p))return;if(this.priere===p)this.priere=null;tenebres.vague(partie);if(M.n)this.doit(this.part(M.n),M.n)}else{if(assez)tenebres.vague(partie);if(M.n)this.doit(this.part(M.n),M.n);if(M.nuit)priere.va(partie,false)}}")
r("charge(v){this.on=0;this.du=0;",
  """attendPriere(p){if(p.fini)return 1;if(this.priere!==p)return 0;const e=[voix.e,...voix.q].find(x=>x?.prio&&/^priere/.test(x.qui));if(!e){this.priere=null;return 0}p.e=e;p.o.priere={t:p.s.time.now};return 1},
 terminePriere(p){if(p.fini)return;p.fini=1;if(this.priere!==p)return;this.priere=null;p.o.priere=null;if(window.partie===p.s&&p.s.h){tenebres.vague(p.s);if(p.n)this.doit(this.part(p.n),p.n)}else this.arrete()},
 charge(v){this.on=0;this.du=0;this.priere=null;""")

# Keep protection active until the prayer ends, and finish immediately when speech is cut.
r("};\n{let d=0;const tour=t=>{requestAnimationFrame(tour);",
  """};
const voixUn_=voix.un_;
voix.un_=async function(e){const p=souffle.priere;if(!p||!/^priere/.test(e?.qui)||p.e&&p.e!==e)return voixUn_.call(this,e);p.e=e;p.debut=performance.now();try{return await voixUn_.call(this,e)}finally{souffle.terminePriere(p)}};
const voixCoupe_=voix.coupe;
voix.coupe=function(...a){const p=souffle.priere,r=voixCoupe_.apply(this,a);if(p)souffle.terminePriere(p);return r};
{let d=0;const tour=t=>{requestAnimationFrame(tour);""")
