# ticket #285 : détail des points par source sur l'écran de fin (bilan), 5 lignes, lignes à 0 masquées, total = somme des lignes ; règles de calcul inchangées
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
# 1) compteurs par catégorie, remis à zéro à chaque niveau (raz) et recalés à la reprise (charge)
r("const jeuPts={n:0,et:0,",
  "const CAT0_=()=>({et:{p:0,k:0},tr:{p:0,k:0},en:{p:0,k:0},ch:{p:0,k:0},bo:{p:0,k:0}});\nconst jeuPts={cat:CAT0_(),n:0,et:0,")
r("raz(){Object.assign(this,",
  "raz(){this.cat=CAT0_();Object.assign(this,")
r("this.t0=Date.now()-(q.t||0);this.montre()}",
  "this.t0=Date.now()-(q.t||0);this.cat=CAT0_();this.cat.bo.p=this.n;this.montre()}")
# plus(k,c) : catégorie inconnue ou absente = Bonus, donc la somme des lignes égale toujours jeuPts.n
r("plus(k){this.n+=k;",
  "plus(k,c){const b=this.cat[c]?c:'bo';this.cat[b].p+=k;this.cat[b].k++;this.n+=k;")
# 2) catégories à chaque appel
r("jeuPts.plus(pc?200:100);", "jeuPts.plus(pc?200:100,'en');")
r("jeuPts.plus(200);bravo('Magnifique !')", "jeuPts.plus(200,'en');bravo('Magnifique !')")
r("jeuPts.pc++;jeuPts.plus(100);bravo('Du premier coup !')", "jeuPts.pc++;jeuPts.plus(100,'en');bravo('Du premier coup !')")
r("S.gros();jeuPts.plus(100);this.epreuve(g.err,x,y-60)", "S.gros();jeuPts.plus(100,'en');this.epreuve(g.err,x,y-60)")
r("this.gain(x,y-46,25)", "this.gain(x,y-46,25,'en')")
r("gain(x,y,n){jeuPts.plus(n)}", "gain(x,y,n,c){jeuPts.plus(n,c)}")
r("this.gain(e.x,e.y,e.sec?25:10)", "this.gain(e.x,e.y,e.sec?25:10,'et')")
r("this.gain(x,y-40,100)", "this.gain(x,y-40,100,'tr')")
r("this.gain(jx,600,100)", "this.gain(jx,600,100,'tr')")
r("this.gain(x,y-60,100)", "this.gain(x,y-60,100,'tr')")
r("this.gain(o.x,o.y-30,50)", "this.gain(o.x,o.y-30,50,'ch')", 2)
r("this.gain(o.x,o.y,50)", "this.gain(o.x,o.y,50,'ch')", 2)
# 3) lignes de l'écran de fin : 5 catégories, les lignes à 0 sont masquées, total = somme
r("const BILANS={1:",
  "const ventil_=()=>{const C=jeuPts.cat,L=[['Étoiles',C.et],['Trouvailles',C.tr],['Énigmes et versets',C.en],['Méchants chassés',C.ch],['Bonus',C.bo]],o=[];let t=0;for(const[a,c]of L)if(c.p>0){o.push([a,c.k+' · '+c.p+' pts']);t+=c.p}o.push(['Total',t+' pts']);return o};\nconst BILANS={1:")
r("for(const[a,b]of[['Points',jeuPts.n],['Étoiles',jeuPts.et+' sur '+tot],['Étoiles cachées',jeuPts.ca+' sur '+sec],['Du premier coup',jeuPts.pc+' sur '+jeuPts.ep],['Méchants chassés',jeuPts.chasse],['Trouvailles',jeuPts.fa+' sur '+(3+N)],['Temps',(s/60|0)+' min '+String(s%60).padStart(2,'0')]]){",
  "for(const[a,b]of ventil_()){")
