import re
src=open('voix.py').read();i=src.index("L=[('n',t)");j=src.index('def dire')
L='''L=[('n',t) for t in ["Il y a environ trois mille ans, un jeune berger invente des chants en gardant ses moutons.",
"D’autres en composent à leur tour. Des chants de joie, de peur, de colère. À Jérusalem, tout un peuple les chante.",
"On en a gardé cent cinquante : c’est le livre des Psaumes. Pendant des siècles, on les recopie à la main, sur des rouleaux.",
"Puis viennent les guerres et les incendies. On cache les rouleaux. Certains n’ont jamais été retrouvés.",
"Aujourd’hui, ta classe visite Jérusalem. Toi, tu ne connais aucun psaume. Enfin… pas encore.",
"C’est lui qui guérit toutes tes maladies.","Il envoya sa parole et les guérit.","Car il ordonnera à ses anges\\nDe te garder dans toutes tes voies.","Éternel, mon Dieu ! J’ai crié à toi,\\net tu m’as guéri.",
"Selon l’Évangile de Jean, on croyait qu’un ange venait agiter l’eau de Béthesda. Cette phrase manque dans les plus anciens manuscrits : un copiste l’a sans doute ajoutée pour expliquer la coutume."]]+[('4','Je n’ai personne pour me porter dans la piscine quand l’eau est agitée.'),('jesus','Lève-toi, prends ton lit, et marche.'),('heros','Encore Jérusalem ! Mais… il y a très longtemps.')]
'''
src=src[:i]+L+src[j:].replace("'clips.json'","'plus2.json'").replace("'out/{","'out/p2_{").replace("R={","R={'jesus':('upmc',1,.82,.94),")
exec(src)
