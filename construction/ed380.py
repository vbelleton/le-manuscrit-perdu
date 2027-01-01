# ticket 313 : fermer le menu pause sans chercher un bouton.
# Reprendre est le premier bouton, sélectionné par défaut. Un clic ou un toucher hors du panneau,
# Pause, Échap, P ou Start reprennent. Un réglage à l'intérieur ne ferme pas. Le même appui
# qui ouvre la pause ne la referme pas tout de suite. Les consignes suivent clavier, manette,
# souris et tactile.
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120])
    s=s.replace(a,b)

r("#hud{position:fixed;inset:0 0 auto 0;display:flex;gap:10px;align-items:center;padding:0 14px;height:56px;background:#211a3a;pointer-events:none;z-index:2;white-space:nowrap}",
  "#hud{position:fixed;inset:0 0 auto 0;display:flex;gap:10px;align-items:center;padding:0 14px;height:56px;background:#211a3a;pointer-events:none;z-index:2;white-space:nowrap}"
  "body.pause-ouverte #hud{z-index:6}"
  "body.pause-ouverte #hud button:not(#pause),body.pause-ouverte #hud>:not(#pause){pointer-events:none}"
  "body.pause-ouverte #pan{padding:28px 22px}"
  "#carte #reprendre{display:block;width:100%;margin:12px 0 8px;font-size:22px;min-height:52px}"
  "#carte #reprendre:focus{outline:4px solid #2f6fc0;outline-offset:3px}"
  "#carte .aide-pause{margin:0 0 10px;font-size:15px;line-height:1.4;text-align:center}")

r("fin=()=>{p.hidden=true;fermant=0;",
  "fin=()=>{p.hidden=true;fermant=0;document.body.classList.remove('pause-ouverte');")

r("const rappelModale_=c=>{const titre=c.querySelector('h2')?.textContent||'';\n if(/Choisir les touches|Les touches de la manette/.test(titre))return;",
  "const rappelModale_=c=>{const titre=c.querySelector('h2')?.textContent||'';\n"
  " if(titre==='Pause'){const parts=[],p=el('p',null,'rappel-modale');\n"
  "  if(manette.active()){parts.push([[manette.nomme('g'),manette.nomme('d')],'choisir']);parts.push([[manette.nomme('v')],'valider']);parts.push([[manette.nomme('st'),manette.nomme('r')],'reprendre'])}\n"
  "  else if(matchMedia('(pointer:coarse)').matches){p.append('Touche hors du menu, ou Pause, pour reprendre.');c.append(p);return}\n"
  "  else{parts.push([['←','→','↑','↓'],'choisir']);parts.push([['Entrée'],'valider']);parts.push([['Échap','P'],'reprendre']);p.append('Clic hors du menu, ou Pause : reprendre.')}\n"
  "  parts.forEach(([ks,t],i)=>{if(i)p.append(' · ');ks.forEach((k,j)=>{if(j)p.append(' ');p.append(el('kbd',k))});p.append(' : '+t)});c.append(p);return}\n"
  " if(/Choisir les touches|Les touches de la manette/.test(titre))return;")

r("KeyP:\"P sert à mettre l'introduction en pause.\"",
  "KeyP:\"P sert à ouvrir et fermer Pause, et à mettre l'introduction en pause.\"")

r("$('pause').onclick=()=>{$('pause').blur();if(!window.partie||partie.busy)return;partie.stop();panneau(c=>{tete(c,'Pause');",
  "const pauseOuverte_=()=>!$('pan').hidden&&$('carte').querySelector('h2')?.textContent==='Pause';\n"
  "const reprendrePause_=vite=>{if(!pauseOuverte_()||fermant)return;if(!vite&&performance.now()-ouvert<450)return;fermer(()=>partie.va())};\n"
  "const aidePause_=()=>{const p=el('p',null,'aide-pause');p.textContent=manette.active()?manette.nomme('st')+' ou '+manette.nomme('r')+' : reprendre.':matchMedia('(pointer:coarse)').matches?'Touche hors du menu, ou Pause, pour reprendre.':'Clique hors du menu, ou Pause, Échap ou P, pour reprendre.';return p};\n"
  "$('pause').onclick=()=>{$('pause').blur();if(!window.partie)return;if(pauseOuverte_()){reprendrePause_();return}if(partie.busy)return;partie.stop();panneau(c=>{tete(c,'Pause');"
  "const b=el('button','Reprendre','go');b.id='reprendre';b.type='button';b.onclick=()=>reprendrePause_(1);c.append(b,aidePause_());")

r("const b=el('button','Reprendre','go');b.onclick=()=>fermer(()=>partie.va());const mn=el('button','Menu principal');",
  "const mn=el('button','Menu principal');")

r("d.append(b,mn);",
  "d.append(mn);")

r("c.append(d,R_)})};",
  "c.append(d,R_)});document.body.classList.add('pause-ouverte');$('reprendre')?.focus({preventScroll:true})};")

r("if(e.code==='Escape'&&!pan&&!e.repeat&&$('titre').hidden)$('pause').click();else if(pan&&['Enter','Space','Escape'].includes(e.code)){",
  "if((e.code==='Escape'||e.code==='KeyP')&&!pan&&!e.repeat&&$('titre').hidden&&$('intro').hidden){$('pause').click();e.preventDefault()}else if(pan&&e.code==='KeyP'&&!e.repeat&&pauseOuverte_()){e.preventDefault();reprendrePause_()}else if(pan&&['Enter','Space','Escape'].includes(e.code)){")

r("let tabul=0;addEventListener('pointerdown',()=>tabul=0,true);",
  "let tabul=0,pauseDedans_=0;addEventListener('pointerdown',e=>{tabul=0;pauseDedans_=!!e.target.closest?.('#carte,.rl')},true);"
  "$('pan').addEventListener('click',e=>{if(!pauseOuverte_()||pauseDedans_||e.target.closest('#carte,.rl,#pause'))return;reprendrePause_()});"
  "addEventListener('pointerdown',()=>tabul=0,true);")
