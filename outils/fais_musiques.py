# fabrique outils/musiques.html depuis outils/musiques.json : [[cle, niveau, [[titre, auteur, adresse, duree, pourquoi]…]]…]
import json,os,html
D=os.path.dirname(os.path.abspath(__file__));L=json.load(open(D+'/musiques.json'))
# les morceaux du jeu sont lus dans le jeu lui-même
import re
J=[(k,f,n,d,t) for k,f,n,d,t in re.findall(r"(\w+):\{f:'([^']+)',nom:'([^']+)',d:([\d.]+),dt:([\d.]+)",re.search(r"const VRAIES=(.*?)\}\};",open(D+'/../index.html').read(),re.S)[1])]
NIV={k:t for k,t,_ in L};DANS={(k,n.split(' (')[0]) for k,f,n,d,t in J}
ORDRE=[k for k,_,_ in L];J.sort(key=lambda x:ORDRE.index(x[0]))
JEU=''.join(f'<div class="jeu"><h3>{html.escape(NIV[k])} : {html.escape(n)}</h3><div class="b"><button type="button" data-j="{f}">Écouter</button><button type="button" data-x="{f}">Danger</button></div></div>\n' for k,f,n,d,t in J)
BOU='{'+','.join(f"'{f}':{{d:{d},dt:{t}}}" for k,f,n,d,t in J)+'}'
e=html.escape;B=[]
for k,t,m in L:
    c=[]
    for n,a,u,d,p in m:
        dedans=any(q==k and n.startswith(x) for q,x in DANS)
        c.append(f'<article data-t="{e(n)}" data-n="{e(t)}"><h3>{e(n)}</h3><p class="a">{e(a)}, {e(d)}</p><audio controls preload="none" src="{e(u)}"></audio><p>{e(p)}</p>'+('<p class="ok">Déjà dans le jeu</p>' if dedans else '')+'<div class="b"><button type="button" aria-pressed="false">À garder</button><a href="'+e(u)+'" target="_blank" rel="noopener">Ouvrir le fichier</a></div></article>')
    B.append(f'<section id="{e(k)}"><h2>{e(t)}</h2><div class="g">{"".join(c)}</div></section>')
