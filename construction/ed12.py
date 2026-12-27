f='/tmp/w/jeu/index.html';s=open(f).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
r("#jeu{position:fixed;inset:0}","#jeu{position:fixed;inset:56px 0 0}")
r("h=this.scale.height-BANDEAU,","h=this.scale.height,");r("c.setViewport(0,BANDEAU,w,h).setZoom(z)","c.setZoom(z)")
r("ligne.q.push({t,ms});","ligne.q.push({t,ms,exp:performance.now()+6000});")
r("const e=this.vu=this.q.shift();e.fin","const e=this.q.shift();if(e.exp<t){this.suit();return}this.vu=e;e.fin")
open(f,'w').write(s)
