# 2.12.0 (suite) : saut fiable, introduction à son rythme, menu dégagé, cadrage plus proche
# ---- le saut : un appui très bref compte toujours, et donne un vrai saut ; un clic de souris saute aussi
r("T.s;T.sj=0;\n","T.s;T.sj=0;if(appui&&this.scene.key==='jerusalem')commandes_.saute=1;\n")
r("this.sol=-1e9;this.monte=1;S.saut()}","this.sol=-1e9;this.monte=1;this.tsaut=t;S.saut()}")
r("if(this.monte&&!tenu&&b.velocity.y<-240)","if(this.monte&&!tenu&&t-(this.tsaut||0)>110&&b.velocity.y<-240)")
r("toile=e.target.closest?.('#jeu')&&e.pointerType==='touch';if(!b&&!toile)return;let k=b?.dataset.k;if(toile)k=e.clientX>innerWidth*.5?'s':'g';","souris=e.pointerType!=='touch',toile=e.target.closest?.('#jeu')&&!(souris&&e.button);if(!b&&!toile)return;let k=b?.dataset.k;if(toile)k=souris||e.clientX>innerWidth*.5?'s':'g';")
r("function touches_vides","function touches_vides") if "function touches_vides" in s else None
r("$('lexique').onclick=()=>{$('lexique').blur();lexique()};","""// les touches de saut sont lues à l'appui même : un appui plus court qu'une image n'est jamais perdu
const commandes_={saute:0,texte:()=>manette.active()?'La croix pour courir. '+manette.nomme('s')+' : sauter. '+manette.nomme('e')+' : libérer la lumière de ta sphère.':matchMedia('(pointer:coarse)').matches?'Les flèches en bas pour courir. Le gros bouton Saut, ou la moitié droite de l’écran, pour sauter : reste appuyé pour sauter plus haut. La sphère bleue en haut libère sa lumière.':'Flèches ← → ou Q et D pour courir. Pour sauter : Espace, flèche ↑, Z ou un clic. Reste appuyé pour sauter plus haut. V libère la lumière de ta sphère.'};
addEventListener('keydown',e=>{if(e.repeat||e.defaultPrevented||!/^(Space|ArrowUp|KeyZ|KeyW)$/.test(e.code)||e.ctrlKey||e.metaKey||e.altKey||!window.partie?.h||partie.busy||!$('titre').hidden||!$('pan').hidden||!$('intro').hidden||/^(INPUT|TEXTAREA|SELECT|BUTTON)$/.test(document.activeElement?.tagName))return;T.sj=1;if(e.code==='Space'||e.code==='ArrowUp')e.preventDefault()});
{ // le rappel des touches, au tout début de la visite, jusqu'au premier saut
 const p=el('div');p.id='rappel';p.hidden=true;p.innerHTML='<span><kbd>←</kbd> <kbd>→</kbd> courir</span><span><kbd>Espace</kbd> ou <kbd>↑</kbd> sauter</span>';document.body.append(p);
 setInterval(()=>{const v=window.partie?.scene?.key==='jerusalem'&&!partie.busy&&!commandes_.saute&&partie.h?.x<1500&&$('titre').hidden&&$('pan').hidden&&$('intro').hidden&&!manette.active()&&!matchMedia('(pointer:coarse)').matches;if(p.hidden===v)p.hidden=!v},400)}
$('lexique').onclick=()=>{$('lexique').blur();lexique()};""")
_a=s.index("c.append(el('p',manette.active()?'La croix pour courir. '");_b=s.index("));const b=el('button','Reprendre','go')",_a);s=s[:_a]+"c.append(el('p',commandes_.texte()"+s[_b:]
r("<li><kbd>Espace</kbd> sauter</li></ul>","<li><kbd>Espace</kbd> <kbd>↑</kbd> ou un clic : sauter</li></ul>")
# ---- l'introduction : le temps de lire et de regarder, une pause, un retour en arrière
r("if(performance.now()-t0<ms||voix.on||voix.q.length||document.hidden)return veille(k,t0,ms);w=setTimeout(()=>!fini&&n===k&&avance(),450+REGL.silence*600)},250)};",
  "if(voix.on)parle_=1;if(pause_()||performance.now()-t0<ms*(parle_?1:1.35)||voix.on||voix.q.length||document.hidden)return veille(k,t0,ms);w=setTimeout(()=>{if(fini||n!==k)return;pause_()?veille(k,t0,ms):avance()},900+REGL.silence*800)},250)};\n let parle_=0,lieux_=0;const pause_=()=>$('introa').getAttribute('aria-pressed')==='true',mets=v=>{$('introa').setAttribute('aria-pressed',v);$('introa').textContent=v?'Reprendre la lecture':'Pause';try{localStorage.introman=v?1:''}catch{}};{let v=0;try{v=localStorage.introman}catch{}mets(!!v)}$('introa').onclick=()=>{mets(!pause_());$('introv').focus()};")
