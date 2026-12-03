import json,os,re
W=lambda s:re.findall(r'\w+',s)
N=lambda s:[w for w in W(s)if w!='I'and w[0].isupper()]
S=lambda s:[w.lower()for w in W(s)]
D=dict.fromkeys
for f in os.listdir('/input'):
 n,mo,H,m=json.load(open('/input/'+f,'rb')).values()
 mw={w for w in S(m)if len(w)>2}
 r=','.join([n,'yay hug nap safe vent hype alone game'.split()['hp sd tr ax ag ec ln br'.split().index(mo[0]+mo[2])],*D(x for h in H if h[0]=='u'and any(len(w)>2 and w in mw for w in S(h[6:]))for x in N(h[6:]))])
 p=''
 for h in H:p=S(h[11:])if h[0]=='c'else p
 while S(r)==p:r+=' x'
 e=[];c=''
 for x in D(N(m)):
  if c and len(c+x)>99:e.append(c);c=''
  c+=' '+x
 if c:e.append(c)
 open('/output/'+f[:-2]+'out','w').write(json.dumps({'reply':r,'remember':e})+'\n')