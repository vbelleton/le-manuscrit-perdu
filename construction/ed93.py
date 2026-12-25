# 2.1.0 : essais avec des joueurs (journal.js)
r("const copie={partie:",open('/tmp/w/journal.js').read().replace("VERSION_",VERSION)+"const copie={partie:")
r("c.append(el('p',B.fin)" if "c.append(el('p',B.fin)" in s else "c.append(cv,el('p',B.fin));","c.append(cv,el('p',B.fin));journal.fini(this.scene.key);c.append(journal.note(this.scene.key));")
r("bt('Mes psaumes',()=>psautier.ouvre(ret));","bt('Donner mon avis',()=>journal.ouvre(ret));bt('Mes psaumes',()=>psautier.ouvre(ret));")
r("{const pa=el('button','Parties');","{const av=el('button','Donner mon avis');av.onclick=()=>fermer(()=>journal.ouvre(()=>partie.va()));d.append(av)}{const pa=el('button','Parties');")
r(".etapes{margin",""".avis{margin:16px 0;padding:12px 16px;background:#fff8e6;border-radius:14px}.avis .choix{margin:4px 0 0}.noter{display:flex;gap:2px}.noter button{background:none;font-size:34px;line-height:1;padding:0 5px;color:#d3bd8c}.noter button.oui{color:#e08a1a}.avis [aria-pressed=true],.questions [aria-pressed=true]{background:#35c9b5!important;color:#10302b}
.questions{display:grid;gap:12px}.questions .choix{margin:4px 0}.questions textarea{display:block;width:100%;box-sizing:border-box;margin-top:4px;border:2px solid #c9a56a;border-radius:10px;background:#fffdf4;color:#3a2418;font:inherit;font-size:16px;padding:8px 10px}
.etapes{margin""")
r("addEventListener('keydown',e=>{if(e.code==='Tab')tabul=1;","addEventListener('keydown',e=>{if(e.target?.tagName==='TEXTAREA'&&e.code!=='Escape')return;if(e.code==='Tab')tabul=1;")
s=s.replace("const copie={partie:","/* qrcode-generator 1.4.4, Copyright (c) 2009 Kazuhiko Arase, licence MIT */\n"+__import__('re').sub(r'(?m)^\s*//.*\n|^\s+','',open('/tmp/w/qrcode.js').read())+"\n"+open('/tmp/w/partage.js').read()+"const copie={partie:",1)
r(".etapes{margin",".qr{display:block;width:min(100%,340px);height:auto;border-radius:12px;margin:10px 0}.etapes{margin")
r("{const av=el('button','Donner mon avis');","{const pt=el('button','Partager le jeu');pt.onclick=()=>fermer(()=>partage.ouvre(()=>partie.va()));d.append(pt)}{const av=el('button','Donner mon avis');")
r("$('jouer').parentNode.append(b,f);","const pj=el('button','Partager');pj.id='bpartage';pj.style.background='#fff4dc26';pj.onclick=()=>{if(!window.partie?.h)return;pj.blur();partage.ouvre()};$('jouer').parentNode.append(b,pj,f);if(location.hash.startsWith('#avis-')){const h=location.hash,w=setInterval(()=>{if(window.partie?.h){clearInterval(w);journal.recoit(h)}},300)}")
