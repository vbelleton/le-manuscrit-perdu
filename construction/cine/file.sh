# file de dessins : lit les travaux dans q/*.json, dans l'ordre, et les dessine un par un (gen2 et enc2 marchent aussi sans calcul bf16)
cd /tmp/flux; mkdir -p q; PY=/tmp/fx/bin/python; export REF=${REF:-.6}
while true; do f=$(ls q/*.json 2>/dev/null | head -1); [ -z "$f" ] && { sleep 5; continue; }; mv $f encours.json; $PY enc2.py encours.json >> file.log 2>&1; $PY gen2.py encours.json >> file.log 2>&1; mv encours.json faits_$(basename $f); done
