// Correction de volume 3D appliquee aux donnees de modele (tronc, bassin, membres)
const fs=require('fs');
function typed(d,k,T){const b=Buffer.from(d[k]||'','base64');const ab=new ArrayBuffer(b.length);new Uint8Array(ab).set(b);return new T(ab);}
function b64(T){return Buffer.from(T.buffer,T.byteOffset,T.byteLength).toString('base64');}
function dump(v){if(Array.isArray(v))return '['+v.map(dump).join(', ')+']';if(v&&typeof v==='object')return '{'+Object.keys(v).map(k=>JSON.stringify(k)+': '+dump(v[k])).join(', ')+'}';return JSON.stringify(v);}
function pct(a,p){if(!a.length)return 0;const s=Array.from(a).sort((x,y)=>x-y);return s[Math.max(0,Math.min(s.length-1,Math.round((s.length-1)*p)))];}
function smooth(a,b,x){let t=Math.max(0,Math.min(1,(x-a)/(b-a)));return t*t*(3-2*t);}
function interp(pts,y){if(y<=pts[0][0])return pts[0][1];for(let i=1;i<pts.length;i++){if(y<=pts[i][0]){const a=pts[i-1],b=pts[i];const t=(y-a[0])/(b[0]-a[0]||1);return a[1]+(b[1]-a[1])*t;}}return pts[pts.length-1][1];}
function zArm(os,x){const right=x>=0;const e=right?os.ep1:os.ep2,c=right?os.co1:os.co2,m=right?os.ma1:os.ma2;const ax=Math.abs(x);if(ax<=Math.abs(e[0]))return e[2];if(ax<=Math.abs(c[0])){const t=(ax-Math.abs(e[0]))/(Math.abs(c[0])-Math.abs(e[0]));return e[2]+(c[2]-e[2])*t;}if(ax<=Math.abs(m[0])){const t=(ax-Math.abs(c[0]))/(Math.abs(m[0])-Math.abs(c[0]));return c[2]+(m[2]-c[2])*t;}return m[2];}
function transform(d,opts={}){
 const P=typed(d,'p',Int16Array), N=typed(d,'n',Int8Array), si=typed(d,'si',Uint8Array), sw=typed(d,'sw',Uint8Array);
 const n=P.length/3, os=d.os;
 const yb=os.bassin[1], yc=os.cou[1], span=Math.max(.25,yc-yb);
 const yAnkle=(os.pi1[1]+os.pi2[1])/2;
 const targets=opts.targets||{poitrine:.88,ventre:.90,bassin:.88};
 const cap=opts.cap||1.5;
 function ratioBand(y0,y1,xm){
  const xs=[],zs=[];
  for(let i=0;i<n;i++){let aw=0;for(let j=0;j<4;j++){const b=si[i*4+j],w=sw[i*4+j]/255;if((b>=2&&b<=5)||(b>=14&&b<=17))aw+=w;}
   const x=P[i*3]/8000,y=P[i*3+1]/8000,z=P[i*3+2]/8000;
   if(y>=y0&&y<=y1&&Math.abs(x)<xm&&aw<.5){xs.push(x);zs.push(z);}}
  if(zs.length<8)return 1;
  const dx=pct(xs,.98)-pct(xs,.02),dz=pct(zs,.98)-pct(zs,.02);
  return dx>1e-4?dz/dx:1;
 }
 const rPoit=ratioBand(yb+span*.58,yb+span*.92,.24);
 const rVent=ratioBand(yb+span*.28,yb+span*.58,.25);
 const rBass=ratioBand(yb-.08,yb+.18,.30);
 const fP=Math.max(1,Math.min(cap,targets.poitrine/rPoit));
 const fV=Math.max(1,Math.min(cap,targets.ventre/rVent));
 const fB=Math.max(1,Math.min(cap,targets.bassin/rBass));
 const pts=[[yb,fB],[yb+span*.42,fV],[yb+span*.75,fP],[yc,fP]];
 let changed=0;
 for(let i=0;i<n;i++){
  const x=P[i*3]/8000,y=P[i*3+1]/8000,z=P[i*3+2]/8000;
  let aw=0;for(let j=0;j<4;j++){const b=si[i*4+j],w=sw[i*4+j]/255;if((b>=2&&b<=5)||(b>=14&&b<=17))aw+=w;}
  let fcore=interp(pts,y);
  // jambes : facteur reduit, retombant a 1 aux pieds
  if(y<yb){const leg=1+(Math.max(fB,1)-1)*.65;const t=smooth(yAnkle, yb, y);fcore=1+(leg-1)*t;}
  // tete/cou : pas de deformation au-dessus de la ligne du cou
  if(y>yc){fcore=1;}
  let zc;
  if(y>=yb){const t=Math.max(0,Math.min(1,(y-yb)/(yc-yb)));zc=os.bassin[2]+(os.cou[2]-os.bassin[2])*t;}
  else {const zFoot=(os.pi1[2]+os.pi2[2])/2;const t=Math.max(0,Math.min(1,(y-yb)/(yAnkle-yb)));zc=os.bassin[2]+(zFoot-os.bassin[2])*t;}
  const wa=smooth(.25,.75,aw);
  const farm=1+(fcore-1)*.4;
  const zarm=zArm(os,x);
  const f=fcore*(1-wa)+farm*wa;
  const zc2=zc*(1-wa)+zarm*wa;
  if(Math.abs(f-1)<.015)continue;
  const zn=zc2+(z-zc2)*f;
  P[i*3+2]=Math.max(-32767,Math.min(32767,Math.round(zn*8000)));
  // normale : mise a l'echelle inverse en profondeur puis renormalisation
  let nx=N[i*3]/127,ny=N[i*3+1]/127,nz=N[i*3+2]/127;
  nz/=f; const L=Math.hypot(nx,ny,nz)||1; nx/=L;ny/=L;nz/=L;
  N[i*3]=Math.max(-127,Math.min(127,Math.round(nx*127)));
  N[i*3+1]=Math.max(-127,Math.min(127,Math.round(ny*127)));
  N[i*3+2]=Math.max(-127,Math.min(127,Math.round(nz*127)));
  changed++;
 }
 d.p=b64(P); d.n=b64(N);
 return {changed, ratios:{poitrine:+rPoit.toFixed(3),ventre:+rVent.toFixed(3),bassin:+rBass.toFixed(3)}, factors:{poitrine:+fP.toFixed(3),ventre:+fV.toFixed(3),bassin:+fB.toFixed(3)}};
}
if(require.main===module){
 const [,,inp,outp]=process.argv;
 const raw=fs.readFileSync(inp,'utf8');
 const d=JSON.parse(raw);
 const info=transform(d,{});
 let out=raw;
 if(info.changed>0){
  out=out.replace(/"p": "[^"]*"/, '"p": "'+d.p+'"').replace(/"n": "[^"]*"/, '"n": "'+d.n+'"');
  if(out===raw) throw new Error('champ p/n introuvable dans '+inp);
 }
 fs.writeFileSync(outp,out);
 console.log(JSON.stringify({inp,outp,...info}));
}
module.exports={transform};
