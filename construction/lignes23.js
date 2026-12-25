// les répliques nouvelles de la 2.3.0 : relevées dans les fichiers du niveau
const fs=require('fs'),n=fs.readFileSync('niv5.js','utf8'),L=[];
for(const m of n.matchAll(/dit\('((?:[^'\\]|\\.)*)',\d+(?:,'(\w+)')?/g))L.push([m[2]||'n',m[1]]);
for(const m of n.matchAll(/q:'(\w+)',a:'\w+',t:'([^']*)'/g))L.push([m[1],m[2]]);
for(const m of n.matchAll(/this\.bloque\('\w',[^']*'([^']*)'/g))L.push(['n',m[1]]);
fs.writeFileSync('tts/lignes23.json',JSON.stringify(L));console.log(L.length);for(const l of L)console.log(l.join(' | '))
