# 2.14.0 : l'ennemi du Temple ment ; on lui répond par la Parole, comme Jésus au désert, puis on prie en langues
import glob as _g,json as _j,base64 as _b,os as _o
# les prières enregistrées : une brève par langue et par voix, une longue pour l'ennemi final
_i=s.index('>',s.index('id="clips"'))+1;_f=s.index('</script>',_i);_C=_j.loads(s[_i:_f])
for _p in sorted(_g.glob('/tmp/w/tts/prieres/*.mp3')):
    _n,_q=_o.path.basename(_p)[:-4].rsplit('_',1);_C['priere'+_q+'|'+_n]=_b.b64encode(open(_p,'rb').read()).decode()
s=s[:_i]+_j.dumps(_C,ensure_ascii=False)+s[_f:]
r("const LUMIERES={","""const RUSES={temple:[
 {m:'Dieu ne viendra jamais ici. Cette porte restera fermée.',v:V.linteaux,i:'Cherche la parole qui parle des portes.'},
 {m:'Ici, tout s’achète. Même Dieu a un prix.',v:{ref:'Jean 2.16',t:'Ne faites pas de la maison de mon Père une maison de trafic.'},i:'Pense aux tables que tu as vues tomber.'},
 {m:'Tu perds ton temps dans ce lieu. Tu serais mieux ailleurs.',v:V.mieux,i:'Un psaume compare un jour ici à mille jours ailleurs.'},
 {m:'Tais-toi. Dieu n’a pas besoin de ta voix.',v:V.respire,i:'Souviens-toi du dernier psaume, celui de l’orchestre.'}]};
/* ---- l'ennemi qui ment : on relit les paroles du lieu, on répond « Il est écrit », puis la prière le chasse */
const menteur={melange(a){a=[...a];for(let i=a.length-1;i>0;i--){const j=Math.random()*(i+1)|0;[a[i],a[j]]=[a[j],a[i]]}return a},
 vaut(o){return!!o?.men&&!o.vrai},
 fumee(m,n){const d=el('div',null,'ment'),y=el('div',null,'yeux');for(let i=0;i<3;i++)y.append(el('i',null,i<n?'eteint':''));d.setAttribute('role','status');d.append(y,el('p',m));return d},
 // les paroles rencontrées dans ce lieu, à relire et à réécouter
 cartes(L){const u=el('div',null,'paroles');for(const{v}of L){const b=el('button');b.type='button';b.append(el('span','« '+v.t.replaceAll('\\n',' ')+' »'),el('b',v.ref));b.onclick=()=>{b.classList.add('lu');voix.lit([v],{vite:1})};u.append(b)}return u},
 commence(s,o){if(s.busy)return;s.stop();o.duel??=this.melange(o.men).slice(0,3).map(q=>({...q,rate:0}));o.no??=0;const x='Dans le désert, Jésus a répondu trois fois à l’ennemi : « Il est écrit. » Relis les paroles de ce lieu avant d’avancer.';
  panneau(c=>{tete(c,'Réviser la Parole');c.append(el('p',x),this.cartes(o.men));const b=el('button','Je suis prêt','go');if(elle_())b.textContent='Je suis prête';b.dataset.va=1;b.onclick=()=>{voix.coupe();fermer(()=>this.dit(s,o))};c.append(b);voix.lit([x],{vite:1})})},
 dit(s,o){const q=o.duel[o.no];if(!q)return this.gagne(s,o);son(58,1.6,'sawtooth',.09,.7);
  panneau(c=>{c.append(this.fumee('« '+q.m+' »',o.no),el('p','Que lui réponds-tu ? « Il est écrit… »','ref'));const g=el('div',null,'paroles rep'),e=el('p',null,'indice');e.setAttribute('role','status');
   const L=this.melange([q,...this.melange(o.men.filter(z=>z.m!==q.m)).slice(0,2)]);
   for(const z of L){const b=el('button');b.type='button';b.dataset.rep=1;b.append(el('span','« '+z.v.t.replaceAll('\\n',' ')+' »'),el('b',z.v.ref));b.onclick=()=>{if(z!==q){q.rate++;jeuPts.err++;S.non();b.disabled=true;e.textContent='C’est une parole vraie, mais elle ne répond pas à ce mensonge. '+q.i;voix.lit(['C’est une parole vraie, mais elle ne répond pas à ce mensonge.'],{vite:1});g.querySelector('button:not([disabled])')?.focus({preventScroll:true});return}
     [...g.children].forEach(k=>{k.disabled=true;k.classList.toggle('juste',k===b)});rv.hidden=true;e.textContent='';c.querySelector('.ment').classList.add('perce');c.querySelectorAll('.yeux i')[o.no]?.classList.add('eteint');S.gros();jeuPts.pc+=q.rate?0:1;if(!q.rate)tresor.plus(s.scene.key+'-mensonge-'+o.men.findIndex(k=>k.m===q.m));jeuPts.plus(q.rate?100:200);o.no++;souffle.plus(1/3+.002);souffle.vole(0);voix.lit(['Il est écrit !'],{vite:1,qui:'heros'});voix.lit([z.v]);
     const n=el('button',o.no<o.duel.length?'Continuer →':'Prier','go');n.dataset.va=1;n.onclick=()=>fermer(()=>this.dit(s,o));c.append(n);n.focus({preventScroll:true})};g.append(b)}
   const rv=el('button','Relire les paroles','relire');rv.type='button';rv.onclick=()=>{voix.coupe();fermer(()=>{s.busy=false;this.commence(s,o)})};c.append(g,e,rv);voix.lit([q.m],{vite:1,qui:'menteur'})})},
 gagne(s,o){o.vrai=1;souffle.on&&souffle.arrete();souffle.v=1;$('esprit').classList.add('plein');o.lu=1;s.va();voix.lit(['Non… Pas cette Parole !'],{qui:'menteur'});dit('Ses mensonges sont démasqués. Prie, et la lumière le chassera.',5200);voix.lit(['Ses mensonges sont démasqués. Prie, et la lumière le chassera.'])},
 // la lumière est plus forte que jamais : la fumée se dissipe tout entière
 chasse(s,o){o.fin=1;s.cameras.main.shake(900,.006);s.cameras.main.flash(700,190,232,255);for(let i=0;i<5;i++)s.time.delayedCall(i*420,()=>{const c=s.add.image(s.h.x,s.h.y,'halo').setBlendMode('ADD').setTint(i%2?0xffffff:0x7fd4ff).setDepth(23).setScale(.5);s.tweens.add({targets:c,scale:9,alpha:0,duration:1300,ease:'Cubic.out',onComplete:()=>c.destroy()});s.eclat(o.x,o.y0-80-i*70,i%2?0xffffff:0x7fd4ff,34);son(98*2**(i/6),.9,'sawtooth',.07,2)})}};
/* ---- prier en langues : la langue est celle du lieu, et l'interprétation suit */
const priere={n:0,langue(s){return{'hébreu':'hebreu','araméen':'arameen','grec':'grec','latin':'latin'}[s.en?.bon]||'hebreu'},
 va(s,longue){const q='priere'+(elle_()?'f':'g'),L=longue?['long']:[1,2,3].map(i=>this.langue(s)+i);const P=L.filter(k=>CLIPS[q+'|'+k]);if(!P.length)return 0;const k=P[this.n++%P.length];voix.attend();voix.fin=-1e9;voix.lit([k],{prio:1,qui:q});
  if(longue){dit('« Lève-toi, Éternel ! » (Psaume 3.8) « Dieu se lève, ses ennemis se dispersent… Comme la fumée se dissipe, tu les dissipes. » (Psaume 68.2-3)',12000);voix.lit(['Dieu se lève, ses ennemis se dispersent.','Comme la fumée se dissipe, tu les dissipes.'])}else dit(k==='hebreu2'?'« Lève-toi, Éternel ! » (Psaume 3.8) « Comme la fumée se dissipe, tu les dissipes. » (Psaume 68.3)':k==='grec1'?'« Dieu se lève, ses ennemis se dispersent… Comme la fumée se dissipe, tu les dissipes. » (Psaume 68.2-3)':'« Dieu se lève, ses ennemis se dispersent. » (Psaume 68.2)',5600);return 1}};
const LUMIERES={""")
r("const tenebres={cout:o=>(o?.n||2)/6,","const tenebres={cout:o=>menteur.vaut(o)?2:(o?.n||2)/6,")
r("if(bx){o.bh=","if(RUSES[s.scene.key]){o.men=RUSES[s.scene.key];o.e[0].setScale(1.5)}if(bx){o.bh=")
r("if(!combat.vu())return combat.montre(s);this.guide(1)}","if(!combat.vu())return combat.montre(s);if(menteur.vaut(o))return menteur.commence(s,o);this.guide(1)}")
r("s.cameras.main.shake(90,.004);this.guide()}","s.cameras.main.shake(90,.004);if(menteur.vaut(o))return menteur.commence(s,o);this.guide()}")
r(" lit(s,o){o.lu="," lit(s,o){if(menteur.vaut(o))return menteur.commence(s,o);o.lu=")
r(" chasse(s,o){o.v=0;o.m=900;"," chasse(s,o){o.v=0;o.m=900;if(o.men)menteur.chasse(s,o);")
r("let d=0;try{d=localStorage.jn15;localStorage.jn15=1}catch{}dit(d?","if(o.men)return;let d=0;try{d=localStorage.jn15;localStorage.jn15=1}catch{}dit(d?")
# à chaque activation, le héros prie à voix haute
r("if(M.n)this.doit(this.part(M.n),M.n);\n","if(M.n)this.doit(this.part(M.n),M.n);{const l=!!M.nuit?.men&&assez;if(priere.va(partie,l)&&l)return}\n")
r("</style>",""".ment{position:relative;margin:0 0 14px;padding:18px 20px 16px;border-radius:18px;color:#efe4ff;text-align:center;background:radial-gradient(circle at 50% 30%,#4a2a78,#1a0c30 75%);box-shadow:inset 0 0 30px #0a0418}.ment p{margin:8px 0 0;font-size:clamp(18px,2.4vw,23px);line-height:1.35}.ment .yeux{display:flex;justify-content:center;gap:22px}.ment .yeux i{width:46px;height:16px;background:radial-gradient(circle at 25% 50%,#fff 0 10%,#c79bff 22%,#7a3bff00 40%),radial-gradient(circle at 75% 50%,#fff 0 10%,#c79bff 22%,#7a3bff00 40%)}.ment .yeux i.eteint{opacity:.15}.ment.perce{background:radial-gradient(circle at 50% 30%,#cfefff,#3b6fb0 80%);color:#0c1c3a;transition:background .4s}.ment.perce p{text-decoration:line-through;opacity:.75}
.paroles{display:grid;gap:9px;margin:12px 0}.paroles button{display:grid;gap:3px;text-align:left;background:#e8d9b6;padding:10px 16px;border-radius:14px;font-weight:500;line-height:1.35}.paroles button b{color:#a83417;font-size:14px}.paroles button.lu,.paroles button.juste{background:#ffe08a}.paroles button:disabled:not(.juste){opacity:.4}.paroles button.juste{opacity:1;box-shadow:0 0 0 3px #7fd4ff}.indice{min-height:1.4em;margin:6px 0}#carte .relire{background:none;text-decoration:underline;padding:6px 10px;margin-right:12px}
</style>""",s.count("</style>") if s.count("</style>")==1 else 1)
r("setTimeout(r,9000+e.t.length*130)","setTimeout(r,9000+e.t.length*130+(/^priere/.test(e.qui)?8000:0))")
