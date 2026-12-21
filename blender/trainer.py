# Blender 4.3: blender -b -P trainer.py. Put CC0 MakeHuman hm08 base.obj next to this file.
# https://github.com/makehumancommunity/makehuman/blob/master/makehuman/data/3dobjs/base.obj
import os,sys,math,struct,gzip
sys.path.insert(0,os.getcwd())
from mh import V,F,np
from math import sin,cos,pi,sqrt
A=lambda *v:np.array(v,dtype=float)
X,Y,Z=np.eye(3)
def unit(a):return a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-8)
def rot(a):return np.array([[cos(a),0,sin(a)],[0,1,0],[-sin(a),0,cos(a)]])
def smooth(t):
 t=np.clip(t,0,1);return t*t*(3-2*t)
skin='d99571';rose='be6758';nail='f0b99d';top='15938f';trim='74ded0';pants='29365a';hair='3b2525';light='faf7ea';rubber='263548';wood='c58954';wall='c7d6df';mat='789baf';orange='f48c35'
B=np.array(F['body'])
def extract(mask):
 faces=B[mask[B].all(1)];ids,ix=np.unique(faces,return_inverse=True)
 return V[ids],ix.reshape(-1,4)
foot,ff=extract((V[:,1]<-6.5)&(V[:,0]<0))
head,hf=extract((V[:,1]>5.74)&(abs(V[:,0])<1.3))
def add(v,f,c):
 v=np.array(v).reshape(-1,3);f=np.array(f,dtype=int)
 if f.shape[1]==4:f=np.r_[f[:,[0,1,2]],f[:,[0,2,3]]]
 shapes.append((v,f,c))
def rings(v,c,cap=True):
 n,k=v.shape[:2];j=np.arange((n-1)*k);l=j+1-(j%k==k-1)*k
 f=np.stack([j,l,l+k,j+k],1)
 if cap:
  q=np.arange(1,k-1);b=(n-1)*k;f=np.r_[f, np.stack([q*0,q+1,q,q*0],1),np.stack([q*0+b,q+b,q+b+1,q*0+b],1)]
 add(v,f,c)
def tube(path,w,h,c,ref=Y,K=16):
 path=np.array(path);T=unit(np.gradient(path,axis=0));U=unit(np.cross(ref,T));R=np.cross(T,U)
 a=np.arange(K)*2*pi/K
 rings(path[:,None,:]+np.broadcast_to(w,(len(path),))[:,None,None]*U[:,None,:]*np.cos(a)[None,:,None]+np.broadcast_to(h,(len(path),))[:,None,None]*R[:,None,:]*np.sin(a)[None,:,None],c)
def shaft(a,b,r,c,ref=Y,K=12):
 tube([a,b],r,r,c,ref,K)
def ball(o,r,c,M=np.eye(3),K=16):
 t=np.linspace(-1.56,1.56,11)[:,None];a=np.arange(K)*2*pi/K
 v=np.stack([np.cos(t)*np.cos(a),np.cos(t)*np.sin(a),np.sin(t)+a*0],2)
 rings((v*r)@M.T+o,c)
def box(o,r,c):
 for j in range(3):
  u,v,w=np.roll(np.eye(3),j,axis=0)*r
  for sign in [-1,1]:add([o+sign*w+x*u+sign*y*v for x,y in [(-1,-1),(1,-1),(1,1),(-1,1)]],[[0,1,2,3]],c)
def ik(a,b,l,r,hint):
 v=b-a;d=np.linalg.norm(v);u=unit(v);t=(l*l-r*r+d*d)/(2*d)
 return a+t*u+sqrt(max(0,l*l-t*t))*unit(hint-u*(u@hint))
def roll(a):
 return np.array([[1,0,0],[0,cos(a),-sin(a)],[0,sin(a),cos(a)]])
def grip(p,emit=False):
 # Anchor the palm and bent fingers in the same MTP frame as the distal toe mesh.
 center=A(32,21.1,81.8)
 heel=A(32,21,65.5)
 def move(v):
  return ((v-A(0,.61,.31)-center)@roll(.57*p).T+center-heel)@roll(.115*p).T+heel
 w=A(32,28.6,83.5)
 if not emit:return move(w)
 def pt(x,y,z):return A(x,y,z+4.5)
 tube([move(q) for q in [w+Y*.65-Z*.55,w,pt(32,26.3,80),pt(32,25.25,81.7),pt(32,24.85,83),pt(32,24.6,83.85)]],[1.85,2.2,2.0,1.94,1.58,1.18],[2.25,2.58,3.45,3.95,3.9,3.45],skin,X)
 for x,z in [(29.15,84.25),(31.18,84.22),(33.15,83.34),(35.04,81.92)]:
  path=[pt(x,24.9,82.8),pt(x,24.05,z+.35),pt(x,22.35,z+1.18),pt(x,20.22,z+.95),pt(x,19.32,z-.55),pt(x,19.1,z-1.57),pt(x,19.14,z-1.84)]
  tube(move(np.array(path)),[.94,.95,.87,.81,.76,.62,.35],[.94,.97,.94,.87,.8,.68,.38],skin,X,14)
  ball(move(pt(x,18.52,z-1.14)),[.49,.14,.62],nail,roll(.685*p),10)
 thumb=[pt(30,26.7,80),pt(27.5,25.1,80.4),pt(26.6,23.6,81.2),pt(26.38,21.4,82.1),pt(26.58,20.85,82.3)]
 tube(move(np.array(thumb)),[1.43,1.39,1.1,.9,.4],[1.34,1.22,1.08,.9,.38],skin,Z)
