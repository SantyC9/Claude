#!/usr/bin/env python3
"""World-scale 0.166-stud flush micro-stud, isolated Cycles AO, and baked Solid-Mode Cavity PBR baker (v2.0).

Distilled from the owner-approved Blast for Monsters masters (Acorn Boar -> Bone Chief).
Generates crisp, un-stretched square micro-studs directly in 3D world space per face,
blends isolated Cycles AO with cool crevice tinting, bakes Blender Solid-Mode Cavity outlines
(crisp white/pastel convex ridge highlights + crisp dark concave valley creases) permanently
into `_color.png` so they appear in Material Preview, GLB, and Roblox Studio, enforces a strict
stud-free flat normal mask on eyes/mouth/fangs/nostrils/dark outlines, and dilates UV gutters
via Euclidean Distance Transform (16.5 px).

Usage:
  1. Print the live-Blender helper snippet that exports mesh.json + isolated Cycles ao.npy:
       python bake_world_studs_pbr.py --dump-blender-snippet

  2. Run the PBR baker:
       python bake_world_studs_pbr.py \\
           --mesh-json mesh_export.json \\
           --ao-npy ao.npy \\
           --config-json pbr_config.json \\
           --out-dir export_ready/B01_02_Acorn_Boar \\
           --prefix Acorn_Boar
"""

from __future__ import annotations

import argparse
import colorsys
import json
import math
import pathlib
import sys
from typing import Any

import numpy as np
from PIL import Image
from scipy.ndimage import distance_transform_edt


