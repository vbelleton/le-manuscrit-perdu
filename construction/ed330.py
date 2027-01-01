# ticket 271 : la phrase qui parle ne recouvre plus ce qui est écrit dans le décor, sur téléphone comme sur ordinateur.
# La classe « bas » ne déplace plus la bulle sur écran tactile ; on mesure donc à l'écran, à chaque phrase et
# pendant qu'elle reste affichée, la bulle et les textes visibles du décor (plus les commandes tactiles), puis on
# pose la bulle sous le texte qu'elle recouvrirait (ou au-dessus, ou en bas de l'écran), au plus près de sa place
# habituelle. Le code est ajouté à la fin du script principal pour rester dans x.js et garder son contrôle de syntaxe.
r("</script></body></html>", """
/* ticket 271 : placement mesuré de la phrase, pour qu'elle ne masque jamais un texte du décor */
(()=>{
 const D=document.getElementById('dit');
 if(!D)return;
 let sig='';
 // L'ancien mécanisme ne faisait que basculer une classe ; sur écran tactile, elle ne change plus la hauteur.
 try{window.place_dit=()=>{}}catch(e){}
 const rec=(a,b)=>Math.max(0,Math.min(a.x+a.w,b.x+b.w)-Math.max(a.x,b.x))*Math.max(0,Math.min(a.y+a.h,b.y+b.h)-Math.max(a.y,b.y));
 // Ce qui est écrit ou utile à l'écran : textes du décor et commandes tactiles.
 const genes=()=>{
  const p=window.partie,c=p&&p.cameras&&p.cameras.main,j=p&&p.game&&p.game.canvas&&p.game.canvas.getBoundingClientRect(),R=[];
  if(c&&j&&c.worldView&&c.worldView.width>0){
   const k=j.width/c.worldView.width,v=c.worldView;
   const ajoute=b=>{if(!b||!(b.width>0))return;const x=j.left+(b.x-v.x)*k,y=j.top+(b.y-v.y)*k,w=b.width*k,h=b.height*k;
    if(w<16||h<7||w>innerWidth*.92||h>innerHeight*.6)return;
    if(x+w<j.left||x>j.right||y+h<j.top||y>j.bottom)return;
    R.push({x:x,y:y,w:w,h:h})};
   for(const o of p.children.list){
    if(!o||!o.visible||!(o.alpha>.1))continue;
    if(o.type==='Text'){if(o.scrollFactorX!==1||!o.text||o.text.length<2)continue;ajoute(o.getBounds())}
    else if(o.type==='Container'&&o.list&&o.list.some(t=>t.type==='Text'&&t.visible&&t.alpha>.1))ajoute(o.getBounds());
   }
  }
  for(const e of document.querySelectorAll('#tact button,#tact #manche')){
   if(e.hidden||!e.getClientRects().length)continue;
   const st=getComputedStyle(e);if(st.display==='none'||st.visibility==='hidden'||+st.opacity===0)continue;
   const b=e.getBoundingClientRect();if(b.width>8&&b.height>8)R.push({x:b.left,y:b.top,w:b.width,h:b.height});
  }
  return R;
 };
 const place=()=>{
  if(!window.partie||D.classList.contains('off')||!D.textContent.trim()){if(D.style.top||D.style.bottom){D.style.top='';D.style.bottom=''}sig='';return}
  const t=D.textContent;if(t!==sig){sig=t;D.style.top='';D.style.bottom=''}
  D.style.top='';D.style.bottom='';
  const base=D.getBoundingClientRect(),H=base.height,W=base.width;
  if(!(H>4)||innerWidth<2||innerHeight<2)return;
  const R=genes().filter(o=>o.x<base.right+12&&o.x+o.w>base.left-12);
  const y0=base.top,ymax=innerHeight-H-8;
  if(y0>ymax)return;
  const score=y=>{const b={x:base.left,y:y,w:W,h:H};let s=0;for(const o of R)s+=rec(b,o);return s};
  const s0=score(y0);if(!(s0>0.5))return;
  let best=y0,bs=s0,bd=0;
  const essai=y=>{if(!(y>=y0-0.5&&y<=ymax))return;const s=score(y),d=Math.abs(y-y0);
   if(s<bs-0.5||(Math.abs(s-bs)<=0.5&&d<bd-0.5)){best=y;bs=s;bd=d}};
  for(const o of R){essai(o.y+o.h+8);essai(o.y-H-8)}
  essai(innerHeight-H-14);
  if(best!==y0){D.style.top=Math.round(best)+'px';D.style.bottom='auto'}
 };
 setInterval(place,140);
 addEventListener('resize',place);
})();
</script></body></html>""")
