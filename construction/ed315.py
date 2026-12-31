# Ticket 166 : accélérer l'enchaînement des répliques parlées, sans raccourcir
# les textes à lire ni les questions.
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)

r("""<button id="introa" aria-pressed="false">Pause</button><button id="introp">""",
  """<button id="introa" aria-pressed="false">Pause</button><button id="introe" type="button" aria-pressed="false">Enchaîner</button><button id="introp">""")
r("</style>", """#introe[aria-pressed=true]{background:#35c9b5;color:#10302b}
@media(max-width:640px) and (min-height:461px){#intro .bas>.choix{flex-wrap:wrap;gap:6px}#intro .bas>.choix button{padding:8px 10px;font-size:15px}}
</style>""")

r("$('introa').onclick=()=>{mets(!pause_());$('introv').focus()};",
  """$('introa').onclick=()=>{mets(!pause_());$('introv').focus()};
 const enchaine_=()=>$('introe').getAttribute('aria-pressed')==='true',
  metsEnchaine_=v=>{$('introe').setAttribute('aria-pressed',v);try{localStorage.introenchaine=v?'1':''}catch{}};
 {let v=0;try{v=localStorage.introenchaine==='1'}catch{}metsEnchaine_(!!v)}
 $('introe').onclick=()=>{metsEnchaine_(!enchaine_());$('introv').focus()};""")
r("return Math.round(base*(900+800*REGL.silence)/1700)};",
  "return typeof enchaine_==='function'&&enchaine_()&&parle_?250:Math.round(base*(900+800*REGL.silence)/1700)};")
r("const minimum=parle_?Math.min(ms,L[k]?.g?3000:0):ms*1.35;",
  "const rapide=parle_&&typeof enchaine_==='function'&&enchaine_(),minimum=parle_?(rapide?0:Math.min(ms,L[k]?.g?3000:0)):L[k]?.pauseCourte?ms:ms*1.35;")
r("let base=650;if(/(?:…|\\.\\.\\.)$/.test(texte))",
  "if(e.pauseCourte)return 0;let base=650;if(/(?:…|\\.\\.\\.)$/.test(texte))")
r("{d:'chambre',t:'',ms:4200}","{d:'chambre',t:'',ms:1700,pauseCourte:1}")
r("$('introv').hidden=$('introa').hidden=!!li.c;",
  "$('introv').hidden=$('introa').hidden=$('introe').hidden=!!li.c;")
r("z('introv').hidden=z('introa').hidden=false;",
  "z('introv').hidden=z('introa').hidden=z('introe').hidden=false;")
r("['introv','introa','introp'].map($).filter(b=>b&&b.getClientRects().length).sort((a,b)=>a.getBoundingClientRect().left-b.getBoundingClientRect().left)",
  "['introv','introa','introe','introp'].map($).filter(b=>b&&b.getClientRects().length)")
r("!['introa','introp'].includes(document.activeElement?.id)",
  "!['introa','introe','introp'].includes(document.activeElement?.id)")

# La manette déplace le focus dans la cinématique ; son bouton de validation
# active ensuite la commande choisie, y compris pendant les questions.
r("const zone=()=>$('intro').querySelector('.reps')||(!$('pan').hidden?$('carte').querySelector('.fiche')||$('carte'):!$('titre').hidden?$('titre'):null);",
  "const zone=()=>$('intro').querySelector('.reps')||(!$('pan').hidden?$('carte').querySelector('.fiche')||$('carte'):!$('intro').hidden?$('intro'):!$('titre').hidden?$('titre'):null);")
r("if(neuf('v'))$('introv').click()",
  """const D=A.g?'g':A.d?'d':A.h?'h':A.z?'z':'',t=performance.now();if(D&&(D!==rep.d||t>rep.t)){rep.t=t+(D!==rep.d?380:130);va(z,D==='g'?-1:D==='d'?1:0,D==='h'?-1:D==='z'?1:0)}rep.d=D;if(neuf('v'))valide(z)""")
