// objets d'un niveau qui se chevauchent ou s'enfoncent dans une plateforme : node t_chevauche.js niveau,niveau
const fs=require('fs');let s=fs.readFileSync('/tmp/w/t_garde.js','utf8');const i=s.indexOf('const r=await p.evaluate');s=s.slice(0,i)+`
const r=await p.evaluate(()=>{const P=partie,nom=o=>o.texture?.key||(o.type==='Text'?'texte «'+o.text.slice(0,18).replace(/\\n/g,' ')+'»':o.type),non=/^(grain|halo|heros|h3d|niv|ciel|mer|falaise|ombre|coeur|bulle|eau|nuage|lueur|rayon|__)/;
 const O=P.children.list.filter(o=>o.visible&&o.alpha>.2&&o.getBounds&&o!==P.h&&/Image|Sprite|Text|Container/.test(o.type)&&!non.test(nom(o))&&!o.scrollFactorX!==1&&o.scrollFactorX===1).map(o=>{const b=o.getBounds();return{o,n:nom(o),x:b.x,y:b.y,w:b.width,h:b.height,t:o.type==='Text'}}).filter(b=>b.w>6&&b.h>6&&b.w<520&&b.h<520);
 const rec=(a,b)=>Math.max(0,Math.min(a.x+a.w,b.x+b.w)-Math.max(a.x,b.x))*Math.max(0,Math.min(a.y+a.h,b.y+b.h)-Math.max(a.y,b.y)),R=[];
 for(let i=0;i<O.length;i++)for(let j=i+1;j<O.length;j++){const a=O[i],b=O[j],q=rec(a,b)/Math.min(a.w*a.h,b.w*b.h);if(q>.2&&!(Math.abs(a.x+a.w/2-b.x-b.w/2)<5&&(a.t||b.t)))R.push([a.n+' / '+b.n,Math.round(q*100),a.x+a.w/2|0,a.y+a.h/2|0])}
 for(const a of O)for(const[x,y,w,h]of P.sols){const q=rec({...a},{x,y:y+6,w,h:h||34})/(a.w*a.h);if(q>.2)R.push([a.n+' dans une plateforme',Math.round(q*100),a.x+a.w/2|0,a.y+a.h/2|0])}
 return{n:O.length,R}});console.log('## '+N,r.n+' objets,',r.R.length+' cas');for(const x of r.R)console.log('  ',x.join(' | '))}
await b.close()})().catch(e=>{console.log('ECHEC',e.message.slice(0,300));process.exit(1)})`;
fs.writeFileSync('/tmp/w/t_chevauche_.js',s);require('/tmp/w/t_chevauche_.js');
