# ---- 1.7.0 : les ténèbres, la Bible remplit la sphère, la page des ressources
s=s.replace("{\"plein\": 1500,","{\"plein\": 3500, \"verset\": 17, \"psaume\": 40,") if "\"verset\"" not in s else s
assert '"verset"' in s
r("let bravoT;",rd('tenebres.js').replace('/*TENEBRES*/{}',rd('tenebres.json'))+"let bravoT;")
r('<div id="hud">','<div id="nuit" aria-hidden="true"></div><div id="hud">')
r('<div id="pts" role','<button id="aide" aria-label="Tes ressources">?</button><div id="pts" role')
r("lance(){if(this.on||this.v<1||!window.partie||partie.busy)return;","lance(){if(this.on||!window.partie?.h||partie.busy)return;const nuit=tenebres.pres(partie,460);if(this.v<1){if(!nuit)return;if(this.v<tenebres.COUT)return son(150,.3,'sine',.12,.6),tenebres.guide();this.v-=tenebres.COUT;return tenebres.vague(partie)}")
r("souffle.maj(this,dt);","tenebres.maj(this,t,dt);souffle.maj(this,dt);")
r("const p=souffle.v>=1&&!souffle.on;","const p=!souffle.on&&(souffle.v>=1||souffle.v>=tenebres.COUT&&!!window.partie?.h&&!!tenebres.pres(partie));$('esprit').classList.toggle('pret',p&&souffle.v<1);")
# un verset complété, un psaume écouté ou relu
r("if(!vite)for(const x of l)if(x?.ref)psautier.gagne(x.ref);","if(!vite)for(const x of l)if(x?.ref){psautier.gagne(x.ref);if($('pan').hidden&&$('intro').hidden)souffle.lecture((window.partie?.scene.key||'')+x.ref,REGL.verset/100)}")
r("a.onended=()=>{b.textContent='Réécouter';","a.onended=()=>{souffle.lecture('ps'+I.ps,REGL.psaume/100);b.textContent='Réécouter';")
r("b.onclick=()=>voix.lit(p.v,{vite:1});","b.onclick=()=>{voix.lit(p.v,{vite:1});souffle.lecture('relu'+p.n,REGL.verset/200)};")
r("const nv=el('button','Niveaux');nv.onclick","const re_=el('button','Tes ressources');re_.onclick=()=>fermer(()=>ressources(()=>partie.va()));d.append(re_);const nv=el('button','Niveaux');nv.onclick")
r("$('persos').onclick=","{let a=0;try{a=localStorage.aide}catch{}if(!a)$('aide').classList.add('neuf')}$('aide').onclick=()=>{$('aide').blur();if(!window.partie?.h||partie.busy||!$('pan').hidden)return;partie.stop();ressources(()=>partie.va())};$('persos').onclick=")
r("['e','Sphère bleue pleine']","['e','Sphère bleue']")
r('</style><meta name="robots"',"""#nuit{position:absolute;inset:0;pointer-events:none;opacity:0;transition:opacity .4s;background:radial-gradient(circle at 50% 50%,transparent 25%,#0a0418 95%)}
#aide{min-width:34px;min-height:34px;width:34px;height:34px;padding:0;border-radius:50%;font-weight:700}#aide.neuf{background:#ffd34d;color:#2a2047;animation:appel 1.6s infinite}@keyframes appel{50%{box-shadow:0 0 0 7px #ffd34d44}}
.volute{position:fixed;left:-13px;top:-13px;width:26px;height:26px;border-radius:50%;pointer-events:none;z-index:60;background:radial-gradient(circle,#fff,#7fd4ff 35%,#3a9bff00 72%)}
#hud #esprit.recoit canvas{animation:recoit 1.1s ease-out}@keyframes recoit{25%{transform:scale(1.35);filter:drop-shadow(0 0 16px #7fd4ff) brightness(1.5)}}#hud #esprit.pret canvas{filter:drop-shadow(0 0 9px #bfeaff)}
#plusesprit{position:fixed;top:90px;background:#1b3fd0;color:#fff;font-weight:700;border-radius:18px;padding:6px 14px;opacity:0;pointer-events:none;white-space:nowrap}#plusesprit.vu{animation:plusesprit 2.8s ease-out}@keyframes plusesprit{0%{opacity:0;transform:translateY(16px)}12%,75%{opacity:1;transform:none}100%{opacity:0;transform:translateY(-10px)}}
.res .ic{width:58px;height:58px;flex:none;display:block}.res .ic svg{width:100%;height:100%;display:block}.res canvas.ic{border-radius:50%}.res li{align-items:center;gap:14px}.res b{display:block}
@media(prefers-reduced-motion:reduce){#aide.neuf,#hud #esprit.recoit canvas{animation:none}}
</style><meta name="robots\"""")
