# ticket 296 (suite de la PR 241), grotte : quand on marche contre la passerelle suivante de l'escalier, le héros s'y hisse tout seul.
# Le saut marche comme avant ; il faut pousser vers la marche un court instant, et elle doit être basse.
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)

r("  if(auSol)this.ysol=b.bottom;if(auSol||b.velocity.y<=-160",
  """  if(auSol&&this.scene.key==='grotte'){const c=(d?1:0)-(g?1:0),o=c&&!this.bas&&!this.garde&&!(this.ko>t)&&(c>0?b.blocked.right||b.touching.right:b.blocked.left||b.touching.left)&&this.pass.getChildren().map(z=>z.body).find(o=>Math.abs(c>0?o.left-b.right:b.left-o.right)<4&&b.bottom-o.top>20&&b.bottom-o.top<90);
   this.pousse_=o?(this.pousse_||0)+Math.min(dt,50):0;if(this.pousse_>110){this.pousse_=0;this.accro={t:150,c,y:o.top,b:c>0?o.left:o.right,x:b.x,y0:b.y,m:1};this.vise=c;this.monte=0;b.setVelocityY(-Math.sqrt(3000*(b.bottom-o.top+10)));son(180,.12,'triangle',.08,1.3);return}}
  if(auSol)this.ysol=b.bottom;if(auSol||b.velocity.y<=-160""")
