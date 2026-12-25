# prépare la page d'admin : prises audio, textes, psaumes
import json,glob,base64,hashlib,os,re,shutil
W='/tmp/w/';A=W+'admin/';os.makedirs(A+'audio',exist_ok=True);H=lambda s:hashlib.md5(s.encode()).hexdigest()[:12]
def clips(f):
    s=open(W+f).read();i=s.index('>',s.index('id="clips"'))+1;return json.loads(s[i:s.index('</script>',i)])
J,O=clips('jeu/index.html'),clips('jeu9.html');X=json.load(open(W+'textes.json'))
N={'REPS':'Le rêve','COMBAT':'Combat spirituel','INTRO':'Introduction','REVES':'Le rêve','Jerusalem':'Jérusalem','Desert':'Le désert','Grotte':'La grotte','Mer':'La mer','Ciel':'La montagne','Bethesda':'Béthesda','Fosse':'Le palais bleu','Vallee':'La vallée','FAITS':'Trouvailles','LEX':'Lexique','FICHES':'Lexique, fiches détaillées','TROUPE':'Personnages','ECRITS':'Inscriptions','BRAVOS':'Félicitations','BILANS':'Fin de niveau','Base':'Fin de niveau','V':'Versets','MENSONGES':'Boss (désactivé)','MUR':'Jérusalem','NOMS':'Manette','CONSEIL':'Manette','ETAPES':'Manette','STD':'Manette'}
dire=lambda t:re.sub(r'\s*…+\s*',', ',re.sub('[«»()]','',re.sub(r'(\d+)\.(\d+)',r'\1, verset \2',t).replace('Iᵉʳ','premier'))).replace('\n',' ')
cle=lambda t:re.sub(r'[^a-zà-ÿœ0-9]+',' ',dire(t).lower()).strip()
src=open(W+'x.js').read();B={cle(t.replace('\\n','\n')) for t in re.findall(r'ref:\'Psaume [^\']*\',t:"([^"]+)"',src)}
Q=[]
for f in glob.glob(W+'tts/prises/*.json')+glob.glob(W+'tts/st_out/*.json')+glob.glob(W+'tts/prises_k/*.json'):
    q=json.load(open(f));Q.append((q['k'],q['t'],q.get('p',{})))
T={}
for k,t,p in Q:
    if k in J:T.setdefault(k,[t,{}])[1].update(p)
L={};[L.setdefault(cle(x['t']),N.get(x['cl'],'Partout')) for x in X];V=[]
for k,(t,p) in T.items():
    r=k.split('|')[0] if '|' in k else 'n';i=H(k);P={('a' if 'a' in p else 'actuelle'):J[k]};P.update({n:p[n]['b'] for n in p if n!='a'});o=O.get(k)
    if o:P['ancienne']=o
    for n,b in P.items():open(A+f'audio/{i}-{n}.mp3','wb').write(base64.b64decode(b))
    c=k.split('|')[-1];V.append({'id':i,'k':k,'r':r,'t':t,'lieu':'Versets' if c in B else L.get(c,'Félicitations' if len(t)<26 else 'Partout'),'p':list(P)})
O_=['Introduction','Le rêve','Combat spirituel','Jérusalem','Le désert','La grotte','La mer','La montagne','Béthesda','Le palais bleu','La vallée','Versets','Inscriptions','Trouvailles','Félicitations','Fin de niveau','Personnages','Lexique','Lexique, fiches détaillées','Partout','Manette','Boss (désactivé)'];z=lambda e:O_.index(e['lieu'])
import sys;ordre=[t for _,t in __import__('importlib').import_module('reve_lignes').R] if sys.path.insert(0,W+'tts') is None else [];V.sort(key=lambda e:(z(e),ordre.index(e['t']) if e['t'] in ordre else 99))
C={k.split('|')[-1] for k in J};E=[]
for x in X:
    if re.search(r'serif|^\d+px|Moteurs :',x['t']):continue
    c=cle(x['t']);b=c in B;E.append({'id':H(x['t']),'t':x['t'],'lieu':'Versets' if b else N.get(x['cl'],'Partout'),'voix':c in C,'bible':b})
E.sort(key=z);P=json.load(open('/mnt/project-files/jeu-psaumes/psaumes-lsg1910.json'))['psaumes'];S=[]
for f in sorted(glob.glob(W+'tts/ps/*.mp3')):
    n=int(os.path.basename(f)[:3]);shutil.copy(f,A+f'audio/ps{n}.mp3');S.append({'n':n,'nom':f'Psaume {n}'+(' (versets 105 à 112)' if n==119 else ''),'t':'\n'.join(t for k,t in P[str(n)].items() if n!=119 or 105<=int(k)<=112)})
for n,l in(('voix',V),('textes',E),('psaumes',S)):open(A+n+'.json','w').write('[\n'+',\n'.join(json.dumps(e,ensure_ascii=False) for e in l)+'\n]')
print(len(V),'voix',sum(len(v['p']) for v in V),'prises',len(E),'textes',len(S),'psaumes',len(os.listdir(A+'audio')),'fichiers')
import collections;print(collections.Counter(v['lieu'] for v in V))
# lots de prises : une page ne reçoit que 256 fichiers à la fois
lots=[];
for v in V:
    if not lots or lots[-1][0]!=v['lieu'] or len(lots[-1][1])>=30:lots.append((v['lieu'],[]))
    v['g']=len(lots)
    for n in v['p']:
        f=A+f"audio/{v['id']}-{n}.mp3";lots[-1][1].append({'id':v['id']+'-'+n,'mp3':base64.b64encode(open(f,'rb').read()).decode()});os.remove(f)
for i,(_,l) in enumerate(lots,1):open(A+f'audio/voix-{i:02}.json','w').write('[\n'+',\n'.join(map(json.dumps,l))+'\n]')
open(A+'voix.json','w').write('[\n'+',\n'.join(json.dumps(e,ensure_ascii=False) for e in V)+'\n]');print(len(lots),'lots')

# les conversations : chaque réplique retrouve son texte et sa voix
D=json.load(open(W+'dialogues.json'));I_={v['k']:v['id'] for v in V};nv=[]
for d in D:
    for x in d['l']+[y for c in d.get('choix',[]) for y in c['l']]:
        x['id']=H(x['t']);k=(x['q']+'|' if x['q']!='n' else '')+cle(x['t']);i=I_.get(k) or I_.get(cle(x['t']))
        if i:x['v']=i
        else:nv.append(x['t'])
open(A+'dialogues.json','w').write('[\n'+',\n'.join(json.dumps(d,ensure_ascii=False) for d in D)+'\n]');print(len(D),'dialogues, sans voix :',nv)
