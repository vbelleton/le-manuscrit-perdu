# le héros attrape le bord de TOUTES les plateformes solides (en bois, en pierre, mobiles…), lues dans la physique et non dans une liste par niveau
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
r("  for(const[x,y,w]of this.sols){const e=b.bottom-y,","  const bords=this.physics.overlapRect(c>0?b.right-6:b.left-10,b.bottom-84,16,88,true,true).filter(o=>o!==b&&o.enable&&(o.immovable||o.physicsType===1)&&o.width>=60&&o.gameObject?.texture?.key!=='parche'&&(o.gameObject?.texture?.key==='rebord'||(c>0?o.checkCollision.left:o.checkCollision.right)&&(this.dur_(o)||o.physicsType===0&&o.checkCollision.down))).map(o=>[o.x,o.y,o.width]);\n  for(const[x,y,w]of bords){const e=b.bottom-y,")
r("if(!L(c>0?q+1:q-9,y+2,8,8)||L(","if(L(")
r(".map(o=>[o.x,o.y,o.width]);\n  for(const[x,y,w]of bords)",".map(o=>[o.x,o.y,o.width,o.gameObject?.texture?.key==='rebord']);\n  for(const[x,y,w,mince]of bords)")
r("{b.setVelocityY(-330);return}continue}","{b.setVelocityY(-330);return}if(!mince)continue}")
