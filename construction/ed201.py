# ticket 134 : le texte affiché pour les commandes suit le vrai mapping.
# Règle de Victor : « Le texte affiché pour les commandes doit être en lien avec
# ce qu'il y a vraiment comme mapping de contrôles. »
# Écarts corrigés ici (audit complet dans le ticket) :
# - tableau/leçon à la manette : « Croix ← / Croix → / Croix ↓ » figés, même
#   après réassignation de gauche/droite/bas ; on nomme le plan en cours.
# - rappel des fenêtres modales (#91) : « Croix : se déplacer » figé ; on nomme
#   'g'/'d'. Valider nomme déjà manette.nomme('v') : consigne Victor/Claude,
#   garder 'v' (pas 's'), donc cette ligne reste inchangée.
# - consigne de la sphère : le tactile était testé avant la manette, donc un
#   écran tactile avec manette active affichait « Touche la sphère » ; la
#   manette passe d'abord (même famille que #127).
# Restent dans le ticket : libellés Parler/Libère à rafraîchir à la bascule de
# mode, alternatives clavier cachées, texte « Manette reconnue » d'origine.
r("m?['Croix \u2190','Croix \u2192']", "m?[manette.nomme('g'),manette.nomme('d')]")
r("m?['Croix \u2193']", "m?[manette.nomme('z')]")
r("parts.push([['Croix'],'se d\u00e9placer'])", "parts.push([[manette.nomme('g'),manette.nomme('d')],'se d\u00e9placer'])")
r("p?matchMedia('(pointer:coarse)').matches?'Touche la sph\u00e8re':manette.active()?'Manette : '+manette.nomme('e'):'Touche '+clavier.nomAction('e'):''",
  "p?manette.active()?'Manette : '+manette.nomme('e'):matchMedia('(pointer:coarse)').matches?'Touche la sph\u00e8re':'Touche '+clavier.nomAction('e'):''")
