import sys,os
sys.path.insert(0,os.getcwd())
from collision import *
key=[pose(0,x) for x in (0,.5,1)]
for precision in [150,None]:
 def coords(x):return np.rint(x*precision)/precision if precision else x
 cnt=0
 for idx in range(161):
  t=1-cos(pi*idx/160)
  j=min(1,int(t));t-=j
  q=[(coords(a)*(1-t)+coords(b)*t,f,c) for (a,f,c),(b,_,_) in zip(key[j],key[j+1])]
  err=inspect(q,idx==0)
  if err:
   if cnt<3: print(idx,err)
   cnt+=1
 print('precision',precision,'frames with collision:',cnt)
v=key[0][41][0];a=np.argmax(v[:,2]);print(v[a],key[2][41][0][a])
