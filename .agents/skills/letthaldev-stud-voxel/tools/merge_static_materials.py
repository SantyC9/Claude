"""Merge static GLB mesh nodes only when they use identical materials.
Usage: python merge_static_materials.py INPUT.glb OUTPUT.glb
Do not use on skinned assets, moving subassemblies, distinct collision groups or large worlds.
This demonstration flattens node transforms; it does not remove any triangles.
"""
import argparse
from pathlib import Path
from collections import defaultdict
import numpy as np
import trimesh
from trimesh.visual.texture import TextureVisuals

def merge(inp, out):
    src=trimesh.load(inp,force="scene",process=False)
    groups=defaultdict(list)
    for node in src.graph.nodes_geometry:
        tf, key=src.graph[node]
        mesh=src.geometry[key].copy()
        mesh.apply_transform(tf)
        mat=mesh.visual.material
        groups[(str(mat.name),hash(mat))].append(mesh)
    result=trimesh.Scene()
    for i,((name,_),meshes) in enumerate(groups.items()):
        vertices=[]; normals=[]; uv=[]; faces=[]; offset=0
        for mesh in meshes:
            vertices.append(mesh.vertices.copy());normals.append(mesh.vertex_normals.copy())
            u=getattr(mesh.visual,"uv",None)
            uv.append(u.copy() if u is not None else np.zeros((len(mesh.vertices),2)))
            faces.append(mesh.faces+offset);offset+=len(mesh.vertices)
        merged=trimesh.Trimesh(vertices=np.concatenate(vertices),faces=np.concatenate(faces),vertex_normals=np.concatenate(normals),process=False)
        merged.visual=TextureVisuals(uv=np.concatenate(uv),material=meshes[0].visual.material)
        result.add_geometry(merged,node_name=f"Static_{i:02d}_{name}",geom_name=f"Static_{i:02d}_{name}")
    out=Path(out)
    out.write_bytes(result.export(file_type="glb"))
    return result
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("input");p.add_argument("output");a=p.parse_args()
    result=merge(a.input,a.output)
    print("Output mesh nodes:",len(result.graph.nodes_geometry))
