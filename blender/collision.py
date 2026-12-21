import sys,os
sys.path.insert(0,os.getcwd())
from trainer import *
from mathutils.bvhtree import BVHTree
def inspect(sh,verbose=False):
 def tree(i):
  v,f,c=sh[i];return BVHTree.FromPolygons(v.tolist(),f.tolist(),all_triangles=True)
 errors={}
 for a in (38,39,40,41,57):
  b=tree(a)
  for j in [*range(42,57),*range(61,74)]:
   if np.any(sh[a][0].min(0)>sh[j][0].max(0)) or np.any(sh[a][0].max(0)<sh[j][0].min(0)):continue
   r=b.overlap(tree(j))
   if r:errors[a,j]=len(r)
 if verbose:
  b=tree(41)
  for k in [range(47,57),range(64,74)]:
   print('clearance mm', [round(10*min(b.find_nearest(pt)[3] for pt in sh[j][0]),2) for j in k])
 return errors
if __name__=='__main__':
 for p in [0,.5,1]:print(p,inspect(pose(0,p),True))
