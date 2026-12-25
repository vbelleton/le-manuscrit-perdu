f='/tmp/w/jeu/index.html';s=open(f).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:100]);s=s.replace(a,b)
r("'#6a4f9a',2.100)","'#9a7fc0',3.200)");r("'#fff0d0',2.600)","'#fff0d0',3.600)");r("'#6fe3ff',2.200)","'#9ff0ff',3)")
r("tete=gr(corps,0,.74,0);","tete=gr(corps,0,.76,0);tete.scale.setScalar(1.180);")
r(".setScale(1/R).setDepth(10);",".setOrigin(.5,72/76).setScale(1.220/R).setDepth(10);")
r("im.setPosition(h.x,h.y)","im.setPosition(h.x,h.y+34)")
r("Math.min(h/620,w/540)","Math.min(h/530,w/500)")
r("this.add.text(4950,725","this.add.text(4950,752")
r("o.setScale(1/3);o.play","o.setScale(1.150/3);o.play")
open(f,'w').write(s)
