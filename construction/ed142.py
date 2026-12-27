# demande du 27/12 : à leur présentation, les démons parlent d'une voix méchante
# « Ah, les humains… », « Vous croyez vraiment que vos versets vont vous sauver ? »,
# et quand le héros répond par la Parole : « Non… pas cette lumière… »
# Voix : canal qui:'menteur' (celui de l'adversaire du Temple) ; en attendant les clips
# Qwen3-TTS de l'atelier, un grondement grave WebAudio (sawtooth bas, écho) marque chaque
# réplique des démons. Pas de speechSynthesis, pour garder la cohérence des voix.
r("const QUI={eleve:'Ta camarade'",
  "const QUI={demons:'Les démons',eleve:'Ta camarade'")
r("{d:'combat',f:0,q:'heros',a:'toi',t:'Il fait froid, tout à coup. Et cette fumée… on dirait qu’elle me regarde.'},{d:'combat',f:.15,t:'Ce sont des esprits mauvais.",
  "{d:'combat',f:0,q:'heros',a:'toi',t:'Il fait froid, tout à coup. Et cette fumée… on dirait qu’elle me regarde.'},{d:'combat',f:.07,q:'menteur',a:'demons',t:'Ah, les humains…'},{d:'combat',f:.11,q:'menteur',a:'demons',t:'Vous croyez vraiment que vos versets vont vous sauver ?'},{d:'combat',f:.15,t:'Ce sont des esprits mauvais.")
r("{d:'combat',f:.85,ref:'Jacques 4.7'",
  "{d:'combat',f:.75,q:'menteur',a:'demons',t:'Non… pas cette lumière…'},{d:'combat',f:.85,ref:'Jacques 4.7'")
# grondement méchant à chaque réplique des démons dans la cinématique
r("t.textContent=insec(li.t||' ');if(li.t&&(!li.c||li.dit)&&!li.muet)voix.lit([li.t],{vite:1,qui:li.q});else voix.coupe()",
  "t.textContent=insec(li.t||' ');if(li.a==='demons'){son(55,1.8,'sawtooth',.1,.55);son(58,1.8,'sawtooth',.07,.55,.18);son(41,2.2,'sawtooth',.08,.5,.36)}if(li.t&&(!li.c||li.dit)&&!li.muet)voix.lit([li.t],{vite:1,qui:li.q});else voix.coupe()")
# salle de la langue : une fois la réponse trouvée, les rouleaux s'effacent et la lampe apparaît
r("['hébreu',ZJ(3800),880]],['hébreu'],()=>dit('C’est de l’hébreu, la langue des Psaumes.',4500),()=>this.compris(),","['hébreu',ZJ(3800),880]],['hébreu'],()=>dit('C’est de l’hébreu, la langue des Psaumes.',4500),()=>{this.compris();for(const b of this.children.list.filter(o=>o.g?.b&&o.x>ZJ(3500))){b.body.enable=false;this.tweens.add({targets:b.co,alpha:0,delay:900,duration:500})}},")
