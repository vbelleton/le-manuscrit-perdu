# fin de niveau : s'il manque une étoile, demander « Es-tu sûr de vouloir passer
# au niveau supérieur ? » et attendre la validation (Oui / Non, je cherche encore)
r(" manqueT_(){const n=(this.et||[]).filter(e=>!e.pris).length;return n>1?'Il te manque '+n+' étoiles.':MANQUE[n]}",
  " manqueT_(){const n=(this.et||[]).filter(e=>!e.pris).length;return n>1?'Il te manque '+n+' étoiles.':MANQUE[n]}\n"
  " manqueN_(){return (this.et||[]).filter(e=>!e.pris).length}\n"
  " confirme_(suite,retour,carte){if(!this.manqueN_())return suite();if(this.confirmeEnCours)return;this.confirmeEnCours=1;const pose=c=>{const d=el('div',null,'confirme-etoile');d.setAttribute('role','alertdialog');d.setAttribute('aria-label','Confirmation : étoile manquante');const p=el('p',this.manqueT_()+' Es-tu sûr de vouloir passer au niveau supérieur ?');p.style.cssText='font-weight:700;font-size:20px';const ch=el('div',null,'choix'),oui=el('button','Oui, passer au niveau supérieur','go'),non=el('button','Non, je cherche encore');oui.onclick=()=>{voix.coupe();this.confirmeEnCours=0;if(carte){d.remove();suite()}else fermer(suite)};non.onclick=()=>{this.confirmeEnCours=0;if(carte){d.remove();retour?.()}else fermer(retour)};ch.append(oui,non);d.append(p,ch);c.append(d);non.focus({preventScroll:true})};if(carte)pose(carte);else panneau(pose)}")
# bilan : le bouton « Continuer l'aventure » demande d'abord, dans la même carte parchemin
r("b.onclick=()=>{voix.coupe();fermer(()=>reve.montre(N,",
  "b.onclick=()=>this.confirme_(()=>{voix.coupe();fermer(()=>reve.montre(N,")
r("setTimeout(()=>p.classList.remove('on'),600)},900)})))};ba.append(b);",
  "setTimeout(()=>p.classList.remove('on'),600)},900)})))} ,()=>{},c);ba.append(b);")
# Jérusalem → désert (sans bilan) : demander avant le passage, reculer si on reste chercher
r("passe(){this.stop();$('parle').hidden=true;",
  "passe(){this.confirme_(()=>{this.stop();$('parle').hidden=true;")
r("setTimeout(()=>{this.scene.start('desert');setTimeout(()=>p.classList.remove('on'),500)},3000)}",
  "setTimeout(()=>{this.scene.start('desert');setTimeout(()=>p.classList.remove('on'),500)},3000)},()=>{this.h.x-=220;this.h.body?.reset(this.h.x,this.h.y)})}")
# désert → grotte (sans bilan) : même confirmation
r("if(h.x>DL-90&&!this.passe){this.passe=1;this.stop();",
  "if(h.x>DL-90&&!this.passe){this.passe=1;this.confirme_(()=>{this.stop();")
r("setTimeout(()=>{this.scene.start('grotte');setTimeout(()=>p.classList.remove('on'),500)},3000)}}",
  "setTimeout(()=>{this.scene.start('grotte');setTimeout(()=>p.classList.remove('on'),500)},3000)},()=>{this.passe=0;this.h.x-=220;this.h.body?.reset(this.h.x,this.h.y)})}}")
