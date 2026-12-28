# Règle générale demandée par Jonathan : les réponses sont mélangées au hasard
# dans tous les niveaux et dans l'intro, pas seulement aux devinettes du niveau 1.
# Audit (main 2.22.0) :
# - déjà mélangés : duel du menteur, rouleau scellé, fragment à trous,
#   rouleau en morceaux, combat final, boss ultime, devinettes de Jérusalem ;
# - pas mélangés : les questions du défi du bus (bonne réponse toujours en
#   premier) et les blocs de mots de tous les niveaux (positions fixes),
#   inscriptions de langues et « Qui es-tu ? » compris.
# Deux points centraux suffisent donc, sans toucher chaque niveau :
# 1. repond() mélange l'affichage des choix de cinématique (défi du bus,
#    scènes témoins, rêve) en gardant l'indice d'origine pour choisi() :
#    la sauvegarde du savoir et du rêve ne change pas. « Je ne sais pas »
#    reste en dernier, ce n'est pas une réponse.
# 2. blocs() répartit les mots au hasard sur les emplacements existants
#    (mêmes x, même y, centre du groupe inchangé). L'ordre du verset à
#    retrouver (ordre) n'est pas touché : seule la place des mots change.
r("const repond=q=>{const d=el('div',null,'reps'),t0=performance.now();q.c.forEach(([x],i)=>{const b=el('button',insec(x));",
  "const repond=q=>{const d=el('div',null,'reps'),t0=performance.now(),O=q.c.map((_,i)=>i),fin=O.length>2&&/^Je ne sais pas/.test(q.c.at(-1)[0])?O.pop():null;for(let i=O.length-1;i>0;i--){const j=Math.random()*(i+1)|0;[O[i],O[j]]=[O[j],O[i]]}if(fin!=null)O.push(fin);O.forEach(i=>{const[x]=q.c[i],b=el('button',insec(x));")
r("blocs(l,ordre,ok,fin,faux){const h=this.h,g={n:0,p:0,ouvert:0,attend:0,cote:0},fini=()=>g.n>=ordre.length;",
  "blocs(l,ordre,ok,fin,faux){const h=this.h,g={n:0,p:0,ouvert:0,attend:0,cote:0,ordre},fini=()=>g.n>=ordre.length;{const mots=menteur.melange(l.map(e=>e[0]));l=l.map((e,i)=>[mots[i],e[1],e[2]])}")
