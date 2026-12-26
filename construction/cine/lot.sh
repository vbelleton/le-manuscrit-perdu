# lot.sh nom:ref ... : détoure, recale, cuit, planche de contrôle
cd /tmp/lv; for a in "$@"; do n=${a%:*}; [ -f /tmp/flux/d/${n}_1.png ] || timeout 110 bash /tmp/flux/taille.sh - ${n}_1 >/dev/null 2>&1; done
N=""; for a in "$@"; do N="$N ${a%:*}"; done
/tmp/fx/bin/python recale.py "$@"
for a in "$@"; do n=${a%:*}; r=${a#*:}; case $n in heros*|heroine*) /tmp/fx/bin/python teinte.py $n $r;; esac; done
/tmp/fx/bin/python cuit.py $N | cut -c1-90; /tmp/fx/bin/python essai.py $N
