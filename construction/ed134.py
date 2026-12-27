# ticket 1 : près d'un camarade immobile à Jérusalem, un bouton « Parler » ; chacun a ses phrases, avec sa voix habituelle.
# Au passage : « Il fait trop chaud » était dit par la voix du garçon au-dessus de la camarade rousse
r("""<button id="libere" hidden><b></b> Libère ta lumière</button>""","""<button id="libere" hidden><b></b> Libère ta lumière</button><button id="parle" hidden><b></b> Parler</button>""")
r("#libere[hidden]{display:none}","#libere[hidden],#parle[hidden]{display:none}#parle{position:absolute;left:50%;top:104px;transform:translateX(-50%);background:#fff4dc;color:#2a2047;border:3px solid #35c9b5;border-radius:26px;padding:9px 20px 9px 10px;font-size:19px;font-weight:700;white-space:nowrap;z-index:3}#parle b{background:#2a2047;color:#fff4dc;border-radius:16px;padding:4px 12px;margin-right:8px}")
r("body:has(#titre:not([hidden])) :is(#tact,#hud,#dit,#libere,#niv)","body:has(#titre:not([hidden])) :is(#tact,#hud,#dit,#libere,#parle,#niv)")
r("body:has(#pan:not([hidden])) :is(#tact,#dit)","body:has(#pan:not([hidden])) :is(#tact,#dit,#parle)")
r("#lexique{display:none}#hud #pause{margin-left:auto}#libere{top:116px}","#lexique{display:none}#hud #pause{margin-left:auto}#libere,#parle{top:116px}")
r(" parole(i,t,quand,dure,muette){"," // i : la voix ; la bulle va toujours à la personne qui a cette voix\n parole(i,t,quand,dure,muette){")
r("montre:()=>{this.qui=this.classe[i];","montre:()=>{this.qui=this.classe.find(e=>e.n===VOIX_[i]);")
r("const insec=t=>","""// parler à un camarade immobile : une phrase à la fois, dans l'ordre, puis on recommence
const VOIX_={0:3,2:2,4:4,eleve:1},BAVARDS={1:['eleve','Coucou !','Tu as vu ces pierres ? Elles sont plus vieilles que tous nos livres d’histoire.','J’ai déjà pris plein de photos !'],2:['2','Salut ! Moi, j’ai déjà faim.','J’ai mangé tout mon goûter dans le car. Il ne me reste rien !','Tu crois qu’il y a des passages secrets, ici ?'],3:['0','Regarde bien autour de toi.','Ici, chaque pierre a une histoire.','Ne t’éloigne pas trop du groupe.'],4:['4','Bienvenue ! On monte ensemble vers la fête.','On chante en marchant. C’est une très vieille habitude.']};
const bavarde={e:null,maj(s){const h=s.h;let c=null,m=105;if(!s.busy&&!ligne.vu&&!ligne.q.length&&!voix.on&&h.body.velocity.y===0)for(const e of s.classe){const d=Math.abs(e.x-h.x);if(BAVARDS[e.n]&&!e.va_&&!e.vol&&e.visible&&d<m&&Math.abs(e.pied-h.y)<90){m=d;c=e}}
  this.e=c;const L=$('parle');if(L.hidden===!!c){L.hidden=!c;if(c)L.firstChild.textContent=manette.active()?manette.nomme('e'):matchMedia('(pointer:coarse)').matches?'Touche ici':'Touche V'}},
 va(){const e=this.e,s=window.partie;if(!e||$('parle').hidden||!s?.classe?.includes(e)||s.busy)return 0;const[v,...P]=BAVARDS[e.n];e.dit_=(e.dit_??-1)+1;$('parle').hidden=true;this.e=null;son(520,.08,'sine',.06,1.4);s.parole(v,P[e.dit_%P.length],0,1500);return 1}};
const insec=t=>""")
r(" lance(){if(!window.partie?.h||partie.busy||this.on)return;"," lance(){if(!window.partie?.h||partie.busy||this.on||bavarde.va())return;")
r("$('libere').onclick=()=>{$('libere').blur();souffle.lance()};","$('libere').onclick=()=>{$('libere').blur();souffle.lance()};$('parle').onclick=()=>{$('parle').blur();bavarde.va()};")
r("  const U=(n,x,f)=>{if(!this.dits[n]&&h.x>x){this.dits[n]=1;f()}};U('j',","  bavarde.maj(this);const U=(n,x,f)=>{if(!this.dits[n]&&h.x>x){this.dits[n]=1;f()}};U('j',")
r(" passe(){this.stop();this.gr.explode("," passe(){this.stop();$('parle').hidden=true;this.gr.explode(")
r(" touches(){"," touches(){$('parle').hidden=true;")
