# demande 99 : des « pierres » qui sont maintenant des parchemins (voix refaite : tts/lignes41.json)
r("Il est dans une de ces pierres. Cogne-la par-dessous !","Il est dans un de ces parchemins. Cogne-le par-dessous !")
r("Les trois pierres attendent une réponse.","Les trois parchemins attendent une réponse.")
r("Ces pierres attendent les mots du verset, par-dessous et dans l’ordre.","Ces parchemins attendent les mots du verset, par-dessous et dans l’ordre.")
i=s.index('id="clips"');i=s.index('>',i)+1;j=s.index('</script>',i);C_=json.loads(s[i:j])
C_.pop('4|ma banderole a perdu un mot il est dans une de ces pierres cogne la par dessous',None)
s=s[:i]+json.dumps(C_,ensure_ascii=False)+s[j:]
