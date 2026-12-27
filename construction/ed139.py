# demande de Jonathan (27/12) : dans le niveau 7 (la colline des pains), on ne peut pas parler
# aux personnages assis. On étend le bouton « Parler » des camarades de Jérusalem aux groupes
# assis (this.rangs) : à proximité, une phrase à la fois, dans la bulle du jeu, en rotation.
# Texte seul pour l'instant : les voix de ces phrases restent à générer dans l'atelier
# Qwen3-TTS (une référence par personnage) pour garder la cohérence des 18 voix.
r("""const bavarde={e:null,maj(s){const h=s.h;let c=null,m=105;if(!s.busy&&!ligne.vu&&!ligne.q.length&&!voix.on&&h.body.velocity.y===0)for(const e of s.classe){const d=Math.abs(e.x-h.x);if(BAVARDS[e.n]&&!e.va_&&!e.vol&&e.visible&&d<m&&Math.abs(e.pied-h.y)<90){m=d;c=e}}
  this.e=c;const L=$('parle');if(L.hidden===!!c){L.hidden=!c;if(c)L.firstChild.textContent=manette.active()?manette.nomme('e'):matchMedia('(pointer:coarse)').matches?'Touche ici':'Touche V'}},
 va(){const e=this.e,s=window.partie;if(!e||$('parle').hidden||!s?.classe?.includes(e)||s.busy)return 0;const[v,...P]=BAVARDS[e.n];e.dit_=(e.dit_??-1)+1;$('parle').hidden=true;this.e=null;son(520,.08,'sine',.06,1.4);s.parole(v,P[e.dit_%P.length],0,1500);return 1}};""",
"""const ASSIS={avant:['On a marché toute la journée… Tu crois qu’il y aura assez pour tout le monde ?','Assieds-toi avec nous ! On attend, on a confiance.','Les enfants ont faim, mais regarde : personne ne se bouscule.'],
 apres:['Merci ! C’était délicieux, et il en reste encore !','Cinq pains, deux poissons… et nous voilà rassasiés !','Tu as vu ? Plus on partageait, plus il y en avait !']};
const bavarde={e:null,maj(s){const h=s.h;let c=null,m=105;if(!s.busy&&!ligne.vu&&!ligne.q.length&&!voix.on&&h.body.velocity.y===0){for(const e of s.classe||[]){const d=Math.abs(e.x-h.x);if(BAVARDS[e.n]&&!e.va_&&!e.vol&&e.visible&&d<m&&Math.abs(e.pied-h.y)<90){m=d;c=e}}
   m=150;for(const e of s.rangs||[]){const d=Math.abs(e.x-h.x);if(e.visible&&d<m&&Math.abs(e.y-h.y)<130){m=d;c=e}}}
  this.e=c;const L=$('parle');if(L.hidden===!!c){L.hidden=!c;if(c)L.firstChild.textContent=manette.active()?manette.nomme('e'):matchMedia('(pointer:coarse)').matches?'Touche ici':'Touche V'}},
 va(){const e=this.e,s=window.partie;if(!e||$('parle').hidden||s.busy)return 0;
  if(s.rangs?.includes(e)){const P=e.e?ASSIS.apres:ASSIS.avant;e.dit_=(e.dit_??-1)+1;$('parle').hidden=true;this.e=null;son(520,.08,'sine',.06,1.4);dit(P[(e.dit_+e.i)%P.length],4600);return 1}
  if(!s?.classe?.includes(e))return 0;const[v,...P]=BAVARDS[e.n];e.dit_=(e.dit_??-1)+1;$('parle').hidden=true;this.e=null;son(520,.08,'sine',.06,1.4);s.parole(v,P[e.dit_%P.length],0,1500);return 1}};""")
# niveau 7 (pains) : proposer « Parler » près des groupes assis, comme à Jérusalem
r("musique.lieu=h.x<560||h.x>3300&&h.x<4100||h.x>8060?'calme':'course'}",
  "bavarde.maj(this);musique.lieu=h.x<560||h.x>3300&&h.x<4100||h.x>8060?'calme':'course'}")
