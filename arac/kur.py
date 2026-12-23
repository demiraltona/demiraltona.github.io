import json,re,os,html,shutil,subprocess,collections,yaml
from concurrent.futures import ThreadPoolExecutor
exec(open('ortak.py',encoding='utf-8').read())
W=json.load(open('W.json'));D=json.load(open('D.json'));K=json.load(open('K.json'))
# 1999-2000 cildi yeni ciltlerin icinde tamamen var; tekrar yayinlananlar ilk tarihinde
at=set(i for i,w in enumerate(W) if '1999_2000' in w['cilt'])
for a,b,r in D:
  if a in at or b in at: continue
  # ayni metnin tarihsiz kopyasi atilir; yoksa sonraki
  x=a if W[a]['t'][1]==0 and W[a]['yil']==1999 else b
  at.add(x);print('TEKRAR ATILDI:',W[x]['t'],W[x]['baslik'][:60])
Y=[w for i,w in enumerate(W) if i not in at]
AY='Ocak Şubat Mart Nisan Mayıs Haziran Temmuz Ağustos Eylül Ekim Kasım Aralık'.split()
e=html.escape
def slug(s,n=60):
  s=s.replace('İ','i').replace('I','ı').lower()
  for a,b in zip('çğıöşüâîûéèëáàäß','cgiosuaiueeeaaas'): s=s.replace(a,b)
  return re.sub(r'[^a-z0-9]+','-',s).strip('-')[:n].strip('-') or 'yazi'
def gizle(t):
  t=re.sub(r'[\w.+-]+\\?@[\w-]+(?:\\?\.[\w-]+)+',lambda m:'[e-posta gizlendi]',t)
  n=[0]
  def f(m): n[0]+=1;return m[1]+'[numara gizlendi]'
  t=re.sub(r'(?i)\b((?:tel(?:efon)?|gsm|cep|handy|faks?|fax|mobil)(?: ?el)?(?:\\?\.|\b)[\s*:\\]{0,6})\(?\+?[\d(][\d ()/.\-–]{6,}\d',f,t)
  t=re.sub(r'(?i)((?:hesap no|konto|iban)\W{0,6})[\dA-Z][\d A-Z.\-]{5,}\d',f,t)
  t=re.sub(r'()(?<![\d/=])(?:\+ ?|00 ?)(?:49|90)[ (][\d ()/.\-–]{7,}\d',f,t)
  t=re.sub(r'()(?<![\d/=])0?5\d\d[-. ]\d{3}[-. ]\d{2}[-. ]?\d{2}(?!\d)',f,t)
  t=re.sub(r'(\bno’lu telefon|numaraya Almanya’dan ulaşmak için ise )[\d][\d \-]{7,}\d',f,t)
  t=re.sub(r'()(?<![\d/=])040-399 ?00 ?864',f,t)
  return t,n[0]
used=set();sirali=[];top=0
for s,w in enumerate(Y):
  y,a,g=w['t']
  undated=(a==0)
  w['iso']=f'{y}'+(f'-{a:02d}' if a else '')+(f'-{g:02d}' if a and g else '')
  w['tarih']=(f'{g} ' if g and a else '')+(AY[a-1]+' ' if a else '')+str(y)
  if 'tarihi belirlenemedi' in w['kaynak'] : w['tarih']='tarihi kesin değil, '+str(y) if not a else w['tarih']
  sl=f"{w['iso']}-{slug(w['baslik'])}";q=sl;i=2
  while q in used: q=f'{sl}-{i}';i+=1
  used.add(q);w['slug']=q;w['yy']=y
  w['md'],n=gizle(w['md']);top+=n
  w['md']=re.sub(r'\[\^y74xf11\]','',w['md'])
  k=w['kaynak']
  m=re.search(r'Yer aldığı derleme(?:ler)?: (.*)',k)
  w['derleme']=[]
  if m:
    seg=m[1];dep=0;cur=''
    for ch in seg:
      if ch=='«': 
        dep+=1
        if dep==1: cur='';continue
      if ch=='»':
        dep-=1
        if dep==0: w['derleme'].append(cur.strip());continue
      if dep: cur+=ch
  L=re.split(r',? ?\(?\d',k.split(' — ')[0])[0].strip(' ,(')
  org=None
  for pat,ad in ORG:
    if re.search(pat,k.split('Yer aldığı')[0]): org=ad;break
  w['yayin']=org;w['taslak']='taslak' in k
print('yazı',len(Y),'gizlenen numara',top)
Y.sort(key=lambda w:(w['yy'],))  # cilt ici sira korunur
print(collections.Counter(w['yayin'] for w in Y))
# md veri bankasi
shutil.rmtree('depo',ignore_errors=True);os.makedirs('depo/yazilar');os.makedirs('depo/docs')
for w in Y:
  d=f"depo/yazilar/{w['yy']}";os.makedirs(d,exist_ok=True)
  fm=dict(baslik=w['baslik'],yazar='Demir Küçükaydın',tarih=w['iso'],kaynak=w['kaynak'])
  if w['yayin']: fm['yayin']=w['yayin']
  if w['taslak']: fm['taslak']=True
  if w['derleme']: fm['derlemeler']=w['derleme']
  ck=K[w['cilt']];fm['cilt']=ck['baslik'];fm['cilt_doi']=ck['z'].get('doi');fm['lisans']='CC0-1.0'
  open(f"{d}/{w['slug']}.md",'w',encoding='utf-8').write('---\n'+yaml.safe_dump(fm,allow_unicode=True,sort_keys=False,width=10000)+'---\n\n# '+w['baslik']+'\n\n'+w['md'].strip()+'\n')
FL='markdown-tex_math_dollars-tex_math_single_backslash-raw_tex-raw_html-citations-example_lists-yaml_metadata_block-smart+autolink_bare_uris'
def cev(w):
  h=subprocess.run(['pandoc','-f',FL,'-t','html','--wrap=none','--shift-heading-level-by=-1','--id-prefix=y'],input=w['md'],capture_output=True,text=True)
  if h.returncode: print('PANDOC',w['slug'],h.stderr[:200])
  x=h.stdout; x=re.sub(r'<h1( [^>]*)?>','<h2>',x).replace('</h1>','</h2>'); return x
with ThreadPoolExecutor(4) as ex: H=list(ex.map(cev,Y))
json.dump([dict(w,html=h) for w,h in zip(Y,H)],open('Y.json','w'),ensure_ascii=False)