def makefoot(o,side,angle,toe,across,knee):
 # MTP pivot keeps the forefoot planted
 v=np.stack([foot[:,2]*10,(foot[:,0]+2.2)*-side*10,(foot[:,1]+7.448)*10],1)
 t=smooth((v[:,0]-10.4)/3.7)[:,None]
 pivot=A(12.3,0,-5.1)
 v=(1-t)*v+t*((v-pivot)@rot(-toe).T+pivot)
 R=np.stack([Z,-X,-Y],1) if across else rot(angle)
 # Blend the ankle into the tibial axis while the heel rotates.
 up=unit(knee-o);scale=smooth((v[:,2]-.5)/5)[:,None]
 a=o+v@R.T+scale*v[:,2,None]*(up-R[:,2])
 a+=scale*(v[:,0,None]*(-.14)*R[:,0]+v[:,1,None]*(-.15)*R[:,1])
 if across:
  hinge=o+A(0,5,-4)
  flex=smooth((a[:,2]-o[2])/11)[:,None]
  a+=flex*((a-hinge)@roll(.115*progress).T-(a-hinge))
 add(a,ff if side<0 else ff[:,::-1],skin)
def leg(hip,knee,ankle,side,across):
 d=unit(knee-hip);e=unit(ankle-knee)
 ref=unit(np.cross(d,e)) if np.linalg.norm(np.cross(d,e))>.1 else Y
 if across:ref=unit(np.cross(d,e))
 nodes=[];w=[];h=[]
 for t,r,s in [(-.13,5,5),(0,9,8.6),(.18,9.6,8.9),(.36,9.2,8.5),(.58,7.8,7.1),(.76,6.3,6),(.90,5.5,5.25)]:
  nodes.append(hip+t*(knee-hip));w.append(r);h.append(s)
 nodes.append(knee-.85*(d-e));w.append(5.55);h.append(5.15)
 for t,r,s in [(.10,5.05,4.7),(.18,5.2,4.9),(.30,5.9,5.4),(.41,5.96,5.32),(.55,5.15,4.5),(.69,4.1,3.7),(.8,3.55,3.17),(.858,3.55,3.29),(.87,3.66,3.4)]:
  nodes.append(knee+t*(ankle-knee)-X*(sin(t*pi)*1.05 if not across else 0));w.append(r);h.append(s)
 tube(nodes,w,h,pants,ref,24)
 tube([nodes[-2],nodes[-1]],3.72,3.39,trim if side<0 else '526488',ref,24)
 tube([ankle-e*6.0,ankle-e*4,ankle-e*1,ankle],[2.97,2.95,2.65,2.1],[2.77,2.77,2.5,2.1],skin,ref)
def face(o,R):
 def pt(x,y,z):return o+R@A(x,y,z)
 v=np.stack([(head[:,2]-.43)*10,head[:,0]*10,(head[:,1]-6)*10],1)
 add(o+v@R.T,hf,skin)
 # fitted scalp, swept bun
 t=np.linspace(.002,1,17)[:,None];a=np.arange(48)*2*pi/48
 b=t*(1.88-.77*np.cos(a)-.15*np.cos(2*a)+.04*np.sin(5*a))
 cap=np.stack([-.75+10.45*np.sin(b)*np.cos(a),8.5*np.sin(b)*np.sin(a),14.7+11.25*np.cos(b)],2)
 rings(o+cap@R.T,hair,False)
 ball(pt(-10.3,0,21),[5.5,5.5,5.1],hair,R)
 for side in [-1,1]:
  ball(pt(8.22,side*3.1,12.8),[2.05,1.65,1.37],light,R)
  ball(pt(10.14,side*3.1,12.8),[.28,.63,.65],hair,R)
  pts=[pt(10.05-.32*j*j,side*(3.3+j*1.77),14.9-.37*j*j) for j in [-1,-.5,0,.5,1]]
  tube(pts,[.14,.26,.28,.21,.06],.19,hair,Z,8)
  ball(pt(2.1,side*8.1,10.4),[.48,.48,.48],'efd293',R,10)
