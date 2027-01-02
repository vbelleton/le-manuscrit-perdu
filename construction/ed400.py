# ticket #285 : détail des points par source sur l'écran de fin (bilan), 5 lignes, lignes à 0 masquées, total = somme des lignes ; règles de calcul inchangées
# ed400 : ed370 est pris sur main par les cinématiques hors ligne
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
# 1) compteurs par catégorie, remis à zéro à chaque niveau (raz) ; reprise : cat gardée, anciennes sauvegardes = tout en Bonus
r("const jeuPts={n:0,et:0,",
  "const CAT0_=()=>({et:{p:0,k:0},tr:{p:0,k:0},en:{p:0,k:0},ch:{p:0,k:0},bo:{p:0,k:0}});\n"
  "const CATL_=q=>{const C=CAT0_(),n=q&&q.n||0;if(q&&q.cat&&typeof q.cat==='object'){let t=0;for(const k of['et','tr','en','ch','bo']){const x=q.cat[k]||{},p=Math.floor(+x.p||0),a=Math.max(0,Math.floor(+x.k||0));C[k].p=p;C[k].k=a;t+=p}if(t===n)return C}C.bo.p=n;C.bo.k=n?1:0;return C};\n"
  "const jeuPts={cat:CAT0_(),n:0,et:0,")
r("raz(){Object.assign(this,",
  "raz(){this.cat=CAT0_();Object.assign(this,")
r("this.t0=Date.now()-(q.t||0);this.montre()}",
  "this.cat=CATL_(q);this.t0=Date.now()-(q.t||0);this.montre()}")
# plus(k,c) : catégorie inconnue ou absente = Bonus, donc la somme des lignes égale toujours jeuPts.n
r("plus(k){this.n+=k}",
  "plus(k,c){if(!this.cat)this.cat=CAT0_();const b=this.cat[c]?c:'bo';this.cat[b].p+=k;if(k>0)this.cat[b].k++;this.n+=k}")
r("const garde_=o=>{if(window.__testSansSauve)return;",
  "window.jeuPts=jeuPts;const garde_=o=>{if(window.__testSansSauve)return;")
r("jeuPts.n-=COUT_AIDE_ETOILE;jeuPts.montre()",
  "jeuPts.plus(-COUT_AIDE_ETOILE,'bo');jeuPts.montre()")
# 2) sauvegarde : la répartition part avec les points
r("const{n,et,err,chasse,ca,fa,pc,ep,mal,t0}=jeuPts;let anc=null;",
  "const{n,et,err,chasse,ca,fa,pc,ep,mal,t0,cat}=jeuPts;let anc=null;")
r("n,et,err,chasse,ca,fa,pc,ep,mal,t:Date.now()-t0}",
  "n,et,err,chasse,ca,fa,pc,ep,mal,cat,t:Date.now()-t0}")
r("for(const k of['n','et','err','chasse','ca','fa','pc','ep','mal'])q[k]=N(g[k],1e7);",
  "for(const k of['n','et','err','chasse','ca','fa','pc','ep','mal'])q[k]=N(g[k],1e7);if(g.cat&&typeof g.cat==='object'){q.cat={};for(const c of['et','tr','en','ch','bo']){const x=g.cat[c]||{},p=Math.floor(+x.p||0);q.cat[c]={p:Math.max(-1e7,Math.min(1e7,p||0)),k:N(x.k,1e7)}}}")
# 3) catégories à chaque appel ; le reste tombe dans Bonus
r("jeuPts.plus(pc?200:100);", "jeuPts.plus(pc?200:100,'en');")
r("jeuPts.plus(200);bravo('Magnifique !')", "jeuPts.plus(200,'en');bravo('Magnifique !')")
r("jeuPts.plus(100);this.fete_('Du premier coup !')", "jeuPts.plus(100,'en');this.fete_('Du premier coup !')")
r("S.gros();jeuPts.plus(100);this.epreuve(g.err,x,y-60)", "S.gros();jeuPts.plus(100,'en');this.epreuve(g.err,x,y-60)")
r("S.gros();jeuPts.plus(200);this.epreuve(E.err,5290,790)", "S.gros();jeuPts.plus(200,'en');this.epreuve(E.err,5290,790)")
r("jeuPts.chasse++;jeuPts.plus(300);bravo('Une seule pierre !')", "jeuPts.chasse++;jeuPts.plus(300,'ch');bravo('Une seule pierre !')")
r("this.gain(x,y-46,25)", "this.gain(x,y-46,25,'en')")
r("this.gain(x,y-60,50);this.epreuve(", "this.gain(x,y-60,50,'en');this.epreuve(")
r("gain(x,y,n){jeuPts.plus(n)}", "gain(x,y,n,c){jeuPts.plus(n,c)}")
r("this.gain(e.x,e.y,e.sec?25:10)", "this.gain(e.x,e.y,e.sec?25:10,'et')")
r("this.gain(x,y-40,100)", "this.gain(x,y-40,100,'tr')")
r("this.gain(jx,600,100)", "this.gain(jx,600,100,'tr')")
r("this.gain(x,y-60,100)", "this.gain(x,y-60,100,'tr')")
r("this.gain(o.x,o.y-30,50)", "this.gain(o.x,o.y-30,50,'ch')", 3)
r("this.gain(o.x,o.y,50)", "this.gain(o.x,o.y,50,'ch')", 5)
r("this.gain(z.x,z.y,50)", "this.gain(z.x,z.y,50,'ch')")
# 4) lignes de l'écran de fin : 5 catégories, lignes à 0 masquées, total = somme = J.n
r("const BILANS={1:",
  "const ventil_=J=>{const C=J.cat||CAT0_(),L=[['Étoiles',C.et],['Trouvailles',C.tr],['Énigmes et versets',C.en],['Méchants chassés',C.ch],['Bonus',C.bo]],o=[];let t=0;for(const[a,c]of L)if(c.p){o.push([a,c.k+' · '+c.p+' pts']);t+=c.p}o.push(['Total',t+' pts']);return o};\nconst BILANS={1:")
r("for(const[a,b]of[[N===1?'Étoiles depuis Jérusalem':'Étoiles',J.et+' sur '+tot],['Étoiles cachées',J.ca+' sur '+sec],...(J.ep?[['Réussi du premier coup',J.pc+' sur '+J.ep]]:[]),['Méchants chassés',J.chasse],['Trouvailles',J.fa+' sur '+(N>1?1:4)],['Temps',(s/60|0)+' min '+String(s%60).padStart(2,'0')]]){",
  "for(const[a,b]of ventil_(J)){")
