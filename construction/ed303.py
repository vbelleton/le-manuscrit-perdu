# ticket 158, première étape (d'après la proposition 204) : tout le livre dans « Mes psaumes », et des rouleaux vraiment cachés dans chaque lieu
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)

# où se cachent les rouleaux : [psaume, x, y] ; ils restent invisibles, avec une petite lueur, jusqu'à ce que le héros soit tout près
r("const psautier={","""const CACHES_PS={jerusalem:[[48,1265,705],[87,6435,705]],desert:[[1,2140,700],[42,4480,520]],grotte:[[142,1660,740],[130,4300,605]],mer:[[46,420,815],[93,6950,815]],ciel:[[8,5625,150],[125,3800,245]],bethesda:[[6,2485,715],[41,8250,815]],pains:[[136,835,700],[65,7470,690]],fosse:[[3,1900,235],[17,3260,705]],vallee:[[16,1500,690],[62,5000,580]],jericho:[[98,2100,895],[81,6660,600]],temple:[[100,700,690],[134,5575,475]]};
const PAGE_PS=4;
const psautier={""")
r("INSTR.forEach((I,i)=>o(I.ps,L[I.sc]).i=i);return this.t=","INSTR.forEach((I,i)=>o(I.ps,L[I.sc]).i=i);for(const k in CACHES_PS)for(const[n]of CACHES_PS[k])o(n).secret=1;return this.t=")
# qui avait déjà tout trouvé avant ces rouleaux garde le livre entier ; `rouleaux` marque une partie faite avec eux
r(" charge(L){this.vus=new Set(Array.isArray(L)?L.filter(n=>Number.isInteger(n)&&n>0&&n<151).slice(0,150):[]);this.garde()},",
  " charge(L,neuf){this.vus=new Set(Array.isArray(L)?L.filter(n=>Number.isInteger(n)&&n>0&&n<151).slice(0,150):[]);if(!neuf)this.ancien();this.garde()},\n ancien(){const T=this.tous();if(T.every(p=>p.secret||this.vus.has(p.n)))for(const p of T)this.vus.add(p.n)},",1)
