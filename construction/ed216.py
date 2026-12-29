# vraies musiques (demande 175) : Old Road à Jérusalem, Zanzibar aux pains, de Kevin MacLeod. Le morceau tourne en boucle ;
# quand un danger approche, une percussion calée sur lui monte, puis redescend. Sans réseau, la musique du jeu reprend sa place.
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
r("const musique={vol:lu('volmus',.5),","""const VRAIES={jerusalem:{f:'old-road',nom:'Old Road',d:97.6271201814059,dt:8.13560090702948,g:.62},pains:{f:'zanzibar',nom:'Zanzibar',d:128,dt:9.142857142857142,g:.41}};
const vraie={cle:null,b:{},rate:{},s:null,tension:0,n:0,
 // le morceau du lieu, si le joueur n'a pas choisi une autre ambiance
 de(){const k=window.partie?.scene?.key,q=musique.style==='auto'&&$('titre').hidden&&VRAIES[k];return q&&!this.rate[q.f]?q:null},
 charge(q){if(this.b[q.f])return this.b[q.f].pret;this.b={[q.f]:{t0:performance.now()}};const o=this.b[q.f],un=n=>fetch('musique/'+n+'.mp3').then(x=>{if(!x.ok)throw Error(x.status);return x.arrayBuffer()}).then(x=>new Promise((f,e)=>ac.decodeAudioData(x,f,e)));
  Promise.all([un(q.f),un(q.f+'-tension')]).then(([m,p])=>{o.m=m;o.p=p;o.pret=1}).catch(e=>{this.rate[q.f]=1;musique.note_('vraie-erreur:'+(e?.message||e));if(this.b[q.f]===o)delete this.b[q.f]});return 0},
 // ce qui presse : l'urgence du lieu, puis les ténèbres, les fauves ou les serpents tout près
 presse(){const s=window.partie,a=LIEUX[musique.lieu];if(a.stress)return 1;let M;try{M=souffle.menace(s)}catch{return 0}return M.nuit?.85:M.n>1?.7:M.n?.4:a.plus&&musique.lieu!=='course'?.6:0},
 maj(){const q=this.de();if(this.s&&(!q||this.s.q!==q))this.stop(.5);if(!q)return 0;const o=this.charge(q);
  if(!o)return this.b[q.f]&&performance.now()-this.b[q.f].t0<6000||!!this.s;
  if(!this.s){const t=ac.currentTime+.06,g=ac.createGain(),f=ac.createBiquadFilter(),gp=ac.createGain(),b=this.b[q.f],j=(x,d,o)=>{const n=ac.createBufferSource();n.buffer=x;n.loop=true;n.loopStart=.2;n.loopEnd=.2+d;n.connect(o);n.start(t,.2+(this.ou?.f===q.f?this.ou.p%d:0));return n};
   f.type='lowpass';f.frequency.value=16000;g.gain.value=.0001;g.gain.setTargetAtTime(q.g,t,.5);gp.gain.value=0;f.connect(g).connect(musique.v);gp.connect(musique.v);this.s={q,g,f,gp,t,p0:this.ou?.f===q.f?this.ou.p:0,m:j(b.m,q.d,f),p:j(b.p,q.dt,gp)};this.tension=0;musique.piste='vraie:'+q.f;musique.note_('piste')}
  if(this.n++%4===0){const x=this.presse(),s=this.s,t=ac.currentTime,c=!!LIEUX[musique.lieu].doux&&!x;if(x!==this.tension||c!==this.calme){const T=x>this.tension?.5:2.2;this.tension=x;this.calme=c;s.gp.gain.setTargetAtTime(x*.5,t,T);s.g.gain.setTargetAtTime(q.g*(c?.62:1+x*.12),t,T);s.f.frequency.setTargetAtTime(c?3200:16000,t,T)}}
  return 1},
 stop(d=.12){const s=this.s;if(!s)return;this.s=null;this.calme=undefined;const t=ac.currentTime;this.ou={f:s.q.f,p:Math.max(0,s.p0+t-s.t)};for(const g of[s.g,s.gp]){g.gain.cancelScheduledValues(t);g.gain.setTargetAtTime(0,t,d/3)}for(const n of[s.m,s.p])try{n.stop(t+d*2)}catch{}}};
const musique={vol:lu('volmus',.5),""")
r("if(this.t<ac.currentTime)this.t=ac.currentTime+.05;const pi=PISTES","if(vraie.maj()){this.t=ac.currentTime+1;this.vr=1;this.souffle();return}if(this.vr){this.vr=0;this.t=ac.currentTime+.1;this.piste=0}if(this.t<ac.currentTime)this.t=ac.currentTime+.05;const pi=PISTES")
r("arrete(){if(this.on)this.note_('arrete');clearInterval(this.on);this.on=0;","arrete(){if(this.on)this.note_('arrete');clearInterval(this.on);this.on=0;vraie.stop();")
# le musicien est nommé là où l'on choisit la musique
r("b.onclick=()=>{this.choisit(k);this.sourdine(0);b.blur()};d.append(b)}return d}","b.onclick=()=>{this.choisit(k);this.sourdine(0);b.blur()};d.append(b)}const c=el('small');c.className='credit_';c.append('Vraies musiques : « Old Road » et « Zanzibar », de ');const a1=el('a','Kevin MacLeod'),a2=el('a','CC BY 4.0');a1.href='https://incompetech.com/';a2.href='https://creativecommons.org/licenses/by/4.0/deed.fr';for(const a of[a1,a2]){a.target='_blank';a.rel='noopener';a.style.color='inherit'}c.append(a1,', mises en boucle pour le jeu, licence ',a2,'.');c.style.cssText='flex:1 0 100%;opacity:.85';d.append(c);return d}")
