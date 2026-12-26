# portraits : on attend que les peintures des modèles soient prêtes ; téléphone couché : les têtes restent dans l'image
r("then(T=>{A3=atelier(T);D3=monde3d(T)})","then(async T=>{const a=atelier(T);await Promise.race([a.bonhomme.pret(),new Promise(f=>setTimeout(f,4000))]);A3=a;D3=monde3d(T)})")
r("#intros canvas{width:82%;left:9%;object-position:50% 82%;","#intros canvas{width:64%;left:18%;object-position:50% 55%;")
