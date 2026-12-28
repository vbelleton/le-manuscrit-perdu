# Jonathan : au niveau 1, la femme à la banderole parle encore de « pierres »
# alors que les mots sont maintenant des parchemins scellés. Même correction
# pour les deux autres mentions du même genre trouvées à l'audit :
# « Les trois pierres attendent une réponse » (Jérusalem, lampe) et
# « Ces pierres attendent les mots du verset » (désert). Les autres
# « pierres » du jeu sont de vraies pierres (fronde, Jérusalem, versets,
# lexique) : on n'y touche pas.
r("Ma banderole a perdu un mot… Il est dans une de ces pierres. Cogne-la par-dessous !",
  "Ma banderole a perdu un mot… Il est dans un de ces parchemins. Cogne-le par-dessous !")
r("La lampe reste éteinte… Les trois pierres attendent une réponse.",
  "La lampe reste éteinte… Les trois parchemins attendent une réponse.")
r("Ces pierres attendent les mots du verset, par-dessous et dans l’ordre.",
  "Ces parchemins attendent les mots du verset, par-dessous et dans l’ordre.")
# Voix : la prise de la banderole (voix 4) dit « pierres ». Aucun clip
# « parchemins » n'existe dans cette voix et l'atelier Qwen3-TTS n'est pas
# disponible ici : on retire l'ancien clip pour ne pas entendre un mot
# différent du texte affiché. La phrase reste en texte seul, le temps de
# régénérer dans l'atelier, avec la référence de la voix 4, la phrase :
# « Ma banderole a perdu un mot… Il est dans un de ces parchemins.
#   Cogne-le par-dessous ! »
# La prise d'origine est conservée dans construction/tts/prises/ (choix
# retiré pour que le vérificateur n'exige plus l'ancien clip).
i=s.index('id="clips"');i=s.index('>',i)+1;j=s.index('</script>',i);C=json.loads(s[i:j])
assert C.pop('4|ma banderole a perdu un mot il est dans une de ces pierres cogne la par dessous',None)
s=s[:i]+json.dumps(C,ensure_ascii=False)+s[j:]
print('pierres -> parchemins : 3 phrases, ancien clip retiré')
