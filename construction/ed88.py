# ---- 1.8.0 : les phrases ralenties ou remises au même volume (egalise.py)
import hashlib,os
if os.path.exists('/tmp/w/egal.json'):
    E_=json.load(open('/tmp/w/egal.json'));i=s.index('id="clips"');i=s.index('>',i)+1;j=s.index('</script>',i);C=json.loads(s[i:j]);n=0
    for k,b in C.items():
        h=hashlib.md5(b.encode()).hexdigest()
        if h in E_:C[k]=E_[h];n+=1
    print('égalisées',n);s=s[:i]+json.dumps(C,ensure_ascii=False)+s[j:]
