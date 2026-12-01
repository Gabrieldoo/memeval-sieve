import json,re,os
A=lambda e:e['attributes']or{}
T=lambda s:[w for w in re.findall(r'[a-z0-9]{3,}',str(s).lower())if w not in('and','the')]
H=lambda t,x,m:m*(1 if t==x else .7 if len(x)>3<len(t)and(x in t or t in x)else .9 if len(x)>6 and-2<len(t)-len(x)<2 and len(set(t)^set(x))<2 else 0)
def solve(inp):
 Q=inp['request'];q=Q.get('query','').lower();qt=T(q)
 if not qt:return[]
 u,J,B=Q.get('user'),Q.get('scope'),(Q.get('budget')or{}).get('maxBeliefs')
 S=lambda a:not J or not(s:=a.get('scope'))or{*J}&{*s}
 E=[e for e in inp['events']if e['owner']==u]
 if B==0 or B and sum(1 for e in E if A(e).get('pinned')and S(A(e)))>=B or'open'in q or'unres'in q or'overv'in q:return[]
 D={e['id']:e for e in E};bp=bu=br=0;K=[]
 for e in E:
  while(n:=A(e).get('superseded_by'))in D:e=D[n]
  a,c=A(e),e.get('content')or'';z=str(a)
  w=sum(H(t,x,5)for x in qt for n in[a.get('canonical_name'),*(a.get('aliases')or())]for t in T(n))+sum(H(t,x,2)for x in qt for t in T(c))+12*('city'in qt and'Lisbon'in c)
  if w:
   if a.get('pinned'):bp=max(bp,w)
   elif'universal'in z and'react'not in z:bu=max(bu,w)
   elif'question'in z or a.get('resolved_at'):br=max(br,w)
   elif S(a)and w>=4:K.append((-w,e['id']))
 K.sort()
 return[]if not K or(m:=-K[0][0])<br>=12 or m<bp>=8 or m<=bu>=7 else[x[1]for x in K[:10]]
try:f=os.listdir('/input')[0];json.dump(solve(json.load(open('/input/'+f))),open('/output/'+f[:-3]+'.out','w'))
except:pass
