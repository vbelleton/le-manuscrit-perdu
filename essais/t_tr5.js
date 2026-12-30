require('./pilote')('desert',0,async g=>{console.log(await g.js(`(()=>{const P=partie,h=P.h,b=h.body;P.blesse=()=>{};const L=[],T0=Object.getOwnPropertyDescriptor(h,'x');
const near=[];for(const k in P){const v=P[k];if(Array.isArray(v))for(const o of v)if(o&&o.x>1950&&o.x<2300)near.push(k+':'+(o.i??'')+'@'+(o.x|0)+(o.body?'b'+o.body.enable:''))}L.push(near.slice(0,30));
let v=h.x;Object.defineProperty(h,'x',{get(){return v},set(n){if(Math.abs(n-v)>40&&L.length<8)L.push([v|0,n|0,new Error().stack.split('\\n').slice(2,6).map(s=>s.trim().slice(0,90)).join('|')]);v=n},configurable:true});
b.reset(2200,1000-(b.bottom-h.y));for(let f=0;f<3;f++)pas({});return JSON.stringify(L)})()`))})
