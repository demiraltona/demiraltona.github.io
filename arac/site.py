import json,re,os,html,shutil,subprocess,collections
Y=[w for w in json.load(open('Y.json')) if not w['taslak']];K=json.load(open('K.json'));e=html.escape
n1990=sorted([w for w in Y if w['yy']==1990],key=lambda w:(w['t'][1] or 0,w['t'][2]))
Y=[w for w in Y if w['yy']<1990]+n1990+[w for w in Y if w['yy']>1990]
AY='Ocak Şubat Mart Nisan Mayıs Haziran Temmuz Ağustos Eylül Ekim Kasım Aralık'.split()
URL='https://demiraltona.github.io';REPO='https://github.com/demiraltona/demiraltona.github.io'
O='depo/docs';shutil.rmtree(O,ignore_errors=True);os.makedirs(O+'/v')
NM='node_modules/@fontsource-variable/'
for p in ('serif-4-latin-ext-standard-normal','serif-4-latin-standard-normal','serif-4-latin-ext-standard-italic','serif-4-latin-standard-italic'): shutil.copy(f'{NM}source-serif-4/files/source-{p}.woff2',O+'/v/')
for p in ('sans-3-latin-ext-wght-normal','sans-3-latin-wght-normal'): shutil.copy(f'{NM}source-sans-3/files/source-{p}.woff2',O+'/v/')
subprocess.run(['convert','dk1.png','-trim','+repage','-resize','x520',O+'/v/don-kisot.png'],check=True)
open(O+'/.nojekyll','w').close()
for w in Y:
  if w['yayin']=='2000’de Yeni Gündem' and w['yy']!=2000: w['yayin']=None
def slug(s):
  s=s.replace('İ','i').replace('I','ı').lower()
  for a,b in zip('çğıöşüâîûéèëáàäß','cgiosuaiueeeaaas'): s=s.replace(a,b)
  return re.sub(r'[^a-z0-9]+','-',s).strip('-')[:70].strip('-')
R1='U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2212'
R2='U+0100-0130,U+0132-0151,U+0154-02BA,U+1E00-1EFF,U+20A0-20AB,U+20AD-20CF'
ff=lambda fam,file,st,rng:f"@font-face{{font-family:'{fam}';src:url({file}.woff2) format('woff2');font-style:{st};font-weight:200 900;font-display:swap;unicode-range:{rng}}}\n"
css=ff('Okuma','source-serif-4-latin-standard-normal','normal',R1)+ff('Okuma','source-serif-4-latin-ext-standard-normal','normal',R2)+ff('Okuma','source-serif-4-latin-standard-italic','italic',R1)+ff('Okuma','source-serif-4-latin-ext-standard-italic','italic',R2)+ff('Arayuz','source-sans-3-latin-wght-normal','normal',R1)+ff('Arayuz','source-sans-3-latin-ext-wght-normal','normal',R2)+open('stil_ek.css').read()
open(O+'/v/stil.css','w').write(css)
shutil.copy('harf.js',O+'/v/harf.js')
NAV=[('Yazılar','yillar/'),('Yayın yerleri','yayinlar/'),('Kitaplar','kitaplar/'),('Hakkında','hakkinda/'),('Ara','ara/')]
sayfalar=[]
def yaz(yol,baslik,ic,aktif=None,tan='',ek='',tam=None):
  k='../'*yol.count('/')
  nav=''.join(f'<a href="{k}{u}"'+(' aria-current="page"' if a==aktif else '')+f'>{a}</a>' for a,u in NAV)
  p=O+'/'+yol+'index.html';os.makedirs(os.path.dirname(p),exist_ok=True)
  open(p,'w',encoding='utf-8').write(f'''<!DOCTYPE html>
<html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(tam or baslik+' – Demir Küçükaydın')}</title><meta name="description" content="{e(tan[:300],True)}"><link rel="canonical" href="{URL}/{yol}">
<meta property="og:title" content="{e(baslik,True)}"><meta property="og:description" content="{e(tan[:300],True)}"><meta property="og:image" content="{URL}/v/don-kisot.png">
<link rel="icon" href="{k}v/don-kisot.png"><link rel="stylesheet" href="{k}v/stil.css"><script src="{k}v/harf.js" defer></script>{ek.replace('@@',k)}</head>
<body><header class="ust"><div><a class="ad" href="{k or './'}">Demir Küçükaydın</a>{nav}<span class="harf"><button data-harf="-1" aria-label="Harfleri küçült">A−</button><button data-harf="1" aria-label="Harfleri büyüt">A+</button></span></div></header>
<main>{ic.replace('@@',k)}</main>
<footer class="alt"><div>Bütün yazılar kamu malıdır (CC0): izin almadan okuyabilir, kopyalayabilir, çevirebilir, paylaşabilirsiniz.<br>
<a href="https://demirden-kapilar.blogspot.com/">Demirden Kapılar bloğu</a> · <a href="https://zenodo.org/communities/demir-kucukaydin">Zenodo arşivi</a> · <a href="{REPO}">Bütün metinler (GitHub)</a></div></footer></body></html>''')
  sayfalar.append(yol)
