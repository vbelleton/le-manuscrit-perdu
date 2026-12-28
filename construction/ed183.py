# ticket 91 : rappel des touches à utiliser dans les fenêtres modales.
# Demande : « rappel des touches à utiliser dans les fenêtres modales ».
# Les fenêtres modales sont les panneaux #pan/#carte ouverts par panneau() : parchemins,
# questions, Pause, Niveaux, personnages, lexique... Aucune ne disait quelles touches utiliser.
# Ici : un rappel court en bas de chaque panneau, seulement les touches qui font quelque
# chose dans cette fenêtre : se déplacer (s'il y a plusieurs boutons), valider, continuer
# (bouton [data-va]), et le bouton principal via Échap / bouton retour de la manette,
# nommé par son libellé réel (« Échap : Reprendre », « Échap : Fermer »...).
# Touches actuellement assignées : à la manette, les boutons valider/retour du plan en
# cours (manette.nomme, donc après remappage, ticket 90 pour le clavier : gauche/droite
# assignées déclenchent aussi « Continuer », en plus des flèches d'origine).
# Au tactile sans manette, pas de rappel : les boutons se touchent, rien à rappeler.
# Pas de voix ajoutée, pas de texte doublé. Les écrans d'assignation des touches
# (clavier ticket 90, manette) expliquent déjà leurs touches : pas de rappel chez eux.
# Hors périmètre : introduction cinématique et combat (pas des panneaux).
r("</style>", """.rappel-modale{margin:16px 0 0;padding-top:10px;border-top:2px solid #c9a56d66;font-size:15px;line-height:1.5;text-align:center;opacity:.9}
.rappel-modale kbd{display:inline-block;min-width:22px;text-align:center;background:#fff;color:#2a2047;border:2px solid #5a4a8a;border-bottom-width:4px;border-radius:7px;padding:0 7px;font:700 14px Rubik,sans-serif}
</style>""")
r("function panneau(remplir,de=partie.h){", r"""const rappelModale_=c=>{const titre=c.querySelector('h2')?.textContent||'';
 if(/Choisir les touches|Les touches de la manette/.test(titre))return;
 const boutons=[...c.querySelectorAll('button')].filter(b=>!b.disabled);if(!boutons.length)return;
 const go=c.querySelector('.go:not([disabled])'),va=c.querySelector('[data-va]');
 const libelle=go?go.textContent.trim().replace(/\s*→$/,''):'';
 const parts=[];
 if(manette.active()){if(boutons.length>1)parts.push([['Croix'],'se déplacer']);
  parts.push([[manette.nomme('v')],'valider']);
  if(go&&libelle)parts.push([[manette.nomme('r')],libelle.toLowerCase()])}
 else if(matchMedia('(pointer:coarse)').matches)return;
 else{if(boutons.length>1)parts.push([['Tab'],'se déplacer']);
  parts.push([['Entrée'],'valider']);
  if(va)parts.push([typeof clavier!=='undefined'?[clavier.nomAction('g'),clavier.nomAction('d')]:['←','→'],'continuer']);
  if(go&&libelle&&!va)parts.push([['Échap'],libelle.toLowerCase()])}
 const p=el('p',null,'rappel-modale');
 parts.forEach(([ks,t],i)=>{if(i)p.append(' · ');ks.forEach((k,j)=>{if(j)p.append(' ');p.append(el('kbd',k))});p.append(' : '+t)});
 c.append(p)};
function panneau(remplir,de=partie.h){""")
r("remplir(c);souligne(c);","remplir(c);rappelModale_(c);souligne(c);")
# gauche/droite assignées au clavier (ticket 90) déclenchent aussi « Continuer »
r("if(/^(Arrow(Left|Right|Up)|Key[ADQ])$/.test(e.code)&&!e.repeat&&!$('pan').hidden&&performance.now()-ouvert>600)$('carte').querySelector('[data-va]')?.click();",
  "if((/^(Arrow(Left|Right|Up)|Key[ADQ])$/.test(e.code)||typeof clavier!=='undefined'&&[...clavier.codes('g'),...clavier.codes('d')].includes(e.code))&&!e.repeat&&!$('pan').hidden&&performance.now()-ouvert>600)$('carte').querySelector('[data-va]')?.click();")