def torso(hip,lean):
 R=rot(lean);u=R@Z;f=R@X
 def pt(z,x=0):return hip+u*z+f*x
 ball(hip+u*2,[11,18.5,11.5],pants,R,28)
 tube([pt(j) for j in [1,4,9,16,24,32,39,45,49,51,52]],[11.7,12.2,11.8,10,10.9,12.4,12.6,10.5,8.5,6.6,5.4],[18.7,19,18.3,15,15,16.8,17.6,19.4,18.5,11,6],top,Y,32)
 tube([pt(1),pt(2.1)],11.94,18.96,'116969',Y,32)
 tube([pt(49),pt(54,1),pt(60,2)],[6,5.4,5.6],[5.6,4.9,5.4],skin)
 tube([pt(51),pt(52)],6.7,7.7,trim)
 face(pt(56,2),rot(lean+(.33 if i==0 else -.06)))
 return pt(45)
def arm(s,w,side):
 e=ik(s,w,29,25.5,(X*1.8-Y*.1 if side<0 else Y*.9-Z*.6+X*.7) if i==0 else -Z+side*Y*.52-X*.22)
 a=unit(e-s);b=unit(w-e);ref=unit(np.cross(a,b))
 tube([s,a*12+s,e-6*a,e-2*a,e,e+4*b,e+8*b,e+15*b,w-2*b,w],[5.65,5.1,4,3.67,3.6,4.2,4.12,3.27,2.59,2.47],[5.4,4.75,3.68,3.52,3.5,3.87,3.78,3,2.36,2.35],skin,ref)
 tube([s+a*t for t in [-6,-5,-2,2,7,14,15]],[2.8,5,6.42,6.68,6.4,5.64,5.72],[2.9,5.3,6.4,6.6,6.3,5.66,5.71],top,ref,24)
 tube([s+a*14,s+a*15],5.8,5.8,trim,ref,24)
 if side==-1:
  tube([w-4*b,w-1.65*b],2.98,2.94,rubber,ref)
  ball(w-2.8*b-Y*2.6,[1.67,.67,1.67],rubber)
def hand(w,d,n,side,bend):
 u=unit(np.cross(n,d));d=unit(np.cross(u,n))
 tube([w+d*t for t in [-1,1,4,7,8]],[1.8,2.33,2.03,1.69,1.27],[2.35,2.9,3.85,3.83,3.48],skin,u)
 for j in range(4):
  y=(j-1.5)*1.86;length=[7.1,7.9,7.6,6.4][j]
  p=w+d*7.1+u*y;arr=[p]
  for m,t in enumerate([.44,.32,.21,.03]):
   a=bend*[.46,1,1.38,1.4][m]
   p=p+length*t*(d*cos(a)+n*sin(a)+u*y*.035);arr.append(p)
  tube(arr,[.99,.89,.78,.66,.26],[.93,.88,.76,.67,.29],skin,u,10)
  ball(arr[-2]-.48*(arr[-2]-arr[-3])-n*.49,[.54,.52,.51],nail,K=8)
 m=side
 tube([w+d*2+u*m*1.7,w+d*4+u*m*4+n*.8,w+d*6+u*m*5.25+n*1.75,w+d*8+u*m*5.8+n*2.3,w+d*8.6+u*m*5.8+n*2.3],[1.65,1.44,1.14,1,.34],[1.5,1.35,1.1,.93,.35],skin,u,10)
