# Le Temple : le boss se fait d'abord passer pour un bon ange, puis la peur monte et son masque tombe (2 Corinthiens 11.14).
# 1. Plus aucun autre démon avant lui : la fumée qui attendait au fond du Temple est retirée, le combat s'ouvre dès l'arrivée.
# 2. Quatre manches au lieu de trois, une voix chacune : « lumiere » (douce), « froid » (inquiétante), « sombre » (menaçante), « dragon ».
#    Il ne trompe que tant qu'il a l'air d'un ange : dès que le masque se fissure (3e), il menace à découvert et dit ce qui arrive si l'on perd ; le dragon vient à la 4e.
# 3. Vaincu, il crie, s'abat au sol dans un fracas, puis s'enfonce. Les félicitations attendent la fin de la chute.
# Les étoiles que l'on gagnait en répondant à cette fumée du premier coup se gagnent maintenant face au boss.
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
r(',"temple":[[7130,670,6970]]','')
# son arrivée : une lumière et quelques notes claires, ni grondement ni secousse
r("B.la=1;son(58,1.6,'sawtooth',.12,.7);son(36,2.6,'sine',.18,.75);this.cameras.main.shake(1100,.011)})",
  "B.la=1;[392,494,587,784,988].forEach((f,i)=>son(f,2.2,'triangle',.07,1,i*.16))})")
r("dit('Je connais les paroles, moi aussi. Je vais juste en changer un mot.',4200,'menteur');this.mancheBoss()",
  "dit('N’aie pas peur. Quel beau chemin tu as fait !',3600,'lumiere');dit('Je suis un ange de lumière, et je connais les psaumes par cœur. Écoute, et répète après moi.',6200,'lumiere');this.mancheBoss()")
# les trois premières questions restent dans un ordre tiré au sort (ticket 283) ; la dernière, face au dragon, est toujours « Je ne crains aucun mal »
r("[q[i],q[j]]=[q[j],q[i]]}B_.mel=q}","[q[i],q[j]]=[q[j],q[i]]}q.push({f:'contre',vrai:'avec',autre:'derrière',v:{ref:'Psaume 23.4',t:'Je ne crains aucun mal, car tu es avec moi.'}});B_.mel=q}")
r("B=this.bossU={manche:0,vie:3,","B=this.bossU={manche:0,vie:4,")
r("(this.bossU.manche+1)+' sur 3. Frappe le vrai mot !'","(this.bossU.manche+1)+' sur 4. Frappe le vrai mot !'")
# ce qu'il dit à chaque étape : q la voix, d avant le verset, non après une erreur
r(" mancheBoss(){const B_=this.bossU;",
  """ tonBoss(){return[{q:'lumiere',non:'Ce n’est rien. Fais-moi confiance, je ne te veux que du bien.'},
  {q:'froid',d:'Tiens… Tu me corriges ? Écoute encore. Et cette fois, obéis.',non:'Tu vois ? Sans moi, tu te perds.'},
  {q:'sombre',d:'Tu m’as démasqué. Tant pis pour toi.',non:'J’ai volé cette parole de ton cœur.'},
  {q:'dragon',d:'Regarde qui je suis vraiment. Si tu perds, mes ténèbres se refermeront sur toi. Pour toujours !',non:'Tu as peur. Je le sens.'}][Math.min(3,this.bossU.manche)]}
 mancheBoss(){const B_=this.bossU;B_.faute=0;B_.etape=Math.min(3,B_.manche);""")
r("' sur 3. Écoute : un mot a changé…');dit(F_,4600,'menteur');",
  "' sur 4. '+(this.bossU.manche?'Écoute : un mot a changé…':'Écoute bien…'));{const q=this.tonBoss();if(this.bossU.manche===1)son(49,3.4,'sine',.16,.9);if(this.bossU.manche===2){son(41,3.2,'sawtooth',.08,.8);son(61,2.8,'sine',.14,.7,.2)}if(q.d)dit(q.d,3000,q.q);dit(F_,4600,q.q)}")
