# Run with Blender -b -P build.py in the directory with index.html
import bpy as b,struct,math,re,base64
from math import sin,cos,pi
b.ops.wm.read_factory_settings(use_empty=True)
d=base64.b64decode(re.search(r"pieces=\[\],raw=Uint8Array.from\(atob\('([^']+)",open('index.html').read())[1])
out=bytearray()
colors=['C68668','EEBAAE','E7D7BB','21CCBB','EFE6CF','B84438','CE574A']
mats=[]
for i,c in enumerate(colors):
 mat=b.data.materials.new(['Skin','Nails','Bone','Plantar fascia','Achilles','Calf','Intrinsic muscle'][i])
 mat.diffuse_color=[(v/255)**2.2 for v in bytes.fromhex(c)]+[1]
 mats.append(mat)
def mesh(name,m,v,f,export=False):
 data=b.data.meshes.new(name)
 data.from_pydata([(x,-z,y) for x,y,z in v],[],f)
 data.update()
 obj=b.data.objects.new(name,data)
 b.context.collection.objects.link(obj)
 data.materials.append(mats[m])
 for p in data.polygons:p.use_smooth=True
 if m<2:obj.hide_set(True);obj.hide_render=True
 if export:
  data.calc_loop_triangles()
  out.extend(struct.pack('<BII',m,len(v),len(data.loop_triangles)))
  for a,(x,y,z) in zip(data.vertices,v):
   u,w,t=a.normal
   out.extend(struct.pack('<hhhbbbB',round(x*6000),round(y*6000),round(z*6000),round(u*127),round(t*127),round(-w*127),248))
  for tri in data.loop_triangles:out.extend(struct.pack('<3H',*tri.vertices))
 if m in (2,3,6) and max(x for x,y,z in v)>-1:
  obj.shape_key_add(name='Rest')
  k=obj.shape_key_add(name='Toe extension')
  for a,(x,y,z) in zip(k.data,v):
   r=1.61-.24*max(0,-z);u=max(0,x-r)
   h= max(0,1-((x+.23)/1.75)**2)
   if u>0:a.co=(r+u*cos(.72)-(y-.29)*sin(.72)*min(1,u*6),-z,.29+u*sin(.72)+(y-.29)*cos(.72*min(1,u*6)))
   else:a.co=(x,-z,y+(.058 if m==3 else .14)*h)
  for frame,val in [(1,0),(42,1),(60,1),(100,0)]:
   k.value=val;k.keyframe_insert(data_path='value',frame=frame)
j=0
while j<len(d):
 start=j;m,n,f=struct.unpack_from('<BII',d,j);j+=9
 v=[tuple(x/6000 for x in struct.unpack_from('<3h',d,j+i*10)) for i in range(n)];j+=n*10
 faces=list(struct.iter_unpack('<3H',d[j:j+f*6]));j+=6*f
 if m not in (3,6):
  mesh(mats[m].name,m,v,faces);out.extend(d[start:j])
def loft(name,m,fn,N=32,K=12):
 v=[];f=[]
 for i in range(N+1):
  x,y,z,w,h=fn(i/N)
  for k in range(K):
   a=2*pi*k/K
   v.append((x,y+h*cos(a),z+w*sin(a)))
   if i:
    u=(i-1)*K+k;q=(i-1)*K+(k+1)%K
    f.append((u,q,q+K,u+K))
 f+=[tuple(reversed(range(K))),tuple(range(N*K,(N+1)*K))]
 mesh(name,m,v,f,True)
for i,z in enumerate([.76,.29,-.10,-.44,-.77]):
 r=1.61-.24*max(0,-z)
 def band(t):
  x=-2.04+(r+2.31)*t
  w=.047+.107*t-.075*max(0,(t-.73)/.27)
  return x,.115-.036*sin(pi*t)-.035*t+.065*max(0,(t-.89)/.11)**2,.225+(.093*(2-i))*(1-t)+(z-.225)*t**1.48,w,.024+.014*(1-t)
 loft('Fascia • '+str(i+1),3,band)
 for k in [-.58,0,.58]:
  def fiber(t):
   x,y,c,w,h=band(t)
   return x,y-h*(1-k*k)**.5,c+k*w,.009,.006
  loft('Fascicle',3,fiber,24,6)
for name,z,w,h,y in [('Abductor hallucis',.83,.19,.155,.265),('Abductor digiti minimi',-.81,.145,.108,.17),('Flexor digitorum brevis',-.13,.31,.118,.17)]:
 def belly(t):
  s=sin(pi*t)**.72
  return -1.95+(3.58+.17*z)*t,.145+y*s,.12*(1-t)+z*(1-(1-t)**2),.028+w*s,.025+h*s
 loft(name,6,belly)
 for k in range(-3,4):
  def strand(t):
   x,a,c,w,h=belly(t);u=k*.24
   return x,a-h*(1-u*u)**.5,c+u*w,.013,.009
  loft(name+' fibers',6,strand,24,6)
open('new','wb').write(out)
b.context.scene.frame_end=100
b.context.scene.frame_set(1)
for screen in b.data.screens:
 for area in screen.areas:
  if area.type=='VIEW_3D':
   space=area.spaces.active;space.overlay.show_overlays=False;space.shading.color_type='MATERIAL';space.shading.show_cavity=True
   from mathutils import Vector
   space.region_3d.view_rotation=Vector((0,1,.8)).to_track_quat('-Z','Y')
   space.region_3d.view_distance=7;space.region_3d.view_location=(0,0,1.3)
b.ops.wm.save_as_mainfile(filepath=b.path.abspath('//RightFoot.blend') if b.data.filepath else __import__('os').path.abspath('RightFoot.blend'),compress=True)
