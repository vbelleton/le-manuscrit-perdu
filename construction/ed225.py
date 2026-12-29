# « Qui part en voyage ? » : les personnages peints des cinématiques, animés, à la place des modèles 3D
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
r("const m=A3.bonhomme(p.q||TENUE,1);vivant_(m,v,k==='toi'?.5:-.5,k==='toi'?0:1);b.type='button';b.setAttribute('aria-label',k==='toi'","peintVivant_(v,k==='toi'?'heros':'heroine',k==='toi'?0:1,()=>vivant_(A3.bonhomme(p.q||TENUE,1),v,k==='toi'?.5:-.5,k==='toi'?0:1));b.type='button';b.setAttribute('aria-label',k==='toi'")
r("const vivant_=(m,v,yaw,n)=>{","""// un personnage peint qui vit : il respire, cligne des yeux et change de pose ; quand on le vise, il ouvre les bras. n=1 : tourné vers la gauche
const peintVivant_=(v,nom,n,secours)=>{const x=v.getContext('2d'),W=v.width,H=v.height,ech=(H-34)/PEINTS[nom+'1'].h,TOUR=['1','d','1','a'];let q='1',av='',tq=-1e9,clin=1600+n*900,der=0,vu=0,rep=0;const t0=performance.now();
 const im=k=>{const e=peints.charge(nom+k);if(PEINTS[nom+k].at)peints.charge(nom+k+'_b');return e.ok&&e.i};
 // pendant un changement de pose, les deux têtes glissent l'une vers l'autre, pieds fixes : pas de visage en double
 const tete=k=>{const P=PEINTS[nom+k],e=P.e||1;return P.yx?[(P.yx[0]+P.yx[2]/2-P.pied)*e,(P.h-P.yx[1]-P.yx[3]/2)*e]:null},vers=(k,o,f)=>{const a=tete(k),b=tete(o);return a&&b?[(b[0]-a[0])*f/a[1],1+(b[1]/a[1]-1)*f]:[0,1]};
 const dessine=(k,al,t,yeux,[pe,gr]=[0,1])=>{const i=im(k),P=PEINTS[nom+k];if(!i)return;const w=P.w,h=P.h;x.save();x.globalAlpha=al;x.translate(W/2,H-14);if(n)x.scale(-1,1);x.rotate(calme.matches?0:Math.sin(t/2100+n*2)*.012);const e=ech*(P.e||1);x.scale(e,e*(calme.matches?1:1+Math.sin(t/620+n*1.7)*.005));x.transform(1,0,-pe,gr,0,0);x.translate(-P.pied,-h);x.imageSmoothingQuality='high';x.drawImage(i,0,0,w,h);
  if(yeux&&P.at&&P.yx){const b=peints.im.get(nom+k+'_b');if(b?.ok)x.drawImage(b.i,P.at[2]*P.ae+2,0,P.yx[2]*P.ae,P.yx[3]*P.ae,...P.yx)}x.restore()};
 const tour=T=>{if(!v.isConnected){if(vu||T-t0>3000)return;return requestAnimationFrame(tour)}if($('pan').hidden&&vu)return;vu=1;requestAnimationFrame(tour);if(T-der<32||document.hidden)return;der=T;if(!im('1'))return;const t=T-t0,act=v.parentElement?.matches(':hover,:focus-visible,:active');
  let k=act?'g':calme.matches?'1':TOUR[Math.floor((t+n*2100)/3600)%4];if(!im(k))k=q;if(k!==q&&t-tq>420){av=q;q=k;tq=t}const f=Math.min(1,(t-tq)/240),d=f*f*(3-2*f);if(t>clin+130)clin=t+2100+(n*977+t)%2400;
  x.clearRect(0,0,W,H);const G=x.createRadialGradient(0,0,0,0,0,1);G.addColorStop(0,'#1a0a2299');G.addColorStop(1,'#1a0a2200');x.save();x.translate(W/2,H-16);x.scale(96,13);x.fillStyle=G;x.fillRect(-1,-1,2,2);x.restore();
  if(av&&d<1){dessine(av,Math.min(1,2-2*d),t,0,vers(av,q,d));dessine(q,Math.min(1,2*d),t,0,vers(q,av,1-d))}else dessine(q,1,t,t>clin)};
 peints.charge(nom+'1').p.then(ok=>{if(!ok&&!rep++)secours();else requestAnimationFrame(tour);for(const k of'gda')im(k)})};
const vivant_=(m,v,yaw,n)=>{""")
