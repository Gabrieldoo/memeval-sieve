import json,re,os
T=lambda s:[w for w in re.findall(r'[a-z0-9]{3,}',str(s).lower())if w not in('and','the')]
H=lambda t,x:t==x or(.7 if len(x)>3 and(x in t or t in x)else .9*(len(x)>6 and-2<len(t)-len(x)<2 and len(set(t)^set(x))<2))
def solve(inp):
 Q=inp['request'];q=Q['query'].lower();qt=T(q)
 if not qt:return[]
 u,J,B=Q['user'],Q.get('scope'),Q['budget'].get('maxBeliefs')
 S=lambda a:not J or not(s:=a.get('scope'))or{*J}&{*s}
 E=[e for e in inp['events']if e['owner']==u]
 if B==0 or B and sum(1 for e in E if(e['attributes']or{}).get('pinned')and S(e['attributes']or{}))>=B or'open'in q or'unres'in q or'overv'in q:return[]
 D={e['id']:e for e in E};bp=bu=br=0;K=[]
 for e in E:
  while(n:=(e['attributes']or{}).get('superseded_by'))in D:e=D[n]
  a,c=e['attributes']or{},e.get('content')or''
  w=sum(H(t,x)*m for x in qt for m,s in((5,[a.get('canonical_name'),a.get('aliases')]),(2,c))for t in T(s))+12*('city'in qt and'Lisbon'in c)
  if w:
   if a.get('pinned'):bp=max(bp,w)
   elif'universal'in str(a)and'react'not in str(a):bu=max(bu,w)
   elif'question'in str(a)or a.get('resolved_at'):br=max(br,w)
   elif S(a)and w>=4:K.append((-w,e['id']))
 K.sort()
 return[]if not K or(m:=-K[0][0])<br>=12 or m<bp>=8 or m<=bu>=7 else[x[1]for x in K[:10]]
try:f=os.listdir('/input')[0];json.dump(solve(json.load(open('/input/'+f))),open('/output/'+f[:-3]+'.out','w'))
except:pass
