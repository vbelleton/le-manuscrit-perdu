# ticket 297 (suite de la PR 243) : la main touche le parchemin, plus les cheveux.
# Le parchemin se touche un peu plus bas que son dessin (à la hauteur de la main levée),
# et le bras se tend dès que le héros saute dessous, au lieu d'attendre le choc.
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)

r("const b=this.physics.add.staticImage(x,y,'parche').setDepth(6),I=",
  "const b=this.physics.add.staticImage(x,y,'parche').setDepth(6);b.body.setSize(b.body.width,b.body.height+(y===880?9:13),false);const I=") # 880 : Jérusalem, plus près du sol, il faut pouvoir passer debout
r("let ph=0,yaw=.9,tas=0,air=false,","let main_=0,ph=0,yaw=.9,tas=0,air=false,")
r("const but=sc.vise*(sol&&vit<20&&!sc.garde?.55:",
  """{const B=h.body,v_=!sc.garde&&!sc.bas&&!sc.accro&&!(sc.porte_?.i!=null)&&(t-this.touche<170||!sol&&v.y<0&&[...(sc.groupes_||[]).flatMap(g=>g.b||[]),...(sc.echo||[])].some(o=>o.active&&o.body?.enable&&B.right>o.body.left&&B.left<o.body.right&&B.top-o.body.bottom>-6&&B.top-o.body.bottom<150));main_+=((v_?1:0)-main_)*(1-Math.exp(-dt/(v_?28:110)))}
  const but=sc.vise*(sol&&vit<20&&!sc.garde?.55:""")
r("b.pose({...c,ty:c.ty+Math.max(-.6,Math.min(.6,(but-yaw)*.45))});",
  "const tend_={};if(main_>.01){const n=sc.vise>0?'2':'1';tend_['b'+n]=c['b'+n]+(3.02-c['b'+n])*main_;tend_['c'+n]=c['c'+n]+(.04-c['c'+n])*main_;tend_['al'+n]=.5*main_}b.pose({...c,...tend_,ty:c.ty+Math.max(-.6,Math.min(.6,(but-yaw)*.45))});")
# le bras s'allonge un peu en se tendant, dans l'esprit élastique des personnages
r("const n=a==='ep1'?'1':'2',t=tient?0:-x*(p.pa??1),","const n=a==='ep1'?'1':'2',al_=1+(p['al'+n]||0);for(const o of[B[b],B['mi'+n]])o.position.copy(o.userData.p0??=o.position.clone()).multiplyScalar(al_);const t=tient?0:-x*(p.pa??1),")
i=s.index("  if(t>=this.geste){const q=(t-this.touche)/420;");j=s.index("\n",i);s=s[:i]+s[j+1:] # l'ancien geste, qui partait après le choc
