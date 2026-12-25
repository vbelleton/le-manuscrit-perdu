# ---- jouer à la manette
r("addEventListener('blur',()=>{for(const k in T)T[k]=0});",rd('manette.js').replace('@@TABLE@@',open('/tmp/w/manettes.b64').read())+"manette.lance();\naddEventListener('blur',()=>{for(const k in T)T[k]=0});")
r("Moteurs : Phaser et Three.js (licence MIT).","Moteurs : Phaser et Three.js (licence MIT). Manettes : SDL_GameControllerDB.")
r('<li><kbd>Espace</kbd> sauter</li></ul>','<li><kbd>Espace</kbd> sauter</li></ul><p id="mano" aria-live="polite"></p>')
r('</style></head>','#titre #mano{margin:10px 0 0;font-size:15px}#mano .mot{color:var(--or,#ffd34d);background:none;padding:0}.manette button:focus,.manette input:focus{outline:4px solid var(--turq);outline-offset:3px}\n.touches{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:8px;margin:10px 0 14px}.touches button{display:flex;justify-content:space-between;gap:12px;background:#e3cd97;color:#3a2418;padding:9px 14px;text-align:left}.touches button.attend{background:var(--turq)}\n</style></head>')
i=s.index("mal:()=>son(170");s=s[:i]+"mal:()=>{manette.secoue();son(170"+s[i+len("mal:()=>son(170"):];j=s.index(",'sawtooth',.09,.5)",i);s=s[:j]+",'sawtooth',.09,.5)}"+s[j+len(",'sawtooth',.09,.5)"):]
r("setText(pres?'Touche X':'Touche C')","setText(manette.active()?manette.bouton(pres?2:3):pres?'Touche X':'Touche C')")
r("const nv=el('button','Niveaux');","if(manette.on){const u=el('button','Touches de la manette');u.onclick=()=>fermer(()=>manette.reglage(()=>partie.va()));d.append(u)}const nv=el('button','Niveaux');")
