# les personnages de la Bible : modèles peints
for _k,_v in(('david',"#c8452f"),('daniel',"#2f6fc0"),('ruth',"#4a86c9"),('moise',"#efe2c0"),('anne',"#8a4fa3"),('salomon',"#3b3aa8"),('asaph',"#2f9a7a")):
    import re as _re
    _m=_re.search(r"\{k:'%s',nom:[^\n]*?q:\{v:'%s',"%(_k,_v),s);assert _m,_k
    s=s[:_m.end()-len("v:'%s',"%_v)]+"peint:'%s',"%_k+s[_m.end()-len("v:'%s',"%_v):]
