# 2.34.0 : le bouton de saut se dirige : glisser le pouce donne le sens et la force du saut
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
r("#tact .seul{position:relative}","#tact .seul,#tact [data-k=s]{position:relative}#tact [data-k=s]::before{content:'◂ ▸';position:absolute;left:0;right:0;bottom:14%;font-size:13px;letter-spacing:.6em;text-indent:.6em;opacity:.65;pointer-events:none}#tact .jet::before{visibility:hidden}#tact .jet::after{content:'';position:absolute;--l:calc(26px + 34px*var(--f));left:calc(50% - var(--l)/2);top:13%;height:14px;width:var(--l);transform:rotate(var(--a));background:#ffd34d;clip-path:polygon(0 34%,calc(100% - 16px) 34%,calc(100% - 16px) 0,100% 50%,calc(100% - 16px) 100%,calc(100% - 16px) 66%,0 66%);pointer-events:none}")
# le doigt posé sur le saut : son départ, puis son glissement
r("if(k==='s'){T.sj=1;T.zv=0}","if(k==='s'){T.sj=1;T.zv=0;T.jx=T.jf=0;T.jv=souris?0:1;jet_={id:e.pointerId,x:e.clientX,y:e.clientY};fleche_()}")
r("suit=e=>{const k=doigts.get(e.pointerId);if(k!=='g'","""fleche_=()=>{const b=B('s'),f=T.jf||0;b.classList.toggle('jet',f>0);if(f){b.style.setProperty('--f',f.toFixed(2));b.style.setProperty('--a',T.ja+'rad')}},
 // un petit glissement : un petit saut de ce côté ; un grand : un saut long
 vise_=e=>{if(!T.jv||jet_?.id!==e.pointerId)return;const x=e.clientX-jet_.x,y=Math.min(0,e.clientY-jet_.y),l=Math.hypot(x,y),q=v=>Math.max(0,Math.min(1,(v-10)/42));T.jx=Math.sign(x)*q(Math.abs(x));T.jf=q(l);T.ja=Math.atan2(y,x);fleche_()},
 suit=e=>{const k=doigts.get(e.pointerId);if(k==='s')return vise_(e);if(k!=='g'""")
r("let arret=0,verrou=0,att_=0;","let arret=0,verrou=0,att_=0,jet_=null;")
r("window.releve_=()=>{T.zv=0;","window.finJet_=()=>{T.jx=T.jf=T.jv=0;fleche_()};window.releve_=()=>{T.zv=0;finJet_();")
# le héros en l'air
r("va_=this.va_(t),g=clavier.down('g')||T.g||va_<0,d=clavier.down('d')||T.d||va_>0;","va_=this.va_(t),fl_=clavier.down('g')||clavier.down('d')||T.g||T.d||va_,jx=!fl_&&T.jx&&!(b.blocked.down||b.touching.down)?T.jx:0,g=clavier.down('g')||T.g||va_<0||jx<0,d=clavier.down('d')||T.d||va_>0||jx>0;")
r("commandes_.tenues.size>0;T.sj=0;","commandes_.tenues.size>0||T.jf>.5;T.sj=0;")
r("if(auSol){this.sol=t;this.saute2=0}","if(auSol){this.sol=t;this.saute2=0;if(T.jv&&!appui&&t-(this.tsaut||0)>120&&this.buf<t)finJet_()}")
r(":this.elanVol?355:275;",":this.elanVol?355:jx?110+245*Math.abs(jx):275;")
r("(this.glisse>t?300:auSol?2200:1500)","(this.glisse>t?300:auSol?2200:jx?2600:1500)")
# l'apprendre
r("'Reste appuyé : plus haut'],","d?'Reste appuyé : plus haut. Glisse le pouce : il saute de ce côté':'Reste appuyé : plus haut'],")
r("reste appuyé pour sauter plus haut. La sphère bleue","reste appuyé pour sauter plus haut, glisse le pouce pour choisir le côté et la force. La sphère bleue")
r("if(x<2520)return[1,'Saute par-dessus le trou.'];","if(x<2520)return[1,commandes_.liste()[0][2]?'Glisse le pouce à droite en sautant : plus tu glisses, plus il va loin.':'Saute par-dessus le trou.'];")