r("if(cle!==nom){nom=cle;","parle_=0;lieux_=0;if(cle!==nom){lieux_=1;nom=cle;")
r("(li.g?2600:0)+(li.ms||900+li.t.length*52))","(li.g?2600:0)+Math.max(li.ms||0,1500+(li.t||'').length*64)+(lieux_?1100:0))")
r("$('introv').hidden=!!li.c;","$('introv').hidden=$('introa').hidden=!!li.c;")
r("""<button id="introp">Passer l’intro</button>""","""<button id="introa" aria-pressed="false">Pause</button><button id="introp">Passer l’intro</button>""")
r("else if(['Enter','Space','ArrowRight'].includes(e.code)){","else if(e.code==='KeyP'){e.stopPropagation();if(!e.repeat)$('introa').click()}else if(['Enter','Space','ArrowRight'].includes(e.code)&&!(e.code!=='ArrowRight'&&['introa','introp'].includes(document.activeElement?.id))){")
# ---- le menu : l'essentiel d'abord, le reste derrière « Réglages » ; les personnages restent visibles
r("$('jouer').parentNode.append(b,av,pj,f);","""{const P=el('div');P.id='plus';const l=el('div',null,'choix');l.append(b,av,pj,f);const o=el('button');o.id='reglb';o.innerHTML='<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="3.2"/><path d="M12 2.8v3M12 18.2v3M2.8 12h3M18.2 12h3M5.5 5.5l2.1 2.1M16.4 16.4l2.1 2.1M18.5 5.5l-2.1 2.1M7.6 16.4l-2.1 2.1"/></svg>';o.setAttribute('aria-label','Réglages');o.title='Réglages';const v=el('button','← Retour','go');v.id='reglr';const va=x=>{$('titre').classList.toggle('regl',x);(x?v:o).focus()};o.onclick=()=>va(true);v.onclick=()=>va(false);addEventListener('keydown',e=>{if(e.code==='Escape'&&$('titre').classList.contains('regl')&&$('pan').hidden)va(false)});$('jouer').parentNode.append(o);P.append(l,$('styles'),$('clav'),$('mano'),v);$('jouer').parentNode.after(P)}""")
# ---- la barre du haut : des pictogrammes, sans bandeau plein ; le jeu occupe toute la hauteur
SON='<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 9.500v5h3.500L12 18.500v-13L7.500 9.500z" fill="currentColor"/><path class="o" d="M15.500 9.200a4 4 0 0 1 0 5.600M18 6.700a7.500 7.500 0 0 1 0 10.600"/><path class="n" d="M16 9.500l5 5M21 9.500l-5 5"/></svg>'
r('<button id="son">Son : oui</button><button id="lexique">Lexique</button><button id="pause">Pause</button>','<button id="son" aria-label="Son" aria-pressed="true">'+SON+'</button><button id="lexique" aria-label="Lexique"><svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 6.500C9.500 4.700 6.500 4.500 3.500 5v13c3-.5 6-.3 8.500 1.500 2.500-1.800 5.500-2 8.500-1.500V5c-3-.5-6-.3-8.500 1.500zM12 6.500V19"/></svg></button><button id="pause">Pause</button>')
r("$('son').textContent='Son : '+(muet?'non':'oui');","$('son').setAttribute('aria-pressed',!muet);")
r("</style><meta name=\"robots\"","""#hud{background:linear-gradient(#170f2ed0,#170f2e70 62%,#170f2e00);height:66px;padding-bottom:8px;box-sizing:border-box}#hud button:not(#esprit):not(#aide){background:#2b2150e0}#son,#lexique,#ecran{width:44px;padding:0!important;display:grid;place-items:center}#son[aria-pressed=true] .n,#son[aria-pressed=false] .o{display:none}#son[aria-pressed=false]{color:#ffb9a6}
#jeu{inset:0!important}
#rappel{position:fixed;left:50%;bottom:22px;transform:translateX(-50%);display:flex;gap:22px;background:#211a3ae6;color:#fff6e0;border-radius:99px;padding:10px 22px;font-size:17px;font-weight:600;white-space:nowrap;z-index:2;pointer-events:none}#rappel[hidden]{display:none}#rappel kbd,#clav kbd{background:#fff6e0;color:#2a2047;border-radius:7px;padding:2px 9px;font:inherit;font-weight:700;box-shadow:0 2px 0 #b9a27c}
#titre .choix.styles button[aria-pressed=true]{background:#35c9b5!important;color:#10302b}#introa[aria-pressed=true]{background:#35c9b5;color:#10302b}
#plus{display:none}#titre.regl #plus{display:grid;gap:12px;justify-items:start}#titre.regl>div>:not(#plus):not(h1){display:none}#titre.regl{background:linear-gradient(90deg,#211a3af7 0,#211a3aee 46%,#211a3a44 88%)}
#titre:not(.regl){background:linear-gradient(90deg,#211a3ad9 0,#211a3a99 34%,#211a3a00 66%);align-items:start;padding-top:max(5vh,14px)}#titre:not(.regl) h1{text-shadow:0 3px 0 #211a3a,0 0 26px #211a3a}#titre:not(.regl) p:not(#tourne){text-shadow:0 1px 6px #211a3a,0 0 14px #211a3a}#titre .choix button:not(.go){background:#2b2150e6!important}
@media(orientation:portrait){#titre:not(.regl){background:linear-gradient(#211a3aee 0,#211a3acc 46%,#211a3a00 64%)}}
@media(max-height:460px){#hud{height:58px}#intro .bas>.choix{flex-wrap:nowrap}#introa,#introp{font-size:15px;padding:8px 12px}}
@media(max-width:560px){#hud #lexique,#hud #ecran{display:none}#hud{gap:4px}#pts{margin:0}}
</style><meta name="robots\"""")
# ---- le cadrage : personnage plus grand, le sol au bas de l'image, la falaise n'en prend plus qu'un cinquième
r("const z=Phaser.Math.Clamp(Math.min(h/490,w/500),.45,1.900);","const z=Phaser.Math.Clamp(Math.min((h-34)/432,w/430),.45,2.150);")
r("regarde(){const h=this.h,c=this.cameras.main;let but=40,zf=1;","""regarde(){const h=this.h,c=this.cameras.main,V_=this.scale.height/this.zb,cou=this.scale.width>this.scale.height;let but=V_*((cou?.775:.7)-.5)-34,zf=1;
  // au menu, la classe se tient à droite du titre
  {const m=!$('titre').hidden,fx=m?this.scale.width/this.zb*(cou?-.27:.06):0;if(m&&!cou)but=V_*.47-34;c.useBounds=!m;if(m!==this.menu_){this.menu_=m;c.followOffset.x=fx}}
  """)
r("T=this.hautT-24;","T=this.hautT-24-52/this.zb;")
r("setPosition(w/2-w/z/2-2,h/2-h/z/2-2);c.setFollowOffset(0,40)}","setPosition(w/2-w/z/2-2,h/2-h/z/2-2);c.setFollowOffset(0,60);this.menu_=undefined}")
# un appareil lent saute des images, mais le jeu garde sa vitesse : avant, tout passait au ralenti et le saut ne se voyait plus
i_=s.index("window.jeu=new Phaser.Game({");j_=s.index("});",s.index("scene:[Jerusalem",i_))+3
s=s[:j_]+"{const L=jeu.loop,f=L.smoothDelta;if(f)L.smoothDelta=function(d){return d>45?Math.min(d,250):f.call(this,d)}}"+s[j_:]
