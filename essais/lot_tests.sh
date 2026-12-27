cd /tmp/w
echo "jeru
desert 0
desert 4
desert 5
mer 0
ciel 0
beth 0
fosse 0
vallee 0
jericho 0
temple 0
pains 0
fins jerusalem desert grotte
fins mer ciel bethesda
fins fosse vallee jericho
fins temple pains
lex
sup
menu
sauve
cont
souffle
nuit
dbl
manette
infos
seule
suite
reve
intro
nue" | xargs -P 4 -I{} bash -c 'set -- {}; n=/tmp/t/$(echo {}|tr " " _).log; timeout 280 node p_$1.js "${@:2}" > $n 2>&1; echo "code $?" >> $n'
echo FINI > /tmp/t/fini