open(D+'/musiques.html','w').write('''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Musiques à écouter</title>
<style>
body{font-family:system-ui,sans-serif;margin:0;padding:0 16px 40px;background:#1b1530;color:#f3eefc;line-height:1.45}
header{position:sticky;top:0;background:#1b1530;padding:12px 0 10px;z-index:5;border-bottom:1px solid #443a66}
h1{font-size:20px;margin:0 0 6px}h2{font-size:18px;margin:26px 0 10px;scroll-margin-top:150px}h3{font-size:16px;margin:0}
a{color:#9fe0d6}nav a{margin-right:14px}p{margin:6px 0}.a{color:#c9bfe6;font-size:14px}
.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,290px),1fr));gap:12px}
article,.jeu{background:#2a2147;border-radius:10px;padding:14px}article.garde{outline:3px solid #ffd34d}
audio{width:100%;margin:8px 0}.b{display:flex;gap:14px;align-items:center;margin-top:8px}
button{font:inherit;border:0;border-radius:6px;padding:9px 14px;background:#4a3d78;color:#fff;cursor:pointer}button[aria-pressed=true]{background:#ffd34d;color:#2a2047}
.ok{color:#8fe3a8}#msg:not(:empty){color:#ffb9a6}small{color:#c9bfe6}
</style></head><body>
<header><h1>Musiques à écouter</h1><nav><a href="inventaire.html">Inventaire</a><a href="modeles.html">Modèles en 3D</a><a href="textes.html">Textes et voix</a></nav>
<p><button type="button" id="copie">Copier les morceaux gardés</button> <span id="n"></span> <span id="msg" role="status"></span></p></header>
<section id="jeu"><h2>Déjà dans le jeu, calme ou tendu</h2><p>Les percussions s’ajoutent à la musique quand un danger approche.</p><div class="g">
'''+JEU+'''</div></section>
<p>Trois propositions par niveau. Les morceaux arrivent directement du site de leur auteur.</p>
'''+''.join(B)+'''
<p><small>Tous ces morceaux sont publiés par leurs auteurs sous licence <a href="https://creativecommons.org/licenses/by/4.0/deed.fr">Creative Commons Attribution 4.0</a>. L’auteur est nommé dans le jeu pour chaque morceau utilisé.</small></p>
<script>
const $=i=>document.getElementById(i),tous=[...document.querySelectorAll('article')];let G=[];try{G=JSON.parse(localStorage.musiques175||'[]')}catch{}
const cle=a=>a.dataset.n+' : '+a.dataset.t,montre=()=>{for(const a of tous){const g=G.includes(cle(a));a.classList.toggle('garde',g);a.querySelector('button').setAttribute('aria-pressed',g)}$('n').textContent=G.length?G.length+(G.length>1?' gardés':' gardé'):''};
for(const a of tous){const s=a.querySelector('audio');a.querySelector('button').onclick=()=>{const k=cle(a);G=G.includes(k)?G.filter(x=>x!==k):[...G,k];try{localStorage.musiques175=JSON.stringify(G)}catch{}montre()};
 s.onplay=()=>{for(const o of tous)if(o!==a)o.querySelector('audio').pause();arrete()};s.onerror=()=>{if(!a.querySelector('.err')){const p=document.createElement('p');p.className='err';p.textContent='Ce morceau ne répond pas ici. Utilise « Ouvrir le fichier ».';s.after(p)}}}
$('copie').onclick=async()=>{const t=G.length?'Musiques gardées\\n'+G.join('\\n'):'';if(!t){$('msg').textContent='Choisis d’abord un morceau avec « À garder ».';return}try{await navigator.clipboard.writeText(t);$('msg').textContent='Copié.'}catch{prompt('Copie ce texte :',t)}};
let ac,on=null;const arrete=()=>{if(!on)return;for(const s of on.s)try{s.stop()}catch{}on=null;etat()},etat=()=>{document.querySelectorAll('[data-j]').forEach(b=>{b.textContent=on?.n===b.dataset.j?'Arrêter':'Écouter'});document.querySelectorAll('[data-x]').forEach(b=>b.setAttribute('aria-pressed',on?.n===b.dataset.x&&!!on.d))};
const joue=async(n,d)=>{arrete();tous.forEach(a=>a.querySelector('audio').pause());ac=ac||new AudioContext();ac.resume();try{const[A,B]=await Promise.all(['','-tension'].map(x=>fetch('../musique/'+n+x+'.mp3').then(r=>{if(!r.ok)throw 0;return r.arrayBuffer()}).then(b=>ac.decodeAudioData(b)))),f=b=>{const s=ac.createBufferSource(),g=ac.createGain();s.buffer=b;s.loop=true;s.connect(g).connect(ac.destination);return[s,g]},[s,g]=f(A),[t,h]=f(B);
 const F=BOUCLES[n];s.loopStart=.2;s.loopEnd=.2+F.d;t.loopStart=.2;t.loopEnd=.2+F.dt;g.gain.value=.6;h.gain.value=d?.6:0;const T=ac.currentTime+.05;s.start(T,.2);t.start(T,.2);on={n,d,s:[s,t],h};etat()}catch{$('msg').textContent='La musique du jeu n’a pas pu se charger.'}};
const BOUCLES='''+BOU+''';
document.querySelectorAll('[data-j]').forEach(b=>b.onclick=()=>on?.n===b.dataset.j?arrete():joue(b.dataset.j,0));
document.querySelectorAll('[data-x]').forEach(b=>b.onclick=()=>{if(on?.n!==b.dataset.x)return joue(b.dataset.x,1);on.d=on.d?0:1;on.h.gain.setTargetAtTime(on.d?.6:0,ac.currentTime,.4);etat()});montre()
</script></body></html>''')
print(sum(len(m) for _,_,m in L),'morceaux')