BLENDER_EXTRACT_SNIPPET = r'''
# === LIVE BLENDER 5.3 HELPER: Export triangulated mesh_export.json + isolated Cycles ao.npy ===
# Run inside Live Blender MCP (port 9876) on your UV-unwrapped approved clay scene.
# Never modifies original meshes or vertices.
import bpy, bmesh, json, math, os
import numpy as np

OUT_DIR = r"C:/Users/User/Downloads/GPT/CHAT GPT/Fish a Brainrot/blast_v1/monsters_96_factory/models/<CODE>/step4_work"
os.makedirs(OUT_DIR, exist_ok=True)
TEX_SIZE = 2048
AO_SAMPLES = 16
AO_DISTANCE = 0.46

meshes = [o for o in bpy.context.scene.objects if o.type == "MESH" and not o.hide_viewport]
meshes.sort(key=lambda o: o.name)

# 1. Export per-object geometry, polygon materials, and triangulated UV/tangent data
export_data = {}
for ob in meshes:
    me = ob.data
    me.calc_tangents(uvmap=me.uv_layers.active.name)
    mw = ob.matrix_world
    nmat = mw.to_3x3().inverted().transposed()
    verts = [list(mw @ v.co) for v in me.vertices]
    polys = [list(p.vertices) for p in me.polygons]
    mats = [p.material_index for p in me.polygons]
    slots = [s.material.name if s.material else "00_Default" for s in ob.material_slots]

    uv_layer = me.uv_layers.active.data
    tris = []
    me.calc_loop_triangles()
    for lt in me.loop_triangles:
        p = me.polygons[lt.polygon_index]
        n = (nmat @ p.normal).normalized()
        lids = list(lt.loops)
        ids = [me.loops[li].vertex_index for li in lids]
        uvs = [[uv_layer[li].uv.x * TEX_SIZE, uv_layer[li].uv.y * TEX_SIZE] for li in lids]
        tans = [list((mw.to_3x3() @ me.loops[li].tangent).normalized()) for li in lids]
        tris.append({"pi": lt.polygon_index, "ids": ids, "uv": uvs, "n": list(n), "tan": tans})
    me.free_tangents()
    export_data[ob.name] = {"v": verts, "f": polys, "m": mats, "slots": slots, "tris": tris}

with open(os.path.join(OUT_DIR, "mesh_export.json"), "w", encoding="utf-8") as fh:
    json.dump(export_data, fh, separators=(",", ":"))
print("Saved mesh_export.json for", len(export_data), "meshes")

# 2. Isolated / Exploded-Grid Cycles AO Bake (zero backface black bleed between armor slabs!)
bm_all = bmesh.new()
uv_dest = bm_all.loops.layers.uv.new("UVMap")
for idx, ob in enumerate(meshes):
    ox, oy = 24.0 * (idx % 8), 24.0 * (idx // 8)
    me = ob.data
    bm_tmp = bmesh.new()
    bm_tmp.from_mesh(me)
    bmesh.ops.triangulate(bm_tmp, faces=bm_tmp.faces[:])
    uv_src = bm_tmp.loops.layers.uv.active
    mw = ob.matrix_world
    vmap = {}
    for v in bm_tmp.verts:
        co = mw @ v.co
        co.x += ox
        co.y += oy
        vmap[v.index] = bm_all.verts.new(co)
    bm_all.verts.ensure_lookup_table()
    for f in bm_tmp.faces:
        try:
            nf = bm_all.faces.new([vmap[v.index] for v in f.verts])
        except ValueError:
            continue
        nf.smooth = False
        for nl, ol in zip(nf.loops, f.loops):
            nl[uv_dest].uv = ol[uv_src].uv.copy()
    bm_tmp.free()

bake_me = bpy.data.meshes.new("_TempIsolatedAO_Mesh")
bm_all.to_mesh(bake_me)
bm_all.free()
bake_ob = bpy.data.objects.new("_TempIsolatedAO", bake_me)
bpy.context.scene.collection.objects.link(bake_ob)

ao_img = bpy.data.images.new("_TempIsolatedAO_Img", width=TEX_SIZE, height=TEX_SIZE, alpha=False, float_buffer=True)
ao_img.colorspace_settings.name = "Non-Color"
mat = bpy.data.materials.new("_TempIsolatedAO_Mat")
mat.use_nodes = True
nodes = mat.node_tree.nodes
img_node = nodes.new("ShaderNodeTexImage")
img_node.image = ao_img
nodes.active = img_node
bake_ob.data.materials.append(mat)

orig_hide = {o.name: o.hide_render for o in bpy.context.scene.objects}
for o in bpy.context.scene.objects:
    o.hide_render = (o != bake_ob)

sc = bpy.context.scene
prev_engine = sc.render.engine
sc.render.engine = "CYCLES"
sc.cycles.device = "CPU"
sc.cycles.samples = AO_SAMPLES
sc.world.light_settings.distance = AO_DISTANCE
sc.render.bake.margin = 16
sc.render.bake.margin_type = "EXTEND"
sc.render.bake.use_selected_to_active = False

bpy.ops.object.select_all(action="DESELECT")
bake_ob.select_set(True)
bpy.context.view_layer.objects.active = bake_ob
bpy.ops.object.bake(type="AO")

px = np.array(ao_img.pixels[:], dtype=np.float32).reshape((TEX_SIZE, TEX_SIZE, 4))[:, :, 0]
np.save(os.path.join(OUT_DIR, "ao.npy"), px)
print("Saved ao.npy shape=", px.shape, "min/med/max=", float(px.min()), float(np.median(px)), float(px.max()))

# Cleanup temporary bake assets & restore original scene visibility
for o in bpy.context.scene.objects:
    if o.name in orig_hide:
        o.hide_render = orig_hide[o.name]
sc.render.engine = prev_engine
bpy.data.objects.remove(bake_ob, do_unlink=True)
bpy.data.meshes.remove(bake_me, do_unlink=True)
bpy.data.materials.remove(mat, do_unlink=True)
bpy.data.images.remove(ao_img, do_unlink=True)
'''.strip()


def srgb_to_linear(arr: np.ndarray) -> np.ndarray:
    a = np.asarray(arr, dtype=np.float64) / 255.0
    return np.where(a < 0.04045, a / 12.92, ((a + 0.055) / 1.055) ** 2.4)


def linear_to_srgb_f(arr: np.ndarray) -> np.ndarray:
    a = np.clip(np.asarray(arr, dtype=np.float64), 0.0, 1.0)
    return np.where(a <= 0.0031308, 12.92 * a, 1.055 * (a ** (1.0 / 2.4)) - 0.055)


def linear_to_srgb_u8(arr: np.ndarray) -> np.ndarray:
    return np.uint8(np.clip(np.round(255.0 * linear_to_srgb_f(arr)), 0, 255))


def smoothstep(edge0: float, edge1: float, x: float) -> float:
    t = max(0.0, min(1.0, (x - edge0) / max(edge1 - edge0, 1e-8)))
    return t * t * (3.0 - 2.0 * t)


