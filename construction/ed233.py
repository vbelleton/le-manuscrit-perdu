# ticket 195 : une instruction déjà accomplie avant d'être utile est interrompue et félicitée
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)

r("let n=0,vu=-1,fait=0,app='',depuis=0;",
  "let n=0,vu=-1,fait=0,app='',depuis=0,saut=0;const deja=new Set();")
r("commandes_.apprend=court=>{try{localStorage.removeItem('lecon')}catch{}n=court?E.length-1:0;vu=-1;fait=0};",
  "commandes_.apprend=court=>{try{localStorage.removeItem('lecon')}catch{}n=court?E.length-1:0;vu=-1;fait=0;saut=0;deja.clear()};")
# Mémoriser chaque action dès qu'elle est faite, même avant que son instruction devienne active.
r("const s=window.partie,ok=s?.scene?.key==='jerusalem'",
  "const s=window.partie;if(s?.scene?.key==='jerusalem'&&s.h?.body)E.forEach((x,i)=>{try{if(x[2](s))deja.add(i)}catch{}});const ok=s?.scene?.key==='jerusalem'")
# Passer la zone de la leçon ne ferme plus sans un mot si quelque chose a déjà été accompli.
r("if(s.h.x>3200)return fin();const e=E[n]",
  "if(s.h.x>3200){const fait_=n>0||deja.size>0;fin();if(fait_)dit('Bravo pour ce que tu as déjà fait ! Tu sais l’essentiel. Le reste, tu vas le découvrir.',4200);return}const e=E[n]")
# Le délai de félicitation après un saut ne doit pas avancer une deuxième fois.
r("if(fait){if(performance.now()>fait){fait=0;if(++n>=E.length)",
  "if(fait){if(performance.now()>fait){fait=0;if(!saut)n++;saut=0;if(n>=E.length)")
# Avant d'afficher une consigne, sauter toutes celles déjà accomplies et féliciter une fois.
r("  if(vu!==n||app!==m||p.hidden){vu=n;app=m;depuis=performance.now();",
  "  if(vu!==n&&deja.has(n)){while(n<E.length&&deja.has(n))n++;vu=n;app=m;depuis=performance.now();p.classList.add('ok');p.replaceChildren(el('span','Bravo, déjà fait !'),el('b','✓'));p.hidden=false;son(784,.12,'sine',.07,1.3);saut=1;fait=performance.now()+800;return}\n   if(vu!==n||app!==m||p.hidden){vu=n;app=m;depuis=performance.now();")
