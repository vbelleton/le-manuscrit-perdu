const R=+process.argv[2];require('./pilote')('grotte',R,async g=>{const l=(...a)=>console.log(JSON.stringify(a));
if(R===1){await g.va(2110,2200,{chute:260});l(await g.js('[partie.h.x|0,partie.h.y|0]'));await g.sous(2485);l('faux',await g.js("[partie.mot,partie.children.list.filter(o=>o.ch).map(b=>[b.m,b.libre|0,b.fait|0])]"));
for(const x of[2360,2485,2110,2235])l(x,await g.sous(x),await g.js('partie.mot'));l('porte',await g.js('partie.porte1.o'))}
else{await g.va(4810,2200,{chute:260});for(const x of[5070,4810])l(x,await g.sous(x),await g.js('partie.children.list.filter(o=>o.ch).map(b=>[b.m,b.x,b.libre|0,b.fait|0])'))}})
