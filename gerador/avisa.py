# avisa os buscadores que aceitam IndexNow (Bing e parceiros) sobre as paginas novas do dia
import json,os,urllib.request as R
d=os.path.dirname(os.path.abspath(__file__)); u=json.load(open(d+'/novas.json')); k=open(d+'/indexnow.txt').read().strip()
if u:
    b=json.dumps({"host":"uniformes.krates.com.br","key":k,"keyLocation":f"https://uniformes.krates.com.br/{k}.txt","urlList":u[:9000]}).encode()
    print(len(u),R.urlopen(R.Request('https://api.indexnow.org/indexnow',b,{'Content-Type':'application/json; charset=utf-8'}),timeout=30).status)
