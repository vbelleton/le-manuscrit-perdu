# ---- jouer à la manette
r("addEventListener('blur',()=>{for(const k in T)T[k]=0});",rd('manette.js')+"manette.lance();\naddEventListener('blur',()=>{for(const k in T)T[k]=0});")
r('<li><kbd>Espace</kbd> sauter</li></ul>','<li><kbd>Espace</kbd> sauter</li></ul><p id="mano" aria-live="polite"></p>')
r('</style></head>','#titre #mano{margin:10px 0 0;font-size:15px}.manette button:focus,.manette input:focus{outline:4px solid var(--turq);outline-offset:3px}\n</style></head>')
i=s.index("mal:()=>son(170");s=s[:i]+"mal:()=>{manette.secoue();son(170"+s[i+len("mal:()=>son(170"):];j=s.index(",'sawtooth',.09,.5)",i);s=s[:j]+",'sawtooth',.09,.5)}"+s[j+len(",'sawtooth',.09,.5)"):]
r("setText(pres?'Touche X':'Touche C')","setText(manette.active()?pres?'Bouton de gauche':'Gâchette':pres?'Touche X':'Touche C')")
