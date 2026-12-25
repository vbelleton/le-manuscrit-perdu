python3 ${1:-ed20.py} && node --check x.js && sed 's/D3.rendu(window.partie/0\&\&D3.rendu(window.partie/' jeu/index.html > jeu/vite.html && python3 - <<'P'
p='/tmp/w/jeu/vite.html';s=open(p).read();i=s.rindex('const three=import(');s=s[:i]+'window.__jeu=c=>eval(c);\n'+s[i:];open(p,'w').write(s)
P
