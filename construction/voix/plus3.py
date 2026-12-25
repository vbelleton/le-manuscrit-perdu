src=open('plus2.py').read()
i=src.index("L='''");j=src.index("src=src[:i]+L")
L="""L='''L=[('n',t) for t in ["Le soir, le matin, et à midi,\\\\nje soupire et je gémis,\\\\nEt il entendra ma voix.","Mon âme est parmi des lions.","L’ange de l’Éternel campe\\\\nautour de ceux qui le craignent,\\\\nEt il les arrache au danger.","Il me fait reposer dans de verts pâturages,\\\\nIl me dirige près des eaux paisibles.","Béni soit l’Éternel, mon rocher,\\\\nQui exerce mes mains au combat.","Ceux-ci s’appuient sur leurs chars,\\\\nceux-là sur leurs chevaux ;\\\\nNous, nous invoquons le nom de l’Éternel, notre Dieu.","Il choisit David, son serviteur,\\\\nEt il le tira des bergeries.",
"Les rois d’Assyrie gardaient des lions en cage pour la chasse. À Babylone, des lions en briques émaillées décoraient la grande avenue de la ville.","La fronde était une arme redoutable : un lanceur entraîné pouvait toucher une cible à plus de cinquante mètres. Les bergers s’en servaient pour défendre leur troupeau.","Tu es Daniel !","Tu es David !"]]+[('roi','Ton Dieu, que tu sers avec persévérance, a-t-il pu te délivrer des lions ?'),('geant','Suis-je un chien, pour que tu viennes à moi avec des bâtons ?'),('heros','Un palais immense… et ces habits, ce ne sont pas les miens.'),('heros','De l’herbe, des moutons… et un bâton de berger dans ma main.')]
'''
"""
src=src[:i]+L+src[j:].replace('plus2.json','plus3.json').replace('p2_{','p3_{').replace("R={'jesus'","R={'roi':('upmc',1,.84,.9),'geant':('upmc',1,.8,.78),'jesus'")
exec(src)
