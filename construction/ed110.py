# 2.6.0 : cinématiques peintes, poses redessinées et lèvres calées sur la voix
import json,os
PJ=json.load(open('peints.json')) if os.path.exists('peints.json') else {}
if PJ:
    PS=json.load(open('pistes.json'))
    fonds=sorted(f[5:-5] for f in os.listdir('peints') if f.startswith('fond_'))
    r("let cineN=0;function cinema(","const PEINTS="+json.dumps(PJ,separators=(',',':'))+",FONDSP="+json.dumps(fonds)+",LEVRES="+json.dumps(PS,ensure_ascii=False,separators=(',',':'))+";\n"+open('lieux_peints.js').read()+open('peints.js').read()+"let cineN=0;function cinema(")
    r("D=decor(li.d,{f:li.f,f0:li.f0,vus:li.vus});","D=(peints.pret(li.d)?decorPeint:decor)(li.d,{f:li.f,f0:li.f0,vus:li.vus});")
    r("li.g?{t:li.g,k,a:u/500}:0);if(li.g)","li.g?{t:li.g,k,a:u/500}:0,li);if(li.g)")
    r("$('introv').onclick=avance;$('introp').onclick=fin;avance();raf=requestAnimationFrame(tour);$('introv').focus()}\nconst intro=","$('introv').onclick=avance;$('introp').onclick=fin;{const l=[...new Set(L.map(x=>x.d))];l.every(d=>!peints.liste(d)||peints.pret(d))?avance():Promise.race([peints.prepare(l),new Promise(f=>setTimeout(f,6000))]).then(()=>fini||n>=0||avance())}raf=requestAnimationFrame(tour);$('introv').focus()}\nconst intro=")
    # le grec du rêve s'écrit de la même façon dans les deux rendus
    a=s.index("if(grec){const k=Math.min(1,grec.k*1.600);");b=s.index("}}}};",a);corps=s[a:b]
    s=s[:a]+"if(grec)grecque(Z,grec)"+s[b+1:]
    r("const decor=(nom,o={})=>{","const grecque=(Z,grec)=>{"+corps[len("if(grec){"):]+"};\nconst decor=(nom,o={})=>{")