def pose(ex,p):
 global shapes,i,progress
 progress=p
 i=ex;shapes=[]
 seated=i in (0,3)
 wallx=59 if i==1 else 50 if i==2 else 45
 if seated:
  hip=A(0,0,51);lean=.42 if i==0 else .065
  box(A(-2,0,39.5),A(20,25,1.7),wood)
  for j in [-1,1]:
   for k in [-1,1]:shaft(A(j*16-2,k*21,39),A(j*19-2,k*23,0),1.65,rubber)
  box(A(-21,0,55),A(1.5,25,14),wood)
 else:
  box(A(wallx+1,0,87),A(1,45,87),wall);box(A(wallx-.4,0,3),A(.4,45,3),light)
  if i==1:
   x=-6+12*p;hip=A(x,0,7.2+sqrt(82**2-(x+32)**2));lean=.225+.14*p
  if i==2:hip=A(-8+6*p,0,88-7*p);lean=.17+.07*p
  if i==4:hip=A(1+4*p,0,89+5.5*p);lean=.105
 box(A(17 if seated else (wallx-43 if i!=1 else 7),0,-.64),A((51 if i==1 else 42) if not seated else 55,31,.61),mat)
 if i==4:
  shaft(A(17.55,-22,1.14),A(17.55,22,1.14),1.14,orange,Z,32)
  for j in [-20,-19,19,20]:shaft(A(17.55,j,1.14),A(17.55,j+.48,1.14),1.18,light,Z,32)
 s=torso(hip,lean)
 for side in [-1,1]:
  across=i==0 and side==-1
  angle=.48*p if i>2 else 0
  x=[41,(-32 if side<0 else 17),(-18 if side<0 else 14),41,0][i]
  ankle=A(x,side*11,7.19)+(rot(angle)-np.eye(3))@A(-12.3,0,5.1)
  toe=angle+(.48 if i==4 else 0)
  h=hip+side*9.8*Y
  if across:ankle=A(32,16,69.5);k=A(32,-24,63);toe=.57*p
  elif seated:k=A(41,side*11,48.6+ankle[2]-7.19)
  elif i==1 and side<0:k=h+(ankle-h)*.51
  else:k=ik(h,ankle,41.5,40.5,X)
  leg(h,k,ankle,side,across);makefoot(ankle,side,angle,toe,across,k)
  shoulder=s+side*17*Y
  if i==0:
   if side==1:
    w=grip(p);arm(shoulder,w,side);grip(p,True);continue
   else:w=A(41.31,18.8,62.30);d=-X;n=Z;bend=.69
  elif i==3:w=A(21,side*12,k[2]+9);d=X;n=-Z;bend=.24
  else:w=A(wallx-2.03,side*17,128 if i!=4 else 130);d=Z;n=X;bend=.04
  arm(shoulder,w,side);hand(w,d,n,side,bend)
  if i==0 and side==-1:
   palm=shapes[-10][0]
   palm[:,2]+=1.14*smooth((40.6-palm[:,0])/4)
 return shapes
def export(i):
 poses=[pose(i,t) for t in [0,.5,1]]
 v=[np.vstack([a for a,b,c in q]) for q in poses]
 cols=[];faces=[];n=0
 for a,b,c in poses[0]:
  cols.append(np.tile(np.array(list(bytes.fromhex(c)),np.uint8),(len(a),1)))
  faces.append(b+n);n+=len(a)
 f=np.vstack(faces);cols=np.vstack(cols)
 assert n<65536
 raw=struct.pack('<II',n,len(f))+f.astype('<u2').tobytes()+cols.tobytes()
 for a in v:
  raw+=np.rint(a*150).astype('<i2').tobytes()
 open('move%d.bin'%i,'wb').write(raw)
 print(i,n,len(f),len(raw))
 if 'bpy' in globals():
  m=bpy.data.meshes.new('Exercise %d'%(i+1));m.from_pydata(v[0].tolist(),[],f.tolist());m.update()
  obj=bpy.data.objects.new(['Plantar fascia','Calf','Soleus','Seated raise','Towel raise'][i],m)
  bpy.context.collection.objects.link(obj);obj.location.x=i*150
  for c in sorted(set(c for a,b,c in poses[0])):
   mat=bpy.data.materials.get(c) or bpy.data.materials.new(c);mat.diffuse_color=[(u/255)**2.2 for u in bytes.fromhex(c)]+[1];m.materials.append(mat)
  for poly in m.polygons:
   poly.material_index=m.materials.find(bytes(cols[poly.vertices[0]]).hex());poly.use_smooth=True
  obj.shape_key_add(name='Set up')
  for j in [1,2]:
   key=obj.shape_key_add(name=['','Move','Hold'][j]);key.data.foreach_set('co',v[j].astype('f').ravel())
   for frame,u in zip([1,25,49,73,97,121],[0,1,2,2,1,0]):
    key.value=float(j==u);key.keyframe_insert(data_path='value',frame=frame)
    for fc in m.shape_keys.animation_data.action.fcurves:
     for pt in fc.keyframe_points:pt.interpolation='LINEAR'
if __name__=='__main__':
 try:
  import bpy
  bpy.ops.wm.read_factory_settings(use_empty=True)
 except ImportError:pass
 for j in range(5):export(j)
 if 'bpy' in globals():
  bpy.context.scene.frame_end=121;bpy.context.scene.frame_set(49)
  from mathutils import Vector
  for area in bpy.context.screen.areas:
   if area.type=='VIEW_3D':
    sp=area.spaces.active;sp.overlay.show_overlays=False;sp.shading.color_type='MATERIAL';sp.shading.show_cavity=True
    sp.region_3d.view_distance=870;sp.region_3d.view_location=(300,0,83);sp.region_3d.view_rotation=Vector((0,1,-.17)).to_track_quat('-Z','Y')
  bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('Exercises.blend'),compress=True)
