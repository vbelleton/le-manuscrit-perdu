# ticket 37 : une note sur cinq à la fin de chaque niveau, avec ce qui fait gagner chaque étoile ; la meilleure est gardée
r("'reponses','don','double','bouclier',","'reponses','don','double','bouclier','notes5','vibre',")
s=s.replace("'pc','ep'","'pc','ep','mal'");s=s.replace("pc:0,ep:0,t0","pc:0,ep:0,mal:0,t0")
r("mal:()=>{vibre.va('mal');","mal:()=>{jeuPts.mal=(jeuPts.mal||0)+1;vibre.va('mal');")
r("n=1+(J.err<=3?1:0)+(J.et>=tot*.6?1:0);","X_=N===1?6:3,G_=[['Le niveau terminé',1],['La moitié des étoiles ramassées',J.et>=tot*.5],[X_+' erreurs au plus dans les versets',J.err<=X_],['Tous les mots trouvés du premier coup',J.ep?J.pc>=J.ep:J.err===0],[X_+' coups reçus au plus',(J.mal||0)<=X_]].map(([a,b])=>[genre_(a),b]),n=G_.filter(e=>e[1]).length;try{const o=JSON.parse(localStorage.notes5||'{}');o[this.scene.key]=Math.max(o[this.scene.key]||0,n);localStorage.notes5=JSON.stringify(o)}catch{}")
r("['','Bien joué !','Superbe !','Parfait !'][n]","['','Bien joué !','Bien joué !','Superbe !','Magnifique !','Parfait !'][n]")
r("n+' étoiles sur 3');no.innerHTML=[0,1,2].map","n+' étoiles sur 5');no.classList.add('cinq');no.innerHTML=[0,1,2,3,4].map")
i=s.index("   if(n<3)c.append(el('p',J.err>3&&");j=s.index("\n",i)
s=s[:i]+"   {const l=el('ul',null,'gagne5');for(const[a,b]of G_){const e=el('li',null,b?'oui':'');e.innerHTML=etoile(b?'#ffd34d':'#dccba4');e.append(el('span',a));l.append(e)}c.append(l)}"+s[j:]
r("b.disabled=!su;if(!su)","b.disabled=!su;{let q=0;try{q=JSON.parse(localStorage.notes5||'{}')[k]||0}catch{}if(su&&q){const e=el('small','★'.repeat(q)+'☆'.repeat(5-q),'n5');e.setAttribute('aria-label',q+' étoiles sur 5');b.append(e)}}if(!su)")
i=s.index("</style>");s=s[:i]+""".notes.cinq svg{width:min(56px,15vw);height:auto}.gagne5{list-style:none;margin:6px 0 16px;padding:0;display:grid;gap:5px;font-size:17px}.gagne5 li{display:flex;align-items:center;gap:10px;opacity:.72}.gagne5 li.oui{opacity:1;font-weight:700}.gagne5 svg{width:24px;height:24px;flex:none}@media(min-width:700px){.gagne5{grid-template-columns:1fr 1fr}}small.n5{display:block;font-size:14px;letter-spacing:1px;color:#8a4b06}
"""+s[i:]
r("ca,fa,pc,ep,t0}=jeuPts","ca,fa,pc,ep,mal,t0}=jeuPts")
r("ca,fa,pc,ep,t:Date.now()-t0","ca,fa,pc,ep,mal,t:Date.now()-t0")
