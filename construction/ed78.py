# ---- chaque message attend que le joueur soit devant ce dont il parle
r("U('j',1270,","U('j',2230,")
r("  U('l',3480,()=>this.parole(0,'Allume cette lampe en passant : si tu tombes, tu repars de la dernière lampe allumée.',0,6500));\n","")
r("if(!this.lp.on&&Math.abs(h.x-ZJ(1340))<50)this.allume(this.lp);","if(!this.lp.on&&Math.abs(h.x-ZJ(1340))<50){this.allume(this.lp);this.parole(0,'Cette lampe est allumée. Si tu tombes, tu repars d’ici.',0,4200)}")
r("U('m',ZJ(1660),","U('m',ZJ(1820),")
r("if(h.x>ZJ(2800)&&h.x<ZJ(3180)&&t-this.t0>90000","if(h.x>ZJ(3000)&&h.x<ZJ(3180)&&t-this.t0>90000")
r("this.une('q',h.x>6700&&","this.une('q',h.x>6830&&")
# un conseil lié à un lieu disparaît de la file si le joueur est déjà parti plus loin
r("function dit(t,ms=4200,qui){ligne.ajoute({t,ms,qui})}","function dit(t,ms=4200,qui,ici){ligne.ajoute({t,ms,qui,ici:ici?window.partie?.h?.x:null})}")
r("this.q=this.q.filter(e=>e.exp>t&&e.sc===window.partie);","this.q=this.q.filter(e=>e.exp>t&&e.sc===window.partie&&!(e.ici!=null&&Math.abs(e.ici-partie.h.x)>420));")
r("if(this.att[n]>s){this.att[n]=-15;dit(m,5500)}","if(this.att[n]>s){this.att[n]=-15;dit(m,5500,undefined,1)}")
r("if(this.att[n]>s){this.att[n]=-18;dit(m,5000)}","if(this.att[n]>s){this.att[n]=-18;dit(m,5000,undefined,1)}")
r("this.dits[n]=1;dit(m,5200)}};","this.dits[n]=1;dit(m,5200,undefined,1)}};")
r("window.partie=this;$('hud').hidden=false;this.va();if(!q)dit('Cette fois","window.partie=this;$('hud').hidden=false;this.va();if(!q)dit('Cette fois")
# ---- une seule voix à la fois, et le moins possible à la suite
r("if(!this.on){this.on=1;musique.sourdine(2)}this.e=e;e.suivi?.(e.x);await Promise.race([this.un(e),new Promise(r=>setTimeout(r,9000+e.t.length*130))]);if(n!==this.n)return;","if(!this.on){this.on=1;musique.sourdine(2)}this.e=e;e.suivi?.(e.x);let trop;await Promise.race([this.un(e),new Promise(r=>trop=setTimeout(r,9000+e.t.length*130))]);clearTimeout(trop);if(n!==this.n)return;this.arrete_();")
r("await new Promise(ok=>{const o=ac.createBufferSource()","this.arrete_();await new Promise(ok=>{const o=ac.createBufferSource()")
r(" tait(){this.n++;"," // jamais deux enregistrements en même temps : l'ancien s'arrête avant que le nouveau parte\n arrete_(){const s=this.s;this.s=null;if(s){s.onended=null;try{s.stop()}catch{}}},\n tait(){this.n++;")
r("if(vite)this.coupe();if(leger&&this.q.length>1)return;","if(vite)this.coupe();\n  // pendant le jeu, on n'empile pas les phrases : une seule peut attendre, et pas plus de cinq secondes\n  const file=!suivi&&!vite&&!prio&&$('pan').hidden&&$('intro').hidden;if(file&&this.on&&(leger||this.q.length))return;")
r("exp:leger?performance.now()+6000:Infinity","exp:file&&this.on?performance.now()+5000:leger?performance.now()+6000:Infinity")
# ---- les scènes jouées remplacent l'ancienne introduction ; un morceau du rêve revient après chaque niveau
i=s.index("/* ---- l'introduction : cinq images peintes");j=s.index("// fin de niveau : roulement",i);s=s[:i]+rd('reve.js')+s[j:]
r("fermer(()=>{const p=$('passage');p.classList.add('on');son(200,1.200,'sine',.12,4);setTimeout(()=>{this.registry.set('direct',1);this.scene.start(B.suite||'jerusalem');setTimeout(()=>p.classList.remove('on'),600)},900)})}","fermer(()=>reve.montre(N,()=>{const p=$('passage');p.classList.add('on');son(200,1.200,'sine',.12,4);setTimeout(()=>{this.registry.set('direct',1);this.scene.start(B.suite||'jerusalem');setTimeout(()=>p.classList.remove('on'),600)},900)}))}")
r("const nv=el('button','Niveaux');","if(A3){const rv=el('button','Mon rêve');rv.onclick=()=>fermer(()=>reve.ouvre(()=>partie.va()));d.append(rv)}const nv=el('button','Niveaux');")
r("uniques:[...tresor.uniques],partie:","uniques:[...tresor.uniques],reve:reve.vus,partie:")
r("tresor.qui=TROUPE.some(p=>p.k===o.perso)?o.perso:'toi';","tresor.qui=TROUPE.some(p=>p.k===o.perso)?o.perso:'toi';reve.vus=L(o.reve,40).filter(n=>REVES[n]);try{localStorage.reve=JSON.stringify(reve.vus)}catch{}")
r("</style></head>","#introt{min-height:1.4em}\n</style></head>")
import glob
i=s.index('id="clips"');i=s.index('>',i)+1;j=s.index('</script>',i);C=json.loads(s[i:j])
for f in sorted(glob.glob('/tmp/w/tts/prises/*.json')):
    q=json.load(open(f));P=q['p']
    if q['neuf']:C[q['k']]=P[q['choix'] if q.get('choix') in P else 'q' if 'q' in P else 'a']['b']
s=s[:i]+json.dumps(C,ensure_ascii=False)+s[j:]
for k in [k for k in C if k.startswith('il y a environ trois mille') or k.startswith('0|allume cette lampe')]:print('retirée',k[:40])
r("</style></head>",'</style><meta name="robots" content="noindex,nofollow,noarchive"></head>')
