# ticket 262 : les messages et bandeaux qui ne sont plus valables disparaissent.
# - ligne.retire() efface un message de la file ou de l'écran, y compris un message découpé ;
# - ligne.verifie() efface un message lié à un lieu dès qu'on s'en éloigne de plus de 420 px, dans les trois niveaux concernés (mer, ciel, pains) ;
# - bloque() retire sa consigne dès que sa condition devient fausse ;
# - l'information de langue est liée au lieu, et les anciens bandeaux sont retirés aux étapes suivantes ;
# - la consigne du parchemin brisé est retirée dès que les éclats sont remis dans l'ordre ;
# - le message du panier est retiré dès le premier groupe servi ;
# - le message des ténèbres qui renvoie au rouleau scellé est retiré quand la sphère se remplit.
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120])
    s=s.replace(a,b)
r("if(P.length>1)return P.forEach(t=>this.ajoute({...e,t,suite:1,ms:e.ms*t.length/e.t.length}))",
  "if(P.length>1)return P.forEach(t=>this.ajoute({...e,t,suite:1,origine:e.origine||e.t,ms:e.ms*t.length/e.t.length}))")
r(" vide(){this.q=[];clearTimeout(this.w);this.cache()}};",
  " vide(){this.q=[];clearTimeout(this.w);this.cache()}, retire(t){const m=o=>typeof t==='string'?o.t===t||o.origine===t:t.test(o.t)||!!o.origine&&t.test(o.origine);this.q=this.q.filter(o=>!m(o));const e=this.vu;if(e&&m(e)){clearTimeout(this.w);this.cache();this.w=setTimeout(()=>this.suit(),0)}}, verifie(){const e=this.vu;if(e&&e.ici!=null&&e.qui==null&&['mer','ciel','pains'].includes(window.partie?.scene?.key)&&window.partie?.h&&Math.abs(e.ici-window.partie.h.x)>420){clearTimeout(this.w);this.cache();this.w=setTimeout(()=>this.suit(),0)}}};")
r("setInterval(()=>{if(ligne.vu&&!ligne.vu.montre)place_dit()},150);",
  "setInterval(()=>{ligne.verifie();if(ligne.vu&&!ligne.vu.montre)place_dit()},150);")
r(" bloque(n,ici,s,m,dt){this.att=this.att||{};if(!ici){this.att[n]=0;return}this.att[n]=(this.att[n]||0)+dt/1000;if(this.att[n]>s){this.att[n]=-18;dit(m,5000,undefined,1)}}",
  " bloque(n,ici,s,m,dt){this.att=this.att||{};this.att_=this.att_||{};if(!ici){this.att[n]=0;if(this.att_[n]){ligne.retire(this.att_[n]);this.att_[n]=0}return}this.att[n]=(this.att[n]||0)+dt/1000;if(this.att[n]>s){this.att[n]=-18;this.att_[n]=m;dit(m,5000,undefined,1)}}")
r("dit(E.info,6500);if(E.porte_)this.ouvre(E.porte_)",
  "dit(E.info,6500,undefined,['mer','ciel','pains'].includes(window.partie?.scene?.key)?1:0);if(E.porte_)this.ouvre(E.porte_)")
r("const gau=el('div'),k='Quelque chose est dessiné dessus. '+(manette.active()?'Avec la croix, choisis un éclat et valide. Choisis-en un autre et valide : ils s’échangent.':'Glisse un éclat sur un autre pour les échanger.');gau.append(c.firstChild,el('p',k));c.append(gau);",
  "const gau=el('div'),k='Quelque chose est dessiné dessus. '+(manette.active()?'Avec la croix, choisis un éclat et valide. Choisis-en un autre et valide : ils s’échangent.':'Glisse un éclat sur un autre pour les échanger.'),con=el('p',k);gau.append(c.firstChild,con);c.append(gau);")
r("if(!fini&&o.every((q,z)=>q===z)){S.gros();jeuPts.plus(200);bravo('Magnifique !');fini=1;[...g.children].forEach(q=>{q.disabled=true;q.style.outline='none'});",
  "if(!fini&&o.every((q,z)=>q===z)){S.gros();jeuPts.plus(200);bravo('Magnifique !');fini=1;con.remove();[...g.children].forEach(q=>{q.disabled=true;q.style.outline='none'});")
r("this.time.delayedCall(2600,()=>dit('Le panier est à toi. Donne du pain à chaque groupe.',4600))}",
  "this.time.delayedCall(2600,()=>{if(!this.servis)dit('Le panier est à toi. Donne du pain à chaque groupe.',4600)})}")
r("sert(o,vite){o.e=1;if(vite){o.setTexture('foule'+o.k+'joie');return}this.servis++;const h=this.h;",
  "sert(o,vite){o.e=1;if(vite){o.setTexture('foule'+o.k+'joie');return}this.servis++;ligne.retire('Le panier est à toi. Donne du pain à chaque groupe.');const h=this.h;")
r("g.replaceChildren();e.textContent='Ta sphère se remplit.';voix.lit([v],{vite:1});",
  "g.replaceChildren();e.textContent='Ta sphère se remplit.';ligne.retire(/^Les ténèbres te barrent la route/);voix.lit([v],{vite:1});")
r("eclaire(s,o){o.encore=performance.now()+1100;o.lu=(o.lu||0)+1;s.eclat(o.b.x,o.b.y,0x7fd4ff,30);froisse(1);",
  "eclaire(s,o){o.encore=performance.now()+1100;o.lu=(o.lu||0)+1;ligne.retire(/^Les ténèbres te barrent la route/);s.eclat(o.b.x,o.b.y,0x7fd4ff,30);froisse(1);")
r("guide(prem){const p=souffle.v>=this.cout(this.pres(partie,460))-.001;dit(p?'Les ténèbres te barrent la route. Libère ta lumière !':'Les ténèbres te barrent la route. Le rouleau scellé te donnera la lumière qu’il faut.',4200)},",
  "guide(prem){const o=this.pres(partie,460);if(o&&o.encore>performance.now())return;const p=souffle.v>=this.cout(o)-.001;dit(p?'Les ténèbres te barrent la route. Libère ta lumière !':'Les ténèbres te barrent la route. Le rouleau scellé te donnera la lumière qu’il faut.',4200)},")
r("apaise(vite){this.calme=1;this.pluie.stop();",
  "apaise(vite){this.calme=1;this.pluie.stop();ligne.retire('Cette fois… on dirait le bord d’une mer en colère.');ligne.retire(/^Du grec !/);")
r("if(x>=MX[1]){c.className='fini';c.textContent='Passage traversé en '+f(this.chr/1000);this.chr=-1;this.time.delayedCall(6000,()=>{c.hidden=true})}",
  "if(x>=MX[1]){c.className='fini';c.textContent='Passage traversé en '+f(this.chr/1000);this.chr=-1;ligne.retire(/^Attention ! L’eau arrive/);this.time.delayedCall(6000,()=>{c.hidden=true})}")
r("leve(vite){this.souffle_=1;this.v1.start();",
  "leve(vite){this.souffle_=1;this.v1.start();ligne.retire('Une montagne… et le soleil se couche.');ligne.retire(/^Du latin !/);")
