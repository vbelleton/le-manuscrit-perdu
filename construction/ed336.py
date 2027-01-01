# ticket 271 : à Jérusalem, la bulle d'un camarade ne recouvre plus le panneau du verset ni un parchemin de réponse.
# L'ancien placement ne regardait que six places près du personnage, et mesurait mal les parchemins (dessinés dans un groupe).
# On mesure maintenant le vrai rectangle de chaque texte, de chaque parchemin et de chaque commande tactile, puis on pose la bulle
# à la place libre la plus proche, toujours sous le bandeau du haut.
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
r("""range_bulle(v){const b=this.texte,q=this.qui;if(!b.visible)return;const L=b.width/2+16,H=b.height+14,O=this.children.list.filter(o=>o!==b&&o.visible&&o.alpha>.05&&(o.type==='Text'&&o.text||o.texture?.key==='parche')&&Math.abs(o.x-v.centerX)<v.width&&Math.abs(o.y-v.centerY)<v.height),
   gene=(x,y)=>O.reduce((n,o)=>{const l=o.displayWidth/2+(o.type==='Text'?18:6),h=o.displayHeight/2+(o.type==='Text'?12:6),X=o.x+(.5-o.originX)*o.displayWidth,Y=o.y+(.5-o.originY)*o.displayHeight;return n+Math.max(0,Math.min(x+L,X+l)-Math.max(x-L,X-l))*Math.max(0,Math.min(y,Y+h)-Math.max(y-H,Y-h))},0);
   const c=Phaser.Math.Clamp(q.x,v.x+L+4,v.right-L-4),y=q.y-(D3?84:46),P=[[c,y],[v.x+L+4,y],[v.right-L-4,y],[c,v.y+H+64],[v.x+L+4,v.y+H+64],[v.right-L-4,v.y+H+64]],k=b.place||0;
   let m=gene(...P[k]),n=k;if(m>40||k&&!gene(...P[0]))P.forEach((p,i)=>{const g=gene(...p);if(g<m-40||g<=m&&i<n)m=g,n=i});b.place=n;b.setPosition(...P[n])}""",
  """range_bulle(v){const b=this.texte,q=this.qui;if(!b.visible||!q)return;const L=b.width/2+12,H=b.height+10,R=[],cv=this.game.canvas.getBoundingClientRect(),e=v.width/cv.width;
   const pose=(r,k)=>{if(r.width<10||r.height<8||r.right<v.x||r.x>v.right||r.bottom<v.y||r.y>v.bottom)return;R.push({x:r.x-8,y:r.y-6,d:r.right+8,b:r.bottom+6,k})},
    ajoute=o=>{if(o&&o!==b&&o.visible&&o.alpha>.08)pose(o.getBounds(),1)};
   for(const o of this.children.list)if(o.type==='Text'&&o.text||o.type==='Container'||o.texture?.key==='parche')ajoute(o);
   // les commandes affichées, puis le héros et celui qui parle : on les évite aussi, mais après les textes
   for(const n of document.querySelectorAll('#tact button,#tact #manche')){const r=n.getBoundingClientRect();if(r.width>8&&getComputedStyle(n).visibility!=='hidden')pose(new Phaser.Geom.Rectangle(v.x+(r.left-cv.left)*e,v.y+(r.top-cv.top)*e,r.width*e,r.height*e),.6)}
   for(const o of[this.h,q])pose(new Phaser.Geom.Rectangle(o.x-20,o.y-50,40,90),.4);
   const haut=v.y+($('hud').getBoundingClientRect().bottom-cv.top)*e+6,cx=x=>Phaser.Math.Clamp(x,v.x+L+6,v.right-L-6),cy=y=>Phaser.Math.Clamp(y,haut+H,v.bottom-8),
    gene=([x,y])=>R.reduce((n,r)=>n+r.k*Math.max(0,Math.min(x+L,r.d)-Math.max(x-L,r.x))*Math.max(0,Math.min(y,r.b)-Math.max(y-H,r.y)),0);
   // d'abord au-dessus de celui qui parle, sinon la place libre la plus proche ; elle ne change que si l'autre est nettement meilleure
   const X0=q.x,Y0=q.y-(D3?92:52),P=[[cx(X0),cy(Y0)]];for(let j=0;j<9;j++)for(let i=0;i<9;i++)P.push([cx(v.x+L+6+(v.width-2*L-12)*i/8),cy(haut+H+(v.bottom-8-haut-H)*j/8)]);
   const note=p=>gene(p)+Math.hypot(p[0]-X0,p[1]-Y0)*.3;if(b.dit_!==b.text){b.dit_=b.text;b.place=0}
   let n=b.place||0,m=note(P[n])-60;P.forEach((p,i)=>{const s=note(p);if(s<m){m=s;n=i}});b.place=n;b.setPosition(...P[n])}""")
