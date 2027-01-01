# ticket 205, essai souris : sauter en avançant avec une seule souris.
# Boutons ↖ ↗, et clic dans le décor : saut avec élan du côté cliqué.
# Le clic proche au-dessus du héros reste un saut vertical. Clavier, manette, tactile inchangés.
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
r('<button data-k="s">Saut</button>',
  '<button data-k="sg" id="tsg" aria-label="Sauter à gauche">↖</button><button data-k="sd" id="tsd" aria-label="Sauter à droite">↗</button><button data-k="s">Saut</button>')
r("</style>","""#tact [data-k=sg],#tact [data-k=sd]{display:none}
@media(pointer:fine){#tact [data-k=sg],#tact [data-k=sd]{display:block;width:58px;height:58px;font-size:26px;line-height:1}
#tact button{background:#211a3a78}
#consigne{top:74px;bottom:auto}
#tact{padding-bottom:8px}}
kbd.t,.cmds kbd,.carte kbd,.rappel-modale kbd,#clav kbd,#lecon kbd,#plus #clav kbd{color:#140e24!important;font-family:Rubik,"Noto Sans Symbols 2","Segoe UI Symbol",sans-serif!important;font-weight:800}
</style>""")
r("let but=V_*((cou?.775:.7)-.5)-34",
  "let but=V_*((cou?(matchMedia('(pointer:fine)').matches?.64:.775):.7)-.5)-34")
r("for(const k of'gdslbz'){const v=[...doigts.values()].includes(k)||k==='z'&&T.zv?1:0;if(k==='g'||k==='d'||v||T[k]&&B(k).classList.contains('tenu'))T[k]=v;B(k).classList.toggle('tenu',!!v);",
  "for(const k of'gdslbz'){const v=[...doigts.values()].includes(k)||k==='z'&&T.zv?1:0;if(k==='g'||k==='d'||v||T[k]&&B(k).classList.contains('tenu'))T[k]=v;B(k).classList.toggle('tenu',!!v);")
r("B('z').setAttribute('aria-pressed',!!T.zv)},",
  """B('z').setAttribute('aria-pressed',!!T.zv);const sg=[...doigts.values()].includes('sg'),sd=[...doigts.values()].includes('sd');if(sg||sd){if(sg)T.g=1;if(sd)T.d=1;T.s=1;T.elanS_=1}else if(T.elanS_&&![...doigts.values()].some(k=>k==='s'||k==='sg'||k==='sd'||k==='g'||k==='d')){T.elanS_=0}B('sg')?.classList.toggle('tenu',sg);B('sd')?.classList.toggle('tenu',sd)},""")
r("let k=b?.dataset.k;if(toile)k=souris||e.clientX>innerWidth*.5?'s':'g';",
  """let k=b?.dataset.k;if(toile){if(souris){const c=partie.cameras.main,R=(partie.game.canvas||$('jeu')).getBoundingClientRect(),v=c.worldView,hx=R.left+(partie.h.x-v.x)/v.width*R.width,hy=R.top+(partie.h.y-v.y)/v.height*R.height,dx=e.clientX-hx,dy=e.clientY-hy;k=Math.abs(dx)<72&&dy<12?'s':dx<0?'sg':'sd'}else k=e.clientX>innerWidth*.5?'s':'g'}""")
r("if(k==='s'){T.sj=1;T.zv=0;T.jx=T.jf=0;T.jv=souris?0:1;jet_={id:e.pointerId,x:e.clientX,y:e.clientY};fleche_()}",
  "if(k==='s'||k==='sg'||k==='sd'){T.sj=1;T.zv=0;T.jx=T.jf=0;T.jv=souris?0:1;if(k==='sg'||k==='sd')T.elanS_=1;jet_={id:e.pointerId,x:e.clientX,y:e.clientY};fleche_()}")
r("g=clavier.down('g')||T.g||va_<0||jx<0,d=clavier.down('d')||T.d||va_>0||jx>0;",
  "g=clavier.down('g')||T.g||va_<0||jx<0||T.elanDir_<0,d=clavier.down('d')||T.d||va_>0||jx>0||T.elanDir_>0;")
r("const auSol=b.blocked.down||b.touching.down;if(auSol){this.sol=t;this.saute2=0;",
  "const auSol=b.blocked.down||b.touching.down;if(auSol&&T.elanDir_&&t-(this.tsaut||0)>80)T.elanDir_=0;if(auSol){this.sol=t;this.saute2=0;")
r("if(this.buf>t){if(t-this.sol<140){b.setVelocityY(souffle.on?-REGL.saut:-640);",
  "if(this.buf>t){if(t-this.sol<140){if(T.elanS_){const c=T.d?1:T.g?-1:0;if(c){b.setVelocityX(c*Math.max(Math.abs(b.velocity.x),275));T.elanDir_=c}}b.setVelocityY(souffle.on?-REGL.saut:-640);")
r("['Sauter',m?n('s'):d?['Saut']:o?[clavier.nomAction('s'),'Saut','clic']:[clavier.nomAction('s')]",
  "['Sauter',m?n('s'):d?['Saut']:o?[clavier.nomAction('s'),'Saut','↖','↗','clic']:[clavier.nomAction('s')]")
r("À la souris : boutons du bas pour courir, sauter, se baisser. Un clic dans le jeu saute aussi. Clique un mot pour le frapper.'}",
  "À la souris : ◀ ▶ pour courir, Saut ou un clic au-dessus pour sauter, ↖ ↗ ou un clic à côté pour sauter en avançant. Reste appuyé : plus haut. Clique un mot pour le frapper.'}")
r("li(['◀','▶','Saut'],'à la souris')",
  "li(['◀','▶','Saut','↖','↗'],'à la souris : ↖ ↗ sautent en avançant')")
r("<li>Souris : boutons du bas, clic pour sauter</li>",
  "<li>Souris : boutons du bas, ↖ ↗ pour sauter en avançant</li>")
r("if(x<2520)return[1,commandes_.liste()[0][2]?'Glisse le pouce à droite en sautant : plus tu glisses, plus il va loin.':'Saute par-dessus le trou.'];",
  "if(x<2520)return[1,commandes_.liste()[0][2]?'Glisse le pouce à droite en sautant : plus tu glisses, plus il va loin.':matchMedia('(pointer:fine)').matches?'Clique ↗, ou clique à droite du héros : il saute en avançant.':'Saute par-dessus le trou.'];")
r("if(x<900)return[1,'Saute par-dessus la marche.'];",
  "if(x<900)return[1,matchMedia('(pointer:fine)').matches&&!manette.active()?'Clique ↗, ou clique à droite : saute la marche.':'Saute par-dessus la marche.'];")
