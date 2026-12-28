# ticket 132 : pas trop de texte à la fois. Une phrase affichée tient en deux lignes environ (95 signes) :
# au-delà, elle est coupée entre deux phrases et la suite vient après. Une réplique dite par une voix reste entière.
r("const ligne={q:[],vu:null,\n ajoute(e){","""const morceaux_=t=>{if(t.length<=95)return[t];const P=[];let n=0;for(const m of t.split(/(?<=[.!?…:;»)]) (?=[^:;!?»(])/)){const o=(m.match(/«/g)||[]).length-(m.match(/»/g)||[]).length;if(P.length&&(n>0||(P.at(-1)+' '+m).length<=95))P[P.length-1]+=' '+m;else P.push(m);n+=o}
 if(P.length>1&&P.at(-1).length<18){const f=P.pop();P[P.length-1]+=' '+f}return P};
const ligne={q:[],vu:null,
 ajoute(e){if(e.qui==null&&!e.montre&&!e.suite){const P=morceaux_(e.t);if(P.length>1)return P.forEach(t=>this.ajoute({...e,t,suite:1,ms:e.ms*t.length/e.t.length}))}""")
# la leçon du début s'efface pendant qu'une phrase est affichée
r("</style>","body:has(#dit:not(.off):not(:empty)) #lecon{visibility:hidden}\n</style>")
