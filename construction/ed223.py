# deux fenêtres du jeu ouvertes : seule la dernière touchée garde le son. Une fenêtre cachée se taisait déjà ; deux fenêtres côte à côte, non.
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
r("const sortie_={t:-1,","""let ailleurs=0;const cachee=()=>document.hidden||!!ailleurs;
{let c=null;try{c=new BroadcastChannel('manuscrit-son')}catch{}
 const ici=()=>{if(document.hidden)return;c?.postMessage(1);if(!ailleurs)return;ailleurs=0;if(!muet)ac?.resume().catch(()=>{});if($('titre').hidden)musique.joue();voix.tourne()};
 if(c){c.onmessage=()=>{if(ailleurs)return;ailleurs=1;musique.arrete();voix.attend();ac?.suspend().catch(()=>{})};let d=0;for(const n of['pointerdown','keydown','focus'])addEventListener(n,()=>{const t=performance.now();if(!ailleurs&&t-d<1000)return;d=t;ici()},true);document.addEventListener('visibilitychange',ici)}}
const sortie_={t:-1,""")
r("joue(){if(this.on||muet||this.pause_)return;","joue(){if(this.on||muet||this.pause_||ailleurs)return;")
for a in("muet||document.hidden?0:musique.vol","if(!document.hidden)ac.resume()","if(this.on||document.hidden||this.tient","if(!ac||muet||document.hidden){this.fige","if(muet||document.hidden||!musique.v)return;reveille()","!voix.on&&!document.hidden;","||voix.q.length||document.hidden)return veille"):r(a,a.replace("document.hidden","cachee()"))
