# ticket 205 : sur ordinateur, la souris commande aussi le héros.
# Les boutons du bas (déjà là pour le doigt) s'affichent à la souris : courir, sauter, se baisser,
# lancer, bouclier. Le clic dans le jeu saute encore. Clavier, manette et tactile iPhone restent.
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
r("</style>","""@media(pointer:fine){#tact{display:flex}#tact #manche{display:none!important}
.joy #tact>div:first-child button{display:block}#tact #tz{display:block}
#tact button{cursor:pointer}#tact [data-k=s]::before{display:none}
#rappel{bottom:100px}#consigne{bottom:100px;max-width:min(620px,calc(100% - 280px))}
#combat{bottom:92px}
body #parle#parle,body #libere#libere{bottom:100px}}
</style>""")
r("<li><kbd>Espace</kbd> <kbd>↑</kbd> ou un clic : sauter</li></ul>",
  "<li><kbd>Espace</kbd> <kbd>↑</kbd> ou un clic : sauter</li><li>Souris : boutons du bas, clic pour sauter</li></ul>")
r("u.replaceChildren(li([nomAction('g'),nomAction('d')],'courir'),li([nomAction('z')],'se baisser'),li([nomAction('s')],'ou un clic : sauter'))};",
  "u.replaceChildren(li([nomAction('g'),nomAction('d')],'courir'),li([nomAction('z')],'se baisser'),li([nomAction('s')],'ou un clic : sauter'),li(['◀','▶','Saut'],'à la souris'))};")
r("liste(){const m=manette.active(),d=!m&&matchMedia('(pointer:coarse)').matches,n=k=>[manette.nomme(k)],s=window.partie,p=s?.p||{};",
  "liste(){const m=manette.active(),d=!m&&matchMedia('(pointer:coarse)').matches,o=!m&&!d,n=k=>[manette.nomme(k)],s=window.partie,p=s?.p||{};")
r("d?joy_.on?['Joystick']:['◀','▶']:[clavier.nomAction('g'),clavier.nomAction('d')]",
  "d?joy_.on?['Joystick']:['◀','▶']:o?[clavier.nomAction('g'),clavier.nomAction('d'),'◀','▶']:[clavier.nomAction('g'),clavier.nomAction('d')]")
r("['Sauter',m?n('s'):d?['Saut']:[clavier.nomAction('s')]",
  "['Sauter',m?n('s'):d?['Saut']:o?[clavier.nomAction('s'),'Saut','clic']:[clavier.nomAction('s')]")
r("['Se baisser',m?n('z'):d?joy_.on?['Joystick','▼']:['▼']:[clavier.nomAction('z')]",
  "['Se baisser',m?n('z'):d?joy_.on?['Joystick','▼']:['▼']:o?[clavier.nomAction('z'),'▼']:[clavier.nomAction('z')]")
r("['Libérer la lumière',m?n('e'):d?['La sphère']:[clavier.nomAction('e')]]",
  "['Libérer la lumière',m?n('e'):d?['La sphère']:o?[clavier.nomAction('e'),'Sphère']:[clavier.nomAction('e')]]")
r("[['Lancer',m?n('l'):d?[$('tl').textContent]:[clavier.nomAction('l')]]",
  "[['Lancer',m?n('l'):d?[$('tl').textContent]:o?[clavier.nomAction('l'),$('tl').textContent||'Lumière']:[clavier.nomAction('l')]]")
r("[['Bouclier',m?n('b'):d?['Le bouclier']:[clavier.nomAction('b')]]",
  "[['Bouclier',m?n('b'):d?['Le bouclier']:o?[clavier.nomAction('b'),'Bouclier']:[clavier.nomAction('b')]]")
r("'+clavier.nomAction('e')+' libère la lumière de ta sphère.'}",
  "'+clavier.nomAction('e')+' libère la lumière de ta sphère. À la souris : boutons du bas pour courir, sauter, se baisser. Un clic dans le jeu saute aussi. Clique un mot pour le frapper.'}")
r("if(m==='d')for(const k of e[3])(joy_.on&&'gdz'.includes(k)?$('manche'):document.querySelector('#tact [data-k='+k+']'))?.classList.add('ici')",
  "if(m==='d'||m==='c')for(const k of e[3])(m==='d'&&joy_.on&&'gdz'.includes(k)?$('manche'):document.querySelector('#tact [data-k='+k+']'))?.classList.add('ici')")
r("m==='d'?['Parler']:m==='m'?[].concat(manette.nomme('e')):[clavier.nomAction('e')]",
  "m==='d'?['Parler']:m==='m'?[].concat(manette.nomme('e')):['Parler',clavier.nomAction('e')]")
r("matchMedia('(pointer:coarse)').matches?'Touche ici':'Touche '+clavier.nomAction('e')",
  "matchMedia('(pointer:coarse)').matches?'Touche ici':'Clique ou '+clavier.nomAction('e')",2)
r("matchMedia('(pointer:coarse)').matches?'Touche la sphère':'Touche '+clavier.nomAction('e')",
  "matchMedia('(pointer:coarse)').matches?'Touche la sphère':'Clique ou '+clavier.nomAction('e')")
r("this.touche.setText(manette.active()?manette.nomme(pres?'l':'b'):'Touche '+clavier.nomAction(pres?'l':'b'))",
  "this.touche.setText(manette.active()?manette.nomme(pres?'l':'b'):'Clique ou '+clavier.nomAction(pres?'l':'b'))")
r("commandes_.liste()[0][2]?'Un mot manque. Touche le bon mot : le héros le frappe.':'Un mot manque. Saute dessous pour le frapper.'",
  "commandes_.liste()[0][2]?'Un mot manque. Touche le bon mot : le héros le frappe.':'Un mot manque. Clique le bon mot, ou saute dessous.'")
r("else{if(boutons.length>1)parts.push([['←','→','↑','↓'],'choisir']);\n  parts.push([['Entrée'],'valider']);",
  "else{if(boutons.length>1)parts.push([['←','→','↑','↓'],'choisir']);\n  parts.push([['Entrée'],'valider']);parts.push([['Clic'],'un bouton']);")
