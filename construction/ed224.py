# modèles « vrai » (héros et héroïne) : leur forme et leur peinture sont déjà justes, on ne redonne donc pas de volume au visage par-dessus
a="volume(d,n,p,nr,c,u,si,sw);const sem"
assert s.count(a)==1,s.count(a)
s=s.replace(a,"if(!d.vrai)"+a)