r("'psaumes','lieuxvus'","'psaumes','rouleaux','lieuxvus'")
r("psa:[...psautier.vus],","psa:[...psautier.vus],rl:1,")
r("psautier.charge(o.psa);","psautier.charge(o.psa,o.rl);")
r(" garde(){try{localStorage.psaumes=JSON.stringify([...this.vus])}catch{}},"," garde(){try{localStorage.rouleaux=1;localStorage.psaumes=JSON.stringify([...this.vus])}catch{}},")
# un seul menu : les cent cinquante cases, sans dire où sont les rouleaux
r("k+(k>1?' psaumes trouvés':' psaume trouvé')+' sur '+T.length+'.'))","(k?k+(k>1?' psaumes trouvés':' psaume trouvé'):'Aucun psaume trouvé pour le moment')+'. Le livre en compte 150.'))")
r("L=fin?Array.from({length:150},(_,n)=>T.find(p=>p.n===n+1)||{n:n+1,v:[]}):T;","L=Array.from({length:150},(_,n)=>T.find(p=>p.n===n+1)||{n:n+1,v:[]});")
r("ok?'Psaume '+p.n:'Psaume à trouver : '+lieuSu(p.l))","ok?'Psaume '+p.n:'Psaume à trouver'+(p.l?' : '+lieuSu(p.l):''))")
# un psaume trouvé se lit en entier, quatre versets à la fois, à partir du verset rencontré
i=s.index(" lis(p,ret){const ent=p.i!==undefined");j=s.index("\nconst PSAUMES=",i)
s=s[:i]+""" lis(p,ret,page){const ent=p.i!==undefined&&instru.vus.includes(p.i);if(ent)return instru.lecture(INSTR[p.i],ret);const D=DECALE(p.n),vus=new Set(p.v.map(v=>+(/\\.(\\d+)/.exec(v.ref)||[])[1]));
  panneau(c=>{tete(c,'Psaume '+p.n);const u=el('div',null,'versets');u.tabIndex=0;c.append(u);const d=el('div',null,'choix'),av=el('button','← Page d’avant'),ap=el('button','Page suivante →'),f=el('button','Fermer','go'),no=el('p','','info');f.onclick=()=>fermer(ret);no.setAttribute('role','status');av.hidden=ap.hidden=true;
   d.append(av,ap);if(p.v.length){const b=el('button','Écouter');b.onclick=()=>voix.lit(p.v,{vite:1});d.append(b)}d.append(f);c.append(no,d);
   const montre=T=>{const N=Math.ceil(T.length/PAGE_PS),k=T.findIndex((_,i)=>vus.has(i+1+D)||!i&&vus.has(1));let q=page??(k<0?0:k/PAGE_PS|0);const va=()=>{u.replaceChildren(...T.slice(q*PAGE_PS,(q+1)*PAGE_PS).map((t,j)=>{const i=q*PAGE_PS+j,e=el('p');e.append(el('sup',D&&!i?'1-'+(1+D):String(i+1+D)),' '+t);if(vus.has(i+1+D))e.classList.add('su');return e}));u.scrollTop=0;no.textContent=N>1?'Page '+(q+1)+' sur '+N:'';av.hidden=ap.hidden=N<2;av.disabled=!q;ap.disabled=q>=N-1};av.onclick=()=>{q--;va();if(av.disabled)ap.focus()};ap.onclick=()=>{q++;va();if(ap.disabled)av.focus()};va()};
   const secours=()=>{u.replaceChildren();for(const v of p.v){const q=el('p',null);q.append('« '+v.t.replaceAll('\\n',' ')+' » ',el('b',v.ref));u.append(q)}if(!p.v.length)u.append(el('p','Le texte n’a pas pu se charger.'))};
   if(this.livre)montre(this.livre[p.n]);else{u.append(el('p','…'));fetch('psaumes.json').then(r=>{if(!r.ok)throw 0;return r.json()}).then(j=>{this.livre=j;if(u.isConnected)montre(j[p.n])}).catch(()=>u.isConnected&&secours())}})}};
{let m=1;try{m=localStorage.rouleaux}catch{}if(!m)setTimeout(()=>{psautier.ancien();psautier.garde()})}"""+s[j:]
r(".psautier button.entier{box-shadow:inset 0 0 0 3px #ffb52e}",".psautier button.entier{box-shadow:inset 0 0 0 3px #ffb52e}#carte .versets p.su{background:#ffe08a88;border-radius:8px}")
# les rouleaux dans les lieux
r(" seme(l,pris){this.et="," seme(l,pris){this.rls=(CACHES_PS[this.scene.key]||[]).filter(q=>!psautier.vus.has(q[0])).map(([n,x,y])=>({n,x,y,lueur:0}));this.et=")
r(" ramasse(){this.inscription();const t=this.time.now;",""" // un rouleau caché : une lueur au loin, il apparaît tout près, et il rejoint le livre sans arrêter le jeu
 rouleaux_(t){for(const e of this.rls||[]){if(e.pris)continue;const h=this.h,d=Math.hypot(e.x-h.x,e.y-h.y);
   if(!e.o){if(d<130&&this.textures.exists('bible')){e.des=t+260;this.eclat(e.x,e.y,0xffe2a6,12);[1175,1397,1760].forEach((f,i)=>son(f,.24,'sine',.06,1,i*.07));e.g=this.add.image(e.x,e.y,'halo').setBlendMode('ADD').setDepth(6).setAlpha(.5).setScale(.7);e.o=this.add.image(e.x,e.y,'bible').setDepth(7).setScale(0);this.tweens.add({targets:e.o,scale:.46,duration:260,ease:'Back.out',onComplete:()=>e.pris||this.tweens.add({targets:[e.o,e.g],y:'-=7',duration:1100,yoyo:true,repeat:-1,ease:'Sine.inOut'})})}else if(d<(this.yeux?900:420)&&t>e.lueur){e.lueur=t+(this.yeux?1300:4600);this.eclat(e.x,e.y,0xffe2a6,this.yeux?6:2)}continue}
   if(Math.abs(e.x-h.x)<42&&Math.abs(e.y-h.y)<52&&!(e.des>t)){e.pris=1;this.tweens.killTweensOf([e.o,e.g]);e.g.destroy();this.eclat(e.x,e.y,0xffe2a6,20);froisse(1);S.ok();this.gain(e.x,e.y-20,50);this.tweens.add({targets:e.o,x:()=>h.x,y:'-=70',scale:.1,alpha:.2,angle:20,duration:520,ease:'Sine.in',onComplete:()=>e.o.destroy()});psautier.gagne('Psaume '+e.n)}}}
 ramasse(){this.inscription();const t=this.time.now;this.rouleaux_(t);""")
# les psaumes trouvés d'abord, puis le reste du livre, en petit et scellé
r("const g=el('div',null,'psautier'),L=Array","const g=el('div',null,'psautier'),z=el('div',null,'psautier scelles'),L=Array")
r("b.append(el('b',ok?String(p.n):'?'),el('span',ok?ent&&p.i!==undefined?'à écouter':'':lieuSu(p.l||'')));","b.append(el('b',String(p.n)));if(ok&&ent&&p.i!==undefined)b.append(el('span','à écouter'));")
r("ok?'Psaume '+p.n:'Psaume à trouver'+(p.l?' : '+lieuSu(p.l):'')","ok?'Psaume '+p.n:'Psaume '+p.n+', à trouver'")
r("this.lis(p,()=>this.ouvre(ret)));g.append(b)}c.append(g);","this.lis(p,()=>this.ouvre(ret)));(ok?g:z).append(b)}if(g.childElementCount)c.append(g);if(z.childElementCount)c.append(el('p','À trouver','info'),z);")
r("#carte .versets p.su{",".psautier.scelles{grid-template-columns:repeat(auto-fill,minmax(46px,1fr));gap:5px}.psautier.scelles button{min-height:38px;padding:2px}.psautier.scelles button b{font-size:18px;opacity:.7}#carte .versets p.su{")
