/* ---- les sons du lieu : un fond continu (vent, eau, foule) et de petits bruits de temps en temps */
const nature={k:'',n:0,
 // [filtre, fréquence, largeur, force, vitesse du mouvement] puis [bruit, attente la plus courte, la plus longue]
 L:{jerusalem:{f:[['bandpass',520,.7,.10,.23],['bandpass',1500,1.6,.022,.7]],e:[['cloche',9,19],['pigeon',4,9]]},
  desert:{f:[['bandpass',380,.8,.13,.09]],e:[['cigale',7,15]]},grotte:{f:[['lowpass',160,.6,.16,.05]],e:[['goutte',1.4,4.5]]},
  mer:{f:[['lowpass',620,.4,.24,.11],['highpass',3200,.4,.022,.11]],e:[['mouette',6,15]]},ciel:{f:[['bandpass',620,1.1,.13,.13]],e:[['aigle',12,24]]},
  bethesda:{f:[['bandpass',1250,.6,.05,.31],['lowpass',420,.5,.08,.17]],e:[['pigeon',5,11],['goutte',3,8]]},fosse:{f:[['lowpass',130,.7,.2,.06]],e:[['fauve',9,19],['goutte',5,11]]},
  vallee:{f:[['bandpass',900,.6,.05,.1]],e:[['mouton',5,12],['clochette',2.5,6],['oiseau',4,9]]},jericho:{f:[['bandpass',460,.7,.09,.12]],e:[['oiseau',5,11],['corne',16,30],['cigale',8,16]]},
  temple:{f:[['bandpass',480,.7,.11,.21],['bandpass',1400,1.6,.02,.6]],e:[['harpe',5,11],['pigeon',7,14]]},
  // un parchemin ouvert : une lampe qui crépite, quelques notes de lyre
  parchemin:{f:[['lowpass',210,.7,.16,.13],['bandpass',2300,1.2,.012,.9]],e:[['braise',.12,.7],['lyre',3.5,7]]},combat:{f:[['lowpass',140,.8,.34,.07],['bandpass',420,3,.09,.19]],e:[['grondement',3,6]]},
  classe:{f:[['bandpass',620,1,.07,.9]],e:[]},maison:{f:[['lowpass',300,.5,.05,.2]],e:[['horloge',1,1]]},chambre:{f:[['lowpass',240,.5,.06,.08]],e:[['cigale',2.5,5]]},reve:{f:[['bandpass',900,2.5,.05,.07]],e:[['harpe',3,6]]},
  car:{f:[['lowpass',150,.8,.34,.4]],e:[]},vue:{f:[['bandpass',520,.7,.12,.2]],e:[['cloche',3,6],['pigeon',3,7]]}},
 o(f,t,l,v,{type='sine',a=.01,f2=0,cut=0}={}){const s=ac.createOscillator(),g=ac.createGain();s.type=type;s.frequency.setValueAtTime(f,t);if(f2)s.frequency.exponentialRampToValueAtTime(f2,t+l);g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(v,t+a);g.gain.exponentialRampToValueAtTime(.0001,t+l);let x=s;if(cut){const q=ac.createBiquadFilter();q.type='lowpass';q.frequency.value=cut;x=s.connect(q)}x.connect(g).connect(this.s);s.start(t);s.stop(t+l+.05);return s},
 B:{cloche(t){const f=[196,220,262][Math.random()*3|0];for(let i=0;i<3;i++)[[.5,.05],[1,.07],[1.19,.035],[1.5,.03],[2,.025],[2.74,.012]].forEach(([k,v])=>this.o(f*k,t+i*1.5,3.4/Math.sqrt(k),v))},
  pigeon(t){for(let i=0;i<3;i++)this.o(430+i*18,t+i*.42,.34,.05,{a:.08,f2:350,type:'triangle',cut:900})},
  goutte(t){const f=900+Math.random()*900;for(let i=0;i<4;i++)this.o(f,t+i*.24,.09,.09/(1+i*1.6),{f2:f*1.9})},
  cigale(t){for(let i=0;i<14;i++)this.o(4300,t+i*.055+(i/5|0)*.16,.04,.016)},
  mouette(t){for(let i=0;i<3;i++)this.o(1250,t+i*.36,.3,.03,{type:'sawtooth',a:.05,f2:760,cut:2300})},
  aigle(t){this.o(2500,t,.9,.03,{a:.06,f2:1500,type:'triangle'});this.o(2300,t+1.05,.6,.018,{a:.06,f2:1450,type:'triangle'})},
  fauve(t){for(let i=0;i<9;i++)this.o(78-i*2,t+i*.13,.2,.13*Math.sin((i+1)/10*3.14),{type:'sawtooth',a:.05,cut:260})},
  mouton(t){const f=290+Math.random()*120;for(let i=0;i<8;i++)this.o(f*(i%2?1.05:1),t+i*.07,.1,.045,{type:'sawtooth',a:.02,cut:1300})},
  clochette(t){for(let i=0;i<2+Math.random()*3;i++)this.o(1650+Math.random()*160,t+i*.19,.5,.022)},
  oiseau(t){for(let i=0;i<4;i++)this.o(2700+Math.random()*1200,t+i*.13,.1,.025,{f2:3300+Math.random()*800})},
  corne(t){this.o(196,t,.5,.05,{type:'sawtooth',a:.12,f2:205,cut:750});this.o(294,t+.45,1.5,.06,{type:'sawtooth',a:.1,cut:850})},
  harpe(t){const G=[62,64,66,69,71,74,76,78],d=Math.random()*4|0;for(let i=0;i<4;i++)this.o(440*2**((G[d+i]-69)/12),t+i*.17,1.6,.03,{type:'triangle'})},
  braise(t){for(let i=0;i<1+Math.random()*3;i++)this.o(700+Math.random()*2600,t+i*.03+Math.random()*.05,.018,.05+Math.random()*.05,{type:'square',a:.002,cut:3600})},
  lyre(t){const G=[57,60,62,64,67,69,72],d=Math.random()*3|0;for(let i=0;i<5;i++)this.o(440*2**((G[(d+i*2)%7]-69)/12),t+i*.34,2.4,.045,{type:'triangle',cut:1800})},
  grondement(t){this.o(55,t,2.6,.16,{type:'sawtooth',a:.8,f2:41,cut:190});this.o(311,t+.6,2.2,.014,{a:.9,f2:293})},
  horloge(t){this.o(1900,t,.03,.02,{type:'square',cut:2600});this.o(1500,t+.5,.03,.016,{type:'square',cut:2200})}},
 depart(){const n=ac.sampleRate*5,b=ac.createBuffer(1,n,ac.sampleRate),x=b.getChannelData(0);for(let i=0;i<n;i++)x[i]=(Math.random()*2-1)*Math.min(1,i/9000,(n-i)/9000);this.b=b;this.s=ac.createGain();this.s.gain.value=0;this.s.connect(ac.destination)},
 // un lieu s'efface pendant que l'autre arrive
 lieu(k){this.k=k;for(const l of this.on||[]){l.g.gain.setTargetAtTime(0,ac.currentTime,.5);setTimeout(()=>{l.s.stop();l.l.stop()},3000)}this.on=[];this.at={};const L=this.L[k];if(!L)return;
  for(const[type,f,q,v,w]of L.f){const s=ac.createBufferSource(),c=ac.createBiquadFilter(),g=ac.createGain(),l=ac.createOscillator(),m=ac.createGain();s.buffer=this.b;s.loop=true;s.playbackRate.value=.93+Math.random()*.14;c.type=type;c.frequency.value=f;c.Q.value=q;g.gain.setValueAtTime(0,ac.currentTime);g.gain.setTargetAtTime(v,ac.currentTime,.9);l.frequency.value=w;m.gain.value=v*.4;l.connect(m).connect(g.gain);s.connect(c).connect(g).connect(this.s);s.start();l.start();this.on.push({s,g,l})}
  for(const[e,a]of L.e)this.at[e]=ac.currentTime+Math.min(a,2.5)*(.5+Math.random())},
 tour(){if(!ac||ac.state!=='running')return;if(!this.s)this.depart();const film=!$('intro').hidden,pa=!film&&$('titre').hidden&&!$('pan').hidden,k=film?this.film||'reve':pa?'parchemin':$('titre').hidden?window.partie?.scene.key||'':'';if(k&&!film&&!pa)visite(k);if(k!==this.k)this.lieu(k);const v=muet||document.hidden?0:musique.vol*(voix.on?.7:pa?1.5:1.8);this.s.gain.setTargetAtTime(v,ac.currentTime,.35);if(!v)return;
  for(const[e,a,b]of this.L[k]?.e||[])if(ac.currentTime>=(this.at[e]||0)){this.at[e]=ac.currentTime+a+Math.random()*(b-a);this.B[e].call(this,ac.currentTime+.05)}}};
setInterval(()=>nature.tour(),250);
