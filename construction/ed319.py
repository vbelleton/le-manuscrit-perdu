# Ticket 225 : étoiles plus lumineuses et moins solides, d'abord dans Jérusalem.
r(
"""toile(sc,'etoile',34,34,c=>{const p=new Path2D(ETOILE);c.scale(1.400,1.400);c.fillStyle='#ffd34d';c.fill(p);c.strokeStyle='#a8740c';c.lineWidth=1.200;c.lineJoin='round';c.stroke(p);c.fillStyle='#fff3b8';c.beginPath();c.ellipse(9,9,2.500,1.500,-.6,0,7);c.fill()});""",
"""toile(sc,'etoile',34,34,c=>{const p=new Path2D(ETOILE);c.scale(1.400,1.400);c.fillStyle='#ffd34d';c.fill(p);c.strokeStyle='#a8740c';c.lineWidth=1.200;c.lineJoin='round';c.stroke(p);c.fillStyle='#fff3b8';c.beginPath();c.ellipse(9,9,2.500,1.500,-.6,0,7);c.fill()});
toile(sc,'etoile_douce',44,44,c=>{const g=c.createRadialGradient(22,22,2,22,22,21);g.addColorStop(0,'rgba(255,247,200,.9)');g.addColorStop(.38,'rgba(255,225,120,.38)');g.addColorStop(1,'rgba(255,211,77,0)');c.fillStyle=g;c.fillRect(0,0,44,44);const p=new Path2D(ETOILE);c.save();c.translate(6,6);c.scale(1.33,1.33);c.globalAlpha=.88;c.fillStyle='#ffe680';c.fill(p);c.globalAlpha=.78;c.strokeStyle='#fff6cf';c.lineWidth=.8;c.lineJoin='round';c.stroke(p);c.fillStyle='#fffbe0';c.beginPath();c.ellipse(11,11,2.2,1.3,-.6,0,7);c.fill();c.restore()});"""
)
r(
"""seme(l,pris){this.rls=(CACHES_PS[this.scene.key]||[]).filter(q=>!psautier.vus.has(q[0])).map(([n,x,y])=>({n,x,y,lueur:0}));this.et=l.map(([x,y,c],i)=>{const e=this.add.image(x,y,'etoile').setDepth(7);if(pris?.includes(i)){e.pris=1;e.setVisible(false);return e}if(c){e.cache=1;e.setVisible(false);e.lueur=0;return e}this.tourne_(e,i*60);return e})}""",
"""seme(l,pris){this.rls=(CACHES_PS[this.scene.key]||[]).filter(q=>!psautier.vus.has(q[0])).map(([n,x,y])=>({n,x,y,lueur:0}));this.et=l.map(([x,y,c],i)=>{const j=this.scene.key==='jerusalem',e=this.add.image(x,y,j?'etoile_douce':'etoile').setDepth(7);if(pris?.includes(i)){e.pris=1;e.setVisible(false);return e}if(j){e.doux=1;e.setAlpha(.84);this.tweens.add({targets:e,alpha:{from:.66,to:.98},duration:1500,yoyo:true,repeat:-1,ease:'Sine.inOut'})}if(c){e.cache=1;e.setVisible(false);e.lueur=0;return e}this.tourne_(e,i*60);return e})}"""
)
r(
"""const mk=OBJ[k];if(!mk)continue;""",
"""const mk=OBJ[k]||(k==='etoile_douce'?OBJ.etoile:null);if(!mk)continue;"""
)
r(
"""etoile:()=>{const g=new T.Group(),m=ms(g,ge('et',formeEt),mat('#f6b92e',{emissive:'#b8641a',emissiveIntensity:.42,roughness:1}));{const c=new T.Mesh(ge('et',formeEt),MA.etc||(MA.etc=new T.MeshBasicMaterial({color:'#5a2a12',side:T.BackSide})));c.scale.set(1.15,1.15,1.3);c.userData.trait=1;m.add(c)}""",
"""etoile:o_=>{const d=!!o_?.doux,g=new T.Group(),m=ms(g,ge('et',formeEt),d?mat('#ffe680',{emissive:'#ffd34d',emissiveIntensity:.95,roughness:1,transparent:true,opacity:.72,depthWrite:false}):mat('#f6b92e',{emissive:'#b8641a',emissiveIntensity:.42,roughness:1}));if(d)m.castShadow=false;if(!d){const c=new T.Mesh(ge('et',formeEt),MA.etc||(MA.etc=new T.MeshBasicMaterial({color:'#5a2a12',side:T.BackSide})));c.scale.set(1.15,1.15,1.3);c.userData.trait=1;m.add(c)}"""
)
r(
"""lu.scale.setScalar(70);lu.position.z=-4;g.add(lu);return{g,maj(o,t){""",
"""lu.scale.setScalar(d?92:70);lu.position.z=-4;g.add(lu);return{g,maj(o,t){"""
)
r(
"""m.rotation.y=t*.003+o.x*.01}}},\n  coeur:""",
"""m.rotation.y=t*.003+o.x*.01;if(d)lu.scale.setScalar(92*(1+.09*Math.sin(t*.004+o.x)))}}},\n  coeur:"""
)