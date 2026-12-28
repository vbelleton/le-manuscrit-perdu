# demandes 125, 129, 131, 133, 135 et tickets 119, 120, 126, 127, 128, 130, 134
# course un peu plus vive (demande 125) ; la vitesse du Souffle reste réglable dans la page d'administration
r('"vitesse": 330','"vitesse": 360')
r("souffle.on?REGL.vitesse:250;","souffle.on?REGL.vitesse:275;")
# « Continuer » (demande 129) : un appui, une étape ; jamais pendant une question ; l'avance automatique est
# annulée à chaque avance à la main. Le second appui pendant qu'une voix parle reste (ticket 52).
r("const passe_=()=>{if(performance.now()-t1<700)return;","const passe_=()=>{if(li?.c&&!li.fait||performance.now()-t1<900)return;")
r("let attend=0;const avance=()=>{if(fini||attend||li?.c&&!li.fait)return;","let attend=0;const avance=()=>{if(fini||attend||li?.c&&!li.fait)return;clearTimeout(w);")
r("if(q.fait||performance.now()-t0<450)return","if(q.fait||performance.now()-t0<900)return")
r("fait:()=>!!S.avant,","fait:()=>!!S.avant&&Q.every(([k])=>k in S.avant),")
# choix visibles (ticket 119) : la première case est choisie dès l'ouverture, les flèches déplacent le choix,
# seuls Entrée, Espace et le bouton valident
r("$('intror').replaceChildren(d);document.activeElement?.blur()};","$('intror').replaceChildren(d);if(matchMedia('(pointer:coarse)').matches&&!manette.active())document.activeElement?.blur();else d.querySelector('button')?.focus({preventScroll:true})};")
r("else if(['Enter','Space','ArrowRight'].includes(e.code)&&!(e.code!=='ArrowRight'&&['introa','introp'].includes(document.activeElement?.id)))","else if(/^Arrow(Left|Right)$/.test(e.code)){e.stopPropagation();e.preventDefault();const C=['introv','introa','introp'].map($).filter(b=>b&&b.getClientRects().length).sort((a,b)=>a.getBoundingClientRect().left-b.getBoundingClientRect().left),i=C.indexOf(document.activeElement);if(C.length)C[i<0?C.indexOf($('introv'))<0?0:C.indexOf($('introv')):(i+(e.code==='ArrowLeft'?-1:1)+C.length)%C.length].focus()}else if(['Enter','Space'].includes(e.code)&&!['introa','introp'].includes(document.activeElement?.id))")
r("if(neuf('v')||neuf('d'))$('introv').click()","if(neuf('v'))$('introv').click()")
r("performance.now()-ouvert>600)$('carte').querySelector('[data-va]')?.click();","performance.now()-ouvert>600&&[...$('carte').querySelectorAll('button')].filter(b=>!b.disabled&&b.getClientRects().length).length<2)$('carte').querySelector('[data-va]')?.click();")
r("M.manque=manque;M.branche=branche;","M.manque=manque;M.branche=branche;M.va=(dx,dy)=>{const z=zone(),a=document.activeElement;if(!z||liste(z).length<2)return false;va(z,dx,dy);return a!==document.activeElement};")
r("manette.lance();","""manette.lance();
// les flèches du clavier déplacent le choix dans toutes les fenêtres, comme la croix de la manette
addEventListener('keydown',e=>{const d={ArrowLeft:[-1,0],ArrowRight:[1,0],ArrowUp:[0,-1],ArrowDown:[0,1]}[e.code];if(!d||e.defaultPrevented||e.ctrlKey||e.metaKey||e.altKey||/^(INPUT|TEXTAREA|SELECT)$/.test(e.target?.tagName||'')||$('pan').hidden&&$('titre').hidden||!$('intro').hidden)return;if(manette.va(...d))e.preventDefault()});""")
r("parts.push([['Tab'],'se déplacer']);","parts.push([['←','→','↑','↓'],'choisir']);")
r("if(va)parts.push([typeof clavier","if(va&&boutons.length<2)parts.push([typeof clavier")
r("""</style>""","""#carte button:focus-visible,#titre button:focus-visible,#intro button:focus-visible{outline:4px solid #2f6fc0;outline-offset:2px}
</style>""")
# compteur d'étoiles (demande 131) : une étoile et un nombre, sans l'allure d'une touche
r("</style>","""#hud #pts{background:none;border:none;box-shadow:none;padding:0 4px;color:#fff6e0;font-weight:800;text-shadow:0 2px 4px #000a}
#hud #pts svg{width:30px;height:30px;flex:none;filter:drop-shadow(0 2px 6px #ffd34d88)}
#hud #pts .pl{color:#ffd34d;font-size:.85em}
@media(max-width:480px){#hud #pts svg{width:25px;height:25px}}
</style>""")
# « Parler » (demande 133) : plus près, et sans clignoter
r("let c=null,m=105;","let c=null,m=70;")
r("!voix.on&&h.body.velocity.y===0){for(const e of s.classe||[]){","!voix.on&&Math.abs(h.body.velocity.y)<40){for(const e of s.classe||[]){")
r("BAVARDS[e.n]&&!e.va_&&!e.vol","BAVARDS[e.n]&&(+e.va_||0)<.05&&!e.vol")
# les commandes affichées suivent l'appareil et les réglages du moment (demande 135, ticket 127).
# « Valider » a sa propre touche (Nintendo, Mega Drive) : on garde manette.nomme('v').
r("m?['Croix ←','Croix →']:","m?[...n('g'),...n('d')]:")
r("m?['Croix ↓']:","m?n('z'):")
r("parts.push([['Croix'],'se déplacer'])","parts.push([[manette.nomme('g'),manette.nomme('d')],'choisir'])")
r("'La croix pour courir. '+manette.nomme('s')","'Courir : '+manette.nomme('g')+' et '+manette.nomme('d')+'. '+manette.nomme('s')")
r("p?matchMedia('(pointer:coarse)').matches?'Touche la sphère':manette.active()?manette.nomme('e'):","p?manette.active()?manette.nomme('e'):matchMedia('(pointer:coarse)').matches?'Touche la sphère':")
r("if(L.hidden===!!c){L.hidden=!c;if(c)L.firstChild.textContent=manette.active()?manette.nomme('e'):matchMedia('(pointer:coarse)').matches?'Touche ici':'Touche '+clavier.nomAction('e')}}","if(L.hidden===!!c)L.hidden=!c;if(c){const w=manette.active()?manette.nomme('e'):matchMedia('(pointer:coarse)').matches?'Touche ici':'Touche '+clavier.nomAction('e');if(L.firstChild.textContent!==w)L.firstChild.textContent=w}}")
r("this.touche.setText(manette.active()?manette.bouton(pres?2:3):pres?'Touche X':'Touche C').setVisible(!doigt&&","this.touche.setText(manette.active()?manette.nomme(pres?'l':'b'):'Touche '+clavier.nomAction(pres?'l':'b')).setVisible((!doigt||manette.active())&&")
