# demande de Jonathan, 27/12 au soir : tableau fin niveau 1 (Jérusalem) plus propre.
# Pierre des gravures raccourcie et recentrée sur l'inscription, piédestal resserré,
# parchemin « Dans quelle langue était-ce écrit ? » retiré (la question est dite),
# rouleaux des langues descendus pour laisser un écart net sous la dalle,
# et recentrés sur l'axe de la pierre (3660) : 3520/3660/3800, pas régulier de 140
# (avant 3280/3420/3560, centrés sur 3420, soit 240 px à gauche de la pierre).
r("c.beginPath();c.roundRect(3480,690,360,130,10);c.fill();c.strokeStyle='#a592d3';c.lineWidth=4;c.stroke();",
  "c.beginPath();c.roundRect(3490,700,340,110,10);c.fill();c.strokeStyle='#a592d3';c.lineWidth=4;c.stroke();")
r("c.fillStyle='#8f7cc0';c.fillRect(3620,930,80,70);c.fillRect(3608,920,104,14);",
  "c.fillStyle='#8f7cc0';c.fillRect(3635,930,50,70);c.fillRect(3623,920,74,14);")
r("""langue(){this.tl=this.time.now;const k='Dans quelle langue\\nétait-ce écrit ?',q=this.add.text(ZJ(3350),772,k,{...POLICE,fontSize:'20px',align:'center'}).setOrigin(.5).setDepth(22);son(200,.6,'sine',.12,2);
  this.blocs([['latin',ZJ(3280)],['grec',ZJ(3420)],['hébreu',ZJ(3560)]],['hébreu'],()=>q.setText('C’est de l’hébreu,\\nla langue des Psaumes.'),()=>this.compris(),""",
  """langue(){this.tl=this.time.now;son(200,.6,'sine',.12,2);dit('Dans quelle langue était-ce écrit ?',4500);
  this.blocs([['latin',ZJ(3520),880],['grec',ZJ(3660),880],['hébreu',ZJ(3800),880]],['hébreu'],()=>dit('C’est de l’hébreu, la langue des Psaumes.',4500),()=>this.compris(),""")
