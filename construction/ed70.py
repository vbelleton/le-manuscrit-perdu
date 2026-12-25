import re
s=open('/tmp/w/jeu9.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
# ---- sauvegarde à télécharger, à recharger sur un autre ordinateur
r("const garde_=o=>{const{n,et,err,chasse,ca,fa,pc,ep,t0}=jeuPts;try{localStorage.manuscrit1=JSON.stringify({...o,n,et,err,chasse,ca,fa,pc,ep,t:Date.now()-t0})}catch{}};",open('/tmp/w/sauve.js').read())
r("d.append(r);c.append(d,reglages())","d.append(r);c.append(d,copie.boutons(),reglages())")
r("const f=el('button','Fermer','go');f.onclick=()=>fermer();c.append(f)})};","const f=el('button','Fermer','go');f.onclick=()=>fermer();c.append(copie.boutons(1),f)})};")
exec(open('/tmp/w/ed71.py').read()) if __import__('os').path.exists('/tmp/w/ed71.py') else 0
exec(open('/tmp/w/ed72.py').read())
exec(open('/tmp/w/ed73.py').read())
exec(open('/tmp/w/ed74.py').read())
exec(open('/tmp/w/ed75.py').read())
exec(open('/tmp/w/ed76.py').read())
exec(open('/tmp/w/ed77.py').read())
exec(open('/tmp/w/ed78.py').read())
exec(open('/tmp/w/ed79.py').read())
exec(open('/tmp/w/ed80.py').read())
exec(open('/tmp/w/ed81.py').read())
exec(open('/tmp/w/ed82.py').read())
exec(open('/tmp/w/ed83.py').read())
exec(open('/tmp/w/ed84.py').read())
exec(open('/tmp/w/ed85.py').read())
exec(open('/tmp/w/ed86.py').read())
exec(open('/tmp/w/ed87.py').read())
exec(open('/tmp/w/ed88.py').read())
open('/tmp/w/jeu/index.html','w').write(s)
i=s.rindex('<script>')+8;open('/tmp/w/x.js','w').write(s[i:s.rindex('</script>')])
