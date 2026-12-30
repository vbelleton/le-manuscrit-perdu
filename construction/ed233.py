# tickets 195 (d'après la proposition 198) : une consigne déjà accomplie n'est plus demandée ; elle est sautée, avec une félicitation
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)

r("let n=0,vu=-1,fait=0,app='',depuis=0;","let n=0,vu=-1,fait=0,app='',depuis=0,saut=1,court_=0;const deja=new Set();")
r("n=court?E.length-1:0;vu=-1;fait=0};","n=court?E.length-1:0;vu=-1;fait=0;saut=1;court_=court?1:0;deja.clear()};")
# chaque geste compte dès qu'il est fait par le joueur, même avant sa consigne (jamais pendant une scène)
r("  if(s.h.x>3200)return fin();const e=E[n],","  E.forEach((x,i)=>{if(i>=n&&!deja.has(i)&&x[2](s))deja.add(i)});\n  if(s.h.x>3200){const b=!court_&&deja.has(n);fin();if(b)dit('Tu sais l’essentiel. Le reste, tu vas le découvrir.',4200);return}const e=E[n],")
r("if(fait){if(performance.now()>fait){fait=0;if(++n>=E.length)","if(fait){if(performance.now()>fait){fait=0;n+=saut;saut=1;vu=-1;if(n>=E.length)")
r("  if(vu!==n||app!==m||p.hidden){vu=n;app=m;depuis=performance.now();","""  if(vu!==n&&deja.has(n)){let k=n;while(deja.has(k))k++;saut=k-n;vu=n;p.classList.add('ok');p.replaceChildren(el('span','Bravo, déjà fait !'),el('b','✓'));p.hidden=false;son(784,.12,'sine',.07,1.3);fait=performance.now()+1100;return}
  if(vu!==n||app!==m||p.hidden){vu=n;app=m;depuis=performance.now();""")
r("if(e[2](s)&&performance.now()-depuis>500)","if(deja.has(n)&&performance.now()-depuis>500)")
