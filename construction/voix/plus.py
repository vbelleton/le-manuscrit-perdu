import re
src=open('voix.py').read();i=src.index("L=[('n',t)");j=src.index('def dire');src=src[:i]+"L=[('n','Du premier coup !')]\n"+src[j:].replace("'clips.json'","'plus.json'").replace("out/","out/plus")
exec(src)
