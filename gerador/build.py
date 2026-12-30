import os,json,html,shutil,datetime,math,zlib,hashlib,re,urllib.parse as U
from dados import S,ORD,QUEM,QPROD,FAQ,OPC
from lugares import LUG,le,sl
from dados2 import S2,ORD2,QPROD2,FAQ2,CID2
from dados3 import SEG,SEG_ORD,SEG_PROD
from dados4 import TP,KT2,SEGT,TIPON
from dados5 import LOC
from textos import *
S.update(S2); FAQ.update(FAQ2); QPROD.update(QPROD2); ORDA=ORD+ORD2
LUG2=le(CID2,'c')
for x in LUG2: x['s']=sl(x['n']); x['novo']=1
AQUI=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(AQUI)
HOST='uniformes.krates.com.br'; BASE=f'https://{HOST}/'; WA='5511995899456'
HOJE=os.environ.get('HOJE') or (datetime.datetime.now(datetime.timezone.utc)-datetime.timedelta(hours=3)).date().isoformat()
e=html.escape; V='5'
def wa(m): return f'https://wa.me/{WA}?text='+U.quote(m)
def h(t): return int(hashlib.md5(t.encode()).hexdigest()[:12],16)
def ch(slug,salt,L): return L[h(slug+'|'+salt)%len(L)]
def km(a,b): return math.hypot((a[0]-b[0])*110.6,(a[1]-b[1])*101.9)
def corta(t,n=155): return t if len(t)<=n else t[:n].rsplit(' ',1)[0].rstrip(',.:;')+'...'
ZAP='<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.2c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.4-.7-2.8-1.1-4.6-4-4.8-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2.1 1-2.4c.3-.3.6-.3.8-.3h.6c.2 0 .4 0 .6.5l.9 2.1c.1.2.1.4 0 .6l-.4.6-.5.5c-.2.2-.3.4-.1.7.2.4.9 1.4 1.9 2.3 1.3 1.1 2.4 1.5 2.7 1.7.3.1.5.1.7-.1l.9-1.1c.2-.3.4-.2.7-.1l2 1c.3.1.5.2.6.3.1.2.1.8-.1 1.4z"/></svg>'
def bt(url,txt,c='bt'): return f'<a class="{c}" href="{e(url)}" rel="nofollow noopener" target="_blank">{ZAP}{e(txt)}</a>'
def det(q,a,o=False):
    a=re.sub(r'^(Sim|Não)\. (\w)',lambda m:m.group(1)+', '+m.group(2).lower(),a)
    return f'<details{" open" if o else ""}><summary>{e(q)}</summary><p>{e(a)}</p></details>'
PG=[]
GEO=json.load(open(AQUI+'/geo.json')); G0=GEO['guarulhos']
PT=[dict(x,g=GEO[x['s']]) for x in LUG+LUG2]
for x in PT: x['viz']=sorted((y for y in PT if y['s']!=x['s']),key=lambda y:km(x['g'],y['g']))[:8]
def perto(r):
    for a,b in (('os ','dos '),('as ','das '),('o ','do '),('a ','da ')):
        if r.startswith(a): return 'perto '+b+r[len(a):]
    return 'perto de '+r
def em_(x): return f"{x['p']} {x['n']}"
def loc(x): return x['n'] if x['f']=='c' else f"{x['n']}, {'Guarulhos' if x['f']=='g' else 'São Paulo'}"

