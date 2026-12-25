# regroupe les voix et les textes à vérifier, par risque : bash -> python3 controle.py puis python3 admin.py puis ce fichier
import json,re,difflib,statistics as st,hashlib,math
W='/tmp/w/';A=W+'admin/';R=json.load(open(W+'controle.json'));V={v['k']:v for v in json.load(open(A+'voix.json'))};H=lambda s:hashlib.md5(s.encode()).hexdigest()[:12]
U={'cent cinquante':'150','trente-huit':'38','trois mille':'3000','six heures':'6h','mille':'1000','cinq':'5','sept':'7','dix':'10','deux':'2','psaumes':'psalms','psaume':'psalm'}
def N(t):
    t=t.lower().replace(' 000','000')
    for a,b in U.items():t=t.replace(a,b)
    return re.sub('[^a-zà-ÿœ0-9]','',t)
hz={r:st.median([x['hz'] for x in R if x['r']==r and x['hz']] or [1]) for r in {x['r'] for x in R}};db=st.median(x['db'] for x in R)
pris=set();G=[]
def groupe(id,titre,pourquoi,cond,cle,note):
    L=[x for x in R if x['k'] not in pris and x['k'] in V and cond(x)];L.sort(key=cle);pris.update(x['k'] for x in L)
    if L:G.append({'id':id,'titre':titre,'pourquoi':pourquoi,'l':[{'v':V[x['k']]['id'],'n':note(x)} for x in L]})
for x in R:x['d']=round(1-difflib.SequenceMatcher(None,N(x['t']),N(x['e']),autojunk=False).ratio(),3);x['c']=len(x['t'])/max(.3,x['s']);x['o']=math.log2(x['hz']/hz[x['r']]) if x['hz'] else 0
groupe('timbre','La voix change de personnage','Déjà arrivé : trois phrases du narrateur étaient dites par une autre voix. On compare la hauteur de chaque phrase avec celle du personnage.',lambda x:len(x['t'])>14 and abs(x['o'])>.3,lambda x:-abs(x['o']),lambda x:'Voix plus '+('aiguë' if x['o']>0 else 'grave')+' que d’habitude pour ce personnage.')
groupe('mots','Un mot se comprend mal','Un programme a réécouté chaque phrase et écrit ce qu’il entendait. Quand il se trompe, un joueur peut se tromper aussi.',lambda x:x['d']>.085,lambda x:-x['d'],lambda x:'Le programme a entendu : « '+x['e'].strip()+' »')
groupe('debit','La phrase va trop vite','Les phrases courtes sont celles que la voix de synthèse presse le plus.',lambda x:x['c']>25 and len(x['t'])>14,lambda x:-x['c'],lambda x:'%d lettres par seconde, contre 18 en moyenne.'%x['c'])
groupe('noms','Un nom propre ou un mot ancien','Qumrân, Béthesda, Lévites : la voix de synthèse les invente parfois, et le programme ne sait pas en juger.',lambda x:re.search(r'Qumr|Béthesda|Lévites|Assyrie|Babylone|Jéricho|linteaux|parvis|chalumeau|Jourdain',x['t']),lambda x:-x['d'],lambda x:'À vérifier à l’oreille : '+', '.join(dict.fromkeys(re.findall(r'Qumrân|Béthesda|Lévites|Assyrie|Babylone|Jéricho|linteaux|parvis|chalumeau|Jourdain',x['t'])))+'.')
groupe('trou','Un silence au milieu de la phrase','Une pause trop longue fait croire que la voix a fini.',lambda x:x['trou']>.9,lambda x:-x['trou'],lambda x:'Silence de %s s dans la phrase.'%str(round(x['trou'],1)).replace('.',','))
groupe('niveau','Plus forte ou plus faible que les autres','',lambda x:abs(x['db']-db)>3.2,lambda x:-abs(x['db']-db),lambda x:'Volume '+('plus fort' if x['db']>db else 'plus faible')+' que la moyenne.')
T=[{'id':'reve-langues','q':'Le rêve après Jéricho : la question du héros et la réponse de Jésus se suivent mal.','pb':'Il demande « Pourquoi est-ce que je comprends toutes ces langues ? » et Jésus répond « Que veux-tu que je te fasse ? ».','t':'Pourquoi est-ce que je comprends toutes ces langues ?','o':['C’est toi qui me fais comprendre toutes ces langues ?','Toutes ces langues que je comprends… ça vient de toi, n’est-ce pas ?']},
{'id':'reve-temps','q':'Le rêve a lieu la nuit avant le voyage, mais le héros y parle déjà de la grotte.','pb':'Soit ce sont des paroles qui lui reviennent après chaque lieu, soit il rêve de nouveau. La première phrase peut lever le doute.','t':'Il faisait si sombre, dans cette grotte.','o':['Il faisait si sombre, dans cette grotte… Et cette voix, je l’ai déjà entendue en rêve.','Je ferme les yeux, et le rêve revient. Il faisait si sombre, dans cette grotte.']},
{'id':'pain','q':'Le pain : les plus jeunes comprendront-ils pourquoi un coup leur prend un pain ?','pb':'Le lien entre le pain et la volonté de Dieu tient dans un seul verset.','t':'C’est ta force. « Ma nourriture est de faire la volonté de celui qui m’a envoyé » (Jean 4.34). Un coup te prend un pain, un ennemi vaincu t’en rend un.','o':['Ta force pour continuer. Jésus disait : « Ma nourriture est de faire la volonté de celui qui m’a envoyé » (Jean 4.34). Sans pain, tu repars de la dernière lampe.','C’est ta force. Un coup te prend un pain, un ennemi vaincu t’en rend un. « Ma nourriture est de faire la volonté de celui qui m’a envoyé » (Jean 4.34).']}]
src=open(W+'x.js').read()
for x in T:
    assert x['t'] in src,x['t'];x['x']=H(x['t'])
reste=[v['id'] for k,v in V.items() if k not in pris]
import random;random.seed(4);json.dump({'g':G,'t':T,'reste':len(reste),'sonde':random.sample(reste,min(5,len(reste))),'total':len(V)},open(A+'controle.json','w'),ensure_ascii=False)
print([(g['titre'],len(g['l'])) for g in G],'reste',len(reste))
for g in G:
    for l in g['l']:print(' ',g['id'],next(v['t'] for v in V.values() if v['id']==l['v'])[:50].replace(chr(10),' '),'|',l['n'][:90])
