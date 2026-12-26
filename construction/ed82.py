# ---- 1.6.0 : noms cachés et accès de test, ambiances musicales, sons du lieu, silences, film du rêve, textes sur papyrus
import json,os
rd=lambda f:open('/tmp/w/'+f).read()
R_=json.load(open('/tmp/w/reglages.json')) if os.path.exists('/tmp/w/reglages.json') else {}
r("const STYLES={",rd('atelier.js').replace('/*REGL*/{}',json.dumps({'plein':1500,'coup':6,'duree':9,'vitesse':330,'saut':720,'silence':1,**R_}))+rd('sons.js')+"const STYLES={")
# réglages de la sphère
s=s.replace('souffle.plus(k/1500)','souffle.plus(k/REGL.plein)').replace('souffle.moins(.06)','souffle.moins(REGL.coup/100)').replace('this.t=9000;','this.t=REGL.duree*1000;').replace('this.t/9000','this.t/(REGL.duree*1000)').replace('souffle.on?330:250','souffle.on?REGL.vitesse:250').replace('souffle.on?-720:-640','souffle.on?-REGL.saut:-640')
assert s.count('REGL.')>=7,s.count('REGL.')
# personnages et niveaux
r("const ouvert_=p=>!p.niv","const ouvert_=p=>!!essai||!p.niv")
r("nom.textContent=secret(p)?'?':p.nom;txt.textContent=secret(p)?'On le découvre en jouant : '+p.niv.toLowerCase()+'.':p.dit","nom.textContent=ok?p.nom:'?';txt.textContent=secret(p)?'Tu le découvriras en jouant.':!ok?'Qui est-ce ? Tu le sauras en jouant avec ce personnage.':p.dit")
r("'Acheter pour '+p.prix","'Obtenir pour '+p.prix")
r("el('b',secret(p)?'?':p.nom)","el('b',ok?p.nom:'?')")
r("(secret(p)?'Personnage à découvrir':p.nom)","(ok?p.nom:'Personnage à découvrir')")
r("const b=el('button',n);b.onclick=()=>fermer(()=>{voix.coupe();ligne.vide();$('titre').hidden=true;","const su=essai||visites.has(k),b=el('button',su?n:'?');b.disabled=!su;if(!su)b.setAttribute('aria-label','Niveau à découvrir');b.onclick=()=>fermer(()=>{voix.coupe();ligne.vide();$('titre').hidden=true;")
r("tete(c,'Choisis un niveau');","tete(c,'Choisis un niveau');c.append(el('p',essai?'Accès de test : tout est ouvert, comme dans l’atelier.':'Les lieux que tu as déjà visités.','info'));")
r("const f=el('button','Fermer','go');f.onclick=()=>fermer(ret);c.append(copie.boutons(1),f)})};$('niveaux')","const f=el('button','Fermer','go');f.onclick=()=>fermer(ret);if(essai){const t=el('div',null,'choix'),a=(n,g)=>{const b=el('button',n);b.onclick=g;t.append(b)};a('Remplir la sphère',()=>{souffle.on=0;souffle.v=.99;souffle.plus(.02);fermer(ret)});a('Voir le film du rêve',()=>fermer(()=>reve.film(()=>ret?.())));a('Voir comme un joueur',()=>{atelierMet(0);if(location.hash==='#atelier')try{history.replaceState(null,'','#joueur')}catch{}fermer(()=>niveaux_(ret))});c.append(t)}c.append(copie.boutons(1),f)})};$('niveaux')")
s=s.replace("ent&&p.i!==undefined?'à écouter':'':p.l||''","ent&&p.i!==undefined?'à écouter':'':lieuSu(p.l||'')").replace("'Psaume à trouver : '+p.l","'Psaume à trouver : '+lieuSu(p.l)")
# une ambiance choisie par le joueur, un air différent à chaque niveau
r("const musique={","const AMBI={auto:'Voyage',electro:'Électro',arcade:'Arcade',lofi:'Lo-fi',epique:'Épique'},airs_={};const versionA=(a,p)=>a==='auto'?STYLES[p]:airs_[a+p]||(airs_[a+p]=Object.assign(Object.create(STYLES[a]),{acc:STYLES[p].acc,air:STYLES[p].air,doux:null,bpm:Math.round(STYLES[a].bpm+(STYLES[p].bpm-112)*.35)}));\nconst musique={")
r("const k=this.style==='auto'?PISTES[window.partie?.scene.key]||'electro':this.style,s=STYLES[k];if(k!==this.piste){this.piste=k;this.pas=k==='electro'?0:64}","const pi=PISTES[window.partie?.scene.key]||'electro',k=this.style+pi,s=versionA(this.style,pi);if(k!==this.piste){this.piste=k;this.pas=pi==='electro'&&this.style==='auto'?0:64}")
r("el('span','Musique')","el('span','Ambiance musicale')");r("el('button',k==='auto'?'Une par niveau':STYLES[k].nom)","el('button',AMBI[k])")
r("if(STYLES[localStorage.musique2])","if(AMBI[localStorage.musique2])")
# un silence entre deux paroles
r("a.push({t,x,suivi,qui,leger,","a.push({t,x,suivi,qui,leger,vite,")
r("this.e=e;e.suivi?.(e.x);let trop;","this.e=e;{const w=e.vite?0:REGL.silence*1000-(performance.now()-(this.fin||-1e9));if(w>30){await new Promise(r=>setTimeout(r,w));if(n!==this.n)return}}e.suivi?.(e.x);let trop;")
r("clearTimeout(trop);if(n!==this.n)return;this.arrete_();","clearTimeout(trop);if(n!==this.n)return;this.fin=performance.now();this.arrete_();")
r("this.cache();this.w=setTimeout(()=>this.suit(),280)}","this.cache();this.w=setTimeout(()=>this.suit(),e.qui!=null?REGL.silence*1000:500)}")
r("w=setTimeout(()=>!fini&&n===k&&avance(),550)","w=setTimeout(()=>!fini&&n===k&&avance(),450+REGL.silence*600)")
# le film du rêve
r("/* un morceau du rêve revient après","/* un morceau du rêve revient après")
i=s.index("const reve={vus:");j=s.index("\n",s.index(" ouvre(ret){panneau(c=>{tete(c,'Mon rêve')",i));s=s[:j+1]+rd('film.js')+s[j+1:]
r("const cle=li.d+(li.f??'');","nature.film=li.d;const cle=li.d+(li.f??'')+(li.vus?.length??'');");r("D=decor(li.d,{f:li.f})","D=decor(li.d,{f:li.f,vus:li.vus})")
r("c.globalAlpha=1;c.fillStyle='#ffe9c044';","c.globalAlpha=1;if(o.vus)visions(c,o.vus);c.fillStyle='#ffe9c044';")
r("cinema([{d:'reve',f,q:'heros',a:'toi',t:r[0]},{d:'reve',f,q:'jesus',a:'jesus',g:r[1],t:r[2],ms:2600}],suite)","const vus=[...this.vus];let deja=0;try{deja=localStorage.film}catch{}cinema([{d:'reve',f,vus,q:'heros',a:'toi',t:r[0]},{d:'reve',f,vus,q:'jesus',a:'jesus',g:r[1],t:r[2],ms:2600}],()=>this.tout()&&!deja?this.film(suite):suite())")
r("const f=el('button','Fermer','go');f.onclick=()=>{voix.coupe();fermer(ret)};c.append(f)})}};\n/* ---- le rêve en entier","const d=el('div',null,'choix'),f=el('button','Fermer','go');f.onclick=()=>{voix.coupe();fermer(ret)};d.append(f);if(this.tout()){const b=el('button','Revoir tout le rêve');b.onclick=()=>{voix.coupe();fermer(()=>this.film(()=>this.ouvre(ret)))};d.append(b)}c.append(d)})}};\n/* ---- le rêve en entier")
# les textes du décor : écrits à l'encre sur une bande de papyrus
r("const POLICE={","""{const P=Phaser.GameObjects.Text.prototype,U=P.updateText,ENCRE='#2e1a0e';
 P.updateText=function(){const y=this.style,t=this._text||'',b=y.backgroundColor==='#fff4dc'||this.papyrus===2;if(!t||!(b||(t.length>20||t.includes('\\n'))&&!y.backgroundColor)||y.fontFamily?.includes('Lalezar'))return U.call(this);
  if(b)this.papyrus=2;const c=y.color,e=y.strokeThickness;y.backgroundColor=null;y.strokeThickness=0;y.color=ENCRE;const p=this.padding;p.left=p.right=30;p.top=p.bottom=13;U.call(this);y.color=c;y.strokeThickness=e;
  const x=this.context,k=y.resolution,W=this.width,H=this.height;let g=t.length*7+3;const h=()=>(g=(g*73+41)%997)/997;x.save();x.scale(k,k);x.globalCompositeOperation='destination-over';
  // les deux bouts roulés, puis la feuille aux bords irréguliers
  for(const a of[5,W-15]){const q=x.createLinearGradient(a,0,a+10,0);q.addColorStop(0,'#8a5a2c');q.addColorStop(.45,'#f0d59c');q.addColorStop(1,'#7a4c24');x.fillStyle=q;x.beginPath();x.roundRect(a,1,10,H-2,5);x.fill()}
  x.strokeStyle='#b98d4e55';x.lineWidth=1;for(let v=8;v<H-5;v+=5+h()*4){x.beginPath();x.moveTo(12,v);x.lineTo(W-12,v+h()*2-1);x.stroke()}
  const q=x.createLinearGradient(0,0,0,H);q.addColorStop(0,'#f3dfae');q.addColorStop(.6,'#ead09a');q.addColorStop(1,'#d9b878');x.fillStyle=q;x.beginPath();x.moveTo(10,5);for(let v=20;v<W-12;v+=14)x.lineTo(v,4+h()*3);x.lineTo(W-10,5);x.lineTo(W-10,H-5);for(let v=W-20;v>12;v-=14)x.lineTo(v,H-4-h()*3);x.lineTo(10,H-5);x.closePath();x.fill();x.restore();
  if(this.renderer?.gl)this.frame.source.glTexture=this.renderer.canvasToTexture(this.canvas,this.frame.source.glTexture,!0);return this}}
const POLICE={""")
# la définition d'un mot : un morceau de papyrus déchiré, glissé dans le manuscrit
i=s.index(".def{position:sticky");j=s.index(".def b{",i);s=s[:i]+""".def{position:sticky;bottom:-4px;margin:16px -6px 0;padding:18px 34px 20px;font-size:18px;color:#3a2413;isolation:isolate;transform:rotate(-.5deg);filter:drop-shadow(0 5px 5px #3a201055);animation:glisse .45s ease-out}.def::before{content:'';position:absolute;inset:0;z-index:-1;background:repeating-linear-gradient(1deg,#a9773a22 0 1px,transparent 1px 6px),repeating-linear-gradient(91deg,#a9773a16 0 1px,transparent 1px 9px),radial-gradient(120% 160% at 50% 40%,#e7c88c,#c99a55 92%);clip-path:polygon(0 9%,4% 3%,9% 8%,15% 2%,22% 7%,29% 3%,37% 9%,45% 2%,53% 6%,61% 1%,68% 8%,76% 3%,83% 7%,90% 1%,96% 6%,100% 12%,98.4% 26%,99.6% 41%,98% 56%,99.5% 71%,98.2% 86%,95% 96%,88% 91%,80% 98%,72% 92%,64% 99%,55% 93%,47% 98%,39% 92%,30% 99%,22% 93%,14% 98%,6% 92%,1% 96%,1.8% 80%,.3% 65%,1.9% 48%,.4% 31%)}@keyframes glisse{from{opacity:0;transform:translateY(26px) rotate(2deg)}}@media(prefers-reduced-motion:reduce){.def{animation:none}}"""+s[j:]