def unit(arr: np.ndarray) -> np.ndarray:
    norm = np.linalg.norm(arr, axis=-1, keepdims=True)
    return arr / np.maximum(norm, 1e-10)


def sample_sheet_median(img_arr: np.ndarray, x: int, y: int, half: int = 3) -> list[float]:
    h, w = img_arr.shape[:2]
    y0, y1 = max(0, y - half), min(h, y + half + 1)
    x0, x1 = max(0, x - half), min(w, x + half + 1)
    patch = img_arr[y0:y1, x0:x1, :3]
    return np.median(patch, axis=(0, 1)).tolist()


def apply_hsv_scale(srgb: list[float], sat_scale: float = 1.0, val_scale: float = 1.0) -> list[float]:
    if abs(sat_scale - 1.0) < 1e-6 and abs(val_scale - 1.0) < 1e-6:
        return srgb
    r, g, b = (max(0.0, min(1.0, c / 255.0)) for c in srgb)
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    s = max(0.0, min(1.0, s * sat_scale))
    v = max(0.0, min(1.0, v * val_scale))
    rr, gg, bb = colorsys.hsv_to_rgb(h, s, v)
    return [round(rr * 255.0, 2), round(gg * 255.0, 2), round(bb * 255.0, 2)]


def resolve_material_table(cfg: dict[str, Any]) -> dict[str, dict[str, Any]]:
    ref_arr = None
    if cfg.get("ref_image"):
        ref_path = pathlib.Path(cfg["ref_image"])
        if not ref_path.is_file():
            raise FileNotFoundError(f"Reference image not found: {ref_path}")
        ref_arr = np.asarray(Image.open(ref_path).convert("RGB"))

    global_sat = float(cfg.get("albedo_sat_scale", 1.0))
    global_val = float(cfg.get("albedo_value_scale", 1.0))

    resolved: dict[str, dict[str, Any]] = {}
    for mat_key, spec in cfg.get("materials", {}).items():
        if "sample_xy" in spec:
            if ref_arr is None:
                raise ValueError(f"Material '{mat_key}' uses sample_xy but 'ref_image' is missing.")
            x, y = int(spec["sample_xy"][0]), int(spec["sample_xy"][1])
            raw_srgb = sample_sheet_median(ref_arr, x, y, half=int(spec.get("sample_radius", 3)))
        elif "srgb" in spec:
            raw_srgb = [float(c) for c in spec["srgb"]]
        else:
            raise ValueError(f"Material '{mat_key}' must define either 'srgb' or 'sample_xy'.")

        is_emissive = bool(spec.get("emissive", False))
        sat_scale = 1.0 if is_emissive else float(spec.get("albedo_sat_scale", global_sat))
        val_scale = 1.0 if is_emissive else float(spec.get("albedo_value_scale", global_val))
        srgb = apply_hsv_scale(raw_srgb, sat_scale=sat_scale, val_scale=val_scale)

        resolved[mat_key] = {
            "raw_srgb": raw_srgb,
            "srgb": srgb,
            "linear": srgb_to_linear(np.array(srgb, dtype=np.float64)),
            "roughness": float(spec.get("roughness", 0.85)),
            "stud_free": bool(spec.get("stud_free", False)),
            "skip_ridge": bool(spec.get("skip_ridge", False)),
            "emissive": is_emissive,
            "luma_floor": spec.get("luma_floor", None),
        }
    return resolved


def match_material(slot_name: str, mat_table: dict[str, dict[str, Any]]) -> tuple[str, dict[str, Any]]:
    if slot_name in mat_table:
        return slot_name, mat_table[slot_name]
    for key, val in mat_table.items():
        if slot_name.startswith(key) or key in slot_name:
            return key, val
    if "__default__" in mat_table:
        return "__default__", mat_table["__default__"]
    raise KeyError(f"Material slot '{slot_name}' not found in config 'materials' (and no '__default__' fallback).")