YL=collections.OrderedDict()
for w in Y: YL.setdefault(w['yy'],[]).append(w)
yol=lambda w:f"yazi/{w['yy']}/{w['slug']}/"
def kisa(w,yil=False):
  y,a,g=w['t'];return (((f'{g} ' if g else '')+AY[a-1] if a else '')+(f' {y}' if yil else '')).strip()
def satir(w,yil=False):
  alt=w['yayin'] or ''
  if w['taslak']: alt=(alt+' · ' if alt else '')+'taslak'
  return f'<li><time datetime="{w["iso"]}">{kisa(w,yil)}</time><a href="@@{yol(w)}">{e(w["baslik"])}</a>'+(f'<small>{e(alt)}</small>' if alt else '')+'</li>'
liste=lambda ws,yil=False:'<ul class="liste">'+''.join(satir(w,yil) for w in ws)+'</ul>'
duz=lambda h:html.unescape(re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',h))).strip()
B={}
for d,k in K.items():
  a=k['z'].get('ana_doi_butun_surumler') or k['z'].get('doi');v=[int(x) for x in str(k['surum']).split('.')]
  if a not in B or v>B[a][0]: B[a]=(v,k)
B=[k for v,k in B.values()]
for i,w in enumerate(Y):
  ck=K[w['cilt']];kk=e(w['kaynak'])
  if kk==w['tarih']: kk=''
  elif kk.startswith(w['tarih']+' — '): kk=kk[len(w['tarih'])+3:]
  for d in w['derleme']:
    m=[k for k in B if k['baslik']==d]
    if m: kk=kk.replace('«'+e(d)+'»',f'«<a href="https://doi.org/{m[0]["z"]["doi"]}">{e(d)}</a>»')
  g='<nav class="gec" aria-label="Önceki ve sonraki yazı">'
  for j,ad in ((i-1,'Önceki yazı'),(i+1,'Sonraki yazı')):
    g+=f'<a href="@@{yol(Y[j])}"><span>{ad} · {Y[j]["tarih"]}</span>{e(Y[j]["baslik"])}</a>' if 0<=j<len(Y) else '<span></span>'
  ic=f'''<article class="dar" data-pagefind-body><h1 data-pagefind-meta="title">{e(w['baslik'])}</h1><div class="kunye"><p class="t"><time datetime="{w['iso']}" data-pagefind-meta="tarih">{w['tarih']}</time></p><p data-pagefind-ignore>{kk}</p></div>
<div class="yazi">{w['html']}</div>
<div class="kunye" data-pagefind-ignore><p>Bu metnin alındığı kitap: <a href="https://doi.org/{ck['z']['doi']}">{e(ck['baslik'])}</a></p><p><a href="@@yil/{w['yy']}/">{w['yy']} yılının bütün yazıları</a></p></div></article><div class="dar">{g}</nav></div>'''
  yaz(yol(w),w['baslik'],ic,'Yazılar',f"{w['tarih']}. "+duz(w['html'][:1500]))
ys=list(YL)
for n,y in enumerate(ys):
  ws=YL[y];ic=f'<div class="dar"><h1>{y}</h1><p class="kunye">{len(ws)} yazı</p>';gr=[]
  for w in ws:
    a=w['t'][1] or (w['ay'] if w['yil']==y else 0)
    if not gr or gr[-1][0]!=a: gr.append((a,[]))
    gr[-1][1].append(w)
  if len(gr)>14 or len(ws)<8: ic+=liste(ws)
  else:
    for a,x in gr: ic+=f'<h2>{AY[a-1] if a else "Ayı belli olmayanlar"}</h2>'+liste(x)
  ic+='<nav class="gec">'+(f'<a href="@@yil/{ys[n-1]}/"><span>Önceki yıl</span>{ys[n-1]}</a>' if n else '<span></span>')+(f'<a href="@@yil/{ys[n+1]}/"><span>Sonraki yıl</span>{ys[n+1]}</a>' if n+1<len(ys) else '<span></span>')+'</nav></div>'
  yaz(f'yil/{y}/',f'{y} yılının yazıları',ic,'Yazılar',f'Demir Küçükaydın’ın {y} yılında yazdığı {len(ws)} yazı.')
mx=max(map(len,YL.values()));a0,a1=ys[0],ys[-1]
ser='<div class="ser">'+''.join(f'<a href="@@yil/{y}/" title="{y}: {len(YL[y])} yazı" aria-label="{y}, {len(YL[y])} yazı"><i style="height:{max(2,100*len(YL[y])/mx):.0f}%"></i></a>' if y in YL else '<a class="bos" aria-hidden="true"><i></i></a>' for y in range(a0,a1+1))+f'</div><div class="on">'+''.join(f'<span style="left:{100*(y-a0+.5)/(a1-a0+1):.2f}%">{y}</span>' for y in (1970,1980,1990,2000,2010,2020))+'</div>'
yl='<ul class="yillar">'+''.join(f'<li><a href="@@yil/{y}/">{y}<span>{len(YL[y])}</span></a></li>' for y in ys)+'</ul>'
bn=lambda n:f'{n:,}'.replace(',','.')
yaz('yillar/','Yıllara göre yazılar',f'<h1>Yıllara göre yazılar</h1><p>{a0}’ten bugüne {bn(len(Y))} yazı, yazıldıkları sırayla.</p>{ser}{yl}','Yazılar','Bütün yazılar, yıllara göre.')
YY=collections.defaultdict(list)
for w in Y:
  if w['yayin']: YY[w['yayin']].append(w)
ic='<div class="dar"><h1>Yayın yerleri</h1><p>Yazıların ilk yayımlandığı gazete, dergi, forum ve siteler, en eskiden yeniye.</p><ul class="liste">'
for o,ws in sorted(YY.items(),key=lambda x:x[1][0]['iso']):
  s=slug(o);r=f"{ws[0]['yy']}–{ws[-1]['yy']}" if ws[0]['yy']!=ws[-1]['yy'] else str(ws[0]['yy'])
  ic+=f'<li><time>{r}</time><a href="@@yayin/{s}/">{e(o)}</a><small>{len(ws)} yazı</small></li>'
  yaz(f'yayin/{s}/',o,f'<div class="dar"><h1>{e(o)}</h1><p class="kunye">{len(ws)} yazı, {r}</p>{liste(ws,True)}</div>','Yayın yerleri',f'{o}: {len(ws)} yazı.')
kal=sum(not w['yayin'] for w in Y)
ic+=f'</ul><p class="kunye" style="margin-top:1.5rem">Kalan {bn(kal)} yazı yazarın kendi dosyalarından alındı ya da ilk yayın yeri belirtilmemiş. Onlara <a href="@@yillar/">yıllardan</a> ulaşabilirsiniz.</p></div>'
yaz('yayinlar/','Yayın yerleri',ic,'Yayın yerleri','Yazıların ilk yayımlandığı yerler.')
G=collections.defaultdict(list)
for k in B: G[k.get('seri') or 'Öteki kitaplar'].append(k)
SR=['Marksizmin Yeniden İnşası','Kitaplar','Konulara Göre Yazılar','Yıllara Göre Yazılar','Yayınlara Göre Yazılar','Öteki kitaplar','Makaleler','Belgeler','Yayınlara Göre Yazılar · Belge Baskısı']
SR+=[s for s in G if s not in SR]
dg=lambda s:[x.zfill(6) if x.isdigit() else slug(x) for x in re.split(r'(\d+)',s)]
ic=f'<div class="dar"><h1>Kitaplar</h1><p>{len(B)} kitap. Hepsini Zenodo’dan karşılıksız indirebilirsiniz.</p>'
for s in SR:
  if s not in G: continue
  ic+=f'<h2>{e(s)}</h2>'
  for k in sorted(G[s],key=lambda k:dg(k['baslik'])):
    ic+=f'<div class="kitap"><h3><a href="https://doi.org/{k["z"]["doi"]}">{e(k["baslik"])}</a></h3><details><summary>Tanıtım</summary>'+''.join(f'<p>{e(p)}</p>' for p in re.split(r'\n\s*\n',k['tanitim']))+'</details></div>'
yaz('kitaplar/','Kitaplar',ic+'</div>','Kitaplar','Demir Küçükaydın’ın kitapları, karşılıksız.')
hm=re.sub(r'^\s*#.*\n','',open('hayat.md').read().strip())
hm='\n'.join(l for l in hm.split('\n') if 'posta' not in l.lower() or '@' not in l)
hy=subprocess.run(['pandoc','-f','markdown-smart+autolink_bare_uris','-t','html','--wrap=none'],input=hm,capture_output=True,text=True).stdout
hy=re.sub(r'<h1[^>]*>','<h2>',hy).replace('</h1>','</h2>')
yaz('hakkinda/','Hakkında','<div class="dar"><h1>Kendini Tanıtmak: Kısa Hayat Hikâyem</h1><div class="yazi">'+hy+'</div></div>','Hakkında','Demir Küçükaydın’ın kısa hayat hikâyesi.')
PF='<link rel="stylesheet" href="@@pagefind/pagefind-ui.css"><script src="@@pagefind/pagefind-ui.js"></script>'
UI='<div id="ara"></div><script>'+open('ara.js').read()+'</script>'
yaz('ara/','Ara','<h1>Yazılarda ara</h1><p>Başlıklarda ve bütün metinlerde arar.</p>'+UI,'Ara','Bütün yazılarda arama.',PF)
gen=subprocess.run(['identify','-format','%w',O+'/v/don-kisot.png'],capture_output=True,text=True).stdout
yaz('','Demir Küçükaydın: Bütün Yazılar',f'<section class="giris"><div><h1>Demir Küçükaydın</h1><p class="soz">Ulussuz, eşitlikçi ve dayanışmacı bir dünya için</p><p>{a0}’ten bugüne yazdıklarım, yazıldıkları sırayla: {bn(len(Y))} yazı ve {len(B)} kitap. Hepsi kamu malıdır.</p></div><img src="v/don-kisot.png" alt="Kalemi mızrak gibi taşıyan Don Kişot, atının üstünde" width="{gen}" height="520"></section>'+UI+f'<h2>Yıllar</h2>{ser}{yl}<h2>Son yazılar</h2>{liste(Y[-6:][::-1],True)}',None,f'{a0}’ten bugüne {bn(len(Y))} yazı ve {len(B)} kitap.',PF,f'Demir Küçükaydın: Bütün Yazılar ({a0}–{a1})')
open(O+'/404.html','w').write('<!DOCTYPE html><html lang="tr"><meta charset="utf-8"><title>Sayfa bulunamadı</title><link rel="stylesheet" href="/v/stil.css"><main class="dar"><h1>Sayfa bulunamadı</h1><p>Adres değişmiş olabilir. <a href="/ara/">Yazılarda arayın</a> ya da <a href="/">ana sayfaya</a> dönün.</p></main></html>')
open(O+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{URL}/{s}</loc></url>' for s in sayfalar)+'</urlset>')
open(O+'/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {URL}/sitemap.xml\n')
open('depo/README.md','w').write(f'''# Demir Küçükaydın: Bütün Yazılar ({a0}–{a1})

Demir Küçükaydın’ın {bn(len(Y))} yazısı, yazıldıkları sırayla. Okumak için: **[demiraltona.github.io]({URL})**

- [`yazilar/`](yazilar): bütün yazılar yıllara göre, Markdown olarak. Her dosyanın başında başlık, tarih, yayın yeri ve yer aldığı derlemeler yazılıdır.
- [`docs/`](docs): sitenin kendisi.

Metinler Zenodo’da yayımlanan [«Yıllara Göre Yazılar»](https://zenodo.org/communities/demir-kucukaydin) ciltlerinden alındı. Telefon, e-posta ve banka hesabı numaraları gizlendi.

Bütün yazılar kamu malıdır (CC0 1.0).
''')
open('depo/LICENSE','w').write('CC0 1.0 Universal\n\nhttps://creativecommons.org/publicdomain/zero/1.0/legalcode\n\nYazar bu eserler üzerindeki bütün telif haklarından yasaların izin verdiği ölçüde vazgeçmiştir.\n')
print(len(sayfalar),len(B),{s:len(v) for s,v in G.items()},mx)
