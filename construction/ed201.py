# ticket 124 : les animaux se règlent à part, leur force et leur nombre ; la difficulté des mots ne les change plus
r("/* ------------------------------------------------------------------ voix qui lit les versets */","""const betes={force:'',nombre:'',N:{force:['Animaux',{calme:'Calmes',normal:'Normaux',vif:'Vifs'}],nombre:['Nombre d’animaux',{peu:'Peu',normal:'Normal',beaucoup:'Beaucoup'}]},
 get f(){return this.force||(difficulte.k==='facile'?'calme':'normal')},get n(){return this.nombre||'normal'},
 // peu : un serpent sur deux ; beaucoup : deux serpents là où le sol est assez long, chacun de son côté
 liste(L){return this.n==='peu'?L.filter((_,i)=>i%2===0):this.n==='beaucoup'?L.flatMap(([a,b,y])=>{const m=(a+b)/2;return b-a<240?[[a,b,y]]:[[a,m-20,y],[m+20,b,y]]}):L},
 choix(){const D=el('div');for(const c in this.N){const[t,o]=this.N[c],d=el('div',null,'choix styles');d.append(el('span',t));for(const k in o){const b=el('button',o[k]);b.type='button';b.dataset[c]=k;b.setAttribute('aria-pressed',k===(c==='force'?this.f:this.n));b.onclick=()=>{this[c]=k;try{localStorage['betes_'+c]=k}catch{}document.querySelectorAll('[data-'+c+']').forEach(x=>x.setAttribute('aria-pressed',x.dataset[c]===k));b.blur()};d.append(b)}if(c==='nombre')d.append(el('small','À partir du prochain lieu'));D.append(d)}return D}};
for(const c of['force','nombre'])try{const v=localStorage['betes_'+c];if(v&&Object.hasOwn(betes.N[c][1],v))betes[c]=v}catch{}
/* ------------------------------------------------------------------ voix qui lit les versets */""")
r("difficulte.choix(),vibre.choix()","difficulte.choix(),betes.choix(),vibre.choix()",2)
r("for(const[a,b,y]of serp){const o=","for(const[a,b,y]of betes.liste(serp)){const o=")
r("for(const[a,b,y]of[[560,860,1000],[1240,1660,1000],[1420,1690,1000],[2080,2320,1000],[4560,4860,690],[5470,5860,330],[6430,6560,1000]]){","for(const[a,b,y]of betes.liste([[560,860,1000],[1240,1660,1000],[1420,1690,1000],[2080,2320,1000],[4560,4860,690],[5470,5860,330],[6430,6560,1000]])){")
r("function serpents_(sc){const h=sc.h,t=sc.time.now,fa=difficulte.k==='facile';","function serpents_(sc){const h=sc.h,t=sc.time.now,F_=betes.f,fa=F_==='calme',vi=F_==='vif';")
r("pr=A<180&&Math.abs(h.y-o.y)<80;","pr=A<(vi?230:180)&&Math.abs(h.y-o.y)<80;")
r("o.s*(fa?270:350)","o.s*(fa?270:vi?420:350)")
r("const q=fa?650:450;o.mord_=t+(fa?4600:3000)","const q=fa?650:vi?340:450;o.mord_=t+(fa?4600:vi?1900:3000)")
r("o.s*(pr?90:62)","o.s*(pr?90:62)*(fa?.8:vi?1.3:1)")
# les lions : ceux de la fosse servent de marches, leur nombre ne change jamais
r(" lion_(a,b,y,dodo){const o="," lion_(a,b,y,dodo){if(!dodo&&!this.dbl_){if(betes.n==='peu'&&this.lions?.length)return;if(betes.n==='beaucoup'&&b-a>=200){const m=(a+b)/2;this.dbl_=1;this.lion_(a,m-30,y);this.lion_(m+30,b,y);this.dbl_=0;return}}const o=")
r(" fauves(dt){for(const o of this.lions||[]){"," fauves(dt){const F_=betes.f,ca=F_==='calme',vi=F_==='vif';for(const o of this.lions||[]){")
r("const pr=Math.abs(this.h.x-o.x)<230&&Math.abs(this.h.y-o.y)<90;","const pr=Math.abs(this.h.x-o.x)<(ca?180:vi?290:230)&&Math.abs(this.h.y-o.y)<90;")
r("o.patt=T_+2400;","o.patt=T_+(ca?3400:vi?1600:2400);")
r("(difficulte.k==='facile'?165:215):pr?125:78)","(ca?165:vi?265:215):(pr?125:78)*(ca?.85:vi?1.25:1))")
r("o.cri=T_+6500;","o.cri=T_+(ca?9500:vi?4200:6500);")