def bake_pbr(
    mesh_data: dict[str, Any],
    ao_map: np.ndarray,
    cfg: dict[str, Any],
    out_dir: pathlib.Path,
    prefix: str,
    size: int = 2048,
    pitch: float = 0.166,
    pad_ratio: float = 0.44,
    ao_floor: float = 0.45,
    ao_strength: float = 0.50,
    ridge_boost: float = 0.12,
    bleed_px: float = 16.5,
    normal_strength: float = 0.88,
    cavity_ridge_strength: float | None = None,
    cavity_ridge_width: float | None = None,
    cavity_valley_strength: float | None = None,
    cavity_valley_width: float | None = None,
) -> dict[str, Any]:
    mat_table = resolve_material_table(cfg)
    cool_tint = np.array(cfg.get("ao_cool_tint", [0.85, 0.82, 0.92]), dtype=np.float64)
    default_luma_floor = float(cfg.get("default_luma_floor", 0.060))
    stud_free_obj_prefixes = tuple(cfg.get("stud_free_object_prefixes", []))
    stud_free_y_rules = cfg.get("stud_free_y_rules", [])

    # Baked Blender Solid-Mode Cavity Outlines (v2.0 Owner Mandate 2026-12-28)
    # Produces crisp white/pastel convex ridge outlines + crisp dark concave valley creases
    # permanently inside _color.png (visible in Material Preview, GLB, and Roblox Studio!).
    c_ridge_str = float(cfg.get("cavity_ridge_strength", 0.44)) if cavity_ridge_strength is None else float(cavity_ridge_strength)
    c_ridge_w = float(cfg.get("cavity_ridge_width", 0.026)) if cavity_ridge_width is None else float(cavity_ridge_width)
    c_ridge_core = float(cfg.get("cavity_ridge_core", min(0.008, c_ridge_w * 0.31)))
    c_ridge_bright_boost = float(cfg.get("cavity_ridge_bright_boost", 0.20))
    c_valley_str = float(cfg.get("cavity_valley_strength", 0.38)) if cavity_valley_strength is None else float(cavity_valley_strength)
    c_valley_w = float(cfg.get("cavity_valley_width", 0.032)) if cavity_valley_width is None else float(cavity_valley_width)
    c_valley_core = float(cfg.get("cavity_valley_core", min(0.009, c_valley_w * 0.28)))
    c_min_angle = float(cfg.get("cavity_min_angle_rad", 0.14))  # ~8 deg: catches muscle facets, skips flat diagonals

    # Stud pad bevel bounds scaled proportionally from the proven 44% pad baseline
    # Baseline (pad_ratio = 0.44): outer = 0.226, inner = 0.118, bevel_width = 0.019
    scale_pad = pad_ratio / 0.44
    outer_r = 0.226 * scale_pad
    inner_r = 0.118 * scale_pad
    bevel_w = 0.019 * scale_pad

    bg_rgb = cfg.get("background_srgb", [161, 69, 47])
    color = np.empty((size, size, 3), dtype=np.uint8)
    color[:] = bg_rgb
    normal = np.empty((size, size, 3), dtype=np.uint8)
    normal[:] = (127, 127, 255)
    rough = np.full((size, size), 217, dtype=np.uint8)

    valid = np.zeros((size, size), dtype=np.int32)
    smooth_mask = np.zeros((size, size), dtype=bool)
    cavity_mask = np.zeros((size, size), dtype=bool)
    key_to_id = {k: i + 1 for i, k in enumerate(mat_table.keys())}

    samples = [(-0.25, -0.25), (-0.25, 0.25), (0.25, -0.25), (0.25, 0.25)]
    luma_weights = np.array([0.2126, 0.7152, 0.0722], dtype=np.float64)

    for obj_name, obj in mesh_data.items():
        verts = np.asarray(obj["v"], dtype=np.float64)
        edges: dict[tuple[int, int], int] = {}
        for poly_idx, face in enumerate(obj["f"]):
            n_f = len(face)
            for idx_e in range(n_f):
                edges[(face[idx_e], face[(idx_e + 1) % n_f])] = poly_idx

        poly_norms: dict[int, np.ndarray] = {}
        for tri in obj["tris"]:
            poly_norms[tri["pi"]] = unit(np.asarray(tri["n"], dtype=np.float64))

        obj_ctr = verts.mean(axis=0)
        obj_stud_free = obj_name.startswith(stud_free_obj_prefixes) if stud_free_obj_prefixes else False

        for tri in obj["tris"]:
            pi = tri["pi"]
            ids = tri["ids"]
            n = poly_norms[pi]
            slot_name = obj["slots"][obj["m"][pi]]
            mat_key, mat_spec = match_material(slot_name, mat_table)
            mat_id = key_to_id[mat_key]

            xyz = verts[ids]
            uv = np.asarray(tri["uv"], dtype=np.float64)

            is_free = bool(mat_spec["stud_free"] or mat_spec["emissive"] or obj_stud_free)
            if not is_free and stud_free_y_rules:
                mean_y = float(xyz[:, 1].mean())
                for rule in stud_free_y_rules:
                    if rule.get("material") == mat_key:
                        if "y_lt" in rule and mean_y < float(rule["y_lt"]):
                            is_free = True
                        if "y_gt" in rule and mean_y > float(rule["y_gt"]):
                            is_free = True

            x0 = max(0, int(math.floor(uv[:, 0].min())))
            y0 = max(0, int(math.floor(uv[:, 1].min())))
            x1 = min(size, int(math.ceil(uv[:, 0].max())))
            y1 = min(size, int(math.ceil(uv[:, 1].max())))
            if x1 <= x0 or y1 <= y0:
                continue

            duv = uv[1:] - uv[0]
            if abs(float(np.linalg.det(duv))) < 1e-12:
                continue
            mat_inv = np.linalg.inv(duv)

            yy, xx = np.mgrid[y0:y1, x0:x1]
            ab = (np.stack([xx, yy], axis=-1) + 0.5 - uv[0]) @ mat_inv
            mask = (ab.min(axis=2) >= -1e-8) & (ab.sum(axis=2) <= 1.00000001)
            if not np.any(mask):
                continue

            yy = yy[mask]
            xx = xx[mask]
            ab_m = ab[mask]
            bary = np.column_stack([1.0 - ab_m.sum(axis=1), ab_m])
            pos = bary @ xyz

            valid[yy, xx] = mat_id
            smooth_mask[yy, xx] = is_free
            rough[yy, xx] = int(round(mat_spec["roughness"] * 255.0))

            # 1. Isolated Cycles AO with cool crevice tint
            ao_term = np.maximum(ao_floor, ao_map[yy, xx, None])
            ao_mult = (1.0 - ao_strength) + ao_strength * ao_term * cool_tint
            base = ao_mult * mat_spec["linear"]

            # 2. Optional linear luminance floor on dark studded surfaces (ONLY near-black <= 0.045)
            floor_val = mat_spec["luma_floor"]
            if floor_val is True:
                floor_val = default_luma_floor
            if isinstance(floor_val, (int, float)) and floor_val > 0.0:
                luma = np.maximum(base @ luma_weights, 1e-10)
                base = base * np.maximum(1.0, float(floor_val) / luma)[:, None]

            if mat_spec["emissive"]:
                base[:] = mat_spec["linear"]

            # 3. World-scale 4x-supersampled flush square micro-studs (zero foreshortening)
            if not is_free:
                axis = int(np.argmax(np.abs(n)))
                d_vec = np.eye(3)[axis] * (1.0 if n[axis] >= 0.0 else -1.0)
                ref_v = np.eye(3)[1 if axis == 2 else 2]
                ref_u = np.cross(ref_v, d_vec)
                denom = max(1.0 + float(n @ d_vec), 1e-6)
                u_vec = ref_u - (float(ref_u @ n) / denom) * (n + d_vec)
                u_vec = unit(u_vec)
                w_vec = unit(np.cross(n, u_vec))
                plane = np.stack([u_vec, w_vec], axis=1)

                cells = ((pos - obj_ctr) @ plane + obj_ctr @ np.stack([ref_u, ref_v], axis=1)) / pitch
                delta = mat_inv @ (xyz[1:] - xyz[0])
                deriv = (delta @ plane) / pitch

                if tri.get("tan"):
                    t_vec = unit(bary @ np.asarray(tri["tan"], dtype=np.float64))
                else:
                    t_raw = delta[0] - n * float(delta[0] @ n)
                    t_vec = np.broadcast_to(unit(t_raw), pos.shape)
                b_vec = np.cross(n, t_vec)

                grad = np.zeros_like(cells)
                rim = np.zeros(len(cells), dtype=np.float64)
                for ox, oy in samples:
                    off = np.array([ox, oy], dtype=np.float64)
                    z = (cells + off @ deriv + 0.5) % 1.0 - 0.5
                    mag = np.abs(z)
                    s_max = mag.max(axis=1)
                    sd = np.sign(z)
                    vec = sd * np.clip(0.5 + (mag - mag[:, ::-1]) * 38.0, 0.0, 1.0)
                    bevel = np.clip(
                        np.minimum((outer_r - s_max) / bevel_w, (s_max - inner_r) / bevel_w),
                        0.0,
                        1.0,
                    )
                    grad += vec * bevel[:, None] / len(samples)
                    light = vec[:, 1] - vec[:, 0]
                    rim += np.where(light > 0.0, 0.10, 0.12) * light * bevel / len(samples)

                q_world = grad @ plane.T
                xy_tan = np.column_stack([(q_world * t_vec).sum(axis=1), (q_world * b_vec).sum(axis=1)]) * normal_strength
                ts = unit(np.column_stack([xy_tan, np.ones(len(xy_tan), dtype=np.float64)]))
                normal[yy, xx] = np.uint8(np.clip(127.5 + 127.5 * ts, 0, 255))
                base = base * (1.0 + rim[:, None])

            # 4. Baked Blender Solid-Mode Cavity Outlines (Convex Ridge + Concave Valley in sRGB)
            # Applied after micro-stud rim so crisp facet outlines pop cleanly in Material Preview,
            # GLB, and Roblox Studio Noon lighting without shifting median face color!
            srgb = linear_to_srgb_f(base)
            if not mat_spec["skip_ridge"] and not mat_spec["emissive"] and (c_ridge_str > 0.0 or c_valley_str > 0.0):
                hi = np.zeros(len(yy), dtype=np.float64)
                lo = np.zeros(len(yy), dtype=np.float64)
                for edge_i in range(3):
                    a_idx, b_idx = ids[edge_i - 2], ids[edge_i - 1]
                    if (b_idx, a_idx) not in edges:
                        continue
                    nb_norm = poly_norms[edges[(b_idx, a_idx)]]
                    edge_dir = unit(verts[b_idx] - verts[a_idx])
                    bend = float(np.cross(n, nb_norm) @ edge_dir)
                    theta = math.atan2(bend, float(n @ nb_norm))
                    if abs(theta) < c_min_angle:
                        continue
                    alt = float(np.linalg.norm(np.cross(xyz[edge_i] - verts[a_idx], edge_dir)))
                    dist_edge = bary[:, edge_i] * alt
                    if theta > 0.0 and c_ridge_str > 0.0:
                        ang_w = smoothstep(c_min_angle, 0.85, theta)
                        edge_prof = np.clip((c_ridge_w - dist_edge) / max(c_ridge_w - c_ridge_core, 1e-6), 0.0, 1.0)
                        hi = np.maximum(hi, ang_w * (edge_prof ** 1.3))
                    elif theta < 0.0 and c_valley_str > 0.0:
                        ang_w = smoothstep(c_min_angle, 0.90, -theta)
                        edge_prof = np.clip((c_valley_w - dist_edge) / max(c_valley_w - c_valley_core, 1e-6), 0.0, 1.0)
                        lo = np.maximum(lo, ang_w * (edge_prof ** 1.2))
                if np.any(lo > 0.0):
                    srgb = srgb * (1.0 - c_valley_str * lo[:, None])
                if np.any(hi > 0.0):
                    lum_s = 0.2126 * srgb[:, 0] + 0.7152 * srgb[:, 1] + 0.0722 * srgb[:, 2]
                    eff_ridge = c_ridge_str + c_ridge_bright_boost * np.clip((lum_s - 0.55) / 0.35, 0.0, 1.0)
                    srgb = srgb + (1.0 - srgb) * (eff_ridge * hi)[:, None]
                cavity_mask[yy, xx] = (hi > 0.08) | (lo > 0.08)

            color[yy, xx] = np.uint8(np.clip(np.round(255.0 * srgb), 0, 255))

    # Strict audit BEFORE dilation
    exempt_count = int(smooth_mask.sum())
    studded_mask = (valid > 0) & (~smooth_mask)
    studded_count = int(studded_mask.sum())
    occupied_count = int((valid > 0).sum())
    cavity_texels = int(cavity_mask.sum())
    cavity_ratio = float(cavity_texels / occupied_count) if occupied_count > 0 else 0.0
    flat_exempt = bool(np.all(normal[smooth_mask] == np.array([127, 127, 255], dtype=np.uint8))) if exempt_count > 0 else True
    uv_fill = float(np.mean(valid > 0))
    non_flat_ratio = float(np.mean(normal[:, :, 2] < 254))
    non_flat_studded_ratio = float(np.mean(normal[studded_mask, 2] < 254)) if studded_count > 0 else 0.0
    normal_xy_std = float(np.std(normal[studded_mask, :2].astype(np.float64) / 255.0)) if studded_count > 0 else 0.0

    # 5. Exact 16.5 px EDT gutter dilation (zero dark mipmap bleeding!)
    dist, (iy, ix) = distance_transform_edt(valid == 0, return_indices=True)
    pad = (dist <= bleed_px) & (dist > 0)
    for arr in (color, normal, rough):
        arr[pad] = arr[iy[pad], ix[pad]]

    out_dir.mkdir(parents=True, exist_ok=True)
    color_path = out_dir / f"{prefix}_color.png"
    normal_path = out_dir / f"{prefix}_normal.png"
    rough_path = out_dir / f"{prefix}_roughness.png"
    Image.fromarray(color[::-1]).save(color_path, compress_level=3)
    Image.fromarray(normal[::-1]).save(normal_path, compress_level=3)
    Image.fromarray(rough[::-1]).save(rough_path, compress_level=3)

    luma_report: dict[str, list[float]] = {}
    hsv_report: dict[str, dict[str, Any]] = {}
    overbright_warnings: list[str] = []
    for mat_key, mid in key_to_id.items():
        m_px = valid == mid
        if np.any(m_px):
            c_m = color[m_px]
            lum = srgb_to_linear(c_m) @ luma_weights
            luma_report[mat_key] = np.round(np.percentile(lum, [0, 50, 100]), 4).tolist()
            f_rgb = c_m.astype(np.float64) / 255.0
            mx = f_rgb.max(axis=1)
            mn = f_rgb.min(axis=1)
            sat = np.where(mx > 1e-6, (mx - mn) / mx, 0.0)
            med_s = round(float(np.median(sat)), 4)
            med_v = round(float(np.median(mx)), 4)
            med_rgb = [round(float(x), 1) for x in np.median(c_m, axis=0)]
            hsv_report[mat_key] = {"med_srgb": med_rgb, "med_S": med_s, "med_V": med_v}
            if not mat_table[mat_key]["emissive"] and med_s > 0.90 and med_v > 0.55:
                overbright_warnings.append(
                    f"{mat_key}: med_S={med_s:.3f}, med_V={med_v:.3f} (hot/over-saturated risk vs Hero & Studio +0.24 sat; consider albedo_value_scale/albedo_sat_scale 0.84-0.92)"
                )

    audit = {
        "prefix": prefix,
        "resolution": size,
        "pitch_studs": pitch,
        "stud_width_studs": round(pitch * pad_ratio, 5),
        "pad_ratio": pad_ratio,
        "ao_floor": ao_floor,
        "ao_strength": ao_strength,
        "ridge_boost": ridge_boost,
        "cavity_ridge_strength": c_ridge_str,
        "cavity_ridge_width": c_ridge_w,
        "cavity_valley_strength": c_valley_str,
        "cavity_valley_width": c_valley_w,
        "cavity_outlined_texels": cavity_texels,
        "cavity_outlined_ratio": round(cavity_ratio, 5),
        "bleed_px": bleed_px,
        "uv_fill_ratio": round(uv_fill, 5),
        "non_flat_normal_ratio": round(non_flat_ratio, 5),
        "non_flat_studded_ratio": round(non_flat_studded_ratio, 5),
        "normal_xy_std": round(normal_xy_std, 5),
        "studded_texels": studded_count,
        "exempt_texels": exempt_count,
        "flat_exempt": flat_exempt,
        "material_luma_percentiles": luma_report,
        "material_hsv_medians": hsv_report,
        "overbright_oversaturated_warnings": overbright_warnings,
        "outputs": {
            "color": str(color_path),
            "normal": str(normal_path),
            "roughness": str(rough_path),
        },
        "passed": bool(
            flat_exempt
            and uv_fill > 0.25
            and (studded_count == 0 or non_flat_studded_ratio > 0.10)
            and ((c_ridge_str <= 0.0 and c_valley_str <= 0.0) or cavity_ratio > 0.04)
        ),
    }
    audit_path = out_dir / "Texture_audit.json"
    audit_path.write_text(json.dumps(audit, indent=2), encoding="utf-8")
    return audit


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Bake Blast for Monsters world-scale 0.166-stud micro-studs + isolated Cycles AO + convex ridge PBR maps."
    )
    p.add_argument("--dump-blender-snippet", action="store_true", help="Print the live-Blender mesh/AO export snippet and exit.")
    p.add_argument("--mesh-json", type=pathlib.Path, help="Path to mesh_export.json generated from Live Blender.")
    p.add_argument("--ao-npy", type=pathlib.Path, help="Path to isolated Cycles ao.npy float map (defaults to 1.0 if omitted).")
    p.add_argument("--config-json", type=pathlib.Path, help="Material palette, roughness, and stud-free mask config JSON.")
    p.add_argument("--out-dir", type=pathlib.Path, help="Output directory for <prefix>_color/normal/roughness.png.")
    p.add_argument("--prefix", type=str, help="Filename prefix (e.g., Acorn_Boar).")
    p.add_argument("--size", type=int, default=2048, help="Texture resolution (default: 2048).")
    p.add_argument("--pitch", type=float, default=0.166, help="World-space micro-stud pitch in studs (default: 0.166).")
    p.add_argument("--pad-ratio", type=float, default=0.44, help="Stud pad width ratio relative to pitch (default: 0.44).")
    p.add_argument("--ao-floor", type=float, default=0.45, help="Minimum AO floor (default: 0.45).")
    p.add_argument("--ao-strength", type=float, default=0.50, help="AO blend weight (default: 0.50).")
    p.add_argument("--ridge-boost", type=float, default=0.12, help="Legacy flag retained for CLI compatibility (use --cavity-ridge-strength).")
    p.add_argument("--cavity-ridge-strength", type=float, default=None, help="Baked Solid-Mode convex ridge outline blend toward white (default: 0.44).")
    p.add_argument("--cavity-ridge-width", type=float, default=None, help="Convex ridge outline width in studs (default: 0.026).")
    p.add_argument("--cavity-valley-strength", type=float, default=None, help="Baked Solid-Mode concave valley crease darkening (default: 0.38).")
    p.add_argument("--cavity-valley-width", type=float, default=None, help="Concave valley crease width in studs (default: 0.032).")
    p.add_argument("--bleed-px", type=float, default=16.5, help="EDT gutter dilation in pixels (default: 16.5).")
    p.add_argument("--normal-strength", type=float, default=0.88, help="Stud normal slope multiplier (default: 0.88).")
    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.dump_blender_snippet:
        print(BLENDER_EXTRACT_SNIPPET)
        return 0

    missing = [flag for flag in ("mesh_json", "config_json", "out_dir", "prefix") if getattr(args, flag) is None]
    if missing:
        parser.error(f"Missing required arguments: {', '.join('--' + m.replace('_', '-') for m in missing)}")

    mesh_data = json.loads(args.mesh_json.read_text(encoding="utf-8"))
    cfg = json.loads(args.config_json.read_text(encoding="utf-8"))

    if args.ao_npy and args.ao_npy.is_file():
        ao_map = np.load(args.ao_npy).astype(np.float64)
        if ao_map.shape != (args.size, args.size):
            raise ValueError(f"ao.npy shape {ao_map.shape} does not match --size {args.size}")
    else:
        print("[WARN] --ao-npy not provided; falling back to flat AO = 1.0.", file=sys.stderr)
        ao_map = np.ones((args.size, args.size), dtype=np.float64)

    audit = bake_pbr(
        mesh_data=mesh_data,
        ao_map=ao_map,
        cfg=cfg,
        out_dir=args.out_dir,
        prefix=args.prefix,
        size=args.size,
        pitch=args.pitch,
        pad_ratio=args.pad_ratio,
        ao_floor=args.ao_floor,
        ao_strength=args.ao_strength,
        ridge_boost=args.ridge_boost,
        bleed_px=args.bleed_px,
        normal_strength=args.normal_strength,
        cavity_ridge_strength=args.cavity_ridge_strength,
        cavity_ridge_width=args.cavity_ridge_width,
        cavity_valley_strength=args.cavity_valley_strength,
        cavity_valley_width=args.cavity_valley_width,
    )
    print(json.dumps(audit, indent=2))
    return 0 if audit["passed"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
