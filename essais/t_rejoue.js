// rejouer un lieu repart-il de zéro ? on marque tout ce que la scène garde, on relance, on liste ce qui a survécu
require('./pilote')('mer',0,async g=>{for(const k of['jerusalem','desert','grotte','mer','ciel','bethesda','pains','fosse','vallee','jericho','temple']){
const r=await g.js(`(async()=>{const S=jeu.scene.getScene('${k}');jeu.registry.set('direct',1);jeu.registry.remove('charge');const go=()=>{partie.scene.start('${k}');for(let i=0;i<40&&!(partie.scene.key==='${k}'&&partie.h?.body&&!partie.busy);i++)pas0()};go();const vu=[];
for(let i=0;i<30;i++)pas({});const av=Object.keys(S).filter(k=>['number','boolean','string'].includes(typeof S[k])||Array.isArray(S[k])&&!S[k].length);const M={};for(const c of av)M[c]=S[c];
for(const c of av)if(!/^(sys|_)/.test(c))S[c]=typeof S[c]==='number'?77.125:S[c]===true||S[c]===false?!S[c]:S[c];S.tnb?.forEach(o=>o.vieux=1);S.en&&(S.en.vieux=1);
go();return av.filter(c=>S[c]===77.125).concat(S.tnb?.some(o=>o.vieux)?['TNB']:[],S.en?.vieux?['EN']:[])})()`);console.log('${k}'.length?k:'',JSON.stringify(r))}})
