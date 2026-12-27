#!/bin/bash
set -euo pipefail
rm -rf /tmp/w dist
cp -a construction /tmp/w
mkdir -p /tmp/w/jeu/peints dist/peints dist/ps
cp peints/*.webp /tmp/w/jeu/peints/ 2>/dev/null || true
(cd /tmp/w && bash prep.sh ed70.py)
cp /tmp/w/jeu/index.html dist/index.html
cp psaumes.json manifest.json icone.png dist/
cp peints/*.webp dist/peints/ 2>/dev/null || true
cp ps/*.mp3 dist/ps/ 2>/dev/null || true
sed -i 's#<meta name="theme-color"#<link rel="manifest" href="manifest.json"><link rel="apple-touch-icon" href="icone.png"><meta name="apple-mobile-web-app-title" content="Manuscrit perdu">&#' dist/index.html
test -s dist/index.html
node --check /tmp/w/x.js
echo "Construit : $(wc -c < dist/index.html) octets"
