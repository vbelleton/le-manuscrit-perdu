# demande de Jonathan (27/12) : Goliath doit être plus couché quand il tombe,
# David doit pouvoir monter dessus et crier « L'Éternel est ma force ! »
# Chute 3D vraiment à plat (rotation -90°, corps au sol), plateforme solide
# sur le corps après la chute, cri une seule fois quand David est dessus.
# Texte + son pour l'instant : voix du cri à générer dans l'atelier Qwen3-TTS.
r("tb=o.e===2?Math.min(1,Math.max(0,(t-o.tb)/900)):0;const f0=tb*tb;g.rotation.z=-f0*1.500;g.position.set(o.x,-1000+f0*22,-12)",
  "tb=o.e===2?Math.min(1,Math.max(0,(t-o.tb)/900)):0;const f0=tb*tb;g.rotation.z=-f0*1.571;g.position.set(o.x,-1000+f0*8,-12)")
r("bravo('Une seule pierre !');for(let i=0;i<2;i++)this.lache(g.x-60+i*60,900)",
  "bravo('Une seule pierre !');this.zone(this.murs,g.x-20,928,300,72);for(let i=0;i<2;i++)this.lache(g.x-60+i*60,900)")
r("musique.lieu=h.x<700||h.x>2250&&h.x<3050||this.g.e===2?'calme':this.g.e===1?'course':h.x>5800?'danger':'ville'}",
  "if(this.g.e===2&&!this.g.cri&&h.x>this.g.x&&h.x<this.g.x+280&&h.y<930&&b.blocked.down){this.g.cri=1;dit('L’Éternel est ma force !',4600,'heros');son(660,.5,'triangle',.12,1.5);this.eclat(h.x,h.y-60,0xffe2a6,24)}\n  musique.lieu=h.x<700||h.x>2250&&h.x<3050||this.g.e===2?'calme':this.g.e===1?'course':h.x>5800?'danger':'ville'}")
