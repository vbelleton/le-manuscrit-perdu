# Jonathan : « À quoi ça sert de pouvoir se baisser si on ne peut pas avancer en même temps »
# Le déplacement accroupi existe déjà (hitbox basse, vitesse réduite), mais sur mobile
# tenir « bas » et une direction en même temps est très difficile. Un appui sur le
# bouton tactile « bas » verrouille donc la position accroupie : on avance ensuite
# avec gauche/droite, et un nouvel appui relève le héros si la place le permet
# (accroupi_ garde de toute façon le héros baissé sous un passage bas).
# Clavier inchangé. Déverrouillage à la perte de focus et au changement de niveau.
r('<button data-k="z" id="tz" aria-label="Se baisser">',
  '<button data-k="z" id="tz" aria-label="Se baisser" aria-pressed="false">')
r("const T={g:0,d:0,s:0,l:0,b:0,z:0}; // commandes tactiles",
  "const T={g:0,d:0,s:0,l:0,b:0,z:0,zv:0}; // commandes tactiles (zv : accroupi verrouillé)")
r("const v=[...doigts.values()].includes(k)?1:0;",
  "const v=([...doigts.values()].includes(k)||k==='z'&&T.zv)?1:0;")
r("B(k).classList.toggle('tenu',!!v)}},",
  "B(k).classList.toggle('tenu',!!v);if(k==='z')B(k).setAttribute('aria-pressed',T.zv?'true':'false')}},")
r("if(k==='s')T.sj=1;if(k==='l')T.lj=1;montre()",
  "if(k==='s')T.sj=1;if(k==='l')T.lj=1;if(k==='z')T.zv=T.zv?0:1;montre()")
r("addEventListener('blur',()=>{doigts.clear();montre()});",
  "addEventListener('blur',()=>{doigts.clear();T.zv=0;montre()});")
r("accroupi_(t){const h=this.h",
  "accroupi_(t){if(T.zsc&&T.zsc!==this&&T.zv){T.zv=0;T.z=0;const bz=document.querySelector('#tz');if(bz){bz.classList.remove('tenu');bz.setAttribute('aria-pressed','false')}}T.zsc=this;const h=this.h")
