// l'interface du jeu en photos, pour l'inventaire : node t_interface.js ordinateur|telephone|couche dossier
const {chromium}=require('/opt/node22/lib/node_modules/playwright');const H={'access-control-allow-origin':'*'},[,,F,out,seul]=process.argv;
const T={etroit:[360,640,1],ordinateur:[1100,640,0],telephone:[390,780,1],couche:[780,370,1]}[F];
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files']}),c=await b.newContext({viewport:{width:T[0],height:T[1]},hasTouch:!!T[2],isMobile:!!T[2]}),p=await c.newPage();p.setDefaultTimeout(30000);p.on('pageerror',e=>console.log('ERR',e.message.slice(0,200)));
await p.route('**/phaser.min.js',r=>r.fulfill({path:'/tmp/npmph/package/dist/phaser.min.js',headers:H}));await p.route('**/three@*/**',r=>r.fulfill({path:'/tmp/npm3/package/build/'+r.request().url().split('/').pop(),headers:H,contentType:'text/javascript'}));
await p.addInitScript(()=>{localStorage.sansintro=1;localStorage.sanschoix=1;localStorage.combat=1;localStorage.moi='elle'});await p.goto('file:///tmp/w/jeu/vite.html');await p.waitForSelector('#jouer:enabled');await p.waitForFunction('partie.m');
const J=x=>p.evaluate(x=>{try{const r=__jeu(x);return typeof r==='object'?0:r}catch(e){return 'ERR '+e.message}},x),dodo=t=>p.waitForTimeout(t),
 // le décor n'est peint qu'au moment de la photo : bien plus rapide sans carte graphique
 S=async k=>{if(seul&&!k.includes(seul))return;const r=await p.evaluate(()=>new Promise(f=>{let n=0;const g=()=>{if(++n<2)return;jeu.events.off('postrender',g);try{__jeu('D3').rendu(partie,performance.now(),16)}catch(e){f(e.message)}jeu.loop.sleep();f(0)};jeu.events.on('postrender',g);setTimeout(()=>{jeu.events.off('postrender',g);f('sans image')},6000)}));if(r)console.log(k,r);await p.screenshot({path:`${out}/${k}-${F}.png`});await p.evaluate(()=>jeu.loop.wake())},
 ouvre=async(k,x,t=1500)=>{const r=await J(`voix.coupe();ligne.vide();if(!$('pan').hidden)$('pan').hidden=true;partie.busy=0;partie.stop();${x};0`);if(r)console.log(k,r);await dodo(t);await J('voix.coupe();0');await S(k);await p.evaluate(()=>{document.getElementById('pan').hidden=true;partie.va()});await dodo(150)};
await dodo(700);await S('01-accueil');
await p.click('#jouer');await dodo(900);await J("ligne.vide();voix.coupe();0");await S('02-pendant-le-jeu');
await J("dit('Cette lampe est allumée. Si tu tombes, tu repars d’ici.');0");await dodo(900);await S('03-phrase-du-haut');await J("ligne.vide();0");
await J("commandes_.apprend();localStorage.removeItem('sanschoix');0");await dodo(500);await S('04-consigne-avec-touche');await J("localStorage.sanschoix=1;0");
await J("$('esprit').classList.add('plein');souffle.v=1;$('libere').hidden=false;$('libere').firstChild.textContent='Touche ici';0");await dodo(300);await p.evaluate(()=>{document.getElementById('libere').hidden=false});await S('05-sphere-pleine');await J("$('libere').hidden=true;$('esprit').classList.remove('plein');souffle.v=.2;0");
await J("psautier.vus.clear();psautier.gagne('Psaume 23.1');0");await dodo(700);await S('06-psaume-gagne');
await p.click('#pause');await dodo(1300);await S('07-pause');await p.evaluate(()=>{document.getElementById('pan').hidden=true;__jeu('musique.pause_=0');partie.va()});
await ouvre('08-choix-du-niveau',"niveaux_(()=>partie.va())");await ouvre('09-personnages',"tresor.ouvre(()=>partie.va())",2500);
await ouvre('10-instruments',"instru.ouvre(()=>partie.va())");await ouvre('11-psaumes',"psautier.ouvre(()=>partie.va())");await ouvre('12-instrument-trouve',"instru.trouve(0,()=>partie.va())");
await ouvre('13-lexique',"partie.busy=0;lexique()");await ouvre('14-avis',"journal.ouvre(()=>partie.va())");await ouvre('15-partager',"partage.ouvre(()=>partie.va())");await ouvre('16-parchemin-brise',"partie.fragment_(1)");await ouvre('17-fin-de-niveau',"partie.bilan(1)",2600);
await b.close()})().catch(e=>{console.log('ECHEC',e.message.slice(0,300));process.exit(1)});