def page(slug,title,desc,h1a,h1b,sub,prod,msg,corpo,trilha,area=None,dia='2026-12-19',v=None):
    v=v or {}
    url=BASE+(slug+'/' if slug else ''); p=S[prod] if prod else None; b=wa(msg); img=f'/img/{p["img"]}.webp' if p else '/img/polo.webp'
    org={"@type":"Organization","name":"Krates","legalName":"RVC VENDAS LTDA","url":"https://krates.com.br/","telephone":"+55-11-99589-9456","address":{"@type":"PostalAddress","addressLocality":"Guarulhos","addressRegion":"SP","addressCountry":"BR"}}
    ld=[{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":u} for i,(n,u) in enumerate(trilha+[(h1a+(' '+h1b if h1b else ''),url)])]}]
    if p:
        ld.append({"@type":"Service","name":p['nome'],"serviceType":p['nome'],"url":url,"image":BASE.rstrip('/')+img,"description":desc,"areaServed":{"@type":"Place","name":area or 'Guarulhos e Grande São Paulo'},"provider":org})
        ld.append({"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ[prod]]})
    else: ld.append(org)
    foto=f'<div class="ft rv"><div class="bs"><svg class="rg" viewBox="0 0 100 100"><circle cx="50" cy="50" r="47"/></svg><img src="{img}" width="600" height="600" alt="{e(p["nome"] if p else "Uniforme Krates")} com logo bordada" fetchpriority="high"></div><div class="cp c1"><i>✓</i>{e(v.get("c1","Prévia aprovada antes"))}</div><div class="cp c2"><i>{e(v.get("c2",("10",""))[0])}</i>{e(v.get("c2",("","Bordadeira 10 agulhas"))[1])}</div></div>'
    H=f'''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{url}"><meta name="theme-color" content="#E5E4E9">
<meta property="og:type" content="website"><meta property="og:site_name" content="Krates"><meta property="og:locale" content="pt_BR"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE.rstrip('/')+img}">
<link rel="icon" href="/img/icon.png"><link rel="preload" href="/archivo.woff2" as="font" type="font/woff2" crossorigin><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@500;700&display=swap" rel="stylesheet"><link rel="stylesheet" href="/k.css?v={V}"><script>document.documentElement.className='js'</script>
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@graph":ld},ensure_ascii=False).replace("</","<\\/")}</script></head><body>
<div class="bg" aria-hidden="true"></div><canvas class="lat" aria-hidden="true"></canvas>
<nav class="nav"><a class="logo" href="https://krates.com.br/"><img src="/img/k.png" alt="" width="26" height="28">KRATES</a><a class="lk2" href="https://krates.com.br/apresentacao">Apresentação</a>{bt(b,"Orçamento")}</nav>
<main><header class="hero"><div class="w hg"><div><p class="eti rv"><b></b>{e(v.get("eti","Referência em camisetas personalizadas · Guarulhos/SP"))}</p><h1 class="rv"><span>{e(h1a)}</span>{f' <em>{e(h1b)}</em>' if h1b else ''}</h1><p class="sub rv">{e(sub)}</p><p class="tec rv">{v.get("tec","<strong>Bordado, DTF e silk screen (serigrafia)</strong> na mesma fábrica: camiseta, polo, moletom e boné com a sua marca.")} <span>{e(v.get("tecs","Bordado a partir de 3 peças · DTF e silk a partir de 5"))}</span></p><div class="rv">{bt(b,v.get("btn","Pedir orçamento no WhatsApp"),"bt big")}</div><div class="st rv">{"".join(f"<div><b>{e(a)}</b>{e(c)}</div>" for a,c in v.get("st",[("3","peças já é pedido"),("5 dias","úteis para ficar pronto"),("NF","em todo pedido")]))}</div></div>{foto}</div></header>
{corpo}
<section class="fim"><div class="w rv"><h2>{v.get("fimh","Vamos vestir <em>o seu time?</em>")}</h2><p>{e(v.get("fimp","Mande a logo da sua empresa e diga quantas peças. A gente monta a prévia para você ver como fica."))}</p>{bt(b,v.get("fimb","Chamar no WhatsApp"),"bt big")}<p class="ob">Ou veja a <a href="https://krates.com.br/apresentacao">apresentação da Krates</a>.</p></div></section></main>
<footer><div class="w"><a class="logo" href="https://krates.com.br/">KRAT<i>E</i>S</a><p>RVC VENDAS LTDA<br>CNPJ 66.927.529/0001-63</p><p>Fábrica em Guarulhos/SP<br>Envio para todo o Brasil</p><p><a href="/">Todas as páginas</a><br><a href="https://krates.com.br/">Site da Krates</a></p></div></footer>
<div class="fx">{bt(b,v.get("fx","Pedir orçamento no WhatsApp"))}</div><script src="/k.js?v={V}" defer></script></body></html>'''
    d=ROOT+'/'+slug if slug else ROOT; os.makedirs(d,exist_ok=True); open(d+'/index.html','w').write(H); PG.append((url,title,desc,dia))

def pick(prod,msg):
    return '<section class="sec"><div class="w"><div class="pk rv"><h2>Quantas peças <em>você precisa?</em></h2><p>Toque e a conversa já abre com o seu pedido escrito.</p><div class="op">'+''.join(f'<a href="{e(wa(msg+" "+o+"."))}" rel="nofollow noopener" target="_blank">{e(o)}{ZAP}</a>' for o in OPC)+'</div></div></div></section>'
def kwsec(prod,em,H_=0):
    p=S[prod]; k=p['kw']; base=KT2[prod] if (H_%2 and prod in KT2) else p['kt']; t=[x.format(em=em) for x in base]
    return (f'<section class="sec"><div class="w"><div class="rv"><h2>{e(k[0])} <em>{e(em)}</em></h2><p class="sub">{e(t[0])}</p></div><div class="g3">'
      +''.join(f'<div class="cd rv"><h3>{e(k[i])} {e(em)}</h3><p>{e(t[i])}</p></div>' for i in (1,2,3))+'</div></div></section>')
PASSOS=[('Você chama no WhatsApp','Diga a peça, a quantidade e para quando.'),('Manda a logo','Foto ou print serve. A gente prepara a arte.'),('Aprova a prévia','Só produzimos depois do seu ok.'),('Recebe pronto','Em até 5 dias úteis. Retira em Guarulhos ou enviamos.')]
def passos(): return '<section class="sec"><div class="w"><h2 class="rv">Do WhatsApp à <em>peça pronta</em></h2><div class="ps">'+''.join(f'<div class="rv"><i>{i+1}</i><b>{a}</b><p>{t}</p></div>' for i,(a,t) in enumerate(PASSOS))+'</div></div></section>'
CONF='<section class="sec"><div class="w g3"><div class="cd rv"><h3>Sinal e restante na entrega</h3><p>Você paga um sinal para começar e o restante só quando o pedido está pronto.</p></div><div class="cd rv"><h3>Ficou diferente? A gente refaz</h3><p>Se a peça sair diferente da prévia aprovada, refazemos sem custo.</p></div><div class="cd rv"><h3>Empresa formal</h3><p>RVC VENDAS LTDA, CNPJ 66.927.529/0001-63. Nota fiscal em todo pedido.</p></div></div></section>'
def faq(prod,extra=None):
    it=(extra if isinstance(extra,list) else [extra] if extra else [])+FAQ[prod]
    return '<section class="sec"><div class="w mais"><h2 class="rv">Perguntas <em>frequentes</em></h2><div class="rv">'+''.join(det(q,a,i==0) for i,(q,a) in enumerate(it))+'</div></div></section>'
def links(grupos): return ''.join(f'<section class="sec lks"><div class="w rv"><h2>{e(t)}</h2><div class="lk">'+''.join(f'<a href="/{s}/">{e(n)}</a>' for s,n in L)+'</div></div></section>' for t,L in grupos if L)
def prods(em=''):
    return '<section class="sec"><div class="w"><h2 class="rv">Tudo com <em>a sua marca</em></h2><div class="pr">'+''.join(f'<a class="rv" href="/{s}-guarulhos/"><img src="/img/{S[s]["img"]}.webp" width="300" height="300" alt="{e(S[s]["nome"])}" loading="lazy"><b>{e(S[s]["nome"])}</b></a>' for s in ORD)+'</div></div></section>'

# --- fila: lugares mais perto de Guarulhos primeiro (bairros de Guarulhos, depois cidades e SP), um produto por vez
PRI=['cumbica-guarulhos','bonsucesso-guarulhos','centro-guarulhos','pimentas-guarulhos','vila-galvao-guarulhos','taboao-guarulhos','macedo-guarulhos','maia-guarulhos','vila-augusta-guarulhos','sao-joao-guarulhos','cecap-guarulhos','porto-da-igreja-guarulhos','presidente-dutra-guarulhos','aracilia-guarulhos','agua-chata-guarulhos','itapegica-guarulhos','ponte-grande-guarulhos','gopouva-guarulhos','picanco-guarulhos','cocaia-guarulhos']
ORDL=sorted([x for x in PT if not x.get('novo')],key=lambda x:(PRI.index(x['s']) if x['s'] in PRI else 99,km(x['g'],G0)))
FILA=[(x,s) for x in ORDL for s in ORD]
# 24/12/2026: depois da fila antiga, cidades novas com todas as peças e depois as peças novas em todos os lugares
NOVL=sorted([x for x in PT if x.get('novo')],key=lambda x:km(x['g'],G0))
FILA+=[(x,s) for x in NOVL for s in ORDA]+[(x,s) for x in ORDL for s in ORD2]
# 25/12/2026: paginas por segmento (peca + para quem + lugar), lugares mais perto primeiro
TODL=sorted(ORDL+NOVL,key=lambda x:(PRI.index(x['s']) if x['s'] in PRI else 99,km(x['g'],G0)))
FILA+=[(x,s,g) for x in TODL for g in SEG_ORD for s in SEG_PROD]
# 28/12/2026: o que ja foi publicado fica igual; o resto vai de Guarulhos para fora (todas as pecas e segmentos do lugar juntos), moletom por ultimo (verao)
_FEITAS=820
_RANK={x['s']:i for i,x in enumerate(TODL)}
_RUIM={('uniforme-empresa','empresa'),('uniforme-empresa','familia'),('uniforme-empresa','formatura')}
FILA=FILA[:_FEITAS]+sorted([it for it in FILA[_FEITAS:] if not(len(it)==3 and (it[1],it[2]) in _RUIM)],key=lambda it:(it[1]=='moletom-personalizado',_RANK.get(it[0]['s'],9999),len(it)))
RIT=json.load(open(AQUI+'/ritmo.json'))
def agenda():
    d=datetime.date.fromisoformat(RIT[0][0]); hj=datetime.date.fromisoformat(HOJE); n=0; r=[]
    while d<=hj and n<len(FILA):
        q=[v for k,v in RIT if k<=d.isoformat()][-1]
        for it in FILA[n:n+q]: r.append((it,d.isoformat()))
        n+=q; d+=datetime.timedelta(days=1)
    return r
PUB=agenda(); PUBS=[(it,d) for it,d in PUB if len(it)==3]; PUB=[(it,d) for it,d in PUB if len(it)==2]; NO={f"{s}-{x['s']}" for (x,s),_ in PUB}; NOS={f"{s}-para-{g}-{x['s']}" for (x,s,g),_ in PUBS}

for f in os.listdir(ROOT):
    if os.path.isdir(ROOT+'/'+f) and f not in('.git','.github','gerador','img','p'): shutil.rmtree(ROOT+'/'+f)

def mapa(x,viz):
    R=max(km(x['g'],y['g']) for y in viz[:6]) or 1; o=[]; box=[(38,44,62,56)]
    for y in viz[:6]:
        px=50+(y['g'][1]-x['g'][1])*101.9/R*36; py=50-(y['g'][0]-x['g'][0])*110.6/R*36
        w=len(y['n'])*1.9+3; bx=(px,py-3,px+w,py+3)
        if px+w>98: bx=(px-w,py-3,px,py+3)
        if any(bx[0]<c[2] and bx[2]>c[0] and bx[1]<c[3] and bx[3]>c[1] for c in box): continue
        box.append(bx); o.append(f'<span class="{"e" if bx[0]<px else ""}" style="--x:{px:.0f}%;--y:{py:.0f}%">{e(y["n"])}</span>')
    return ''.join(o)
MOD=['Atendemos {em}{sub}. As referências por ali são {ref}. ','Quem está {em}{sub} conhece bem {ref}. ','{N}{sub}: {pref}. ']
ENT={'g':'Como estamos em Guarulhos, você pode retirar na fábrica ou receber no seu endereço.','c':'Você recebe o pedido no seu endereço, ou retira na nossa fábrica em Guarulhos.','s':'Enviamos o pedido até você, ou você retira na nossa fábrica em Guarulhos, perto da Dutra.'}
MODELOS={'camiseta':[('Camiseta algodão','100% algodão, fio 30.1','P ao G3'),('Camiseta malha fria (PV)','67% poliéster e 33% viscose, não amassa','P ao G3'),('Camiseta dry fit','100% poliéster, seca rápido','P ao XG'),('Camiseta oversized','50% algodão e 50% poliéster, modelagem larga','P ao XG'),('Camiseta baby look','100% algodão, modelagem feminina','P ao XG'),('Camiseta manga longa','100% algodão','P ao GG'),('Regata','100% algodão','P ao GG'),('Camiseta infantil','100% algodão','2 a 16 anos')],
'polo':[('Camisa polo piquet','50% algodão e 50% poliéster, masculina','P ao G3'),('Polo baby look','piquet 50% algodão e 50% poliéster, feminina','P ao XG')],
'moletom':[('Moletom careca','50% algodão e 50% poliéster','P ao G3'),('Moletom canguru','com capuz e bolso, 50% algodão e 50% poliéster','P ao G3')],
'bone':[('Boné dad hat','aba curva, algodão, ajuste com fivela','tamanho único'),('Boné trucker','frente estruturada e tela atrás','tamanho único')]}
MODP={'uniforme-empresa':['polo','camiseta','moletom','bone'],'camiseta-personalizada':['camiseta'],'polo-bordada':['polo'],'bone-personalizado':['bone'],'moletom-personalizado':['moletom'],'bordado-de-logo':['polo','camiseta','moletom','bone'],'camiseta-bordada':['camiseta'],'camiseta-para-empresa':['camiseta','polo'],'uniforme-profissional':['polo','camiseta','moletom'],'camiseta-para-evento':['camiseta'],'camiseta-oversized-personalizada':['camiseta'],'uniforme-para-restaurante':['polo','camiseta','bone'],'bone-trucker-personalizado':['bone'],'estamparia-de-camisetas':['camiseta']}
def modelos(prod):
    L=[m for k in MODP.get(prod,[]) for m in MODELOS[k]]
    if not L: return ''
    return ('<section class="sec"><div class="w"><div class="rv"><h2>Modelos e <em>tecidos</em></h2><p class="sub">Todas as peças saem com a sua logo bordada (a partir de 3 peças) ou estampada em DTF ou silk (a partir de 5). Você escolhe a cor e recebe a prévia antes.</p></div><div class="g3">'
      +''.join(f'<div class="cd rv"><h3>{e(n)}</h3><p>{e(t)}. Tamanhos: {e(z)}.</p></div>' for n,t,z in L)+'</div></div></section>')
# ---- 30/12/2026: blocos com variação por página (peça + lugar e segmento) ----
def fm(slug,salt,L,**f): return ch(slug,salt,L).format(**f)
def vhero(slug,f):
    return dict(eti=fm(slug,'eti',ETI,**f),tec=ch(slug,'tec',TEC),tecs=ch(slug,'tecs',TECS),btn=ch(slug,'btn',BTN),
      st=[ch(slug,f'st{i}',STAT[i]) for i in range(3)],c1=ch(slug,'c1',CHIP1),c2=ch(slug,'c2',CHIP2),
      fimh=ch(slug,'fimh',FIMH),fimp=fm(slug,'fimp',FIMP,**f),fimb=ch(slug,'fimb',BTN),fx=fm(slug,'fx',FX,**f))
def pick2(slug,msg,f):
    return (f'<section class="sec"><div class="w"><div class="pk rv"><h2>{ch(slug,"pkh",PKH)}</h2><p>{e(fm(slug,"pkp",PKP,**f))}</p><div class="op">'
      +''.join(f'<a href="{e(wa(msg+" "+o+"."))}" rel="nofollow noopener" target="_blank">{e(o)}{ZAP}</a>' for o in OPC)+'</div></div></div></section>')
def passos2(slug,b,f):
    return (f'<section class="sec"><div class="w"><h2 class="rv">{ch(slug,"psh",PSH)}</h2><div class="ps p5">'
      +''.join(f'<div class="rv"><i>{i+1}</i><b>{e(a)}</b><p>{e(fm(slug,f"ps{i}",L,**f))}</p></div>' for i,(a,L) in enumerate(PS))
      +f'</div><div class="rv cta2">{bt(b,"Começar: mandar a logo no WhatsApp")}</div></div></section>')
def gar2(slug):
    return (f'<section class="sec"><div class="w"><h2 class="rv">{ch(slug,"garh",GARH)}</h2><div class="g3">'
      +''.join(f'<div class="cd rv"><h3>{e(a)}</h3><p>{e(t)}</p></div>' for a,t in (ch(slug,f'gar{i}',G) for i,G in enumerate(GAR)))+'</div></div></section>')
def fotos(slug,prod):
    L=sorted(FOTOS,key=lambda x:h(slug+x[0]))
    L=[x for x in L if x[0]=='bone-jesus']+[x for x in L if x[0]!='bone-jesus'] if 'bone' in prod else [x for x in L if x[0]!='bone-jesus']
    return (f'<section class="sec"><div class="w"><div class="rv"><h2>{ch(slug,"fth",FTH)}</h2><p class="sub">{e(ch(slug,"ftp",FTP))}</p></div><div class="fo">'
      +''.join(f'<figure class="rv"><img src="/img/site/{n}.jpg" width="800" height="1000" alt="{e(a)}" loading="lazy"><figcaption>{e(a)}</figcaption></figure>' for n,a in L[:3])+'</div></div></section>')
def prods2(slug,f):
    hd=ch(slug,'prh',['Tudo com <em>a sua marca</em>','Outras peças <em>com a sua logo</em>','Monte o kit <em>da equipe</em>','Também fazemos <em>'+e(f['em'])+'</em>'])
    return '<section class="sec"><div class="w"><h2 class="rv">'+hd+'</h2><div class="pr">'+''.join(f'<a class="rv" href="/{s}-guarulhos/"><img src="/img/{S[s]["img"]}.webp" width="300" height="300" alt="{e(S[s]["nome"])}" loading="lazy"><b>{e(S[s]["nome"])}</b></a>' for s in ORD)+'</div></div></section>'
def kwsec2(prod,em,slug):
    p=S[prod]; k=p['kw']; pools=[p['kt']]+([KT2[prod]] if prod in KT2 else [])
    t=[ch(slug,f'kt{i}',pools)[i].format(em=em) for i in range(4)]
    ids=sorted((1,2,3),key=lambda i:h(slug+'kc'+str(i)))
    return (f'<section class="sec"><div class="w"><div class="rv"><h2>{e(k[0])} <em>{e(em)}</em></h2><p class="sub">{e(t[0])}</p></div><div class="g3">'
      +''.join(f'<div class="cd rv"><h3>{e(k[i])} {e(em)}</h3><p>{e(t[i])}</p></div>' for i in ids)+'</div></div></section>')
def mods(slug,prod,f):
    L=sorted([m for k in MODP.get(prod,[]) for m in MODELOS[k]],key=lambda m:h(slug+m[0]))[:3]
    if not L or (len(L)<3 and h(slug+'md')%2): return ''
    hd=ch(slug,'mdh',['Modelos e <em>tecidos</em>','Qual peça <em>escolher</em>','Tecidos <em>que a gente usa</em>'])
    sb=fm(slug,'mds',['Você escolhe a cor e recebe a prévia antes. Alguns dos modelos mais pedidos:','A logo vai bordada (a partir de 3 peças) ou em DTF (a partir de 5). Veja alguns modelos:',
        'Para {em}, estes são modelos que costumam sair bastante:','Cada tecido tem um uso. Alguns modelos que a gente trabalha:'],**f)
    return (f'<section class="sec"><div class="w"><div class="rv"><h2>{hd}</h2><p class="sub">{e(sb)}</p></div><div class="g3">'
      +''.join(f'<div class="cd rv"><h3>{e(n)}</h3><p>{e(t)}, tamanhos {e(z)}.</p></div>' for n,t,z in L)+'</div></div></section>')
_FQK={0:'mínim',1:'tempo',2:'nota',3:'pagamento',4:'formato',5:'nome'}
def faq2(slug,prod,f,extra=()):
    loc=sorted(range(len(FQL)),key=lambda i:h(slug+'fl'+str(i)))[:2]
    it=[(FQL[i][0].format(**f),fm(slug,f'fla{i}',FQL[i][1],**f)) for i in loc]+list(extra)
    pq=sorted(FAQ[prod],key=lambda q:h(slug+q[0]))[:2]; it+=pq
    gs=[i for i in sorted(range(len(FQG)),key=lambda i:h(slug+'fg'+str(i))) if not any(_FQK[i] in q.lower() for q,_ in it)][:1]
    it+=[(FQG[i][0],ch(slug,f'fga{i}',FQG[i][1])) for i in gs]
    it=sorted(it,key=lambda q:h(slug+'o'+q[0]))
    return '<section class="sec"><div class="w mais"><h2 class="rv">'+ch(slug,'fqh',['Perguntas <em>frequentes</em>','Dúvidas <em>comuns</em>','Antes de <em>pedir</em>'])+'</h2><div class="rv">'+''.join(det(q,a,i==0) for i,(q,a) in enumerate(it))+'</div></div></section>',it
def ordem(slug,L): return ''.join(x for _,x in sorted(L,key=lambda t:h(slug+t[0])))
def kmv(a,b): return f'{max(1,round(km(a,b)))} km'

for (x,prod),dia in PUB:
    p=S[prod]; slug=f"{prod}-{x['s']}"; H_=h(slug); em=em_(x); N=x['n']
    sub={'c':'','g':', em Guarulhos','s':f", {'no' if x['z']=='Centro' else 'na Zona'} {x['z']} de São Paulo"}[x['f']]
    cid={'c':N,'g':'Guarulhos','s':'São Paulo'}[x['f']]
    lc=LOC.get(x['s'],''); viz=x['viz']
    dk=km(x['g'],G0); dt=('fica no centro de Guarulhos' if dk<1.5 else f'fica a cerca de {dk:.0f} km do centro de Guarulhos')
    f=dict(N=N,em=em,nome=p['nome'],nomel=p['nome'].lower(),cid=cid,dt=dt,v1=viz[0]['n'],v2=viz[1]['n'])
    msg=f"{p['msg']}. Estou {em}{'' if x['f']=='c' else ', Guarulhos' if x['f']=='g' else ', São Paulo'}."; b=wa(msg)
    tp=TP.get(prod,{}).get(x['t'],QUEM[x['t']]); sg=[SEG[g][0] for g in SEGT[x['t']]]
    sg=sorted(sg,key=lambda q:h(slug+q)); sgt=', '.join(sg[:-1])+' e '+sg[-1]
    vk=', '.join(f"{y['n']} ({kmv(x['g'],y['g'])})" for y in viz[:3])
    h2l=ch(slug,'lh',[f'{e(p["nome"])} {e(em)}: <em>o que mais sai por aqui</em>',f'Quem pede {e(p["nome"].lower())} <em>{e(em)}</em>',f'{e(N)} <em>e a sua equipe</em>',f'O que se pede <em>{e(em)}</em>'])
    m1=ch(slug,'l1',[f'Por aqui, quem mais pede peças com a logo são {sgt}.',f'Os pedidos que mais aparecem por aqui vêm de {sgt}.',f'Na região, {sgt} estão entre quem mais uniformiza a equipe.'])
    m2=ch(slug,'l2',[f'Para quem trabalha {perto(x["ref"])}, dá para combinar tudo pelo WhatsApp sem sair do lugar.',f'Se a sua empresa fica {perto(x["ref"])}, mande a logo e a quantidade que a gente responde com a prévia.',f'Atendemos {em} e os vizinhos {viz[0]["n"]} e {viz[1]["n"]}, com o mesmo prazo e as mesmas condições.',''])
    loc_=(f'<section class="sec"><div class="w rv"><h2>{h2l}</h2>'+(f'<p>{e(lc)}</p>' if lc else '')+f'<p>{e(tp)}</p><p>{e(N)} é {e(TIPON[x["t"]])} e {e(dt)}.</p><p class="mut">{e(m1)} {e(m2)}</p></div></section>')
    txt=MOD[H_%3].format(em=em,sub=sub,ref=x['ref'],N=N,pref=perto(x['ref']))
    vz=ch(slug,'vz',[f'Também atendemos {", ".join(y["n"] for y in viz[:4])} e {viz[4]["n"]}.',f'Vizinhos com o mesmo prazo: {vk}.',f'Perto de {N}: {vk}, com as mesmas condições.',f'Quem está {em} pode retirar na nossa fábrica em Guarulhos ou receber no endereço, assim como {viz[0]["n"]} e {viz[1]["n"]}.'])
    zo=f'<section class="sec"><div class="w zo rv"><div><h2>{e(p["nome"])} <em>{e(em)}</em></h2><p>{e(txt)}</p><p class="mut">{e(vz)}</p></div><div class="mp"><b>{e(N)}</b>'+mapa(x,viz)+'</div></div></section>'
    fqx=[(f'O que mais pedem de {p["nome"].lower()} {em}?',tp.split('. ')[0].rstrip('.')+'.')] if h(slug+'fx')%2 else []
    fq,_=faq2(slug,prod,f,fqx)
    corpo=pick2(slug,msg,f)+ordem(slug,[('a',loc_),('b',kwsec2(prod,em,slug)),('c',zo),('d',mods(slug,prod,f))])
    corpo+=ordem(slug,[('p',passos2(slug,b,f)),('f',fotos(slug,prod))])+gar2(slug)+fq+prods2(slug,f)
    per=[(f"{prod}-{y['s']}",y['n']) for y in viz if f"{prod}-{y['s']}" in NO]
    out=[(f"{s}-{x['s']}",S[s]['nome']) for s in ORDA if s!=prod and f"{s}-{x['s']}" in NO]
    corpo+=links([(f'{p["nome"]} perto de você',per+[(f'{prod}-guarulhos','Guarulhos')]),(f'Outras peças {em}',out)])
    t=f"{p['kw'][0].replace(' perto de mim','')} {em}{'' if x['f']=='c' else ', Guarulhos' if x['f']=='g' else ', SP'} | Krates"
    d_=corta(f"{p['nome']} {em}{sub} com a logo da sua empresa. A partir de 3 peças, prévia antes, nota fiscal e pronto em até 5 dias úteis. Chame a Krates no WhatsApp.")
    page(slug,t,d_,p['nome'],em,fm(slug,'hsub',HSUB,**f),prod,msg,corpo,[('Krates',BASE),(p['nome']+' em Guarulhos',BASE+prod+'-guarulhos/')],loc(x),dia,vhero(slug,f))

for (x,prod,g),dia in PUBS:
    p=S[prod]; sg=SEG[g]; slug=f"{prod}-para-{g}-{x['s']}"; H_=h(slug); em=em_(x); N=x['n']
    sub={'c':'','g':', em Guarulhos','s':f", {'no' if x['z']=='Centro' else 'na Zona'} {x['z']} de São Paulo"}[x['f']]
    cid={'c':N,'g':'Guarulhos','s':'São Paulo'}[x['f']]; viz=x['viz']
    dk=km(x['g'],G0); dt=('fica no centro de Guarulhos' if dk<1.5 else f'fica a cerca de {dk:.0f} km do centro de Guarulhos')
    f=dict(N=N,em=em,nome=p['nome']+' '+sg[1],nomel=(p['nome']+' '+sg[1]).lower(),cid=cid,dt=dt,v1=viz[0]['n'],v2=viz[1]['n'])
    msg=f"{p['msg']} {sg[1]}. Estou {em}{'' if x['f']=='c' else ', Guarulhos' if x['f']=='g' else ', São Paulo'}."; b=wa(msg)
    ab=['{nome} {para} {em}{sub}: {ben}.','Para {segp} {em}{sub}, a Krates faz {nomel} com a logo bordada: {ben}.','{nome} {para}, feito na nossa fábrica em Guarulhos, para quem está {em}{sub}. Na prática, {ben}.'][H_%3]
    t1=ab.format(nome=p['nome'],nomel=p['nome'].lower(),para=sg[1],em=em,sub=sub,ben=sg[2],segp=sg[0])
    lc=LOC.get(x['s'],'')
    txt=MOD[(H_//3)%3].format(em=em,sub=sub,ref=x['ref'],N=N,pref=perto(x['ref']))
    vk=', '.join(f"{y['n']} ({kmv(x['g'],y['g'])})" for y in viz[:3])
    vz=ch(slug,'vz',[f'Também atendemos {", ".join(y["n"] for y in viz[:4])} e {viz[4]["n"]}.',f'Vizinhos com o mesmo prazo: {vk}.',f'Perto de {N}: {vk}, com as mesmas condições.',f'{N} {dt}: dá para retirar na fábrica ou receber no endereço.'])
    zo=f'<section class="sec"><div class="w zo rv"><div><h2>{e(p["nome"])} <em>{e(sg[1])}</em></h2><p>{e(t1)}</p><p>{e(txt)}</p>'+(f'<p>{e(lc)}</p>' if lc else '')+f'<p class="mut">{e(vz)}</p></div><div class="mp"><b>{e(N)}</b>'+mapa(x,viz)+'</div></div></section>'
    fq,_=faq2(slug,prod,f,[(sg[3],sg[4])])
    corpo=pick2(slug,msg,f)+zo+ordem(slug,[('b',kwsec2(prod,em,slug)),('d',mods(slug,prod,f))])
    corpo+=ordem(slug,[('p',passos2(slug,b,f)),('f',fotos(slug,prod))])+gar2(slug)+fq+prods2(slug,f)
    per=[(f"{prod}-para-{g}-{y['s']}",y['n']) for y in viz if f"{prod}-para-{g}-{y['s']}" in NOS]
    out=[(f"{prod}-para-{g2}-{x['s']}",p['nome']+' '+SEG[g2][1]) for g2 in SEG_ORD if g2!=g and f"{prod}-para-{g2}-{x['s']}" in NOS][:10]
    base=[(f"{prod}-{x['s']}",p['nome']+' '+em)] if f"{prod}-{x['s']}" in NO else []
    corpo+=links([(f'{p["nome"]} {sg[1]} perto de você',per),(f'Outros segmentos {em}',base+out)])
    t=f"{p['nome']} {sg[1]} {em}{'' if x['f']=='c' else ', Guarulhos' if x['f']=='g' else ', SP'} | Krates"
    d_=corta(f"{p['nome']} {sg[1]} {em}{sub}: {sg[2]}. A partir de 3 peças, prévia antes, nota fiscal e pronto em até 5 dias úteis. Chame no WhatsApp.")
    page(slug,t,d_,p['nome']+' '+sg[1],em,fm(slug,'hsub',HSUB,**f),prod,msg,corpo,[('Krates',BASE),(p['nome']+' em Guarulhos',BASE+prod+'-guarulhos/')],loc(x),dia,vhero(slug,f))

for prod in ORDA:
    p=S[prod]; msg=f"{p['msg']}. Estou em Guarulhos."
    bz=[(f"{prod}-{x['s']}",x['n']) for (x,s),_ in PUB if s==prod and x['f']=='g']
    bc=[(f"{prod}-{x['s']}",x['n']) for (x,s),_ in PUB if s==prod and x['f']=='c']
    bs=[(f"{prod}-{x['s']}",x['n']) for (x,s),_ in PUB if s==prod and x['f']=='s']
    corpo=pick(prod,msg)+kwsec(prod,'em Guarulhos')+modelos(prod)+CONF+passos()+prods()+faq(prod)
    corpo+=links([(f'{p["nome"]} por bairro de Guarulhos',bz),(f'{p["nome"]} em outras cidades',bc),(f'{p["nome"]} em São Paulo',bs),('Outras peças',[(f'{s}-guarulhos',S[s]['nome']+' em Guarulhos') for s in ORDA if s!=prod])])
    page(f'{prod}-guarulhos',f"{p['kw'][0].replace(' perto de mim','')} em Guarulhos: a partir de 3 peças | Krates",corta(f"{p['nome']} em Guarulhos com a logo da sua empresa, feito na nossa fábrica. A partir de 3 peças, com prévia antes e nota fiscal. Peça no WhatsApp."),p['nome'],'em Guarulhos',p['sub'],prod,msg,corpo,[('Krates',BASE)],'Guarulhos')

corpo=prods()+CONF+passos()+links([(S[s]['nome'],[(f'{s}-guarulhos','Guarulhos')]+[(f"{s}-{x['s']}",x['n']) for (x,q),_ in PUB if q==s][:40]) for s in ORDA])
page('','Uniformes bordados para empresas em Guarulhos | Krates','Krates: fábrica de uniformes em Guarulhos. Polo, camiseta, moletom e boné com a logo da sua empresa, a partir de 3 peças, com nota fiscal.','Uniformes bordados','para empresas','Polo, camiseta, moletom e boné com a logo da sua empresa. A partir de 3 peças, com prévia aprovada antes e nota fiscal.',None,'Olá, Krates! Quero orçamento de uniforme para a minha empresa.',corpo,[])

for f in('archivo.woff2','k.css','k.js'): shutil.copy(AQUI+'/'+f,ROOT+'/'+f)
open(ROOT+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{u}</loc><lastmod>{max(d,"2026-12-26")}</lastmod></url>\n' for u,_,_,d in PG)+'</urlset>\n')
open(ROOT+'/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
open(ROOT+'/CNAME','w').write(HOST+'\n')
k=open(AQUI+'/indexnow.txt').read().strip(); open(ROOT+f'/{k}.txt','w').write(k)
assert len({p[0] for p in PG})==len(PG)==len({p[1] for p in PG}),'repetido'
NOVAS=[p[0] for p in PG if p[3]==HOJE]; json.dump(NOVAS,open(AQUI+'/novas.json','w'))
print(len(PG),'paginas,',len(NOVAS),'novas hoje, faltam',len(FILA)-len(PUB)-len(PUBS),'de',len(FILA))
