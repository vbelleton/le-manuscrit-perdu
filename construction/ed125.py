# 2.13.3 : la sphère se vide à chaque niveau et seule la Bible la remplit
# les réussites et les étoiles ne donnent plus de lumière
r("plus(k){souffle.plus(k/REGL.plein);this.n+=k}","plus(k){this.n+=k}")
r("À chaque fois, tu regagnes un pain, ou de la lumière pour ta sphère.","À chaque fois, tu regagnes un pain.")
r("if(s.coeur<3)s.soigne();else souffle.plus(.12);","if(s.coeur<3)s.soigne();")
r('"verset": 17, "psaume": 40,','"verset": 10, "psaume": 25,')
r("Math.max(o.lu===1?1/6:0,this.cout(o)-souffle.v)","Math.max(o.lu===1?REGL.verset/100:0,this.cout(o)-souffle.v)")
# à l'entrée d'un niveau : vide, sauf quand on reprend une partie (lumière gardée à la dernière lampe)
r("Object.assign(souffle,{lus:new Set(),","Object.assign(souffle,{lus:new Set(),\n entre(q){if(!q)this.lus.clear();this.charge(q?.sph||0)},")
r("class Base extends Phaser.Scene{\n touches(){","class Base extends Phaser.Scene{\n touches(){souffle.entre(this.registry.get('charge'));")
r("g=JSON.stringify({...o,n,et,","g=JSON.stringify({...o,sph:+souffle.v.toFixed(3),n,et,")
# demande de fusion 13 : alerte sonore quand l'eau arrive (niveau 4, la mer se referme)
r("if(sec&&h.x>5330&&!this.referme)this.referme=5040;","if(sec&&h.x>5330&&!this.referme){this.referme=5040;dit('Attention ! L’eau arrive derrière toi, cours !',3600,'heros');son(880,.25,'square',.08,.7);son(880,.25,'square',.08,.7,.3)}")
