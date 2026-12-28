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
# alleger.js range les voix dans voix-debut.json et voix.json, celles de la première scène dans persos/base.json.
for f in ('dist/voix-debut.json', 'dist/voix.json'):
    if os.path.exists(f):
        clips.update(json.load(open(f, encoding='utf-8')))
if os.path.exists('dist/persos/base.json'):
    clips.update(json.load(open('dist/persos/base.json', encoding='utf-8'))['VOIX'])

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
    g = 'dist/persos/' + os.path.basename(f)
    if not os.path.exists(g) or json.load(open(g, encoding='utf-8')) != json.load(open(f, encoding='utf-8')):
        erreurs.append(f'modèle 3D absent ou différent : {os.path.basename(f)}')

print(f'{len(clips)} phrases dans le jeu, {len(prises)} prises et {len(modeles)} modèles 3D vérifiés')
for e in erreurs:
    print('ERREUR :', e)
sys.exit(bool(erreurs))
