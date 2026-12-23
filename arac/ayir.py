import re,glob,os,json,yaml,unicodedata,collections
AY='Ocak Şubat Mart Nisan Mayıs Haziran Temmuz Ağustos Eylül Ekim Kasım Aralık'.split();AR='|'.join(AY)
K={}
for f in glob.glob('kaynak/*/kunye.yaml'):
  d=os.path.basename(os.path.dirname(f));k=yaml.safe_load(open(f,encoding='utf-8-sig'))
  z=f.replace('kunye','zenodo_sonuc');k['z']=yaml.safe_load(open(z,encoding='utf-8-sig')) if os.path.exists(z) else {};K[d]=k
norm=lambda s:re.sub(r'[^a-zçğıöşüâîû0-9]','',s.replace('I','ı').replace('İ','i').lower())
def tarih(s,yil,ay):
  y0=[int(x) for x in re.findall(r'\b(19[67]\d|19[89]\d|20[0-2]\d)\b',s)]
  for m in re.finditer(r'\b(\d{1,2}) (%s) (\d{4})'%AR,s):
    if int(m[3])==yil: return (yil,AY.index(m[2])+1,int(m[1]))
  for m in re.finditer(r'\b(%s) (\d{4})'%AR,s):
    if int(m[2])==yil: return (yil,AY.index(m[1])+1,0)
  return (yil,ay,0)
W=[]
dirs=sorted({os.path.basename(os.path.dirname(f)) for f in glob.glob('kaynak/*/*.md')+glob.glob('kaynak/*/*.epubmd')},key=lambda d:(int(re.search(r'(19|20)\d\d',d)[0]),d))
for d in dirs:
  f=(glob.glob(f'kaynak/{d}/*.md')+glob.glob(f'kaynak/{d}/*.epubmd'))[0];ep=f.endswith('epubmd');t=open(f,encoding='utf-8').read()
  by=int(re.search(r'(19|20)\d\d',d)[0]);yil=by;ay=0
  fn=dict(re.findall(r'(?m)^\[\^([^\]]+)\]:[ \t]*((?:.+\n?(?:[ \t]+.*\n?|\n(?=[ \t]))*))',t))
  t=re.sub(r'(?m)^\[\^([^\]]+)\]:[ \t]*((?:.+\n?(?:[ \t]+.*\n?|\n(?=[ \t]))*))','',t)
  parts=re.split(r'(?m)^(#{1,2} .*)$',t);atla=ep
  for h,b in zip(parts[1::2],parts[2::2]):
    if h.startswith('# '):
      x=h[2:].strip();atla=False
      if re.fullmatch(r'(19|20)\d\d',x): yil=int(x);ay=0
      elif x in AY: ay=AY.index(x)+1
      elif ep: atla=True;print('ATLANAN BÖLÜM',d,x)
      else: print('BÖLÜM?',d,x);ay=0
      continue
    if atla: continue
    title=re.sub(r'\\(.)',r'\1',h[3:]).strip()
    title=re.sub(r'\*+','',title); title=re.sub(r'\[\^[^\]]+\]','',title)
    b=b.strip()
    m=re.match(r'ZZKAYNAK (.*?)(?:\n\n|\Z)',b,re.S) or (ep and re.match(r'\*([^*].*?)\*(?:\n\n|\Z)',b,re.S))
    kay=''
    if m: kay=re.sub(r'\\(.)',r'\1',' '.join(m[1].split()));b=b[m.end():].strip()
    else: print('KAYNAKSIZ',d,title[:60],'|',b[:80].replace('\n',' '))
    for r in sorted(set(re.findall(r'\[\^([^\]]+)\]',b))):
      if r in fn: b+=f'\n\n[^{r}]: '+fn[r].strip()
      else: print('DIPNOT YOK',d,title[:40],r)
    W.append(dict(cilt=d,baslik=title,kaynak=kay,t=tarih(kay,yil,ay),ay=ay,yil=yil,md=b))
print(len(W),collections.Counter(w['cilt'] for w in W if len(w['md'])<40))
# tekrarlar
def sh(s):
  n=norm(s);return {hash(n[i:i+40]) for i in range(0,max(1,len(n)-40),7)} if 0 else {n[i:i+40] for i in range(0,max(1,len(n)-39),40)}
full={}
inv=collections.defaultdict(set);S=[]
for i,w in enumerate(W):
  n=norm(w['md']);S.append(n)
  for j in range(0,max(1,len(n)-29)): 
    if j%1==0 and hash(n[j:j+30])%37==0: inv[n[j:j+30]].add(i)
C=collections.Counter();sz=collections.Counter()
for k,v in inv.items():
  for a in v: sz[a]+=1
  if 1<len(v)<12:
    v=sorted(v)
    for a in range(len(v)):
      for b in range(a+1,len(v)): C[v[a],v[b]]+=1
D=[]
for (a,b),n in C.items():
  r=n/max(1,min(sz[a],sz[b]));R=n/max(1,max(sz[a],sz[b]))
  if R>.8: D.append((a,b,R))
print('çift',len(D))
for a,b,R in sorted(D): print(' ',W[a]['cilt'][-12:],W[a]['t'],W[a]['baslik'][:45],'==',W[b]['cilt'][-12:],W[b]['t'],W[b]['baslik'][:45],round(R,2),len(S[a]),len(S[b]))
json.dump(W,open('W.json','w'),ensure_ascii=False);json.dump(D,open('D.json','w'));json.dump(K,open('K.json','w'),ensure_ascii=False,default=str)
