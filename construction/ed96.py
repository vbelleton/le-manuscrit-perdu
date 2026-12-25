# 2.3.0 : ce que les quatre agents testeurs ont relevé et qui a été vérifié sur image
# les bulles des camarades se rangent là où elles ne cachent ni un bloc ni un autre texte
r("  if(this.qui)this.texte.setPosition(Phaser.Math.Clamp(this.qui.x,v.x+145,v.right-145),this.qui.y-46);","""  if(this.qui)this.range_bulle(v);""")
r(" parole(i,t,quand,dure,muette){",""" range_bulle(v){const b=this.texte,q=this.qui;if(!b.visible)return;const L=b.width/2+16,H=b.height+14,O=this.children.list.filter(o=>o!==b&&o.visible&&o.alpha>.05&&(o.type==='Text'&&o.text||o.texture?.key==='mot')&&Math.abs(o.x-v.centerX)<v.width&&Math.abs(o.y-v.centerY)<v.height),
   gene=(x,y)=>O.reduce((n,o)=>{const l=o.displayWidth/2+(o.type==='Text'?18:6),h=o.displayHeight/2+(o.type==='Text'?12:6),X=o.x+(.5-o.originX)*o.displayWidth,Y=o.y+(.5-o.originY)*o.displayHeight;return n+Math.max(0,Math.min(x+L,X+l)-Math.max(x-L,X-l))*Math.max(0,Math.min(y,Y+h)-Math.max(y-H,Y-h))},0);
   const c=Phaser.Math.Clamp(q.x,v.x+L+4,v.right-L-4),y=q.y-46,P=[[c,y],[v.x+L+4,y],[v.right-L-4,y],[c,v.y+H+64],[v.x+L+4,v.y+H+64],[v.right-L-4,v.y+H+64]],k=b.place||0;
   let m=gene(...P[k]),n=k;if(m>40||k&&!gene(...P[0]))P.forEach((p,i)=>{const g=gene(...p);if(g<m-40||g<=m&&i<n)m=g,n=i});b.place=n;b.setPosition(...P[n])}
 parole(i,t,quand,dure,muette){""")
r("this.texte.setText(t).setVisible(true)}","this.texte.setText(insec(t)).setVisible(true)}")
r("function dit(t,ms=4200,qui,ici){","const insec=t=>t.replace(/ ([!?:;»])/g,'\\u00a0$1').replace(/« /g,'«\\u00a0');\nfunction dit(t,ms=4200,qui,ici){")
r("else{$('dit').textContent=e.t;","else{$('dit').textContent=insec(e.t);")
r("else{t.textContent=li.t||' ';","else{t.textContent=insec(li.t||' ');")
r("q.c.forEach(([x],i)=>{const b=el('button',x);","q.c.forEach(([x],i)=>{const b=el('button',insec(x));")
# aucune réponse surlignée avant que le joueur ne choisisse
r("$('intror').replaceChildren(d);d.firstChild.focus()};","$('intror').replaceChildren(d);document.activeElement?.blur()};")
r("if(i<0){(z.querySelector('.go:not([disabled])')||L[0])?.click();return}","if(i<0&&z.classList.contains('reps')){L[0]?.focus();return}if(i<0){(z.querySelector('.go:not([disabled])')||L[0])?.click();return}")
# le compteur annonce dès le début le vrai nombre d'images
r("$('intron').textContent=(n+1)+' / '+L.length;","$('intron').textContent=(n+1)+' / '+(L.length+L.slice(n).filter(e=>e.c&&!e.fait).length);")
r("top:22%;transform:translateX(-50%);font:64px Lalezar","top:70%;transform:translateX(-50%);font:64px Lalezar")
r("#touche2{position:absolute;","#fruit.vu{top:84px!important}#touche2{position:absolute;")
r("musique.pas=0;partie.depart()}","musique.pas=0;if(partie.depart)partie.depart();else{jeu.registry.set('direct',1);partie.scene.start('jerusalem')}}")
# « Recommencer » demande une confirmation
r("const r=el('button','Recommencer');r.onclick=()=>fermer(","const r=el('button','Recommencer');r.onclick=()=>!r.sur?(r.sur=1,r.textContent='Quitter ce niveau ? Appuie encore'):fermer(")
# le second verset de la grotte attend que la première porte soit ouverte
r("  const ver1=this.add.text(2700,765,'Il rend mes pieds semblables\\nà ceux des …',{...POLICE,fontSize:'20px',align:'center'}).setOrigin(.5).setDepth(22);","  const ver1=this.add.text(2700,765,'Il rend mes pieds semblables\\nà ceux des …',{...POLICE,fontSize:'20px',align:'center'}).setOrigin(.5).setDepth(22).setVisible(false);this.time.addEvent({delay:200,loop:true,callback:()=>{if(!ver1.visible&&!ver1.vu&&!this.busy&&(this.porte1.o||h.x>2610)){ver1.vu=1;ver1.setVisible(true).setAlpha(0);this.tweens.add({targets:ver1,alpha:1,duration:500})}}});")
# textes
s=s.replace("C’est la langue de presque tous les psaumes.","C’est la langue des psaumes.")
assert _n('C’est lui qui pardonne toutes tes iniquités, Qui guérit toutes tes maladies') in _n(_P5['103']['3'])
r('t:"C’est lui qui guérit toutes tes maladies."','t:"C’est lui qui pardonne toutes tes iniquités,\\nQui guérit toutes tes maladies."')
r("'C’est lui qui guérit\\ntoutes tes '+(n?'maladies. Psaume 103.3':'……')","'C’est lui qui pardonne toutes tes iniquités,\\nQui guérit toutes tes '+(n?'maladies. Psaume 103.3':'……')")
r("['richesses',1480,850]","['larmes',1480,850]");r("['fatigue',3600,730]","['force',3600,730]")
r("Réveille-toi, on est arrivés !","Réveille-toi, on arrive !")
# les deux poissons dans le panier de l'enfant
r("X.fillStyle='#9a6230';X.beginPath();X.moveTo(640,610)","for(const[x,y,a]of[[652,598,-1.1],[724,598,-1.9]]){X.save();X.translate(x,y);X.rotate(a);X.fillStyle='#8fc3d0';X.beginPath();X.ellipse(8,0,24,9,0,0,7);X.fill();X.beginPath();X.moveTo(28,0);X.lineTo(46,-12);X.lineTo(42,0);X.lineTo(46,12);X.fill();X.fillStyle='#e6f6f4';X.beginPath();X.ellipse(8,4,17,3.5,0,0,7);X.fill();X.restore()}X.fillStyle='#9a6230';X.beginPath();X.moveTo(640,610)")
i=s.index('id="clips"');i=s.index('>',i)+1;j=s.index('</script>',i);C=json.loads(s[i:j])
for k in('c est lui qui guérit toutes tes maladies','0|réveille toi on est arrivés'):C.pop(k,None)
s=s[:i]+json.dumps(C,ensure_ascii=False)+s[j:]
