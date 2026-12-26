# 2.9.2 : jamais de scène en 3D pendant que les dessins arrivent ; on attend chaque scène
r("const avance=()=>{if(fini||li?.c&&!li.fait)return;","""let attend=0;const avance=()=>{if(fini||attend||li?.c&&!li.fait)return;{const s=L[n+1];if(s&&peints.liste(s.d)&&!peints.pret(s.d)&&!avance.tard){attend=1;clearTimeout(w);if(n<0)t.textContent='…';Promise.race([peints.prepare([s.d]),new Promise(f=>setTimeout(f,40000))]).then(()=>{attend=0;avance.tard=!peints.pret(s.d);avance();avance.tard=0});return}}""")
a=s.index("{const l=[...new Set(L.map(x=>x.d))];l.every(");b=s.index("raf=requestAnimationFrame(tour);$('introv').focus()}",a)
s=s[:a]+"peints.suite(L.map(x=>x.d));avance();"+s[b:]
# les dessins de l'intro se chargent dès l'accueil
r("const intro=suite=>{","setTimeout(()=>{let l=0;try{l=localStorage.sansintro}catch{}if(!l)peints.suite(INTRO.map(x=>x.d)).then(()=>['heroine1','heroine1_b','heroine2','heroine2_b','heroine3','heroine3_b','fond_chambre_heroine'].forEach(n=>peints.charge(n)))},300);\nconst intro=suite=>{")
# la course : grandes foulées, un temps en l'air, le corps descend sur l'appui et rebondit
a=s.index("const CLES=[[0,");b=s.index("function foulee(k)",a)
s=s[:a]+"const CLES=[[0,.62,.2,-.25],[.09,.55,1.12,.05],[.19,.03,1.05,.12],[.3,-.72,.25,.75],[.42,-.72,1.15,1.1],[.56,-.02,1.95,.8],[.7,.95,1.7,.2],[.83,1.24,1.02,-.1],[.93,1.02,.42,-.25],[1,.62,.2,-.25]];\n"+s[b:]
r("P=CLES[i?i-1:7],S=CLES[i+2>8?1:i+2]","P=CLES[i?i-1:CLES.length-2],S=CLES[i+2>CLES.length-1?1:i+2]")
a=s.index("function course(k,");b=s.index("\n",a)
s=s[:a]+"""
// hauteur du bassin : la jambe d'appui touche toujours le sol, puis les deux pieds décollent
const PAS_=142,APPUI=[5.4,4.9,4.8,5,5.4,5.8,6.1,6.2,5.9,5.2,4.6,4.4],appui=k=>{k=((k%.5)+.5)%.5*40;if(k<11){const i=k|0;return APPUI[i]+(APPUI[i+1]-APPUI[i])*(k-i)}const u=(k-11)/9;return 4.4+u-4*u*(1-u)*6.5};
function course(k,f=1,l=.24){const[a,b,e]=foulee(k),[c,d,g]=foulee(k+.5),s=Math.cos(k*6.283),y=appui(k);return{j1:(a+l)*f,p1:.12+(b-.12)*f,j2:(c+l)*f,p2:.12+(d-.12)*f,b1:(-s*.98-.12)*f,b2:(s*.98-.12)*f,c1:1.35-.25*s*f,c2:1.35+.25*s*f,l:l*f,y:y*f,q:-.3,e1:e*f,e2:g*f,ch:(y-3)*-.02*f,t:-.03*f}}"""+s[b:]
r("ph+=vit*dt/1000*.066;","ph+=vit*dt/1000*6.283/PAS_;")
r("b.peint?.86:1.080)","vit>20&&sol?1.12:b.peint?.95:1.080)")
r("ph+=dt*(cr?.0125:.002)","ph+=dt*(cr?.0098:.002)")
