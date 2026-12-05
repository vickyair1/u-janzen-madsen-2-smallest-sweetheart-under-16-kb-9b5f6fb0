import glob,json,re
W=re.compile(r'\w+').findall
N=lambda s:[w for w in W(s)if w[0].isupper()*(w!='I')]
S=lambda s:W(s.lower())
for f in glob.glob('/input/*'):
 n,o,H,m=json.load(open(f,'rb')).values();R=[];p=[];e=[]
 for h in H:
  if h[0]<'u':p=S(h)
  elif{*S(m)}&{w for w in S(h[6:])if w[2:]}:R+=N(h)
 r=' '.join([n,'apyay adhug irnap nxsafe ngvent xchype onvisit orgame'.split(o[1:3])[1].split()[0],*dict.fromkeys(R)])
 while S(r)==p[1:]:r+=' x'
 for x in N(m):
  if e and len(e[-1]+x)<100:e[-1]+=' '+x
  else:e+=x,
 open(f'/output/{f[7:-2]}out','w').write(json.dumps(dict(reply=r,remember=e)))