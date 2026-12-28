"""Vérifie que les voix retenues et les modèles 3D de construction/ sont dans dist/index.html.

Usage, après construire.sh : python3 .github/scripts/verifier.py
"""
import glob
import hashlib
import json
import os
import sys

page = open('dist/index.html', encoding='utf-8').read()
i = page.index('>', page.index('id="clips"')) + 1
clips = json.loads(page[i:page.index('</script>', i)])
# Les voix qui ne sont pas dans la page sont dans voix.json (alleger.js).
if os.path.exists('dist/voix.json'):
    clips.update(json.load(open('dist/voix.json', encoding='utf-8')))

# egal.json : versions remises au même volume, rangées par empreinte de l'original.
egal = json.load(open('construction/egal.json', encoding='utf-8'))

erreurs = []
prises = sorted(glob.glob('construction/tts/prises/*.json'))
for f in prises:
    q = json.load(open(f, encoding='utf-8'))
    # Une prise marquée r, q ou j est retenue : c'est elle qu'on doit entendre dans le jeu.
    if q.get('choix') not in ('r', 'q', 'j'):
        continue
    son = q['p'][q['choix']]['b']
    attendus = (son, egal.get(hashlib.md5(son.encode()).hexdigest()))
    if clips.get(q['k']) not in attendus:
        erreurs.append(f'voix retenue absente ou différente : {f}')

modeles = sorted(glob.glob('construction/modeles/*.json'))
for f in modeles:
    if json.dumps(json.load(open(f, encoding='utf-8')), separators=(',', ':')) not in page:
        erreurs.append(f'modèle 3D absent ou différent : {os.path.basename(f)}')

print(f'{len(clips)} phrases dans le jeu, {len(prises)} prises et {len(modeles)} modèles 3D vérifiés')
for e in erreurs:
    print('ERREUR :', e)
sys.exit(bool(erreurs))
