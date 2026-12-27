// chaînes : frapper sans attendre ne valide rien, une erreur remet les chaînes, puis pause → recommencer → menu principal
require('./pilote')('mer',0,async g=>{const l=(...a)=>console.log(JSON.stringify(a));
l('lu',await g.js(`(()=>{const E=partie.en;va(E.x+72,900);for(let i=0;i<420&&!E.q;i++)pas({});window.B=partie.children.list.filter(o=>o.ch);return[E.q,B.length]})()`));
const etat=()=>g.js(`B.slice(-3).map(b=>[b.m,b.fait|0,b.libre|0,+b.p.toFixed(2),+b.ch[0].alpha.toFixed(1)])`);
l('saut immédiat',await g.js(`(()=>{const E=partie.en;va(E.x+140,900);for(let i=0;i<70;i++)pas({s:i<22});return[E.fini|0,partie.h.x|0]})()`),await etat());
l('mauvais mot',await g.js(`(()=>{for(let i=0;i<90;i++)pas({});for(let i=0;i<70;i++)pas({s:i<22});return partie.en.fini|0})()`),await etat());
await g.js(`(()=>{for(let i=0;i<40;i++)pas({})})()`);l('enchaîné de nouveau',await etat());
l('deux de suite',await g.js(`(()=>{const E=partie.en;va(E.x,900);for(let i=0;i<90;i++)pas({});return 1})()`),await etat());
await g.js(`sous(partie.en.x-144)`);l('bon mot',await g.js('partie.en.fini|0'),await etat());
await g.js("$('pause').click()".replace('$',"document.getElementById").replace("('pause')","('pause')"));await g.dodo(800);await g.js("[...document.querySelectorAll('#carte button')].find(b=>b.textContent==='Recommencer ce niveau').click()");await g.js("[...document.querySelectorAll('#carte button')].find(b=>/Appuie encore/.test(b.textContent)).click()");await g.dodo(900);
l('recommencé',await g.js(`(()=>{for(let i=0;i<8;i++)pas({});return[partie.scene.key,partie.h.x|0,!!partie.en.fini]})()`));await g.dodo(500);
await g.js("document.getElementById('pause').click()");await g.dodo(700);await g.js("document.getElementById('menup').click()");await g.dodo(900);l('menu',await g.js(`[document.getElementById('titre').hidden,document.getElementById('suite').hidden,getComputedStyle(document.getElementById('ecran0')).display]`))})
