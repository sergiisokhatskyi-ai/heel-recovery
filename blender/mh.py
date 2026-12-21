import numpy as np
from collections import defaultdict
F=defaultdict(list);V=[]
for l in open('base.obj'):
 if l.startswith('v '):V.append(list(map(float,l.split()[1:4])))
 if l.startswith('g '):g=l.split()[1]
 if l.startswith('f '):F[g].append([int(a.split('/')[0])-1 for a in l.split()[1:]])
V=np.array(V)
if __name__=='__main__':
 for k in F:
  if ('joint-r-' in k and not any(j in k for j in ['finger','toe'])) or k=='body':
   a=V[np.unique(np.array(F[k]).flatten())];print(k,len(a),a.mean(0).round(3))
 for z in np.arange(-.4,2,.2):
  a=V[:13380];a=a[(a[:,1]<-7.5)&(a[:,0]<0)&(abs(a[:,2]-z)<.1)]
  if len(a):print(round(z,2),a.min(0).round(2),a.max(0).round(2))