# toute phrase enregistrée doit être dans le jeu
i=s.index('id="clips"');i=s.index('>',i)+1;j=s.index('</script>',i);C=json.loads(s[i:j]);import glob
for f in sorted(glob.glob('/tmp/w/tts/prises/*.json')):
    q=json.load(open(f));c=q.get('choix','a');c=c if c in q['p'] else 'a'
    if q.get('choix') in('r','q','j'):C[q['k']]=q['p'][q['choix']]['b'];continue
    if (q['k'] not in C and q['neuf']) and c in q['p']:C[q['k']]=q['p'][c]['b'];print('ajoutée',q['k'][:50])
s=s[:i]+json.dumps(C,ensure_ascii=False)+s[j:]

# la vallée de David : sept cents pas de plus avant le géant, pour laisser finir le psaume 20
def plus700(t):return re.sub(r'(?<![\d.#\w])(\d{4})(?![\d\w.])',lambda m:str(int(m[1])+700) if 5800<int(m[1])<9000 else m[1],t)
i=s.index('const WS=[[');j=s.index('le Jéricho' if 0 else '/* ------------------------------------------------------------------ Jéricho : un fleuve',i);z=plus700(s[i:j]);assert '[5800,1000,2150,500]' in z;z=z.replace('[5800,1000,2150,500]','[5800,1000,2850,500]').replace('[5860,1000]','X').replace('[6560,1000]','[5860,1000]').replace('[6050,950],','')
z=z.replace('const ETV=','const ETV=').replace(' ETV=[',' ETV=[[6050,950],[6180,950],[6310,950],[6520,950],');s=s[:i]+z+s[j:]
i=s.index(' LIEUX3.vallee=s=>{');j=s.index(' const fauve=()=>',i);s=s[:i]+plus700(s[i:j])+s[j:]
r("t=this.add.text(x,y+3,m,{...POLICE,fontSize:'20px'}).setOrigin(.5).setDepth(22);b.m=m;","t=this.add.text(x,y+3,m,{...POLICE,fontSize:'20px'}).setOrigin(.5).setDepth(22);if(t.width>98)t.setFontSize(20*98/t.width);b.m=m;")
