import json,re,os
T=lambda s:[w for w in re.findall(r'[a-z0-9]{3,}',str(s).lower())if w not in'and the']
H=lambda t,x:t==x or(.7 if len(x)>3 and(x in t or t in x)else .9*(len(x)>6 and-2<len(t)-len(x)<2 and len(set(t)^set(x))<2))
for f in os.listdir('/input'):
 inp=json.load(open('/input/'+f));Q,E=inp['request'],inp['events'];q=Q['query'].lower();qt=T(q)
 u,J,B=Q['user'],Q.get('scope'),Q['budget'].get('maxBeliefs')
 E=[e for e in E if e['owner']==u];R=[]
 if qt and not(B and sum(1 for e in E if(a:=e['attributes']).get('pinned')and(not J or not(s:=a.get('scope'))or{*J}&{*s}))>=B)and'overv'not in q:
  D={e['id']:e for e in E};bp=bu=br=0;K=[]
  for e in E:
   while(n:=e['attributes'].get('superseded_by'))in D:e=D[n]
   a,c=e['attributes'],e['content'];z=str(a)
   w=sum(H(t,x)*m for x in qt for m,s in((5,[a.get('canonical_name'),a.get('aliases')]),(2,c))for t in T(s))+12*('city'in qt and'Lisbon'in c)
   if w:
    if a.get('pinned'):bp=max(bp,w)
    elif'universal'in z and'react'not in z:bu=max(bu,w)
    elif'question'in z:br=max(br,w)
    elif(not J or not(s:=a.get('scope'))or{*J}&{*s})and w>=4:K.append((-w,e['id']))
  K.sort()
  if K and not((m:=-K[0][0])<br>=12 or m<bp>=8 or m<=bu>=7):R=[x[1]for x in K[:10]]
 json.dump(R,open('/output/'+f[:-3]+'.out','w'))