r("dit('Même toi, tu ne sais plus.',2600,'menteur');this.blesse(7400)","const q=this.tonBoss();this.bossU.faute=1;dit(q.non,2600,q.q);this.blesse(7400)")
# dès la bonne réponse, il se tait : une phrase trompeuse en retard ne doit pas tomber après que son masque a craqué
r("bossTouche(M){const B=this.bossU;","bossTouche(M){const B=this.bossU,lui=o=>['lumiere','froid','sombre','dragon'].includes(o?.qui);ligne.q=ligne.q.filter(o=>!lui(o));if(lui(ligne.vu)){voix.laisse_();ligne.vide()}if(!B.faute)tresor.plus('temple-mensonge-'+B.manche);")
# l'allure : 1re et 2e manches, l'ange intact (à la 2e sa lumière baisse) ; 3e, le masque fissuré ; 4e, le dragon
r("k=B.k,e=B.manche,D=dt/1000","k=B.k,n_=B.etape??B.manche,e=Math.max(0,n_-1),D=dt/1000")
r("G.fis=va(G.fis||0,e>0?1:0,3.2);","G.fis=va(G.fis||0,e>0?1:0,3.2);G.dou=va(G.dou||0,n_===1?1:0,.8);")
r("setAlpha(L*(.12+.5*G.fis+.33*m))","setAlpha(L*(.62*G.fis+.33*m+.5*G.dou*(1-G.fis)))")
r("setAlpha(L*.5*(1-G.fis))","setAlpha(L*.5*(1-G.fis)*(1-.7*G.dou))")
# l'allure change quand il reprend la parole, pas pendant la réplique du joueur : aucun grondement ne couvre « Non, je m'en souviens ! »
r("son(196,1.2,'sawtooth',.09,2);this.cameras","this.cameras")
# la chute : il se dresse, s'abat, reste à terre, puis s'enfonce
r("L=Math.min(1,k*1.4);","L=Math.min(1,k*(B.fini?4:1.4));")
r("const ch=B.fini?1-k:0,tombe=ch*ch*620,","""const ch=B.fini?1-k:0,sol=Math.min(1,ch/.38),terre=Math.max(0,Math.min(1,(ch-.36)/.05)),fond=Math.max(0,(ch-.68)/.32),tombe=-90*K*Math.sin(Math.PI*sol)+fond*fond*560;if(ch>=.38)this.chuteBoss();const """)
r(".49*q*(1+.02*Math.sin(t*.0017+.6)))",".49*q*(1+.02*Math.sin(t*.0017+.6))*(1-.3*terre))")
r("hy=670+(o.y+Math.cos(w*1.23)*10-G.coup*26+lance*40)*q+tombe*(.8+o.i*.06),","hy=670+(o.y+Math.cos(w*1.23)*10*(1-terre)-G.coup*26+lance*40)*q*(1-.78*terre)+tombe*(.8+o.i*.06),")
r("B.fini?-dt/(B.G?2400:1600)","B.fini?(t<B.cri?0:-dt/(B.G?4600:1600))")
i=s.index(" victoireBoss(){");j=s.index("\n finale(){",i)
s=s[:i]+r""" victoireBoss(){const B=this.bossU;if(B.fini)return;B.t.setText('');dit('Non… Pas cette Parole !',2600,'dragon');B.fini=1;B.cri=performance.now()+2900;jeuPts.plus(300);this.time.delayedCall(2800,()=>fracas_(0));if(!B.G)this.time.delayedCall(4600,()=>this.chuteBoss())}
 // l'instant où il touche le sol
 chuteBoss(){const B=this.bossU;if(B.bas_)return;B.bas_=1;const X=B.X||7478;fracas_(1);vibre.va('chasse');this.cameras.main.shake(1500,.02);for(let i=0;i<7;i++)this.eclat(X-190+i*62,655,i%2?0xcbb89a:0x8d785b,26);
  this.time.delayedCall(900,()=>{if(B.t.active)B.t.setText('« Et il fut précipité, le grand dragon, le serpent ancien… »\nApocalypse 12.9')});
  this.time.delayedCall(3200,()=>{S.gros();this.cameras.main.flash(800,255,250,230);for(let i=0;i<5;i++)this.time.delayedCall(i*320,()=>this.eclat(B.x,630-i*55,0xfff3b8,34));bravo('Tu as répondu par la Parole !')});
  this.time.delayedCall(8200,()=>{B.libre=1;if(B.t.active)B.t.setText('')})}"""+s[j:]
# le rugissement qui s'effondre (0), puis le choc sourd et les gravats (1)
r("const vibre={on:","""function fracas_(n){if(muet)return;try{ac=ac||new (window.AudioContext||webkitAudioContext)();const t=ac.currentTime,b=fracas_.b||=(()=>{const q=ac.createBuffer(1,ac.sampleRate*2,ac.sampleRate),d=q.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1;return q})();
 const bruit=(type,f0,f1,d,v,ret=0)=>{const o=ac.createBufferSource(),f=ac.createBiquadFilter(),g=ac.createGain();o.buffer=b;o.loop=true;f.type=type;f.Q.value=type==='bandpass'?1.4:.5;f.frequency.setValueAtTime(f0,t+ret);f.frequency.exponentialRampToValueAtTime(f1,t+ret+d);g.gain.setValueAtTime(.0001,t+ret);g.gain.linearRampToValueAtTime(v,t+ret+.012);g.gain.exponentialRampToValueAtTime(.001,t+ret+d);o.connect(f).connect(g).connect(ac.destination);o.start(t+ret);o.stop(t+ret+d)};
 if(!n){son(165,2.7,'sawtooth',.13,.2);son(171,2.7,'sawtooth',.11,.19,.03);son(82,2.8,'square',.06,.3);bruit('bandpass',1100,160,2.7,.4);return}
 son(98,1.3,'sine',.75,.25);son(52,2.4,'sine',.5,.5);son(140,.25,'square',.16,.3);bruit('lowpass',1500,70,1.9,.85);son(70,1.1,'sine',.4,.35,.42);bruit('lowpass',700,60,1.1,.4,.42);for(let i=0;i<9;i++)bruit('bandpass',500+Math.random()*1500,300,.16+Math.random()*.15,.16*(1-i*.08),.55+i*.17+Math.random()*.1)}catch{}}
const vibre={on:""")
