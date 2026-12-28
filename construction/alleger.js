// Allège la page en ligne : node alleger.js index.html voix.json
// Seules les voix de l'introduction et de l'arrivée restent dans la page ; toutes les autres vont dans voix.json, chargé pendant l'accueil.
const fs=require('fs'),[,,page,sortie]=process.argv;let s=fs.readFileSync(page,'utf8');
const a=s.indexOf('id="clips"'),i=s.indexOf('>',a)+1,j=s.indexOf('</script>',i),C=JSON.parse(s.slice(i,j));
const prend=(d,f)=>{const x=s.indexOf(d),y=s.indexOf(f,x+d.length);if(x<0||y<0)throw Error('introuvable : '+d);return s.slice(x,y)};
const cleVoix=eval('(()=>{'+prend('const dire=','\n')+'\n'+prend('const cleVoix=','\n')+'\nreturn cleVoix})()');
const T=' '+cleVoix(prend('const INTRO=','const REVES=')+' '+prend('const savoir=','refait(suite)'))+' ',debut=k=>{const t=k.split('|').pop().replace(/^(oui|raté) /,'');return t.length>7&&T.includes(' '+t+' ')};
const garde={},reste={};for(const k in C)(debut(k)?garde:reste)[k]=C[k];
if(Object.keys(garde).length<15)throw Error('voix du début introuvables');
s=s.slice(0,a)+'id="clips" data-suite="voix.json">'+JSON.stringify(garde)+s.slice(j);fs.writeFileSync(page,s);fs.writeFileSync(sortie,JSON.stringify(reste));
console.log(Object.keys(garde).length,'voix dans la page,',Object.keys(reste).length,'à part ; page',s.length>>10,'ko');
