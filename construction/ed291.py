# objets fixes qui se superposaient : lutrins écartés des lampes, instruments sortis des plateformes, étoiles remontées au-dessus d'un lutrin, d'une jarre, d'un rouleau ou d'une table
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
r('"mer":[[6860,1000,6680]]','"mer":[[6860,1000,6720]]')
r('"bethesda":[[6810,1000,6690]]','"bethesda":[[6810,1000,6715]]')
r("[6840,1000],[8110,1000]]","[6840,1000],[8070,1000]]")
r("ps:57,sc:'fosse',x:5115,y:690","ps:57,sc:'fosse',x:5115,y:560")
r("ps:4,sc:'grotte',x:4400,y:690","ps:4,sc:'grotte',x:4300,y:690")
r(" tourne_(e,delay=0){",""" // une étoile posée sur un objet fixe remonte juste assez pour qu'on voie les deux
 ecarte_(){if(this.ecart_===this.et||!this.et)return;this.ecart_=this.et;const F=this.children.list.filter(o=>/^(jarre|rouleau|table|lampe)$/.test(o.texture?.key)&&o.visible).map(o=>[o.x-o.displayWidth/2,o.y-o.displayHeight/2-(o.texture.key==='rouleau'?12:0),o.displayWidth,o.displayHeight+(o.texture.key==='rouleau'?12:0)]);for(const[,y,bx]of TENEBRES[this.scene.key]||[])if(bx)F.push([bx-45,y-85,90,85]);
  const sur=(x,y)=>F.some(([a,b,w,h])=>x+18>a&&x-18<a+w&&y+18>b&&y-18<b+h);
  for(const e of this.et){if(e.pris||e.cache||!sur(e.x,e.y))continue;for(let d=6;d<=126;d+=6)if(!sur(e.x,e.y-d)){if(!this.sols?.some(([x,y,w,h])=>e.x+16>x&&e.x-16<x+w&&e.y-d+16>y&&e.y-d-16<y+(h||34)))e.y-=d;break}}}
 tourne_(e,delay=0){""")
r(" va(){if(!this.debut&&"," va(){this.ecarte_();if(!this.debut&&")
