# Contrôle de qualité, sans que personne ait à désigner les phrases :
#   bash qualite.sh          note toutes les voix et relit tous les textes
#   bash qualite.sh refaire  refait en plus les voix les moins bonnes, garde seulement les progrès, puis reconstruit le jeu
set -e; PY=/tmp/qw/bin/python; cd /tmp/w; node juge_textes.js 20
cd tts; FILS=4 TOP=${TOP:-25} $PY juge.py 2>/dev/null
if [ "$1" = refaire ]; then $PY refaire.py ${SEUIL:-1.3} 2>/dev/null; cd /tmp/w; bash prep.sh ed70.py > b.log 2>&1; $PY controle.py > /dev/null; python3 egalise.py | tail -1; bash prep.sh ed70.py > b.log 2>&1; cd /tmp/lv/tout; python3 pistes.py 1 | tail -1; cp pistes.json /tmp/w/; cd /tmp/w; bash prep.sh ed70.py > b.log 2>&1; fi
