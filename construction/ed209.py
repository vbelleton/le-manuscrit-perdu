# tickets 153 et 154 : rotation du téléphone et plein écran déjà acquis dans l'application installée
# ---- rotation : au démarrage en portrait puis bascule en paysage, Phaser gardait parfois l'ancienne taille
# (ou les caméras leur ancien cadrage). On réapplique la taille réelle de l'écran tout de suite et après la rotation,
# et le canevas remplit toujours son cadre.
r("""#jeu canvas{display:block;position:absolute;inset:0}#jeu canvas:not(#fond){z-index:1}""","""#jeu canvas{display:block;position:absolute;inset:0;width:100%;height:100%}#jeu canvas:not(#fond){z-index:1}""")
r("""cadre(){const w=this.scale.width,h=this.scale.height,c=this.cameras.main;if(!c)return;const z=""","""cadre(){const w=this.scale.width,h=this.scale.height,c=this.cameras.main;if(!c)return;c.setSize(w,h);const z=""")
r("""Tuto]});{const L=jeu.loop""","""Tuto]});
 // Le téléphone peut annoncer la rotation avant d'avoir sa nouvelle taille : on relit donc l'écran
 // tout de suite, puis une fois la rotation terminée, et on force la taille du jeu.
 const suit_ecran=()=>{const g=window.jeu;if(!g?.scale?.parentSize)return;try{const l=Math.round(innerWidth),h=Math.round(innerHeight);if(g.scale.width!==l||g.scale.height!==h||g.scale.parentSize.width!==l||g.scale.parentSize.height!==h)g.scale.setParentSize(l,h);else g.scale.updateBounds()}catch{}};
 let demande_ecran=0;const recadre_ecran=()=>{cancelAnimationFrame(demande_ecran);demande_ecran=requestAnimationFrame(suit_ecran)};
 addEventListener('resize',recadre_ecran);addEventListener('orientationchange',()=>{recadre_ecran();setTimeout(suit_ecran,80);setTimeout(suit_ecran,320);setTimeout(suit_ecran,900)});
 try{screen.orientation?.addEventListener?.('change',recadre_ecran)}catch{}
 try{visualViewport?.addEventListener('resize',recadre_ecran)}catch{}
 if(window.ResizeObserver)new ResizeObserver(recadre_ecran).observe($('jeu'));
{const L=jeu.loop""")
# ---- plein écran : en application installée, le bouton restait visible à cause du CSS et affichait les étapes d'installation
r("""#ecran[aria-pressed=true]{background:#35c9b5!important;color:#10302b}""","""#ecran[aria-pressed=true]{background:#35c9b5!important;color:#10302b}#ecran[hidden],#ecran0[hidden],#plein[hidden]{display:none!important}""")
r("""async va(){const E=document.documentElement;if(this.on())""","""async va(){if(this.seul()&&!this.on())return;const E=document.documentElement;if(this.on())""")
r("""bouton(b,court){const maj=()=>{const o=this.on();if(!court)b.textContent=o?'Quitter le plein écran':'Plein écran';b.setAttribute('aria-label',o?'Quitter le plein écran':'Plein écran');b.setAttribute('aria-pressed',o)};b.onclick=()=>{b.blur();this.va()};for(const e of['fullscreenchange','webkitfullscreenchange'])document.addEventListener(e,maj);maj();if(this.seul()&&!this.on())b.hidden=true;return b}};""","""bouton(b,court){const maj=()=>{const o=this.on(),cache=this.seul()&&!o;if(!court)b.textContent=o?'Quitter le plein écran':'Plein écran';b.setAttribute('aria-label',o?'Quitter le plein écran':'Plein écran');b.setAttribute('aria-pressed',o);b.hidden=cache;if(cache)b.style.setProperty('display','none','important');else b.style.removeProperty('display')};b.onclick=()=>{b.blur();this.va()};for(const e of['fullscreenchange','webkitfullscreenchange'])document.addEventListener(e,maj);maj();return b}};""")
