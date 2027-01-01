# ticket 271 : à Jérusalem, la bulle d'un camarade ne recouvre plus le panneau du verset ni un parchemin de réponse.
# L'ancien placement ne regardait que six places près du personnage, et mesurait mal les parchemins (dessinés dans un groupe).
# On mesure maintenant le vrai rectangle de chaque texte et de chaque parchemin, puis on pose la bulle au plus près, sans rien masquer.
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
r("""range_bulle(v){const b=this.texte,q=this.qui;if(!b.visible)return;const L=b.width/2+16,H=b.height+14,O=this.children.list.filter(o=>o!==b&&o.visible&&o.alpha>.05&&(o.type==='Text'&&o.text||o.texture?.key==='parche')&&Math.abs(o.x-v.centerX)<v.width&&Math.abs(o.y-v.centerY)<v.height),
   gene=(x,y)=>O.reduce((n,o)=>{const l=o.displayWidth/2+(o.type==='Text'?18:6),h=o.displayHeight/2+(o.type==='Text'?12:6),X=o.x+(.5-o.originX)*o.displayWidth,Y=o.y+(.5-o.originY)*o.displayHeight;return n+Math.max(0,Math.min(x+L,X+l)-Math.max(x-L,X-l))*Math.max(0,Math.min(y,Y+h)-Math.max(y-H,Y-h))},0);
   const c=Phaser.Math.Clamp(q.x,v.x+L+4,v.right-L-4),y=q.y-(D3?84:46),P=[[c,y],[v.x+L+4,y],[v.right-L-4,y],[c,v.y+H+64],[v.x+L+4,v.y+H+64],[v.right-L-4,v.y+H+64]],k=b.place||0;
   let m=gene(...P[k]),n=k;if(m>40||k&&!gene(...P[0]))P.forEach((p,i)=>{const g=gene(...p);if(g<m-40||g<=m&&i<n)m=g,n=i});b.place=n;b.setPosition(...P[n])}""",
  """range_bulle(v){const b=this.texte,q=this.qui;if(!b.visible||!q)return;const L=b.width/2+12,H=b.height+10,R=[];
   const ajoute=o=>{if(!o||o===b||!o.visible||!(o.alpha>.08))return;const r=o.getBounds();if(r.width<10||r.height<8)return;if(r.right<v.x-20||r.x>v.right+20||r.bottom<v.y-20||r.y>v.bottom+20)return;R.push(r)};
   for(const o of this.children.list){if(o.type==='Text'&&o.text)ajoute(o);else if(o.type==='Container')ajoute(o);else if(o.texture?.key==='parche')ajoute(o)}
   for(const g of this.groupes_||[]){if(g.q?.co)ajoute(g.q.co);if(g.q?.t)ajoute(g.q.t);for(const p of g.b||[]){ajoute(p);ajoute(p.co)}}
   const gene=(x,y)=>R.reduce((n,r)=>n+Math.max(0,Math.min(x+L,r.right+8)-Math.max(x-L,r.x-8))*Math.max(0,Math.min(y,r.bottom+6)-Math.max(y-H,r.y-6)),0);
   let bas=v.bottom-12;const tact=document.getElementById('tact'),cv=this.game.canvas.getBoundingClientRect();
   if(tact&&tact.getClientRects().length&&cv.height>0){const tr=tact.getBoundingClientRect();if(tr.height>8)bas=Math.min(bas,v.y+(tr.top-cv.top)/cv.height*v.height-8)}
   const cx=x=>Phaser.Math.Clamp(x,v.x+L+6,v.right-L-6),cy=y=>Phaser.Math.Clamp(y,v.y+H+10,bas),P=[];
   const tete=q.y-(D3?92:52);P.push([cx(q.x),cy(tete)],[cx(v.x+L+8),cy(tete)],[cx(v.right-L-8),cy(tete)],[cx(q.x),cy(Math.min(bas,q.y-8))],[cx(v.centerX),cy(v.y+H+78)]);
   for(const r of R){P.push([cx(r.centerX),cy(r.bottom+H+12)],[cx(r.x-L-10),cy(Math.min(r.bottom,tete))], [cx(r.right+L+10),cy(Math.min(r.bottom,tete))], [cx(q.x),cy(r.y-10)],[cx(r.centerX),cy(r.y-10)])}
   let best=P[0],bs=gene(...best);for(const p of P){const s=gene(...p);if(s<bs-.5){best=p;bs=s}if(bs<1)break}b.place=0;b.setPosition(best[0],best[1])}""")
