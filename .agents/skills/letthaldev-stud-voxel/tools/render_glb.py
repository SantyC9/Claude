"""Render actual exported mesh data with VTK (offscreen EGL)."""
from pathlib import Path
import numpy as np, trimesh, vtk, math
from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray
from PIL import Image,ImageDraw,ImageFont
import sys
asset=Path(sys.argv[1]).resolve(); P=asset.parent
s=trimesh.load(asset,force='scene',process=False)
T=trimesh.transformations.rotation_matrix(math.pi/2,[1,0,0]);
ren=vtk.vtkRenderer(); ren.SetBackground(.105,.142,.16); ren.SetBackground2(.33,.40,.42); ren.GradientBackgroundOn()
win=vtk.vtkRenderWindow();win.SetOffScreenRendering(1);win.AddRenderer(ren);win.SetSize(960,840);win.SetMultiSamples(4)
ren.AutomaticLightCreationOff()
# use single actor per material for efficient previews
from collections import defaultdict
by=defaultdict(list)
for node in s.graph.nodes_geometry:
 tf,g=s.graph[node];m=s.geometry[g].copy(); m.apply_transform(tf);m.apply_transform(T);by[m.visual.material.name].append(m)

def actor_for(meshes,matname):
 v=np.concatenate([m.vertices for m in meshes]);uv=np.concatenate([m.visual.uv if getattr(m.visual,'uv',None) is not None else np.zeros((len(m.vertices),2)) for m in meshes]);fs=[];off=0
 for m in meshes:fs.append(m.faces+off);off+=len(m.vertices)
 f=np.concatenate(fs);pd=vtk.vtkPolyData();pts=vtk.vtkPoints();pts.SetData(numpy_to_vtk(v,deep=1));pd.SetPoints(pts);cells=vtk.vtkCellArray();cells.SetCells(len(f),numpy_to_vtkIdTypeArray(np.c_[np.full(len(f),3),f].ravel().astype(np.int64),deep=1));pd.SetPolys(cells);pd.GetPointData().SetTCoords(numpy_to_vtk(uv,deep=1));
 normals=vtk.vtkPolyDataNormals();normals.SetInputData(pd);normals.ComputePointNormalsOn();normals.ComputeCellNormalsOn();normals.SplittingOff();normals.Update()
 mapper=vtk.vtkPolyDataMapper();mapper.SetInputConnection(normals.GetOutputPort());actor=vtk.vtkActor();actor.SetMapper(mapper)
 path=P/'textures'/f'{matname}.png';reader=vtk.vtkPNGReader();reader.SetFileName(str(path));reader.Update();tex=vtk.vtkTexture();tex.SetInputConnection(reader.GetOutputPort());tex.RepeatOn();tex.InterpolateOn();tex.MipmapOn();
 if matname not in ['brass','brass_dark','jade_light','glow','amber','rune_dark','rope']:actor.SetTexture(tex)
 prop=actor.GetProperty();prop.SetAmbient(.42);prop.SetDiffuse(.83);prop.SetSpecular(.12);prop.SetSpecularPower(24);prop.SetInterpolationToFlat()
 if matname in ['brass','brass_dark','jade_light','glow','amber','rune_dark','rope']:
  pixel=Image.open(path).getpixel((0,0));prop.SetColor(*(np.array(pixel)/255))
 if matname in ['glow','amber']:prop.SetAmbient(.95);prop.SetDiffuse(.25);prop.SetSpecular(.05)
 ren.AddActor(actor)
 return actor
for name,meshes in by.items():actor_for(meshes,name)

# stage and camera are for previews only.
b=s.bounds; center=(b[0]+b[1])/2
focus=np.array([center[0],-center[2],center[1]])
radius=max(b[1]-b[0])
floor=vtk.vtkCubeSource(); floor.SetCenter(focus[0],focus[1],b[0,1]-.12);floor.SetXLength(radius*20);floor.SetYLength(radius*20);floor.SetZLength(.20)
fm=vtk.vtkPolyDataMapper();fm.SetInputConnection(floor.GetOutputPort());fa=vtk.vtkActor();fa.SetMapper(fm);fa.GetProperty().SetColor(.30,.36,.35);fa.GetProperty().SetAmbient(.5);fa.GetProperty().SetDiffuse(.6);ren.AddActor(fa)
for pos,color,intensity in [((-8,-14,19),(1,.89,.73),1.0),((12,-6,9),(.69,.85,1),.43),((4,9,15),(.8,1,.91),.65)]:
 l=vtk.vtkLight();l.SetLightTypeToSceneLight();l.SetPosition(*(focus+np.array(pos)*radius/8));l.SetFocalPoint(*focus);l.SetColor(*color);l.SetIntensity(intensity);ren.AddLight(l)
steps=vtk.vtkRenderStepsPass();ssao=vtk.vtkSSAOPass();ssao.SetDelegatePass(steps);ssao.SetRadius(radius*.075);ssao.SetBias(.025);ssao.SetKernelSize(48);ssao.SetBlur(True);ren.SetPass(ssao)
cam=ren.GetActiveCamera();cam.ParallelProjectionOn();cam.SetViewUp(0,0,1)
for name,delta in [('Front_34',(1.2,-2.6,1.15)),('Back_34',(-1.35,2.6,1.1))]:
 cam.SetPosition(*(focus+np.array(delta)*radius));cam.SetFocalPoint(*focus);cam.SetParallelScale(radius*.64)
 ren.ResetCameraClippingRange();win.Render();w=vtk.vtkWindowToImageFilter();w.SetInput(win);w.ReadFrontBufferOff();w.Update()
 writer=vtk.vtkPNGWriter();writer.SetFileName(str(P/f'{asset.stem}_{name}.png'));writer.SetInputConnection(w.GetOutputPort());writer.Write()
 print('render',name,flush=True)
