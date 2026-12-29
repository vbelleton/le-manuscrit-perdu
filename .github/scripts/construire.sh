#!/bin/bash
# Reconstruit le jeu depuis construction/ et prépare le site complet dans dist/.
# Usage, à la racine du dépôt : bash .github/scripts/construire.sh
# Travaille dans un dossier temporaire : l'atelier installé dans /tmp/w n'est jamais touché.
set -euo pipefail
cd "$(dirname "$0")/../.."
W=$(mktemp -d); trap 'rm -rf "$W"' EXIT

cp -a construction/. "$W/"
cp VERSION "$W/"
cp -a peints "$W/"
# Les plus anciennes voix sont rangées dans construction/voix, les scripts les cherchent dans tts/.
cp -a construction/voix/. construction/tts/. "$W/tts/"
mkdir -p "$W/jeu"
cp -a peints "$W/jeu/"
# Les scripts utilisent des chemins absolus : on les fait pointer vers le dossier temporaire.
find "$W" -type f \( -name '*.py' -o -name '*.sh' \) -exec sed -i \
  -e "s#/mnt/project-files/jeu-psaumes/psaumes-lsg1910.json#$W/psaumes-lsg1910.json#g" \
  -e "s#/tmp/w/#$W/#g" {} +

# Les scripts ignorent en silence un dossier de voix ou de modèles vide : on s'arrête avant.
for d in tts/prises tts/st_out tts/ps tts/prieres modeles; do
  n=$( (find "$W/$d" -name "*.json" -o -name "*.mp3" 2>/dev/null || true) | wc -l)
  echo "$d : $n fichiers"
  [ "$n" -gt 0 ] || { echo "ERREUR : construction/$d est vide, le jeu perdrait ses voix ou ses personnages."; exit 1; }
done

(cd "$W" && bash prep.sh ed70.py)
node --check "$W/x.js"

rm -rf dist; mkdir -p dist/peints dist/ps
cp "$W/jeu/index.html" dist/
sed -i 's#<meta name="theme-color"#<link rel="manifest" href="manifest.json"><link rel="apple-touch-icon" href="icone.png"><meta name="apple-mobile-web-app-title" content="Manuscrit perdu">&#' dist/index.html
grep -q 'rel="manifest"' dist/index.html
# La page s'ouvre seule ; personnages (persos/) et voix (voix-debut.json, voix.json) arrivent ensuite.
node construction/alleger.js dist/index.html dist/voix.json
cp psaumes.json manifest.json icone.png VERSION HISTORIQUE.md .nojekyll dist/
cp peints/*.webp dist/peints/
cp ps/*.mp3 dist/ps/
mkdir -p dist/musique; cp musique/*.mp3 dist/musique/
# Jeu hors ligne : le service worker à la racine, et la liste des fichiers à garder quand le jeu est installé.
cp construction/sw.js dist/
(cd dist && ls voix-debut.json voix.json persos/*.json peints/*.webp ps/*.mp3 musique/*.mp3 | sed 's/.*/"&"/' | paste -sd, | sed 's/.*/[&]/' > fichiers.json)
# Outils d'atelier (ticket 167) : ouverts à la main, jamais liés depuis le jeu ni gardés hors ligne.
cp -r outils TEXTES.md dist/ && mkdir -p dist/construction && cp -r construction/textures dist/construction/
echo "Construit : version $(cat VERSION), $(wc -c < dist/index.html) octets"
