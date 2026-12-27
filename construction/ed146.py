# demande 45 : parler aux groupes assis de la colline ; chaque groupe a sa voix et ses phrases (avant et après le repas)
i=s.index("const bavarde={e:null,");j=s.index("return 1}};",i)+len("return 1}};")
s=s[:i]+"""const ASSIS=[['foulef','On a marché toute la journée… Tu crois qu’il y aura assez pour tout le monde ?','Merci ! C’était délicieux, et il en reste encore !'],['fouleh','Assieds-toi avec nous ! On attend, on a confiance.','Cinq pains, deux poissons… et nous voilà rassasiés !'],['foulee','Les grands ont faim, mais regarde : personne ne se bouscule.','Tu as vu ? Plus on partageait, plus il y en avait !']];
const bavarde={e:null,maj(s){const h=s.h;let c=null,m=105;if(!s.busy&&!ligne.vu&&!ligne.q.length&&!voix.on&&h.body.velocity.y===0){for(const e of s.classe||[]){const d=Math.abs(e.x-h.x);if(BAVARDS[e.n]&&!e.va_&&!e.vol&&e.visible&&d<m&&Math.abs(e.pied-h.y)<90){m=d;c=e}}
   if(!c){m=150;for(const e of s.rangs||[]){const d=Math.abs(e.x-h.x);if(e.visible&&d<m&&Math.abs(e.y-h.y)<130&&e.dite!==e.e+1){m=d;c=e}}}}
  this.e=c;const L=$('parle');if(L.hidden===!!c){L.hidden=!c;if(c)L.firstChild.textContent=manette.active()?manette.nomme('e'):matchMedia('(pointer:coarse)').matches?'Touche ici':'Touche V'}},
 va(){const e=this.e,s=window.partie;if(!e||$('parle').hidden||s.busy)return 0;if(s.rangs?.includes(e)){const P=ASSIS[e.k];e.dite=e.e+1;$('parle').hidden=true;this.e=null;son(520,.08,'sine',.06,1.4);dit(P[e.e?2:1],4600,P[0]);return 1}
  if(!s?.classe?.includes(e))return 0;const[v,...P]=BAVARDS[e.n];e.dit_=(e.dit_??-1)+1;$('parle').hidden=true;this.e=null;son(520,.08,'sine',.06,1.4);s.parole(v,P[e.dit_%P.length],0,1500);return 1}};"""+s[j:]
r("musique.lieu=h.x<560||h.x>3300&&h.x<4100||h.x>8060?'calme':'course'}","bavarde.maj(this);musique.lieu=h.x<560||h.x>3300&&h.x<4100||h.x>8060?'calme':'course'}")
# ticket 41 : les langues de la Bible, comparées sur un même mot, et comment elle a été écrite ; chaque carte se lit et s'écoute
r("const ressources=ret=>{","""const LANGUES_=[['Hébreu','שלום','Presque tout l’Ancien Testament, et tous les psaumes, ont été écrits en hébreu, la langue du peuple d’Israël.'],
 ['Araméen','שלמא','Des passages de Daniel et d’Esdras sont en araméen. On le parlait dans tout l’empire de Babylone, puis au temps de Jésus.'],
 ['Grec','εἰρήνη','Le Nouveau Testament a été écrit en grec, la langue que l’on comprenait tout autour de la Méditerranée.'],
 ['Latin','PAX','C’était la langue de Rome. Vers l’an quatre cents, Jérôme a traduit la Bible en latin, pour que les gens de son temps la comprennent.'],
 ['Hébreu ou araméen ?','','Ce sont deux langues cousines, qui partagent les mêmes lettres. Mais les mots changent : fils se dit « ben » en hébreu, et « bar » en araméen.'],
 ['Comment la Bible a été écrite','','La Bible est une bibliothèque. Beaucoup d’auteurs l’ont écrite, pendant environ mille ans. On la recopiait à la main, sur des rouleaux.']];
const langues_=ret=>panneau(c=>{tete(c,'Les langues de la Bible');c.append(el('p','Un même mot, « paix », dans quatre langues. Touche une carte pour l’écouter.','info'));const d=el('div',null,'langs');for(const[n,m,t]of LANGUES_){const b=el('button');b.type='button';b.append(el('b',n));if(m)b.append(el('span',m,'mot_'));b.append(el('span',t));b.onclick=()=>{d.querySelectorAll('.lu').forEach(x=>x.classList.remove('lu'));b.classList.add('lu');voix.lit([t],{vite:1})};d.append(b)}c.append(d);const f=el('button','Fermer','go');f.onclick=()=>fermer(ret);const k=el('div',null,'choix');k.append(f);c.append(k)});
const ressources=ret=>{""")
r("tete(c,'Lexique');","tete(c,'Lexique');{const b=el('button','Les langues de la Bible');b.type='button';b.id='blang';b.onclick=()=>fermer(()=>langues_(()=>partie.va()));const k=el('div',null,'choix');k.append(b);c.append(k)}")
r(" compris(){this.sait=1;"," compris(){this.sait=1;$('lexique').classList.add('neuf');")
i=s.index("</style>");s=s[:i]+""".langs{display:grid;gap:10px;margin:0 0 14px}@media(min-width:700px){.langs{grid-template-columns:1fr 1fr}}.langs button{display:grid;gap:4px;text-align:left;align-content:start;padding:12px 16px;font-weight:400;line-height:1.4;background:#fff6e0;border:2px solid #c9a56d;color:#2a1a10}.langs button.lu{background:#ffe9a0;border-color:#8a4b06}.langs b{font-size:19px;color:#8a2f10}.mot_{font:700 30px 'Frank Ruhl Libre','GFS Didot','Times New Roman',serif}
"""+s[i:]
