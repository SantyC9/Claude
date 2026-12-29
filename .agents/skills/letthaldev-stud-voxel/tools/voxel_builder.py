"""Original Stud + Voxel example. Z-up build; GLB export converted to Y-up. No external assets."""
from pathlib import Path
import math, json, numpy as np, trimesh
from PIL import Image, ImageDraw
from collections import defaultdict
from trimesh.visual.texture import TextureVisuals
from trimesh.visual.material import PBRMaterial
P=Path(__file__).parent
# palette: base RGB, stud treatment, emissive
M={
 'stone':('#677888',True,None),'stone_light':('#93a4aa',True,None),'slate':('#354a55',True,None),
 'stone_dark':('#435762',True,None),'stone_warm':('#a69a79',True,None),
 'wood':('#795039',True,None),'wood_light':('#b3814d',True,None),'wood_dark':('#493b30',True,None),
 'brass':('#cba35b',False,None),'brass_dark':('#886842',False,None),
 'moss':('#587f49',True,None),'leaf':('#78a952',True,None),'leaf_light':('#a5c66a',True,None),
 'jade':('#247d75',True,None),'jade_light':('#66c9ac',False,None),
 'glow':('#9cf4d6',False,(.19,.57,.37)),'amber':('#ffcf7e',False,(.8,.37,.09)),
 'rune_dark':('#233a3c',False,None),'rope':('#c1a477',False,None),
 'ground':('#84957e',True,None)}

def rgb(hex): return np.array([int(hex[i:i+2],16) for i in (1,3,5)],dtype=float)
def tile(base,stud):
 c=rgb(base); N=128
 a=np.zeros((N,N,3),dtype=np.uint8); a[:]=c.astype('uint8'); im=Image.fromarray(a); d=ImageDraw.Draw(im)
 if stud:
  # one small square relief per tile; no physical stud geometry
  def shade(k):return tuple(np.clip(c*k,0,255).astype('uint8'))
  d.rectangle([42,45,91,94],fill=shade(.77)); d.rectangle([39,40,87,87],fill=shade(.94));
  d.polygon([(39,40),(87,40),(80,47),(46,47),(46,80),(39,87)],fill=shade(1.13))
  d.polygon([(87,40),(87,87),(39,87),(46,80),(80,80),(80,47)],fill=shade(.87))
  d.rectangle([47,48,79,79],fill=shade(1.04))
 return im
textures={n:tile(c,s) for n,(c,s,e) in M.items()}
parts=[]
def add(name,mat,v,f):
 m=trimesh.Trimesh(vertices=v,faces=f,process=False)
 m.fix_normals()
 # split vertices per triangle to preserve independent planar UV islands and flat normals
 v=np.asarray(m.vertices)[m.faces].reshape(-1,3); f=np.arange(len(v)).reshape(-1,3)
 n=np.repeat(m.face_normals,3,axis=0); uv=np.zeros((len(v),2));
 for axis in range(3):
  mask=np.argmax(np.abs(n),axis=1)==axis; axes=[i for i in range(3) if i!=axis]
  uv[mask]=v[mask][:,axes]/.43
 mm=trimesh.Trimesh(v,f,process=False); mm.visual=TextureVisuals(uv=uv,material=PBRMaterial(name=mat,baseColorTexture=textures[mat] if M[mat][1] else None,baseColorFactor=[1.,1.,1.,1.] if M[mat][1] else [*(rgb(M[mat][0])/255),1.],metallicFactor=.15 if 'brass' in mat else 0,roughnessFactor=.65 if 'brass' in mat else .88,emissiveFactor=M[mat][2] or (0,0,0)))
 parts.append((name,mat,mm)); return mm

def box(name,mat,center,extent,rot=0):
 m=trimesh.creation.box(extents=extent)
 if rot: m.apply_transform(trimesh.transformations.rotation_matrix(math.radians(rot),[0,1,0]))
 m.apply_translation(center); return add(name,mat,m.vertices,m.faces)

def beam(name,mat,a,b,w,d=None):
 a,b=np.array(a),np.array(b); vec=b-a; L=np.linalg.norm(vec); mesh=trimesh.creation.box(extents=(w,d or w,L)); mesh.apply_transform(trimesh.geometry.align_vectors([0,0,1],vec));mesh.apply_translation((a+b)/2);return add(name,mat,mesh.vertices,mesh.faces)

def extrude(name,mat,poly,y0,y1):
 # convex polygon in x-z, two caps; no triangulation dependency
 n=len(poly); v=[[x,y,z] for y in (y0,y1) for x,z in poly]; f=[]
 for i in range(1,n-1):f.extend([(0,i+1,i),(n,n+i,n+i+1)])
 for i in range(n):j=(i+1)%n;f.extend([(i,j,n+j),(i,n+j,n+i)])
 return add(name,mat,v,f)

def octa(name,mat,c,r):
 x,y,z=c;rx,ry,rz=r; v=[[x+rx,y,z],[x,y+ry,z],[x-rx,y,z],[x,y-ry,z],[x,y,z+rz],[x,y,z-rz]]; f=[]
 for i in range(4):j=(i+1)%4;f.extend([(i,j,4),(j,i,5)])
 return add(name,mat,v,f)

def wedge(name,mat,a,b,ri,ro,zc,y0,y1):
 poly=[(ri*math.cos(a),zc+ri*math.sin(a)),(ro*math.cos(a),zc+ro*math.sin(a)),(ro*math.cos(b),zc+ro*math.sin(b)),(ri*math.cos(b),zc+ri*math.sin(b))]
 return extrude(name,mat,poly,y0,y1)

def export_asset(path, label):
    path=Path(path); path.parent.mkdir(parents=True,exist_ok=True)
    T=trimesh.transformations.rotation_matrix(-math.pi/2,[1,0,0])
    scene=trimesh.Scene()
    for name,mat,mesh in parts:
        m=mesh.copy();m.apply_transform(T);scene.add_geometry(m,node_name=name,geom_name=name)
    path.write_bytes(scene.export(file_type="glb"))
    for n,im in textures.items():
        (path.parent/"textures").mkdir(exist_ok=True)
        im.save(path.parent/"textures"/f"{n}.png")
    info={"model":label,"source":"original independent share-pack example","nodes":len(parts),
          "triangles":sum(len(m.faces) for _,_,m in parts),"up":"Y",
          "bounds":scene.bounds.tolist(),"uv_pitch":.43}
    (path.parent/"model_info.json").write_text(json.dumps(info,indent=2))
    print(info)
