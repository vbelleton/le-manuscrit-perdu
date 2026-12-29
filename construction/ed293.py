# toucher un mot : le héros va dessous et le frappe ; toucher un rouleau scellé : il va au milieu. La course lancée continue après une félicitation, et s'arrête seulement après une chute ou une fenêtre
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
r("if(window.partie!==p||p.busy||!$('titre').hidden||!$('pan').hidden||!$('intro').hidden)return finGarde()","if(!p.busy)occ=0;else occ=occ||performance.now();if(window.partie!==p||occ&&performance.now()-occ>2600||!$('titre').hidden||!$('pan').hidden||!$('intro').hidden)return finGarde()")
r("const p=window.partie;const tour=()=>{if(!doigts","const p=window.partie;let occ=0;const tour=()=>{if(!doigts")
r("window.releve_=()=>{T.zv=0;montre()};","window.releve_=()=>{T.zv=0;finGarde();montre()};")
r("if(!b&&!toile)return;","if(!b&&!toile)return;if(toile&&partie.touche_?.(e.clientX,e.clientY)){e.preventDefault();finGarde();return}")
r("  blocs(l,ordre,ok,fin,faux){const h=this.h,g={n:0,p:0,ouvert:0,attend:0,cote:0,ordre},fini=()=>g.n>=ordre.length;","""  // le doigt choisit le mot : le héros se place dessous, puis saute
 touche_(px,py){if(this.busy||this.ko>this.time.now)return 0;const R=$('jeu').getBoundingClientRect(),q=this.cameras.main.getWorldPoint(px-R.left,py-R.top),h=this.h;
  for(const g of this.groupes_||[]){if(g.fini_())continue;for(const b of g.b){if(!b.active||b.fait||Math.abs(q.x-b.x)>62||Math.abs(q.y-b.y)>44)continue;const bas=h.body.bottom-b.y;if(bas<50||bas>250||Math.abs(h.x-b.x)>620)continue;
   this.vers_={x:g.ouvert?b.x:g.x,b:g.ouvert?b:0,g,t:this.time.now};son(660,.08,'triangle',.08,1.2);b.tremble();return 1}}
  return 0},
 va_(t){const V=this.vers_;if(!V)return 0;const h=this.h,v=h.body.velocity.x,dx=V.x-h.x;if(T.g||T.d||T.s||clavier.down('g')||clavier.down('d')||clavier.down('s')||this.busy||t-V.t>4500||V.b&&(V.b.fait||!V.g.ouvert)){this.vers_=0;return 0}
  if(Math.abs(dx)<11&&Math.abs(v)<40){if(this.auSol_()){this.vers_=0;if(V.b&&V.g.attend<=t){T.sj=1;this.tenuM_=t+300}}return 0}
  if(Math.abs(dx)<v*v/4400+5&&dx*v>0)return 0;return Math.sign(dx)},
 blocs(l,ordre,ok,fin,faux){const h=this.h,g={n:0,p:0,ouvert:0,attend:0,cote:0,ordre},fini=()=>g.n>=ordre.length;g.fini_=fini;(this.groupes_=(this.groupes_||[]).filter(q=>q.b?.[0]?.active)).push(g);""") if s.count("  blocs(l,ordre,ok,fin,faux){") else r(" blocs(l,ordre,ok,fin,faux){const h=this.h,g={n:0,p:0,ouvert:0,attend:0,cote:0,ordre},fini=()=>g.n>=ordre.length;",""" // le doigt choisit le mot : le héros se place dessous, puis saute
 touche_(px,py){if(this.busy||this.ko>this.time.now)return 0;const R=$('jeu').getBoundingClientRect(),q=this.cameras.main.getWorldPoint(px-R.left,py-R.top),h=this.h;
  for(const g of this.groupes_||[]){if(!g.b||g.fini_())continue;for(const b of g.b){if(!b.active||b.fait||Math.abs(q.x-b.x)>62||Math.abs(q.y-b.y)>44)continue;const bas=h.body.bottom-b.y;if(bas<50||bas>250||Math.abs(h.x-b.x)>620)continue;
   this.vers_={x:g.ouvert?b.x:g.x,b:g.ouvert?b:0,g,t:this.time.now};son(660,.08,'triangle',.08,1.2);b.tremble();return 1}}
  return 0}
 va_(t){const V=this.vers_;if(!V)return 0;const h=this.h,v=h.body.velocity.x,dx=V.x-h.x;if(T.g||T.d||T.s||clavier.down('g')||clavier.down('d')||clavier.down('s')||this.busy||t-V.t>4500||V.b&&(V.b.fait||!V.g.ouvert)){this.vers_=0;return 0}
  if(Math.abs(dx)<11&&Math.abs(v)<40){if(this.auSol_()){this.vers_=0;if(V.b&&V.g.attend<=t){T.sj=1;this.tenuM_=t+300}}return 0}
  if(Math.abs(dx)<v*v/4400+5&&dx*v>0)return 0;return Math.sign(dx)}
 blocs(l,ordre,ok,fin,faux){const h=this.h,g={n:0,p:0,ouvert:0,attend:0,cote:0,ordre},fini=()=>g.n>=ordre.length;g.fini_=fini;(this.groupes_=(this.groupes_||[]).filter(q=>q.b?.[0]?.active)).push(g);""")
r("g=clavier.down('g')||T.g,d=clavier.down('d')||T.d;\n  const appui=T.sj,tenu=clavier.down('s')||T.s||","va_=this.va_(t),g=clavier.down('g')||T.g||va_<0,d=clavier.down('d')||T.d||va_>0;\n  const appui=T.sj,tenu=clavier.down('s')||T.s||this.tenuM_>t||")
r("releve_();this.accro=","releve_();this.vers_=this.tenuM_=0;this.accro=")
r("'Un mot manque. Saute dessous pour le frapper.'","commandes_.liste()[0][2]?'Un mot manque. Touche le bon mot : le héros le frappe.':'Un mot manque. Saute dessous pour le frapper.'")
