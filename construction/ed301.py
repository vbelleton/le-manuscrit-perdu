# ticket 171, désert : les derniers rebords étaient si serrés que le héros semblait pouvoir les enjamber ; deux rebords au lieu de trois, bien écartés
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
r("[4005,655,.8],[4135,640,.8],[4265,665,.8]]","[4009,650,.9],[4207,650,.9]]")
r("[3975,655],[4105,640],[4240,665]]","[3988,650,1.2],[4197,650,1.2]]")
# ticket 170 : la glissade s'apprend dans le tutoriel, devant le premier serpent
r("return[1,'Un serpent ! Saute dessus, ou par-dessus.']","return[2,'Un serpent ! Baisse-toi en courant : tu glisses et tu le renverses. Ou saute dessus.']")
