# ticket 163 : une bulle n'apparaît que si son personnage est immobile et qu'il est possible de lui parler
r("let c=null,m=70;","let c=null,m=110;")
r("if(!c){m=150;for(const e of s.rangs||[])","if(!c){m=110;for(const e of s.rangs||[])")
r("BAVARDS[e.n]&&(+e.va_||0)<.05&&!e.vol","BAVARDS[e.n]&&(+e.va_||0)<=.02&&!e.vol")
r("v=n&&e.visible&&!e.vol&&!s.busy&&e!==c&&Math.abs(e.x-h.x)<620;",
  "v=n&&e.visible&&!e.vol&&!s.busy&&!ligne.vu&&!ligne.q.length&&!voix.on&&Math.abs(h.body.velocity.y)<40&&(+e.va_||0)<=.02&&Math.abs(e.x-h.x)<620;")
r("va(){const e=this.e,s=window.partie;if(!e||$('parle').hidden||s.busy)return 0;",
  "va(){const e=this.e,s=window.partie,h=s?.h,assis=e&&s?.rangs?.includes(e);if(!e||$('parle').hidden||!s||s.busy||ligne.vu||ligne.q.length||voix.on||!h||Math.abs(h.body.velocity.y)>=40||!e.visible||e.vol||(+e.va_||0)>.02||Math.abs(e.x-h.x)>=110||Math.abs((assis?e.y:e.pied)-h.y)>=(assis?130:90)||assis&&e.dite===e.e+1)return 0;")
