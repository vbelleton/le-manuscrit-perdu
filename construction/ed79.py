r("if(manette.on){const u=el('button','Touches de la manette');","if(manette.manque()){const g=manette.branche(()=>g.textContent='Gauche et droite : activé');d.append(g)}if(manette.on){const u=el('button','Touches de la manette');")
# ---- le pain remplace les cœurs : « Ma nourriture est de faire la volonté de celui qui m'a envoyé » (Jean 4.34)
PAIN='M2.500 14.500C2.500 9.500 6.500 6 12 6s9.500 3.500 9.500 8.500c0 2.600-1.600 4-4 4h-11c-2.400 0-4-1.400-4-4z'
i=s.index("(_,i)=>i).map(i=>`<svg viewBox");j=s.index("</svg>`)",i)+7
s=s[:i]+"(_,i)=>i).map(i=>`<svg viewBox=\"0 0 24 24\"><path d=\""+PAIN+"\" fill=\"${i<n?'#e59a45':'#211a3a99'}\" stroke=\"#fff4dc\" stroke-width=\"1.500\"/>${i<n?'<path d=\"M7.500 9.500l2 3.500M11.500 8.500l2 3.500M15.500 9l2 3.500\" stroke=\"#fff0c4\" stroke-width=\"1.700\" stroke-linecap=\"round\" fill=\"none\"/>':''}</svg>`"+s[j:]
r("toile(sc,'coeur',34,34,c=>{const p=new Path2D('M12 21C4 15 2 11 2 7.500A5 5 0 0 1 12 6a5 5 0 0 1 10 1.500C22 11 20 15 12 21z');c.scale(1.400,1.400);c.fillStyle='#ff6b4a';c.fill(p);","toile(sc,'coeur',34,34,c=>{const p=new Path2D('"+PAIN+"');c.scale(1.400,1.400);c.fillStyle='#e59a45';c.fill(p);")
r("m=ms(g,ge('co',formeCo),mat('#ff4b3a',{emissive:'#8a0f10',emissiveIntensity:.5,roughness:.3}));return{g,maj(o,t){suit(g,o);m.rotation.y=Math.sin(t*.003)*.7}}","m=new T.Group();g.add(m);const cr=mat('#d9883a',{emissive:'#7a3a0a',emissiveIntensity:.45,roughness:.75}),mi=mat('#fff0c4',{emissive:'#8a6a2a',emissiveIntensity:.4,roughness:.9}),bo=ge('pa',()=>new T.SphereGeometry(1,24,16)),co=ge('pc',()=>new T.CapsuleGeometry(1.700,9,4,8));ms(m,bo,cr).scale.set(18,11,12);for(const x of[-8,0,8]){const q=ms(m,co,mi,x,8.800-Math.abs(x)*.12,3.500);q.rotation.set(.35,0,.45)}return{g,maj(o,t){suit(g,o);m.rotation.set(.25,Math.sin(t*.003)*.7,0)}}")
s=s.replace("this.eclat(c.x,c.y,0xff6b4a,14)","this.eclat(c.x,c.y,0xffc46b,14)").replace("this.eclat(h.x,h.y,0xff6b4a,14);S.ok();","this.eclat(h.x,h.y,0xffc46b,14);S.ok();if(!souffle.pain){souffle.pain=1;dit('« Ma nourriture est de faire la volonté de celui qui m’a envoyé. » (Jean 4.34)',5200)}")
# ---- la sphère bleue
r('<div id="pts" role="status"','<button id="esprit" aria-label="Souffle"><canvas width="112" height="112"></canvas><span id="touche2"></span><span id="fruit" aria-live="polite"></span></button><div id="pts" role="status"')
r("</style></head>" if s.count("</style></head>") else '</style><meta name="robots"',"""#hud #esprit{position:relative;flex:none;width:58px;height:58px;padding:0;background:none;border-radius:50%;margin:0 4px;align-self:flex-start;margin-top:-3px}#esprit canvas{width:58px;height:58px;display:block}#esprit.plein canvas{animation:esp 1s ease-in-out infinite alternate;filter:drop-shadow(0 0 10px #6fc8ff)}#esprit.souffle canvas{filter:drop-shadow(0 0 14px #9be4ff)}@keyframes esp{to{transform:scale(1.13)}}
#touche2{position:absolute;left:50%;top:62px;transform:translateX(-50%);white-space:nowrap;font-size:14px;font-weight:700;color:#d8f3ff;text-shadow:0 1px 4px #0a1040,0 0 2px #0a1040}#fruit{position:absolute;left:50%;top:60px;white-space:nowrap;font:400 24px Lalezar,Rubik,sans-serif;color:#bfeaff;text-shadow:0 2px 6px #0a1040,0 0 2px #0a1040;opacity:0;transform:translateX(-50%);pointer-events:none}#fruit.vu{animation:fru 2.6s ease-out}#esprit.plein #fruit{top:80px}@keyframes fru{0%{opacity:0;transform:translate(-50%,-14px) scale(.7)}18%{opacity:1;transform:translate(-50%,0)}75%{opacity:1}100%{opacity:0;transform:translate(-50%,12px)}}
@media(max-width:480px){#hud #esprit,#esprit canvas{width:44px;height:44px}#touche2,#fruit{top:48px}}@media(prefers-reduced-motion:reduce){#esprit.plein canvas{animation:none}}
</style><meta name="robots\"""")
r("let bravoT;",rd('souffle.js')+"let bravoT;")
r("plus(k){this.n+=k;","plus(k){souffle.plus(k/1500);this.n+=k;")
assert s.count("blesse(x){if(this.time.now<this.invu")==3
s=s.replace("blesse(x){if(this.time.now<this.invu","blesse(x){if(souffle.on||this.time.now<this.invu").replace("S.mal();coeurs(--this.coeur);this.cameras","S.mal();souffle.moins(.06);coeurs(--this.coeur);this.cameras")
r("const vm=this.garde?120:250;","souffle.maj(this,dt);const vm=this.garde?120:souffle.on?330:250;")
r("if(t-this.sol<110){b.setVelocityY(-640);","if(t-this.sol<110){b.setVelocityY(souffle.on?-720:-640);")
r("if(Math.abs(e.x-this.h.x)<34&&Math.abs(e.y-this.h.y)<48&&!(e.des>t))this.range_(e)","if((Math.abs(e.x-this.h.x)<34&&Math.abs(e.y-this.h.y)<48||souffle.on&&d<210)&&!(e.des>t))this.range_(e)")
r("reve:reve.vus,partie:","reve:reve.vus,souffle:souffle.on?0:souffle.v,partie:")
r("reve.vus=L(o.reve,40)","souffle.charge(o.souffle);reve.vus=L(o.reve,40)")
# à la manette
r("x:['b3','b8'],b:['b4','b5','b6','b7'],st:['b9']},\n  autre","x:['b3','b8'],b:['b4','b6'],e:['b5','b7'],st:['b9']},\n  autre")
r("x:['b3','b8'],b:['b4','b5','b6','b7'],st:['b9']},\n  sega","x:['b3','b8'],b:['b4','b6'],e:['b5','b7'],st:['b9']},\n  sega")
r("b:['b0','b4'],st:['b9']}}","b:['b0'],e:['b4','b8'],st:['b9']}}")
r("x:['b3','b8'],b:['b0'],e:['b4','b8']","x:['b3'],b:['b0'],e:['b4','b8']")
r("b:L(...[4,5,6,7].map(i=>/^b/.test(c[i])?c[i]:null))","b:L(...[4,6].map(i=>/^b/.test(c[i])?c[i]:null)),e:L(...[5,7].map(i=>/^b/.test(c[i])?c[i]:null))")
r("['b','Bouclier'],","['b','Bouclier'],['e','Sphère bleue pleine'],")
r("if(neuf('st'))$('pause').click();","if(neuf('e'))souffle.lance();if(neuf('st'))$('pause').click();")
r("M.active=()=>!!actif;","M.nomme=k=>nomme((plan[k]||PLANS.std[k])[0]||'b5');M.active=()=>!!actif;")
