# ticket 304 : objets 2D passes en volume, Bible en rouleau.
# - OBJ.lutrin : socle pose, fut galbe, chapiteau et pupitre epais dans les tons pierre du dessin peint ; le dessin 2D reste le repli sans Three.js ;
# - OBJ.lampe : meme argile peinte, panse et bandeau clair, pied pose, bec montant vers la meche, anse detachee, ombre de contact et tres legere orientation trois quarts ;
# - OBJ.bible : rouleau de parchemin ouvert sur le lutrin, deux rouleaux de bois et leurs embouts rouges, trois lignes d'ecriture ; remplace le livre scelle 2D dans les tenebres, avec repli 2D et zone de lecture inchanges ;
# - le halo bleu 2D n'est masque que lorsque le rouleau 3D est actif, sinon son melange additif voile le volume ;
# - relais_ : une zone statique courte autour du pied de chaque lampe empeche de la traverser ; on peut encore la sauter ;
# - aucune position, aucun reglage, aucun texte, aucune sauvegarde modifies ; seul changement de collision : la courte zone du pied des lampes.
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120])
    s=s.replace(a,b)
r("""  lampe:()=>{const g=new T.Group(),m=new T.MeshStandardMaterial({color:'#c97a44',roughness:.5});ms(g,ico[1],m,0,-4,0,15,8,11);ms(g,ge('bec',()=>new T.ConeGeometry(6,16,12)),m,16,-1,0).rotation.z=-1.200;ms(g,ge('ans',()=>new T.TorusGeometry(5,1.800,8,16)),m,-17,0,0);return{g,m,c:'#c97a44',maj(o){suit(g,o);g.scale.setScalar(o.scaleX)}}},
""","""  lampe:()=>{const g=new T.Group(),b=new T.Group();g.add(b);
   // lampe d'argile : panse ronde, bandeau clair, pied posé, bec montant vers la mèche et anse bien détachée
   const mc=(c,r)=>new T.MeshStandardMaterial({color:c,roughness:r});const corps=mc('#c97a44',.58),clair=mc('#efb36c',.55),sombre=mc('#96502f',.72),becM=mc('#d68a4e',.56),anse=mc('#dc9556',.60),meche=mc('#40241a',.92);
   ms(b,ge('lco',()=>new T.SphereGeometry(1,28,18)),corps,0,-3.2,0,16,9.4,12.8);
   const bande=ms(b,ge('lba',()=>new T.TorusGeometry(15.75,.95,10,40)),clair,0,-2.0,0,1,.80,1);bande.rotation.x=1.571;
   ms(b,ge('lpi',()=>new T.CylinderGeometry(9.2,12.6,5.2,28)),sombre,0,-12.1,0);
   const lv=ms(b,ge('lvi',()=>new T.TorusGeometry(12.55,.55,8,32)),clair,0,-13.7,0,1,.80,1);lv.rotation.x=1.571;
   const sp=ms(b,ge('lbe',()=>new T.CylinderGeometry(2.3,7.4,22.5,20,1)),becM,11.2,-1.2,0);sp.rotation.z=-.49;
   const me=ms(b,ge('lme',()=>new T.CylinderGeometry(1.05,1.25,7.9,10)),meche,17.24,12.35,0);me.rotation.z=-.204;
   const an=ms(b,ge('lan',()=>new T.TorusGeometry(6.3,2.05,10,26)),anse,-16.9,-1.2,-2.5);an.rotation.y=.15;
   const om=A3.contact(g);om.position.set(-1.2,-15,-1);om.scale.set(23,1,12);om.material.opacity=.78;
   const mats=[[corps,C('#c97a44'),.06],[clair,C('#efb36c'),.06],[sombre,C('#96502f'),.05],[becM,C('#d68a4e'),.06],[anse,C('#dc9556'),.06],[meche,C('#40241a'),.02]],chaud=C('#ffe2a6');
   return{g,m:corps,c:'#c97a44',maj(o,t){
     suit(g,o);g.scale.setScalar(o.scaleX);b.rotation.y=-.24+Math.sin(t*.0013+o.x*.02)*.06;
     for(const q of mats){const mt=q[0];mt.color.copy(q[1]);if(o.isTinted){mt.color.lerp(chaud,.75);mt.emissive.copy(mt.color).multiplyScalar(.3)}else mt.emissive.copy(q[1]).multiplyScalar(q[2])}
   }}},
""")
r("""  rouleau:()=>{const g=new T.Group();ms(g,ge('ro',()=>arrondi(40,26,5,2))""","""  lutrin:()=>{const g=new T.Group();
   // lutrin de pierre : socle pose, fut galbe, chapiteau et pupitre epais aux teintes du dessin peint
   const roche=peinture('roche');const pierre=mat('#b09a78',{roughness:.82,map:roche.t,bumpMap:roche.b,bumpScale:1.4}),plateau=mat('#cfbb94',{roughness:.76,map:roche.t,bumpMap:roche.b,bumpScale:1.1,emissive:'#5d4a2c',emissiveIntensity:.22}),sombre=mat('#8d785b',{roughness:.86,map:roche.t,bumpMap:roche.b,bumpScale:1.6,emissive:'#322619',emissiveIntensity:.20}),clair=mat('#ead7ad',{roughness:.68,emissive:'#77623e',emissiveIntensity:.24});
   const ba=ge('luBa',()=>{const q=arrondi(50,8,30,3),a=q.attributes.position;for(let i=0;i<a.count;i++){const u=(a.getY(i)+4)/8;a.setX(i,a.getX(i)*(.84+.16*u));a.setZ(i,a.getZ(i)*(.78+.22*u))}q.computeVertexNormals();return q});ms(g,ba,sombre,0,4,0);
   ms(g,ge('luPl',()=>arrondi(42,5,25,2)),pierre,0,10,0);
   const fu=ge('luFu',()=>{const q=arrondi(24,36,18,3),a=q.attributes.position;for(let i=0;i<a.count;i++){const u=(a.getY(i)+18)/36;a.setX(i,a.getX(i)*(1-.25*u));a.setZ(i,a.getZ(i)*(1-.15*u))}q.computeVertexNormals();return q});ms(g,fu,pierre,0,29,0);
   ms(g,ge('luVe',()=>arrondi(1.8,25,1,1)),clair,-4,29,8.6);
   ms(g,ge('luCo',()=>arrondi(36,6,22,3)),sombre,0,44.5,0);
   const pup=new T.Group();g.add(pup);pup.position.set(0,52.5,1);pup.rotation.x=-.16;
   const pl=ge('luPup',()=>{const q=arrondi(66,13,28,3),a=q.attributes.position;for(let i=0;i<a.count;i++){const u=(a.getY(i)+6.5)/13;a.setX(i,a.getX(i)*(.78+.22*u));a.setZ(i,a.getZ(i)*(.68+.32*u))}q.computeVertexNormals();return q});ms(pup,pl,plateau,0,0,0);
   ms(pup,ge('luLi',()=>arrondi(46,2.2,1.6,1)),clair,0,1.2,12.2);
   const om=A3.contact(g);om.position.set(0,.8,-1);om.scale.set(54,1,28);om.material.opacity=.72;
   return{g,maj(o){suit(g,o)}}},
  bible:()=>{const g=new T.Group();
   // la Bible avant les ténèbres : un rouleau de parchemin ouvert sur le lutrin, deux rouleaux de bois et leurs embouts rouges
   const papier=mat('#f0d79f',{roughness:.92,emissive:'#8f612b',emissiveIntensity:.20}),bois=mat('#a86b38',{roughness:.7,emissive:'#4d2a12',emissiveIntensity:.13}),bout=mat('#932f21',{roughness:.62,emissive:'#43110b',emissiveIntensity:.18});
   ms(g,ge('biP',()=>arrondi(54,22,4.4,3)),papier,0,0,0);
   for(const a of[-1,1]){ms(g,ge('biR',()=>new T.CylinderGeometry(5.6,5.6,30,18)),bois,a*30.5,0,0);for(const b of[-1,1])ms(g,ico[1],bout,a*30.5,b*16.5,0,4.6)}
   for(const q of[[-6.5,34],[0,27],[6.5,31]])ms(g,ge('biT'+q[0],()=>arrondi(q[1],1.7,2,.75)),mat('#6f4e2e',{roughness:1}),0,q[0],3.5);
   return{g,maj(o,t){o.halo3d=1;suit(g,o,12);g.position.y+=7.5;g.scale.setScalar(o.scaleX*1.56);g.rotation.y=Math.sin(t*.0012+o.x)*.07;g.rotation.z=-.03}}},
  rouleau:()=>{const g=new T.Group();ms(g,ge('ro',()=>arrondi(40,26,5,2))""")
r(""" relais_(x,y,on){const o={x,y,on};this.add.image(x,y-15,'lampe').setDepth(4);""",""" relais_(x,y,on){const o={x,y,on};this.zone(this.murs,x-24,y-34,33,34);this.add.image(x,y-15,'lampe').setDepth(4);""")
r("""o.bh.setVisible(b);if(b){o.b.y=""","""o.bh.setVisible(b&&!o.b.halo3d);if(b){o.b.y=""")
