# demande 65 : au doigt, un appui bref sur « bas » garde le héros baissé pendant qu'on avance ; un nouvel appui ou un saut le relève. Appui long : comme avant. En pleine course, l'appui reste une glissade.
r("const T={g:0,d:0,s:0,l:0,b:0,z:0};","const T={g:0,d:0,s:0,l:0,b:0,z:0,zv:0};")
r("const v=[...doigts.values()].includes(k)?1:0;","const v=[...doigts.values()].includes(k)||k==='z'&&T.zv?1:0;")
r("B(k).classList.toggle('tenu',!!v)}},","B(k).classList.toggle('tenu',!!v)}B('z').setAttribute('aria-pressed',!!T.zv)},")
r("doigts.set(e.pointerId,k);if(k==='s')T.sj=1;if(k==='l')T.lj=1;montre()},","doigts.set(e.pointerId,k);if(k==='s'){T.sj=1;T.zv=0}if(k==='l')T.lj=1;if(k==='z'){T.zt=T.zv||Math.abs(partie.h.body.velocity.x)>190?0:performance.now();T.zv=0}montre()},")
r("lache=e=>{if(doigts.delete(e.pointerId))montre()};","lache=e=>{const k=doigts.get(e.pointerId);if(!doigts.delete(e.pointerId))return;if(k==='z'&&e.type==='pointerup'&&T.zt&&performance.now()-T.zt<320)T.zv=1;montre()};window.releve_=()=>{T.zv=0;montre()};")
r("addEventListener('blur',()=>{doigts.clear();montre()})","addEventListener('blur',()=>{doigts.clear();T.zv=0;montre()})")
r("creeHeros(x,y){","creeHeros(x,y){releve_();this.etoilesOK=0;")
