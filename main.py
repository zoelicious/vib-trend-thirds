import json,os
def m(x):return sorted(x)[len(x)//2]
def f(t,v):
 J='insufficient_data';G=m(v);a=[p for p in zip(t,v)if p[1]>.25*G];H=.25*max(v);C=[p for p in a if p[1]>H]
 if len(C)<15 or C[-1][0]-C[0][0]<14:return J,None
 x,y=zip(*a);n=len(a);P=y[:12];Q=m(P);P=[q for q in P if q>.5*Q];b=m(P);o=m([abs(q-b)for q in P]);S=1.5*b;K=max(y);k=y.index(K)
 if K>=1.8*b:
  while k>0 and y[k-1]>S:k-=1
  j=k
  while j+1<n and y[j+1]>S:j+=1
  if j>k and j<n-7 and m(y[j+1:j+10])<S and x[-1]-x[k]>=14:return'spike_recovery',x[k]
 c=n//3;w=m(y[:c]);h=max(m(y[c:2*c]),m(y[2*c:]))
 if h>1.15*w:
  Y=min((w+h)/2,max(1.15*b,b+3*o));q=next((k for k in range(n-5)if m(y[k:k+5])>Y<m(y[k+5:k+10])),-1)
  if q>=0 and x[-1]-x[q]>=14:return'sustained_rise'if m(y[-8:])>1.3*m(y[q+8:q+16]or y[-8:])else'step_stable',x[q]
 e=sum(z>1.5*b for z in y[-5:])
 return(J,None)if 2<=e<=5 and y[-6]<=1.5*b and 2*x[-1]-x[n-1-e]-x[n-e]<14 else('no_change',None)
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output');os.makedirs(O,exist_ok=1)
for p in os.listdir(I):
 d=json.load(open(I+'/'+p));l,o=f(*d.values());json.dump({'label':l,'onset_time':o},open(O+'/'+p[:~2]+'.out','w'))
