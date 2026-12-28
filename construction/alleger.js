// Allège la page en ligne : node alleger.js index.html voix.json
// Seules les voix de l'introduction et de l'arrivée restent dans la page ; toutes les autres vont dans voix.json, chargé pendant l'accueil.
const fs=require('fs'),[,,page,sortie]=process.argv;let s=fs.readFileSync(page,'utf8');
const a=s.indexOf('id="clips"'),i=s.indexOf('>',a)+1,j=s.indexOf('</script>',i),C=JSON.parse(s.slice(i,j));
const prend=(d,f)=>{const x=s.indexOf(d),y=s.indexOf(f,x+d.length);if(x<0||y<0)throw Error('introuvable : '+d);return s.slice(x,y)};
const cleVoix=eval('(()=>{'+prend('const dire=','\n')+'\n'+prend('const cleVoix=','\n')+'\nreturn cleVoix})()');
const T=' '+cleVoix(prend('const INTRO=','const REVES=')+' '+prend('const savoir=','refait(suite)'))+' ',debut=k=>{const t=k.split('|').pop().replace(/^(oui|raté) /,'');return t.length>7&&T.includes(' '+t+' ')};
const garde={},reste={};for(const k in C)(debut(k)?garde:reste)[k]=C[k];
if(Object.keys(garde).length<15)throw Error('voix du début introuvables');
// Les personnages, leurs visages et les matières du décor : un fichier chacun, dans persos/
const path=require('path'),dos=path.join(path.dirname(sortie),'persos'),ecrit=(n,o)=>fs.writeFileSync(path.join(dos,n+'.json'),JSON.stringify(o));fs.mkdirSync(dos,{recursive:true});
const base={};let noms='';
s=s.slice(0,a)+'id="clips" data-suite="voix.json" data-persos="@@">{}'+s.slice(j);
for(const n of['PEINTS3','MIMIQUES','MP']){const x=s.indexOf(' const '+n+'='),d=x+n.length+8,y=n==='MP'?s.indexOf('],MATIERES',d)+1:s.indexOf(';\n',d);if(x<0||y<0)throw Error('introuvable : '+n);const v=eval('('+s.slice(d,y)+')');
 if(n==='PEINTS3'){noms=Object.keys(v);for(const k of noms)ecrit(k,v[k])}else base[n]=v;s=s.slice(0,d)+(n==='PEINTS3'?'persos.d':'persos.base.'+n)+s.slice(y)}
// les phrases de la toute première scène viennent avec le premier lot : l'introduction parle sans attendre
{const T1=' '+cleVoix(prend('const INTRO=',"{d:'maison'"))+' ';base.VOIX={};for(const k in garde){const t=k.split('|').pop();if(T1.includes(' '+t+' ')){base.VOIX[k]=garde[k];delete garde[k]}}if(!Object.keys(base.VOIX).length)throw Error('voix de la première scène introuvables')}
ecrit('base',base);s=s.replace('data-persos="@@"','data-persos="'+noms.join()+'"');if(noms.length<18)throw Error('personnages introuvables');
fs.writeFileSync(page,s);fs.writeFileSync(sortie,JSON.stringify(reste));fs.writeFileSync(sortie.replace(/voix\.json$/,'voix-debut.json'),JSON.stringify(garde));
const gz=x=>require('zlib').gzipSync(x).length>>10;console.log(Object.keys(garde).length,'voix du début ('+gz(JSON.stringify(garde)),'ko),',Object.keys(reste).length,'ensuite,',noms.length,'personnages ; page',gz(s),'ko compressée');
