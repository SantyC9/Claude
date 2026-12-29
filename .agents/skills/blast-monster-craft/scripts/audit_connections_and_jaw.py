#!/usr/bin/env python3
"""Deep Clay Connection, Seam-Gap, Belly-Arch, Back-Layering, Top-Silhouette & Jaw-Profile Audit Gate (v2.3).

Designed to run 100% natively inside Live Blender 5.3 MCP (port 9876) OR via
`blender --background --python audit_connections_and_jaw.py -- ...` using ONLY
Blender's built-in `bpy`, `bmesh`, `mathutils.bvhtree`, and `numpy` (no PIL required!).

Why this script exists (Owner Mandates 2026-12-29):
  Coarse `0 floating islands` checks and upper-dorsal-only raycasts miss:
    1. Hanging/floating belly plates under S-curved torsos that touch only at one end
       or touch each other in mid-air without hugging the trunk (`BAD_SK01`).
    2. Narrow open cracks/seams where shoulder collars, mantles, or pauldrons stop
       0.01-0.14 studs short of the dorsal spine (`BAD_SK02`).
    3. Over-buried ribs/trims swallowed deep inside the torso (`BAD_BC03`).
    4. Floating or needle-thin fangs/claws not solidly rooted inside the jaw/paw.
    5. Off-model lower jaws (too long, too thin/straight like a stick `BAD_SK03`,
       flat horizontal shovels `BAD_M01`, or detached hinges) and bulging gullets.
    6. Over-stretched torsos hidden behind a passing claw-to-claw `Left` IoU (`BAD_MG02`),
       over-thick lifted back shingles casting black hollow shadow caves (`BAD_MG01`),
       zero-thickness paper-flat plates (`REF_MG01`), flat shutter bands (`BAD_MG03`),
       and uncovered bare lower rumps peeking out between hind legs (`BAD_MG01`).

Outputs (written to `--out-dir`):
  - `connection_and_jaw_audit.json` : Hard numeric PASS/FAIL + layering/Top metrics + exact (x,y,z) coords.
  - `Audit_Anomalies_ContactSheet.png` : High-res 12-panel (`4x3`) zoomed diagnostic sheet including
      `Left` AND `Top` silhouette overlays vs reference sheet, side-by-side sheet Head/Jaw & Back/Top
      targets, left-facing side head, mouth interior, underside belly arch, shoulder-collar seam,
      dedicated `3x Rear Back & Rump Layering` close-up, dorsal 3/4 layering check, and auto-aimed
      `3x` zooms pointed straight at the #1 and #2 worst detected gaps/anomalies!

Live Blender MCP usage:
    import sys
    sys.path.insert(0, r"C:/Users/User/Downloads/GPT/CHAT GPT/.agents/skills/blast-monster-craft/scripts")
    import audit_connections_and_jaw as acj
    report = acj.run_live_audit(
        out_dir=r"C:/.../models/<CODE>/audit_gate",
        ref_sheet=r"C:/.../monsters_96_sheets/<CODE>.png",
        manifest_json=r"C:/.../models/<CODE>/reference_manifest.json",
        jaw_spec_json=None,   # optional measured target ratios from sheet
    )
    assert report["passed"], report["hard_fails"]

CLI usage:
    blender --background --python audit_connections_and_jaw.py -- \
        --blend path/to/Clay.blend \
        --out-dir path/to/audit_gate \
        --ref-sheet path/to/sheet.png \
        --manifest path/to/reference_manifest.json
"""

from __future__ import annotations

import argparse
import json
import math
import os
import pathlib
import sys
from typing import Any

import bmesh
import bpy
import numpy as np
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree


# ---------------------------------------------------------------------------
# Minimal crisp 5x7 bitmap font (uppercase/digits/symbols) for pure-numpy labels
# ---------------------------------------------------------------------------
_FONT_5X7: dict[str, list[str]] = {
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "B": ["11110", "10001", "10001", "11110", "10001", "10001", "11110"],
    "C": ["01111", "10000", "10000", "10000", "10000", "10000", "01111"],
    "D": ["11110", "10001", "10001", "10001", "10001", "10001", "11110"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "F": ["11111", "10000", "10000", "11110", "10000", "10000", "10000"],
    "G": ["01111", "10000", "10000", "10111", "10001", "10001", "01111"],
    "H": ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
    "I": ["11111", "00100", "00100", "00100", "00100", "00100", "11111"],
    "J": ["00111", "00010", "00010", "00010", "10010", "10010", "01100"],
    "K": ["10001", "10010", "10100", "11000", "10100", "10010", "10001"],
    "L": ["10000", "10000", "10000", "10000", "10000", "10000", "11111"],
    "M": ["10001", "11011", "10101", "10001", "10001", "10001", "10001"],
    "N": ["10001", "11001", "10101", "10011", "10001", "10001", "10001"],
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "P": ["11110", "10001", "10001", "11110", "10000", "10000", "10000"],
    "Q": ["01110", "10001", "10001", "10001", "10101", "10010", "01101"],
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "S": ["01111", "10000", "10000", "01110", "00001", "00001", "11110"],
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    "U": ["10001", "10001", "10001", "10001", "10001", "10001", "01110"],
    "V": ["10001", "10001", "10001", "10001", "10001", "01010", "00100"],
    "W": ["10001", "10001", "10001", "10001", "10101", "11011", "10001"],
    "X": ["10001", "10001", "01010", "00100", "01010", "10001", "10001"],
    "Y": ["10001", "10001", "01010", "00100", "00100", "00100", "00100"],
    "Z": ["11111", "00001", "00010", "00100", "01000", "10000", "11111"],
    "0": ["01110", "10011", "10101", "10101", "11001", "10001", "01110"],
    "1": ["00100", "01100", "00100", "00100", "00100", "00100", "01110"],
    "2": ["01110", "10001", "00001", "00110", "01000", "10000", "11111"],
    "3": ["11110", "00001", "00001", "01110", "00001", "00001", "11110"],
    "4": ["00010", "00110", "01010", "10010", "11111", "00010", "00010"],
    "5": ["11111", "10000", "11110", "00001", "00001", "10001", "01110"],
    "6": ["01110", "10000", "11110", "10001", "10001", "10001", "01110"],
    "7": ["11111", "00001", "00010", "00100", "01000", "01000", "01000"],
    "8": ["01110", "10001", "10001", "01110", "10001", "10001", "01110"],
    "9": ["01110", "10001", "10001", "01111", "00001", "00010", "11100"],
    " ": ["00000", "00000", "00000", "00000", "00000", "00000", "00000"],
    ".": ["00000", "00000", "00000", "00000", "00000", "01100", "01100"],
    ":": ["00000", "01100", "01100", "00000", "01100", "01100", "00000"],
    "-": ["00000", "00000", "00000", "11111", "00000", "00000", "00000"],
    "_": ["00000", "00000", "00000", "00000", "00000", "00000", "11111"],
    "/": ["00001", "00010", "00010", "00100", "01000", "01000", "10000"],
    "%": ["11001", "11010", "00010", "00100", "01000", "01011", "10011"],
    "+": ["00000", "00100", "00100", "11111", "00100", "00100", "00000"],
    "|": ["00100", "00100", "00100", "00100", "00100", "00100", "00100"],
    "=": ["00000", "00000", "11111", "00000", "11111", "00000", "00000"],
    "#": ["01010", "11111", "01010", "01010", "11111", "01010", "00000"],
    "(": ["00010", "00100", "01000", "01000", "01000", "00100", "00010"],
    ")": ["01000", "00100", "00010", "00010", "00010", "00100", "01000"],
    ",": ["00000", "00000", "00000", "00000", "00110", "00100", "01000"],
}


def draw_text(img: np.ndarray, x: int, y: int, text: str, color: tuple[int, int, int], scale: int = 2) -> None:
    h, w = img.shape[:2]
    cx = x
    for ch in text.upper():
        glyph = _FONT_5X7.get(ch, _FONT_5X7[" "])
        for ry, row in enumerate(glyph):
            for rx, bit in enumerate(row):
                if bit == "1":
                    y0, y1 = y + ry * scale, y + (ry + 1) * scale
                    x0, x1 = cx + rx * scale, cx + (rx + 1) * scale
                    if 0 <= y0 < h and 0 <= x0 < w:
                        img[max(0, y0) : min(h, y1), max(0, x0) : min(w, x1), :3] = color
        cx += 6 * scale


def resize_nn(arr: np.ndarray, new_h: int, new_w: int) -> np.ndarray:
    h, w = arr.shape[:2]
    yi = np.clip(np.floor(np.linspace(0, h - 1e-4, new_h)).astype(np.int32), 0, h - 1)
    xi = np.clip(np.floor(np.linspace(0, w - 1e-4, new_w)).astype(np.int32), 0, w - 1)
    return arr[yi][:, xi]


def fit_into_box(arr: np.ndarray, box_h: int, box_w: int, bg: tuple[int, int, int] = (24, 28, 36)) -> np.ndarray:
    out = np.empty((box_h, box_w, 3), dtype=np.uint8)
    out[:] = bg
    h, w = arr.shape[:2]
    if h == 0 or w == 0:
        return out
    sc = min(box_w / w, box_h / h)
    nh, nw = max(1, int(round(h * sc))), max(1, int(round(w * sc)))
    resized = resize_nn(arr[:, :, :3], nh, nw)
    oy = (box_h - nh) // 2
    ox = (box_w - nw) // 2
    out[oy : oy + nh, ox : ox + nw] = resized
    return out


def save_rgb_png(arr_top_down: np.ndarray, out_path: pathlib.Path) -> None:
    h, w = arr_top_down.shape[:2]
    rgba = np.ones((h, w, 4), dtype=np.float32)
    rgba[:, :, :3] = arr_top_down[::-1].astype(np.float32) / 255.0
    img = bpy.data.images.new("_AuditOutTmp", width=w, height=h, alpha=True)
    img.pixels.foreach_set(rgba.ravel())
    img.filepath_raw = str(out_path)
    img.file_format = "PNG"
    img.save()
    bpy.data.images.remove(img)


def load_image_top_down(path: pathlib.Path) -> np.ndarray:
    img = bpy.data.images.load(str(path), check_existing=False)
    w, h = img.size[0], img.size[1]
    px = np.empty(w * h * 4, dtype=np.float32)
    img.pixels.foreach_get(px)
    bpy.data.images.remove(img)
    arr = np.uint8(np.clip(np.round(px.reshape((h, w, 4)) * 255.0), 0, 255))
    return arr[::-1]  # top-down RGBA


# ---------------------------------------------------------------------------
# Geometry / BVH helpers
# ---------------------------------------------------------------------------
def build_bvh_for_objects(objs: list[bpy.types.Object]) -> tuple[BVHTree | None, list[Vector], list[tuple[int, int, int]]]:
    verts: list[Vector] = []
    tris: list[tuple[int, int, int]] = []
    offset = 0
    for ob in objs:
        me = ob.data
        mw = ob.matrix_world
        me.calc_loop_triangles()
        for v in me.vertices:
            verts.append(mw @ v.co)
        for lt in me.loop_triangles:
            i0, i1, i2 = lt.vertices
            tris.append((offset + i0, offset + i1, offset + i2))
        offset += len(me.vertices)
    if not tris:
        return None, verts, tris
    return BVHTree.FromPolygons(verts, tris, all_triangles=True), verts, tris


def sample_object_points(ob: bpy.types.Object, include_centroids: bool = True) -> np.ndarray:
    me = ob.data
    mw = ob.matrix_world
    pts = [list(mw @ v.co) for v in me.vertices]
    if include_centroids:
        me.calc_loop_triangles()
        for lt in me.loop_triangles:
            p0 = mw @ me.vertices[lt.vertices[0]].co
            p1 = mw @ me.vertices[lt.vertices[1]].co
            p2 = mw @ me.vertices[lt.vertices[2]].co
            c = (p0 + p1 + p2) / 3.0
            pts.append([c.x, c.y, c.z])
    return np.asarray(pts, dtype=np.float64)


def signed_distances_to_bvh(pts: np.ndarray, bvh: BVHTree) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Return (unsigned_dist, signed_dist, nearest_pts).

    signed_dist < 0 means the point lies INSIDE a closed outward-normal mesh.
    Uses ray-parity check along +X/+Z tie-breaker when very close to a corner so
    concave pockets never misclassify embedded vs outside points.
    """
    n = len(pts)
    udists = np.empty(n, dtype=np.float64)
    sdists = np.empty(n, dtype=np.float64)
    npts = np.empty((n, 3), dtype=np.float64)
    ray_dirs = (Vector((1.0, 0.137, 0.071)).normalized(), Vector((0.093, 0.211, 1.0)).normalized())

    for i in range(n):
        p = Vector((float(pts[i, 0]), float(pts[i, 1]), float(pts[i, 2])))
        loc, norm, _idx, d = bvh.find_nearest(p)
        if loc is None:
            udists[i] = 999.0
            sdists[i] = 999.0
            npts[i] = pts[i]
            continue
        udists[i] = float(d)
        npts[i] = (loc.x, loc.y, loc.z)
        # Ray parity vote (robust on closed manifold meshes)
        inside_votes = 0
        for rd in ray_dirs:
            hits = 0
            cur = p + rd * 1e-4
            for _ in range(16):
                hloc, _hn, _hi, _hd = bvh.ray_cast(cur, rd)
                if hloc is None:
                    break
                hits += 1
                cur = hloc + rd * 1e-4
            if hits % 2 == 1:
                inside_votes += 1
        # Normal dot fallback when votes tie
        if inside_votes == 2:
            sign = -1.0
        elif inside_votes == 0:
            sign = 1.0
        else:
            sign = -1.0 if (p - loc).dot(norm) < 0.0 else 1.0
        sdists[i] = sign * float(d)
    return udists, sdists, npts


def classify_object(name: str) -> str:
    nl = name.lower()
    if nl in ("geo-01", "body", "torso", "trunk") or nl.startswith("geo-01"):
        return "body"
    if any(k in nl for k in ("belly", "ventral", "plastron")):
        return "belly"
    if any(k in nl for k in ("rib_", "rib", "sternum")):
        return "rib"
    if any(k in nl for k in ("mantle", "collar", "pauldron", "carapace", "shell", "plate", "armor", "saddle", "spine_plate", "dorsal_plate")):
        return "collar_armor"
    if any(k in nl for k in ("sleeve", "bracer", "cuff", "gauntlet")):
        return "limb_armor"
    if any(k in nl for k in ("mandible", "lowerjaw", "lower_jaw", "jaw")) and "upper" not in nl:
        return "mandible"
    if any(k in nl for k in ("skull", "head", "snout", "cranium", "maxilla", "upper_jaw")):
        return "skull"
    if any(k in nl for k in ("fang", "tooth", "teeth", "saber", "tusk", "upper_", "lower_")):
        return "fang"
    if any(k in nl for k in ("eye_", "eyel", "eyer")) and "socket" not in nl and "orbit" not in nl:
        return "eye"
    if any(k in nl for k in ("socket", "orbit")):
        return "socket"
    if any(k in nl for k in ("gullet", "throat", "mouth_cav", "pit")):
        return "gullet"
    if "tongue" in nl:
        return "tongue"
    if "brow" in nl:
        return "brow"
    if any(k in nl for k in ("nostril", "nasal")):
        return "nostril"
    if any(k in nl for k in ("claw", "talon", "hoof")):
        return "claw"
    if any(k in nl for k in ("ridge_", "fin", "crest", "horn", "antler", "branch", "sakura", "stamen", "petal", "lotus", "mane", "whisker", "diadem", "cheek", "bezel", "pearl_core", "core", "tail_core", "toe", "digit", "warpaint", "fan", "rune")):
        return "accent"
    return "other"


def find_primary_body(meshes: list[bpy.types.Object]) -> bpy.types.Object:
    for ob in meshes:
        if ob.name.lower().startswith("geo-01") or ob.name.lower() in ("body", "torso", "trunk"):
            return ob
    # Fallback: largest vertex count
    return max(meshes, key=lambda o: len(o.data.vertices))


# ---------------------------------------------------------------------------
# Core Geometric & Structural Audits
# ---------------------------------------------------------------------------
def audit_connections(meshes: list[bpy.types.Object]) -> dict[str, Any]:
    body = find_primary_body(meshes)
    body_bvh, _, _ = build_bvh_for_objects([body])
    skull_objs = [o for o in meshes if classify_object(o.name) == "skull"]
    mandible_objs = [o for o in meshes if classify_object(o.name) == "mandible"]
    core_anchors = [body] + skull_objs + mandible_objs
    core_bvh, _, _ = build_bvh_for_objects(core_anchors)

    # Pre-build world bounds for quick checks
    hard_fails: list[dict[str, Any]] = []
    warnings: list[dict[str, Any]] = []
    worst_gaps: list[dict[str, Any]] = []
    part_reports: dict[str, Any] = {}

    for ob in meshes:
        if ob == body:
            continue
        role = classify_object(ob.name)
        pts = sample_object_points(ob, include_centroids=True)
        if len(pts) == 0:
            continue
        part_bvh, _, _ = build_bvh_for_objects([ob])

        # 1. Exact C++ triangle overlap + point distances to ALL OTHER meshes
        other_objs = [o for o in meshes if o != ob]
        other_bvh, _, _ = build_bvh_for_objects(other_objs)
        overlap_any = len(part_bvh.overlap(other_bvh)) if (part_bvh and other_bvh) else 0
        u_other, s_other, n_other = signed_distances_to_bvh(pts, other_bvh)
        min_u_other = 0.0 if overlap_any > 0 else float(u_other.min())
        min_s_other = float(s_other.min())
        embedded_frac_other = float(np.mean(s_other < -0.004))

        # 2. Exact C++ triangle overlap + point distances specifically to CORE BODY trunk
        overlap_body = len(part_bvh.overlap(body_bvh)) if (part_bvh and body_bvh) else 0
        u_body, s_body, n_body = signed_distances_to_bvh(pts, body_bvh)
        min_u_body = 0.0 if overlap_body > 0 else float(u_body.min())
        min_s_body = float(s_body.min())
        embedded_frac_body = float(np.mean(s_body < -0.004))
        deep_buried_frac_body = float(np.mean(s_body < -0.055))

        rec: dict[str, Any] = {
            "role": role,
            "verts": len(ob.data.vertices),
            "overlap_tris_any": overlap_any,
            "overlap_tris_body": overlap_body,
            "min_dist_any": round(min_u_other, 5),
            "min_signed_any": round(min_s_other, 5),
            "embedded_frac_any": round(embedded_frac_other, 4),
            "min_dist_body": round(min_u_body, 5),
            "min_signed_body": round(min_s_body, 5),
            "embedded_frac_body": round(embedded_frac_body, 4),
            "deep_buried_frac_body": round(deep_buried_frac_body, 4),
        }

        # Check A: Globally floating part (Neon eyes intentionally hover 0.01-0.03 studs in front of socket floor -> exempt <= 0.05!)
        float_thresh = 0.050 if role == "eye" else 0.008
        if overlap_any == 0 and min_u_other > float_thresh:
            idx_min = int(np.argmin(u_other))
            issue = {
                "code": "FLOATING_PART",
                "object": ob.name,
                "role": role,
                "gap_studs": round(min_u_other, 4),
                "point": [round(float(v), 4) for v in pts[idx_min]],
                "detail": f"{ob.name} floats {min_u_other:.4f} studs away from all neighbors (0 triangle overlap).",
            }
            hard_fails.append(issue)
            worst_gaps.append(issue)

        # Check B: Belly plates MUST hug the body trunk itself (not just neighboring hanging plates!)
        if role == "belly":
            # B1: Whole-object check (catches discrete floating Belly_04..09 under S-arch!)
            if overlap_body == 0 and min_s_body > 0.015:
                idx_min = int(np.argmin(u_body))
                issue = {
                    "code": "HANGING_BELLY_PLATE",
                    "object": ob.name,
                    "role": role,
                    "gap_studs": round(min_u_body, 4),
                    "point": [round(float(v), 4) for v in pts[idx_min]],
                    "detail": f"Belly plate {ob.name} hangs {min_u_body:.4f} studs off the trunk (zero body contact!).",
                }
                hard_fails.append(issue)
                worst_gaps.append(issue)

            # B2: Longitudinal multi-station check (catches continuous belly strip bridging an S-arch gap!)
            y_min, y_max = float(pts[:, 1].min()), float(pts[:, 1].max())
            if (y_max - y_min) > 0.65:
                n_st = 8
                station_worst = []
                for si in range(n_st):
                    ya = y_min + (y_max - y_min) * (si / n_st)
                    yb = y_min + (y_max - y_min) * ((si + 1) / n_st)
                    m_st = (pts[:, 1] >= ya) & (pts[:, 1] <= yb)
                    if not np.any(m_st):
                        continue
                    s_slice = s_body[m_st]
                    u_slice = u_body[m_st]
                    p_slice = pts[m_st]
                    min_st_s = float(s_slice.min())
                    min_st_u = float(u_slice.min())
                    station_worst.append(round(min_st_s, 4))
                    if min_st_s > 0.035:
                        idx_s = int(np.argmin(u_slice))
                        issue = {
                            "code": "BELLY_ARCH_MIDSPAN_GAP",
                            "object": ob.name,
                            "role": role,
                            "station": f"{si+1}/{n_st}",
                            "gap_studs": round(min_st_u, 4),
                            "point": [round(float(v), 4) for v in p_slice[idx_s]],
                            "detail": f"{ob.name} station {si+1}/{n_st} floats {min_st_u:.4f} studs below trunk arch.",
                        }
                        hard_fails.append(issue)
                        worst_gaps.append(issue)
                rec["belly_station_min_signed"] = station_worst

        # Check C: Chest Ribs — must seat cleanly onto body (no floating, AND no >65% deep burial!)
        if role == "rib":
            if overlap_body == 0 and overlap_any == 0 and min_s_body > 0.010:
                idx_min = int(np.argmin(u_body))
                issue = {
                    "code": "UNSEATED_RIB",
                    "object": ob.name,
                    "role": role,
                    "gap_studs": round(min_u_body, 4),
                    "point": [round(float(v), 4) for v in pts[idx_min]],
                    "detail": f"{ob.name} fails to seat cleanly onto chest/torso ({min_u_body:.4f} studs).",
                }
                hard_fails.append(issue)
                worst_gaps.append(issue)
            if "rib" in ob.name.lower() and deep_buried_frac_body > 0.62:
                idx_mid = len(pts) // 2
                issue = {
                    "code": "OVER_BURIED_CHEST_RIB",
                    "object": ob.name,
                    "role": role,
                    "buried_frac": round(deep_buried_frac_body, 3),
                    "gap_studs": round(deep_buried_frac_body, 3),
                    "point": [round(float(v), 4) for v in pts[idx_mid]],
                    "detail": f"{ob.name} has {deep_buried_frac_body*100:.1f}% of points buried >0.055 studs deep inside torso (Trap #29).",
                }
                warnings.append(issue)
                worst_gaps.append(issue)

        # Check D: Shoulder Collar / Mantle trailing-edge seam cracks (BAD_SK02!)
        if role == "collar_armor":
            y_min, y_max = float(pts[:, 1].min()), float(pts[:, 1].max())
            if (y_max - y_min) > 0.35 and ("mantle" in ob.name.lower() or "collar" in ob.name.lower()):
                rear_mask = pts[:, 1] >= (y_max - 0.18 * (y_max - y_min))
                if np.any(rear_mask):
                    rear_p = pts[rear_mask]
                    rear_s = s_body[rear_mask]
                    rear_u = u_body[rear_mask]
                    z_cut = float(np.median(rear_p[:, 2]))
                    top_rear = rear_p[:, 2] >= z_cut
                    check_s = rear_s[top_rear] if np.any(top_rear) else rear_s
                    check_u = rear_u[top_rear] if np.any(top_rear) else rear_u
                    check_p = rear_p[top_rear] if np.any(top_rear) else rear_p
                    min_rear_s = float(check_s.min())
                    crack_frac = float(np.mean((check_s >= 0.008) & (check_s <= 0.14)))
                    rec["rear_seam_min_signed_body"] = round(min_rear_s, 4)
                    rec["rear_seam_crack_frac"] = round(crack_frac, 3)
                    if (0.006 <= min_rear_s <= 0.14) or (crack_frac >= 0.55 and float(np.median(check_s)) >= 0.015):
                        idx_r = int(np.argmax(np.where((check_s >= 0.008) & (check_s <= 0.14), check_s, -1.0)))
                        issue = {
                            "code": "OPEN_SHOULDER_COLLAR_SEAM",
                            "object": ob.name,
                            "role": role,
                            "gap_studs": round(float(check_u[idx_r]), 4),
                            "point": [round(float(v), 4) for v in check_p[idx_r]],
                            "detail": f"{ob.name} dorsal rear edge leaves an open seam crack beside spine (median={float(np.median(check_s)):.4f}, crack_frac={crack_frac*100:.0f}%, Trap #31).",
                        }
                        hard_fails.append(issue)
                        worst_gaps.append(issue)

        # Check E: Limb Armor (Sleeves / Bracers) must stay seated around the limb
        if role == "limb_armor":
            if overlap_body == 0 and min_s_body > 0.012:
                idx_min = int(np.argmin(u_body))
                issue = {
                    "code": "UNSEATED_LIMB_ARMOR",
                    "object": ob.name,
                    "role": role,
                    "gap_studs": round(min_u_body, 4),
                    "point": [round(float(v), 4) for v in pts[idx_min]],
                    "detail": f"{ob.name} floats {min_u_body:.4f} studs off the limb.",
                }
                hard_fails.append(issue)
                worst_gaps.append(issue)

        # Check F: Fangs / Claws must root solidly into jaw/snout/paw
        if role in ("fang", "claw"):
            if overlap_any == 0 and (min_s_other > 0.002 or embedded_frac_other < 0.03):
                idx_min = int(np.argmin(u_other))
                issue = {
                    "code": f"UNROOTED_{role.upper()}",
                    "object": ob.name,
                    "role": role,
                    "gap_studs": round(max(min_u_other, 0.005), 4),
                    "point": [round(float(v), 4) for v in pts[idx_min]],
                    "detail": f"{ob.name} has 0 triangle overlap with jaw/paw (min_dist={min_u_other:.4f}, embed={embedded_frac_other*100:.1f}%).",
                }
                hard_fails.append(issue)
                worst_gaps.append(issue)

        part_reports[ob.name] = rec

    # Sort worst gaps descending by severity/gap size (deduplicated spatially)
    worst_gaps.sort(key=lambda g: g.get("gap_studs", 0.0), reverse=True)
    return {
        "primary_body": body.name,
        "total_meshes_checked": len(meshes),
        "hard_fails": hard_fails,
        "warnings": warnings,
        "worst_gaps": worst_gaps[:6],
        "parts": part_reports,
    }


def audit_jaw_and_head(meshes: list[bpy.types.Object], jaw_spec: dict[str, Any] | None = None) -> dict[str, Any]:
    """Measure detailed jaw/mouth/fang/brow/eye/gullet geometry invariants."""
    hard_fails: list[dict[str, Any]] = []
    warnings: list[dict[str, Any]] = []
    metrics: dict[str, Any] = {}

    body = find_primary_body(meshes)
    skulls = [o for o in meshes if classify_object(o.name) == "skull"]
    mandibles = [o for o in meshes if classify_object(o.name) == "mandible"]
    fangs = [o for o in meshes if classify_object(o.name) == "fang"]
    eyes = [o for o in meshes if classify_object(o.name) == "eye"]
    sockets = [o for o in meshes if classify_object(o.name) == "socket"]
    brows = [o for o in meshes if classify_object(o.name) == "brow"]
    gullets = [o for o in meshes if classify_object(o.name) == "gullet"]
    tongues = [o for o in meshes if classify_object(o.name) == "tongue"]

    # Head/snout reference box (from Skull if separate, else front 28% of body)
    if skulls:
        head_pts = np.vstack([sample_object_points(o, include_centroids=False) for o in skulls])
    else:
        bpts = sample_object_points(body, include_centroids=False)
        y0, y1 = float(bpts[:, 1].min()), float(bpts[:, 1].max())
        head_pts = bpts[bpts[:, 1] <= y0 + 0.28 * (y1 - y0)]

    snout_y_min = float(head_pts[:, 1].min())
    snout_y_max = float(head_pts[:, 1].max())
    snout_len = max(snout_y_max - snout_y_min, 1e-4)
    snout_z_min = float(head_pts[:, 2].min())
    snout_z_max = float(head_pts[:, 2].max())
    snout_depth = max(snout_z_max - snout_z_min, 1e-4)
    metrics["snout"] = {
        "y_min": round(snout_y_min, 4),
        "y_max": round(snout_y_max, 4),
        "length": round(snout_len, 4),
        "z_min": round(snout_z_min, 4),
        "z_max": round(snout_z_max, 4),
        "depth": round(snout_depth, 4),
    }

    # Mandible longitudinal profile analysis (catches stick jaws BAD_SK03 & flat shovels BAD_M01!)
    if mandibles:
        m_pts = np.vstack([sample_object_points(o, include_centroids=False) for o in mandibles])
        my_min, my_max = float(m_pts[:, 1].min()), float(m_pts[:, 1].max())
        m_len = max(my_max - my_min, 1e-4)
        chin_recess = my_min - snout_y_min

        # Sample 5 stations along Y from chin (0) to hinge (4)
        st_y, st_z_mid, st_z_bot, st_z_top, st_thick = [], [], [], [], []
        for i in range(5):
            ya = my_min + m_len * (i / 5.0)
            yb = my_min + m_len * ((i + 1) / 5.0)
            sl = m_pts[(m_pts[:, 1] >= ya) & (m_pts[:, 1] <= yb)]
            if len(sl) == 0:
                continue
            st_y.append(float(sl[:, 1].mean()))
            zb, zt = float(sl[:, 2].min()), float(sl[:, 2].max())
            st_z_bot.append(zb)
            st_z_top.append(zt)
            st_z_mid.append(0.5 * (zb + zt))
            st_thick.append(zt - zb)

        overall_slope = 0.0
        front_slope = 0.0
        rear_slope = 0.0
        jaw_curve = 0.0
        if len(st_y) >= 3:
            overall_slope = math.degrees(math.atan2(st_z_mid[-1] - st_z_mid[0], max(st_y[-1] - st_y[0], 1e-5)))
            mid_i = len(st_y) // 2
            front_slope = math.degrees(math.atan2(st_z_mid[mid_i] - st_z_mid[0], max(st_y[mid_i] - st_y[0], 1e-5)))
            rear_slope = math.degrees(math.atan2(st_z_mid[-1] - st_z_mid[mid_i], max(st_y[-1] - st_y[mid_i], 1e-5)))
            jaw_curve = abs(rear_slope - front_slope)

        mid_thick = float(np.median(st_thick)) if st_thick else 0.0
        thick_to_len = mid_thick / m_len
        jaw_to_snout = m_len / snout_len

        # Verify hinge seating (rear 25% of mandible must seat into skull/body/cheek!)
        anchor_objs = [o for o in meshes if o not in mandibles and classify_object(o.name) not in ("fang", "tongue")]
        anchor_bvh, _, _ = build_bvh_for_objects(anchor_objs)
        hinge_pts = m_pts[m_pts[:, 1] >= my_max - 0.25 * m_len]
        _, hinge_s, _ = signed_distances_to_bvh(hinge_pts, anchor_bvh) if (anchor_bvh and len(hinge_pts)) else (np.zeros(1), np.zeros(1), np.zeros((1, 3)))
        hinge_min_s = float(hinge_s.min())

        metrics["mandible"] = {
            "objects": [o.name for o in mandibles],
            "length": round(m_len, 4),
            "jaw_to_snout_ratio": round(jaw_to_snout, 3),
            "chin_recess_studs": round(chin_recess, 4),
            "overall_slope_deg": round(overall_slope, 2),
            "front_slope_deg": round(front_slope, 2),
            "rear_slope_deg": round(rear_slope, 2),
            "curvature_deg": round(jaw_curve, 2),
            "mid_thickness_studs": round(mid_thick, 4),
            "thickness_to_length": round(thick_to_len, 3),
            "hinge_min_signed": round(hinge_min_s, 4),
        }

        if hinge_min_s > 0.005:
            hard_fails.append({
                "code": "DETACHED_JAW_HINGE",
                "object": mandibles[0].name,
                "gap_studs": round(hinge_min_s, 4),
                "point": [round(float(v), 4) for v in hinge_pts.mean(axis=0)],
                "detail": f"Mandible hinge does not seat into skull/neck (min_signed={hinge_min_s:.4f}).",
            })

        if chin_recess < -0.08:
            warnings.append({
                "code": "CHIN_UNDERBITE_OVERHANG",
                "object": mandibles[0].name,
                "detail": f"Mandible chin protrudes {-chin_recess:.3f} studs ahead of snout tip.",
            })

        # Hard fail paper-thin stick mandibles (caught Sakura Dragon BAD_SK03 at thick/len=0.050 vs fixed 0.152!)
        if m_len > 0.45 and thick_to_len < 0.095:
            hard_fails.append({
                "code": "THIN_STICK_MANDIBLE",
                "object": mandibles[0].name,
                "gap_studs": round(thick_to_len, 4),
                "point": [round(float(v), 4) for v in m_pts.mean(axis=0)],
                "detail": f"Mandible is razor-thin like a stick (mid_thickness={mid_thick:.3f} studs, thick/len={thick_to_len:.3f} < 0.095, Trap #31).",
            })

        # Flag flat horizontal shovel jaws (Mosasaur BAD_M01!)
        if m_len > 0.55 and overall_slope < 12.0 and front_slope < 12.0:
            warnings.append({
                "code": "FLAT_HORIZONTAL_SHOVEL_JAW_RISK",
                "object": mandibles[0].name,
                "detail": f"Mandible runs nearly flat horizontally (overall={overall_slope:.1f} deg, front={front_slope:.1f} deg) — compare tightly against sheet side/jaw crop (Trap #24).",
            })

        # Optional user/agent-measured jaw_spec contract check
        if jaw_spec:
            if "jaw_to_snout_ratio" in jaw_spec:
                tgt = float(jaw_spec["jaw_to_snout_ratio"])
                if abs(jaw_to_snout - tgt) > float(jaw_spec.get("ratio_tol", 0.14)):
                    hard_fails.append({
                        "code": "JAW_LENGTH_RATIO_MISMATCH",
                        "object": mandibles[0].name,
                        "detail": f"jaw/snout ratio {jaw_to_snout:.2f} deviates from sheet target {tgt:.2f}.",
                    })
            if "slope_deg" in jaw_spec:
                tgt = float(jaw_spec["slope_deg"])
                tol = float(jaw_spec.get("slope_tol_deg", 6.0))
                if abs(overall_slope - tgt) > tol:
                    hard_fails.append({
                        "code": "JAW_SLOPE_MISMATCH",
                        "object": mandibles[0].name,
                        "detail": f"Mandible slope {overall_slope:.1f} deg deviates from sheet target {tgt:.1f} +- {tol:.1f} deg (Trap #24).",
                    })

    # Fang / tooth aspect ratio check (Trap #27 & #31 — no toothpick needles!)
    thin_fangs = []
    fang_ratios = []
    for f in fangs:
        fpts = sample_object_points(f, include_centroids=False)
        if len(fpts) < 4:
            continue
        ext = fpts.max(axis=0) - fpts.min(axis=0)
        dims = sorted([float(ext[0]), float(ext[1]), float(ext[2])])
        h_fang = max(dims[2], 1e-4)
        w_fang = dims[1]
        ratio = w_fang / h_fang
        fang_ratios.append(round(ratio, 3))
        if ratio < 0.28 and "saber" not in f.name.lower() and "tusk" not in f.name.lower():
            thin_fangs.append({"object": f.name, "width_over_height": round(ratio, 3)})
    metrics["fangs"] = {
        "count": len(fangs),
        "min_width_over_height": min(fang_ratios) if fang_ratios else None,
        "median_width_over_height": round(float(np.median(fang_ratios)), 3) if fang_ratios else None,
        "thin_needle_fangs": thin_fangs,
    }
    if len(thin_fangs) >= 2:
        warnings.append({
            "code": "THIN_NEEDLE_FANGS",
            "detail": f"{len(thin_fangs)} fangs have width/height < 0.28 (toothpick risk, Trap #27/#31): {[x['object'] for x in thin_fangs[:4]]}",
        })

    # Eye-to-Socket seating clearance check (Trap #18)
    if eyes and sockets:
        sock_bvh, _, _ = build_bvh_for_objects(sockets)
        eye_clearances = {}
        for eo in eyes:
            epts = sample_object_points(eo, include_centroids=False)
            u_sock, s_sock, _ = signed_distances_to_bvh(epts, sock_bvh)
            # Check how many eye verts are strictly in front/outside the socket floor vs buried deep
            max_out = float(s_sock.max())
            min_out = float(s_sock.min())
            eye_clearances[eo.name] = {"min_signed_to_socket": round(min_out, 5), "max_signed_to_socket": round(max_out, 5)}
            if max_out < 0.004:
                hard_fails.append({
                    "code": "EYE_BURIED_IN_SOCKET",
                    "object": eo.name,
                    "detail": f"{eo.name} is recessed behind socket floor (max_signed={max_out:.4f}) — will clip/disappear!",
                })
        metrics["eyes"] = eye_clearances

    # Brow-to-crown height step check (Trap #26 — rabbit-ear brows!)
    if brows and skulls:
        brow_z = max(float(sample_object_points(b, False)[:, 2].max()) for b in brows)
        metrics["brow_peak_minus_skull_z"] = round(brow_z - snout_z_max, 4)

    # Tongue clipping check against lower fangs (caught early on Bone Chief!)
    if tongues and fangs:
        lower_fangs = [f for f in fangs if "lower" in f.name.lower()]
        if lower_fangs:
            lf_bvh, _, _ = build_bvh_for_objects(lower_fangs)
            tpts = sample_object_points(tongues[0], include_centroids=True)
            _, ts, _ = signed_distances_to_bvh(tpts, lf_bvh)
            if float(ts.min()) < -0.012:
                hard_fails.append({
                    "code": "TONGUE_CLIPS_LOWER_FANGS",
                    "object": tongues[0].name,
                    "detail": f"Tongue intersects lower fangs by {-float(ts.min()):.4f} studs.",
                })

    return {
        "hard_fails": hard_fails,
        "warnings": warnings,
        "metrics": metrics,
        "head_box": {
            "x_min": round(float(head_pts[:, 0].min()), 4),
            "x_max": round(float(head_pts[:, 0].max()), 4),
            "y_min": round(snout_y_min, 4),
            "y_max": round(snout_y_max, 4),
            "z_min": round(snout_z_min, 4),
            "z_max": round(snout_z_max, 4),
        },
    }


def audit_back_layering(meshes: list[bpy.types.Object]) -> dict[str, Any]:
    """Audit Goldilocks dorsal plate thickness, underside shadow-cave lift, and rear-rump coverage (Trap #32)."""
    hard_fails: list[dict[str, Any]] = []
    warnings: list[dict[str, Any]] = []
    layer_gaps: list[dict[str, Any]] = []
    plate_stats: list[dict[str, Any]] = []

    body = find_primary_body(meshes)
    bpts = sample_object_points(body, include_centroids=False)
    bz_min, bz_max = float(bpts[:, 2].min()), float(bpts[:, 2].max())
    bz_mid = 0.5 * (bz_min + bz_max)
    by_min, by_max = float(bpts[:, 1].min()), float(bpts[:, 1].max())
    bx_min, bx_max = float(bpts[:, 0].min()), float(bpts[:, 0].max())

    dorsal_keys = ("plate", "shield", "shingle", "carapace", "shell", "mane", "tuft", "spire", "cascade", "finial", "scale", "armor", "saddle", "cap")
    excl_keys = ("belly", "ventral", "plastron", "crater", "hover", "rim", "pit", "tier", "shoulderplate", "shoulder_slab", "eye", "fang", "claw", "skull", "mandible", "brow", "rib", "sternum", "mantle", "collar", "rune", "petal", "fin", "wing_blade", "whisker", "horn", "antler", "ear")

    dorsal_objs: list[bpy.types.Object] = []
    for ob in meshes:
        if ob == body:
            continue
        nl = ob.name.lower()
        if any(k in nl for k in dorsal_keys) and not any(ek in nl for ek in excl_keys):
            pts = sample_object_points(ob, include_centroids=False)
            if len(pts) >= 4 and float(pts[:, 2].mean()) >= bz_mid - 0.15:
                dorsal_objs.append(ob)

    ray_parity_dir = Vector((1.0, 0.137, 0.071)).normalized()
    for ob in dorsal_objs:
        pbvh, _, _ = build_bvh_for_objects([ob])
        other_objs = [o for o in meshes if o != ob]
        other_bvh, _, _ = build_bvh_for_objects(other_objs)
        if pbvh is None or other_bvh is None:
            continue
        me = ob.data
        mw = ob.matrix_world
        nm = mw.to_3x3().inverted_safe().transposed()
        me.calc_loop_triangles()
        vpts = sample_object_points(ob, include_centroids=False)
        xy_span = float(max(vpts[:, 0].max() - vpts[:, 0].min(), vpts[:, 1].max() - vpts[:, 1].min()))

        thicks: list[float] = []
        cave_dists: list[float] = []
        cave_pts: list[Vector] = []
        for lt in me.loop_triangles:
            p0 = mw @ me.vertices[lt.vertices[0]].co
            p1 = mw @ me.vertices[lt.vertices[1]].co
            p2 = mw @ me.vertices[lt.vertices[2]].co
            c = (p0 + p1 + p2) / 3.0
            n = (nm @ lt.normal).normalized()
            # Measure true perpendicular plate wall thickness via inward ray onto same mesh
            if n.z > 0.20:
                hl, _, _, hd = pbvh.ray_cast(c - n * 1e-4, -n, 1.5)
                if hl is not None and hd > 1e-4:
                    thicks.append(float(hd))
            # Measure exposed underside lip clearance over underlying back/plate surfaces
            if n.z < -0.20:
                hits = 0
                cur = c + ray_parity_dir * 1e-4
                for _ in range(12):
                    hl, _, _, _ = other_bvh.ray_cast(cur, ray_parity_dir)
                    if hl is None:
                        break
                    hits += 1
                    cur = hl + ray_parity_dir * 1e-4
                if hits % 2 == 0:
                    # Only count lips hovering directly over underlying geometry (not cantilevered outer wing tips)
                    hlz, _, _, _ = other_bvh.ray_cast(c + Vector((0.0, 0.0, -1e-4)), Vector((0.0, 0.0, -1.0)), 0.70)
                    if hlz is not None:
                        oloc, _, _, od = other_bvh.find_nearest(c)
                        if oloc is not None:
                            cave_dists.append(float(od))
                            cave_pts.append(c)

        t_med = float(np.median(thicks)) if thicks else 0.0
        cave_p90 = float(np.percentile(cave_dists, 90)) if cave_dists else 0.0
        cave_max = float(max(cave_dists)) if cave_dists else 0.0
        thick_ratio = t_med / max(xy_span, 1e-4)

        rec = {
            "object": ob.name,
            "xy_span": round(xy_span, 3),
            "median_thickness_studs": round(t_med, 4),
            "thickness_over_span": round(thick_ratio, 3),
            "underside_cave_p90_studs": round(cave_p90, 4),
            "underside_cave_max_studs": round(cave_max, 4),
        }
        plate_stats.append(rec)

        # 1. Paper-thin / zero-thickness open sheet check (owner critique on Frost Wendigo zero-thickness look!)
        if t_med < 0.006:
            hard_fails.append({
                "code": "ZERO_THICKNESS_PAPER_PLATE",
                "object": ob.name,
                "gap_studs": round(t_med, 4),
                "point": [round(float(v), 4) for v in vpts.mean(axis=0)],
                "detail": f"{ob.name} has zero/open single-sided plate thickness ({t_med:.4f} studs) — add clean subtle 0.03-0.06 stud sculpted rim thickness (Trap #32).",
            })
        elif t_med < 0.024:
            warnings.append({
                "code": "PAPER_THIN_LAYER_PLATE",
                "object": ob.name,
                "thickness_studs": round(t_med, 4),
                "detail": f"{ob.name} is paper-thin ({t_med:.4f} studs) — target sleek subtle 0.03-0.06 stud edge step so layers read crisply without looking flat (Trap #32).",
            })

        # 2. Over-thick bulky shingle wedge check (catches Meteor Golem 0.31-0.49 stud thick bricks without flagging full-width arches!)
        if xy_span < 1.85 and (t_med > 0.27 or thick_ratio > 0.23):
            issue = {
                "code": "OVER_THICK_SHINGLE_PLATE",
                "object": ob.name,
                "thickness_studs": round(t_med, 4),
                "gap_studs": round(t_med, 4),
                "point": [round(float(v), 4) for v in vpts.mean(axis=0)],
                "detail": f"{ob.name} is overly thick/blocky for a layered shingle (thick={t_med:.3f} studs, ratio={thick_ratio:.2f}) — slim down to sleek body-hugging subtle thickness (Trap #32, BAD_MG01).",
            }
            warnings.append(issue)
            layer_gaps.append(issue)

        # 3. Underside lip shadow-cave lift check (catches lifted lips casting black hollow pockets under plates!)
        if cave_p90 > 0.135 and cave_pts:
            worst_i = int(np.argmax(cave_dists))
            wp = cave_pts[worst_i]
            issue = {
                "code": "PLATE_SHADOW_CAVE_LIFT",
                "object": ob.name,
                "cave_p90_studs": round(cave_p90, 4),
                "gap_studs": round(cave_p90, 4),
                "point": [round(float(wp.x), 4), round(float(wp.y), 4), round(float(wp.z), 4)],
                "detail": f"{ob.name} underside lip lifts {cave_p90:.3f} studs above underlying back surface — creates dark hollow shadow cave (Trap #32, BAD_MG01).",
            }
            warnings.append(issue)
            layer_gaps.append(issue)

    # 4. Rear-rump bare-trunk exposure check (when >= 3 dorsal plates exist, inspect rear-high rays onto rear rump!)
    rear_rump_exposed_frac = 0.0
    if len(dorsal_objs) >= 3:
        all_dorsal_pts = np.vstack([sample_object_points(o, include_centroids=False) for o in dorsal_objs])
        armor_ymax = float(all_dorsal_pts[:, 1].max())
        # Measure rays from rear-high (+Y, +Z) aimed at the rear-center rump band of GEO-01
        trunk_w = max(bx_max - bx_min, 1e-4)
        trunk_l = max(by_max - by_min, 1e-4)
        all_bvh, _, _ = build_bvh_for_objects(meshes)
        body_bvh, _, _ = build_bvh_for_objects([body])
        # Build BVH of non-body armor/accents to compare hit distance
        armor_objs = [o for o in meshes if o != body]
        armor_bvh, _, _ = build_bvh_for_objects(armor_objs)
        if body_bvh and armor_bvh:
            # Sample rear-central trunk vertices near upper/mid rump (|x| <= 0.22 * trunk_w, y near armor_ymax..by_max)
            rump_mask = (np.abs(bpts[:, 0] - 0.5 * (bx_min + bx_max)) <= 0.20 * trunk_w) & (bpts[:, 1] >= armor_ymax - 0.12 * trunk_l) & (bpts[:, 2] >= bz_min + 0.35 * (bz_max - bz_min))
            rump_pts = bpts[rump_mask]
            if len(rump_pts) >= 4:
                cam_rear = Vector((0.5 * (bx_min + bx_max), by_max + 3.5, bz_max + 2.2))
                exposed = 0
                exposed_coords = []
                for rp in rump_pts:
                    tgt = Vector((float(rp[0]), float(rp[1]), float(rp[2])))
                    dvec = tgt - cam_rear
                    dist_t = dvec.length
                    if dist_t < 1e-4:
                        continue
                    rdir = dvec / dist_t
                    hb, _, _, db = body_bvh.ray_cast(cam_rear, rdir, dist_t + 0.05)
                    ha, _, _, da = armor_bvh.ray_cast(cam_rear, rdir, dist_t + 0.05)
                    if hb is not None and (ha is None or db + 0.015 < da):
                        exposed += 1
                        exposed_coords.append(hb)
                rear_rump_exposed_frac = exposed / max(len(rump_pts), 1)
                if rear_rump_exposed_frac > 0.35 and exposed_coords:
                    mp = np.mean([[p.x, p.y, p.z] for p in exposed_coords], axis=0)
                    issue = {
                        "code": "EXPOSED_REAR_RUMP_RISK",
                        "object": body.name,
                        "exposed_frac": round(rear_rump_exposed_frac, 3),
                        "gap_studs": round(rear_rump_exposed_frac * 0.25, 4),
                        "point": [round(float(v), 4) for v in mp],
                        "detail": f"{rear_rump_exposed_frac*100:.0f}% of central rear-rump vertices are exposed from rear-high view beneath/behind dorsal armor — verify against sheet Back/180 deg (Trap #32, BAD_MG01).",
                    }
                    warnings.append(issue)
                    layer_gaps.append(issue)

    return {
        "hard_fails": hard_fails,
        "warnings": warnings,
        "layer_gaps": layer_gaps,
        "metrics": {
            "dorsal_plates_checked": len(plate_stats),
            "trunk_bbox": {
                "width": round(bx_max - bx_min, 4),
                "length": round(by_max - by_min, 4),
                "height": round(bz_max - bz_min, 4),
                "width_over_length": round((bx_max - bx_min) / max(by_max - by_min, 1e-4), 3),
            },
            "rear_rump_exposed_frac": round(rear_rump_exposed_frac, 3),
            "plates": plate_stats,
        },
    }


# ---------------------------------------------------------------------------
# Reference Silhouette Side-Head Overlay & Zoomed Anomaly Contact Sheet
# ---------------------------------------------------------------------------
def extract_foreground_mask(rgb: np.ndarray) -> np.ndarray:
    """Segment subject from clean studio/sky-blue sheet panel background."""
    h, w = rgb.shape[:2]
    border = np.concatenate([rgb[0, :], rgb[-1, :], rgb[:, 0], rgb[:, -1]], axis=0).astype(np.float64)
    bg = np.median(border, axis=0)
    dist = np.linalg.norm(rgb.astype(np.float64) - bg[None, None, :], axis=2)
    mask = dist > 32.0
    # Strip any tiny bottom text label rows if isolated
    return mask


def render_diagnostic_sheet(
    meshes: list[bpy.types.Object],
    conn_rep: dict[str, Any],
    jaw_rep: dict[str, Any],
    layer_rep: dict[str, Any],
    out_dir: pathlib.Path,
    ref_sheet_path: pathlib.Path | None = None,
    manifest_path: pathlib.Path | None = None,
) -> dict[str, Any]:
    """Render 12 zoomed diagnostic panels (4x3) using Blender Workbench Solid-Cavity without mutating the scene."""
    sc = bpy.context.scene
    # Snapshot scene render settings to restore cleanly
    prev_cam = sc.camera
    prev_engine = sc.render.engine
    prev_rx, prev_ry = sc.render.resolution_x, sc.render.resolution_y
    prev_trans = sc.render.film_transparent
    prev_fp = sc.render.filepath
    prev_samples = getattr(sc.eevee, "taa_render_samples", 16) if hasattr(sc, "eevee") else 16

    # Use BLENDER_WORKBENCH with Solid Cavity ON for super-fast (~0.1s/frame) crystal-clear seam/silhouette renders!
    sc.render.engine = "BLENDER_WORKBENCH"
    sc.display.shading.light = "STUDIO"
    sc.display.shading.color_type = "MATERIAL"
    sc.display.shading.show_cavity = True
    sc.display.shading.cavity_type = "BOTH"
    sc.display.shading.cavity_ridge_factor = 1.2
    sc.display.shading.cavity_valley_factor = 1.2
    sc.render.resolution_x = 640
    sc.render.resolution_y = 480
    sc.render.film_transparent = True

    cam_data = bpy.data.cameras.new("_AuditCam")
    cam_ob = bpy.data.objects.new("_AuditCam", cam_data)
    sc.collection.objects.link(cam_ob)
    sc.camera = cam_ob

    # Compute overall bounds & key anatomical targets
    all_pts = np.vstack([sample_object_points(o, include_centroids=False) for o in meshes])
    bmin, bmax = all_pts.min(axis=0), all_pts.max(axis=0)
    bctr = 0.5 * (bmin + bmax)
    bspan = bmax - bmin

    hb = jaw_rep["head_box"]
    head_ctr = Vector((0.5 * (hb["x_min"] + hb["x_max"]), 0.5 * (hb["y_min"] + hb["y_max"]), 0.5 * (hb["z_min"] + hb["z_max"])))
    head_span = max(hb["y_max"] - hb["y_min"], hb["z_max"] - hb["z_min"], 1.0)
    # Include mandible in head framing if present
    m_objs = [o for o in meshes if classify_object(o.name) == "mandible"]
    if m_objs:
        mp = np.vstack([sample_object_points(o, False) for o in m_objs])
        h_zmin = min(hb["z_min"], float(mp[:, 2].min()))
        h_ymin = min(hb["y_min"], float(mp[:, 1].min()))
        h_zmax = max(hb["z_max"], float(mp[:, 2].max()))
        h_ymax = max(hb["y_max"], float(mp[:, 1].max()))
        head_ctr = Vector((0.0, 0.5 * (h_ymin + h_ymax), 0.5 * (h_zmin + h_zmax)))
        head_span = max(h_ymax - h_ymin, h_zmax - h_zmin, 1.1)

    tmp_png = out_dir / "_audit_tmp_render.png"

    def snap(loc: Vector, target: Vector, ortho_scale: float | None = None, lens: float = 65.0) -> tuple[np.ndarray, np.ndarray]:
        if ortho_scale is not None:
            cam_data.type = "ORTHO"
            cam_data.ortho_scale = ortho_scale
        else:
            cam_data.type = "PERSP"
            cam_data.lens = lens
        cam_ob.location = loc
        cam_ob.rotation_euler = (target - loc).to_track_quat("-Z", "Y").to_euler()
        sc.render.filepath = str(tmp_png)
        bpy.ops.render.render(write_still=True)
        rgba = load_image_top_down(tmp_png)
        alpha = rgba[:, :, 3] > 20
        bg = np.array([34, 38, 48], dtype=np.uint8)
        rgb = np.where(alpha[:, :, None], rgba[:, :, :3], bg[None, None, :])
        return rgb, alpha

    # 0. Full Hero 3/4 View (Front-Left ~35 deg azimuth, ~18 deg elevation — matches sheet Hero panel 1:1!)
    hero_dist = max(float(bspan[0]), float(bspan[1]), float(bspan[2])) * 1.45
    hero_rgb, _ = snap(
        Vector((float(bctr[0]) - hero_dist * 0.62, float(bctr[1]) - hero_dist * 0.92, float(bctr[2]) + hero_dist * 0.34)),
        Vector((float(bctr[0]), float(bctr[1]), float(bctr[2]))),
        lens=55.0,
    )

    # 1. Side Head Ortho (Left side looking from +X toward -X: -Y snout faces LEFT matching sheet Hero/Left/Crown & jaw!)
    side_head_rgb, side_head_alpha = snap(
        head_ctr + Vector((6.0, 0.0, 0.0)),
        head_ctr,
        ortho_scale=head_span * 1.45,
    )

    # 2. Full Left Ortho (+X looking toward -X so snout faces LEFT matching sheet Left panel!)
    full_left_rgb, full_left_alpha = snap(
        Vector((12.0, float(bctr[1]), float(bctr[2]))),
        Vector((float(bctr[0]), float(bctr[1]), float(bctr[2]))),
        ortho_scale=max(float(bspan[1]), float(bspan[2])) * 1.18,
    )

    # 2b. Full Top Ortho (+Z looking straight down -Z, snout -Y facing DOWN by default)
    full_top_rgb, full_top_alpha = snap(
        Vector((float(bctr[0]), float(bctr[1]), float(bmax[2] + 9.0))),
        Vector((float(bctr[0]), float(bctr[1]), float(bctr[2]))),
        ortho_scale=max(float(bspan[0]), float(bspan[1])) * 1.16,
    )

    # 3. Mouth Interior & Jaw Close-Up (3/4 open-mouth angle facing left)
    mouth_rgb, _ = snap(
        head_ctr + Vector((head_span * 1.45, -head_span * 1.35, -head_span * 0.15)),
        head_ctr + Vector((0.0, -head_span * 0.12, -head_span * 0.12)),
        lens=70.0,
    )

    # 4. Underside Belly Arch Close-Up (el = -28 deg looking UP at belly/ribs/chest!)
    belly_ctr = Vector((float(bctr[0]), float(bctr[1] + 0.05 * bspan[1]), float(bmin[2] + 0.30 * bspan[2])))
    belly_rgb, _ = snap(
        belly_ctr + Vector((-max(float(bspan[1]) * 0.72, 2.2), -0.45 * float(bspan[1]), -max(float(bspan[2]) * 0.55, 1.1))),
        belly_ctr,
        lens=60.0,
    )

    # Build full-scene BVH once so close-up cameras automatically avoid occluding floating plates/craters!
    scene_bvh, _, _ = build_bvh_for_objects(meshes)

    def pick_clear_cam(target: Vector, candidates: list[Vector]) -> Vector:
        if scene_bvh is None:
            return candidates[0]
        best_cam = candidates[0]
        best_score = -1.0
        for cp in candidates:
            dvec = target - cp
            dist = dvec.length
            if dist < 0.2:
                continue
            rdir = dvec / dist
            hl, _, _, hd = scene_bvh.ray_cast(cp, rdir, dist)
            # Clear line of sight to within 0.25 studs of target gets top score
            score = (dist if hl is None else hd) / dist
            if score >= 0.88:
                return cp
            if score > best_score:
                best_score = score
                best_cam = cp
        return best_cam

    # 5. Shoulder / Collar Spine Seam Close-Up (auto-selects unobstructed angle around floating craters/wings!)
    sh_y = float(bmin[1] + 0.32 * bspan[1])
    sh_z = float(bmin[2] + 0.62 * bspan[2])
    sh_l_ctr = Vector((float(bspan[0] * 0.14), sh_y, sh_z))
    sh_cam = pick_clear_cam(
        sh_l_ctr,
        [
            sh_l_ctr + Vector((1.7, 0.9, 1.4)),
            sh_l_ctr + Vector((0.35, 1.8, 2.2)),
            sh_l_ctr + Vector((0.4, -1.6, 2.3)),
            sh_l_ctr + Vector((2.6, 1.8, 2.4)),
        ],
    )
    sh_l_rgb, _ = snap(sh_cam, sh_l_ctr, lens=72.0)

    # 6. Rear Back & Rump Layering Close-Up (exact rear-high +Y/+Z BAD_MG01 angle exposing shadow caves & bare rump!)
    rump_tgt = Vector((float(bctr[0]), float(bmin[1] + 0.68 * bspan[1]), float(bmin[2] + 0.55 * bspan[2])))
    rear_layer_rgb, _ = snap(
        rump_tgt + Vector((0.0, max(float(bspan[1]) * 0.72, 2.4), max(float(bspan[2]) * 0.95, 1.8))),
        rump_tgt,
        lens=70.0,
    )

    # 7. Dorsal 3/4 Layering Check (45 deg rear-left oblique showing full back silhouette + flank wrap!)
    dorsal_tgt = Vector((float(bctr[0]), float(bctr[1] + 0.08 * bspan[1]), float(bmin[2] + 0.52 * bspan[2])))
    dorsal_34_rgb, _ = snap(
        dorsal_tgt + Vector((-max(float(bspan[0]) * 0.65, 2.2), max(float(bspan[1]) * 0.75, 2.5), max(float(bspan[2]) * 1.15, 2.4))),
        dorsal_tgt,
        lens=60.0,
    )

    # 8 & 9. Auto-Aimed 3x Zoom onto Worst Detected Gaps/Layering Anomalies #1 & #2 (auto-clear of floating occluders!)
    combined_gaps = list(conn_rep.get("worst_gaps", [])) + list(layer_rep.get("layer_gaps", []))
    combined_gaps.sort(key=lambda g: g.get("gap_studs", 0.0), reverse=True)
    gaps = combined_gaps[:4]
    gap_panels: list[tuple[str, np.ndarray]] = []
    for gi in range(2):
        if gi < len(gaps) and "point" in gaps[gi]:
            gp = Vector(gaps[gi]["point"])
            out_vec = gp - Vector((float(bctr[0]), gp.y, float(bctr[2])))
            if out_vec.length < 0.08:
                out_vec = Vector((0.0, 0.85, 0.55)) if gp.y > bctr[1] else Vector((-1.0, -0.3, -0.4))
            out_vec.normalize()
            sx = 1.0 if gp.x >= bctr[0] else -1.0
            sy = 1.0 if gp.y >= bctr[1] else -1.0
            sz = 1.0 if gp.z >= bctr[2] else -1.0
            cam_pos = pick_clear_cam(
                gp,
                [
                    gp + out_vec * 1.65 + Vector((0.0, 0.50 * sy, 0.45 * sz)),
                    gp + Vector((0.85 * sx, 1.85 * sy, 1.65 * sz)),
                    gp + Vector((0.0, 2.20 * sy, 1.80 * sz)),
                    gp + Vector((2.30 * sx, 1.30 * sy, 1.90 * sz)),
                ],
            )
            g_rgb, _ = snap(cam_pos, gp, lens=78.0)
            lbl = f"GAP #{gi+1}: {gaps[gi]['object']} ({gaps[gi].get('gap_studs', 0):.3f}S)"
            gap_panels.append((lbl, g_rgb))
        else:
            if gi == 0:
                p_rgb, _ = snap(Vector((0.0, float(bmax[1] + 6.5), float(bctr[2] + 0.8))), Vector((0.0, float(bctr[1]), float(bctr[2]))), ortho_scale=max(float(bspan[0]), float(bspan[2])) * 1.2)
                gap_panels.append(("BACK ORTHO CHECK (0 GAPS)", p_rgb))
            else:
                gap_panels.append(("TOP ORTHO CHECK (0 GAPS)", full_top_rgb))

    # Helper to compute silhouette red/green overlay IoU (optionally testing 4 90-deg rotations for Top sheets!)
    def make_overlay(ref_rgb: np.ndarray, mod_alpha: np.ndarray, test_rotations: bool = False) -> tuple[float | None, np.ndarray | None]:
        ref_m = extract_foreground_mask(ref_rgb)
        if not np.any(ref_m) or not np.any(mod_alpha):
            return None, None
        ry, rx = np.where(ref_m)
        ref_tight = ref_m[ry.min() : ry.max() + 1, rx.min() : rx.max() + 1]
        my, mx = np.where(mod_alpha)
        mod_tight0 = mod_alpha[my.min() : my.max() + 1, mx.min() : mx.max() + 1]
        ch, cw = 260, 460

        def norm_mask(m_bin: np.ndarray) -> np.ndarray:
            mh, mw = m_bin.shape
            sc_f = min((cw - 16) / max(mw, 1), (ch - 16) / max(mh, 1))
            nh, nw = max(1, int(round(mh * sc_f))), max(1, int(round(mw * sc_f)))
            r_u8 = resize_nn(m_bin.astype(np.uint8)[:, :, None] * 255, nh, nw)[:, :, 0] > 127
            canv = np.zeros((ch, cw), dtype=bool)
            oy, ox = (ch - nh) // 2, (cw - nw) // 2
            canv[oy : oy + nh, ox : ox + nw] = r_u8
            return canv

        rm = norm_mask(ref_tight)
        best_iou = -1.0
        best_mm = None
        rots = (0, 1, 2, 3) if test_rotations else (0,)
        for k in rots:
            mt = np.rot90(mod_tight0, k) if k else mod_tight0
            mm = norm_mask(mt)
            iou_k = int(np.sum(rm & mm)) / max(int(np.sum(rm | mm)), 1)
            if iou_k > best_iou:
                best_iou = iou_k
                best_mm = mm
        ov = np.zeros((ch, cw, 3), dtype=np.uint8)
        ov[:] = (18, 22, 28)
        ov[rm & best_mm] = (235, 240, 248)     # White = match
        ov[rm & (~best_mm)] = (235, 65, 65)    # Red = missing reference mass
        ov[(~rm) & best_mm] = (55, 225, 115)   # Green = extra model overhang
        return round(best_iou, 4), fit_into_box(ov, 480, 640, (18, 22, 28))

    # Optional Reference Sheet Left + Top Silhouette Overlays + Head/Back Callouts
    side_iou = None
    top_iou = None
    overlay_panel = side_head_rgb.copy()
    top_overlay_panel = full_top_rgb.copy()
    ref_callout_panel = None
    ref_back_top_panel = None
    if ref_sheet_path and ref_sheet_path.is_file():
        sheet_rgba = load_image_top_down(ref_sheet_path)
        sh_h, sh_w = sheet_rgba.shape[:2]
        manifest = json.loads(manifest_path.read_text(encoding="utf-8-sig")) if (manifest_path and manifest_path.is_file()) else {}
        crops = manifest.get("crops") or manifest.get("panels") or {}

        for ck in ("face", "jaw", "crown_and_jaw", "head", "hero"):
            if ck in crops:
                x0, y0, x1, y1 = [int(v) for v in crops[ck]]
                ref_callout_panel = sheet_rgba[max(0, y0) : min(sh_h, y1), max(0, x0) : min(sh_w, x1), :3]
                break

        # Build composite Sheet Back + Top reference panel if present
        back_crop = None
        top_crop = None
        if "back" in crops:
            x0, y0, x1, y1 = [int(v) for v in crops["back"]]
            back_crop = sheet_rgba[max(0, y0) : min(sh_h, y1), max(0, x0) : min(sh_w, x1), :3]
        if "top" in crops:
            x0, y0, x1, y1 = [int(v) for v in crops["top"]]
            top_crop = sheet_rgba[max(0, y0) : min(sh_h, y1), max(0, x0) : min(sh_w, x1), :3]
            t_iou, t_ov = make_overlay(top_crop, full_top_alpha, test_rotations=True)
            if t_ov is not None:
                top_iou = t_iou
                top_overlay_panel = t_ov
        if back_crop is not None and top_crop is not None:
            comp = np.empty((480, 640, 3), dtype=np.uint8)
            comp[:] = (24, 28, 36)
            comp[:238, :] = fit_into_box(back_crop, 238, 640)
            comp[242:, :] = fit_into_box(top_crop, 238, 640)
            ref_back_top_panel = comp
        elif back_crop is not None:
            ref_back_top_panel = back_crop
        elif top_crop is not None:
            ref_back_top_panel = top_crop

        if "left" in crops:
            x0, y0, x1, y1 = [int(v) for v in crops["left"]]
            ref_left = sheet_rgba[max(0, y0) : min(sh_h, y1), max(0, x0) : min(sh_w, x1), :3]
            s_iou, s_ov = make_overlay(ref_left, full_left_alpha, test_rotations=False)
            if s_ov is not None:
                side_iou = s_iou
                overlay_panel = s_ov

    # Assemble 4x3 high-res diagnostic contact sheet (2560 x 1590)
    pw, ph, hdr = 640, 480, 40
    canvas = np.empty((3 * (ph + hdr) + 16, 4 * pw + 15, 3), dtype=np.uint8)
    canvas[:] = (16, 18, 24)

    mand = jaw_rep["metrics"].get("mandible", {})
    jaw_lbl = f"SIDE HEAD | JAW {mand.get('overall_slope_deg', 0):.0f}D R={mand.get('jaw_to_snout_ratio', 0):.2f}"
    ov_lbl = f"LEFT SILHOUETTE OVERLAY IOU={side_iou:.3f}" if side_iou is not None else "LEFT ORTHO"
    top_lbl = f"TOP SILHOUETTE OVERLAY IOU={top_iou:.3f}" if top_iou is not None else "TOP ORTHO"
    callout_tile = fit_into_box(ref_callout_panel, ph, pw) if ref_callout_panel is not None else full_left_rgb
    back_top_tile = fit_into_box(ref_back_top_panel, ph, pw) if ref_back_top_panel is not None else full_top_rgb
    rump_pct = layer_rep["metrics"].get("rear_rump_exposed_frac", 0.0) * 100.0

    tiles = [
        (ov_lbl, overlay_panel),
        (top_lbl, top_overlay_panel),
        ("SHEET HEAD / JAW CALLOUT", callout_tile),
        (jaw_lbl, side_head_rgb),
        ("MOUTH INTERIOR & FANG ROOTS", mouth_rgb),
        ("UNDERSIDE BELLY ARCH (EL -28D)", belly_rgb),
        ("SHOULDER/COLLAR SEAM (LEFT)", sh_l_rgb),
        (f"REAR BACK & RUMP LAYERING ({rump_pct:.0f}%)", rear_layer_rgb),
        ("SHEET BACK + TOP TARGET", back_top_tile),
        ("DORSAL 3/4 LAYERING CHECK", dorsal_34_rgb),
        (gap_panels[0][0], gap_panels[0][1]),
        (gap_panels[1][0], gap_panels[1][1]),
    ]

    for idx, (title, img_arr) in enumerate(tiles):
        r, c = divmod(idx, 4)
        y0 = 4 + r * (ph + hdr + 4)
        x0 = 3 + c * (pw + 3)
        canvas[y0 : y0 + hdr, x0 : x0 + pw] = (30, 36, 48)
        is_bad = title.startswith("GAP #")
        draw_text(canvas, x0 + 10, y0 + 12, title[:48], (255, 110, 110) if is_bad else (140, 235, 255), scale=2)
        canvas[y0 + hdr : y0 + hdr + ph, x0 : x0 + pw] = fit_into_box(img_arr, ph, pw)

    sheet_out = out_dir / "Audit_Anomalies_ContactSheet.png"
    save_rgb_png(canvas, sheet_out)

    # Also write dedicated 2-panel Hero_vs_Sheet.png (SHEET HERO left | MODEL HERO 3/4 right) so overall artistic
    # silhouette & beauty are ALWAYS reviewed first before approving Clay (never fooled by zoomed close-ups alone!)
    hero_out = out_dir / "Hero_vs_Sheet.png"
    sheet_hero_crop = None
    if ref_sheet_path and ref_sheet_path.is_file():
        s_rgba = load_image_top_down(ref_sheet_path)
        sh_h2, sh_w2 = s_rgba.shape[:2]
        man2 = json.loads(manifest_path.read_text(encoding="utf-8-sig")) if (manifest_path and manifest_path.is_file()) else {}
        cr2 = man2.get("crops") or man2.get("panels") or {}
        if "hero" in cr2:
            hx0, hy0, hx1, hy1 = [int(v) for v in cr2["hero"]]
            sheet_hero_crop = s_rgba[max(0, hy0) : min(sh_h2, hy1), max(0, hx0) : min(sh_w2, hx1), :3]
        else:
            sheet_hero_crop = s_rgba[: sh_h2 // 2, : sh_w2 // 2, :3]
    hw, hh, hhdr = 760, 560, 44
    hcanv = np.empty((hh + hhdr + 8, 2 * hw + 9, 3), dtype=np.uint8)
    hcanv[:] = (16, 18, 24)
    hcanv[4 : 4 + hhdr, 3 : 3 + hw] = (30, 36, 48)
    hcanv[4 : 4 + hhdr, 6 + hw : 6 + 2 * hw] = (30, 36, 48)
    draw_text(hcanv, 14, 16, "SHEET HERO TARGET", (140, 235, 255), scale=2)
    draw_text(hcanv, hw + 17, 16, "MODEL HERO 3/4 (CLAY BEAUTY GATE)", (140, 235, 255), scale=2)
    if sheet_hero_crop is not None:
        hcanv[4 + hhdr : 4 + hhdr + hh, 3 : 3 + hw] = fit_into_box(sheet_hero_crop, hh, hw)
    hcanv[4 + hhdr : 4 + hhdr + hh, 6 + hw : 6 + 2 * hw] = fit_into_box(hero_rgb, hh, hw)
    save_rgb_png(hcanv, hero_out)

    # Cleanup temp camera & file, restore scene state cleanly
    if tmp_png.exists():
        tmp_png.unlink()
    sc.camera = prev_cam
    bpy.data.objects.remove(cam_ob, do_unlink=True)
    bpy.data.cameras.remove(cam_data, do_unlink=True)
    sc.render.engine = prev_engine
    sc.render.resolution_x, sc.render.resolution_y = prev_rx, prev_ry
    sc.render.film_transparent = prev_trans
    sc.render.filepath = prev_fp
    if hasattr(sc, "eevee"):
        sc.eevee.taa_render_samples = prev_samples

    return {
        "contact_sheet": str(sheet_out),
        "hero_comparison": str(hero_out),
        "left_silhouette_iou": side_iou,
        "top_silhouette_iou": top_iou,
    }


def run_live_audit(
    out_dir: str | pathlib.Path,
    ref_sheet: str | pathlib.Path | None = None,
    manifest_json: str | pathlib.Path | None = None,
    jaw_spec_json: str | pathlib.Path | None = None,
    render_sheet: bool = True,
) -> dict[str, Any]:
    """Run full deep clay connection, back-layering, Top-silhouette & jaw/mouth audit on active Blender scene."""
    out_p = pathlib.Path(out_dir)
    out_p.mkdir(parents=True, exist_ok=True)
    ref_p = pathlib.Path(ref_sheet) if ref_sheet else None
    man_p = pathlib.Path(manifest_json) if manifest_json else None
    jaw_spec = json.loads(pathlib.Path(jaw_spec_json).read_text(encoding="utf-8-sig")) if (jaw_spec_json and pathlib.Path(jaw_spec_json).is_file()) else None

    meshes = [o for o in bpy.context.scene.objects if o.type == "MESH" and not o.hide_viewport]
    meshes.sort(key=lambda o: o.name)
    if not meshes:
        raise RuntimeError("No visible MESH objects found in active Blender scene.")

    conn_rep = audit_connections(meshes)
    jaw_rep = audit_jaw_and_head(meshes, jaw_spec=jaw_spec)
    layer_rep = audit_back_layering(meshes)
    vis_rep = render_diagnostic_sheet(meshes, conn_rep, jaw_rep, layer_rep, out_p, ref_p, man_p) if render_sheet else {}

    hard_fails = list(conn_rep["hard_fails"]) + list(jaw_rep["hard_fails"]) + list(layer_rep["hard_fails"])
    warnings = list(conn_rep["warnings"]) + list(jaw_rep["warnings"]) + list(layer_rep["warnings"])
    if vis_rep.get("left_silhouette_iou") is not None and vis_rep["left_silhouette_iou"] < 0.72:
        warnings.append({
            "code": "LOW_LEFT_SIDE_SILHOUETTE_IOU",
            "iou": vis_rep["left_silhouette_iou"],
            "detail": f"Left side silhouette IoU is {vis_rep['left_silhouette_iou']:.3f} (<0.72) — inspect overlay panel closely!",
        })
    if vis_rep.get("top_silhouette_iou") is not None and vis_rep["top_silhouette_iou"] < 0.65:
        warnings.append({
            "code": "LOW_TOP_SILHOUETTE_IOU",
            "iou": vis_rep["top_silhouette_iou"],
            "detail": f"Top silhouette IoU is {vis_rep['top_silhouette_iou']:.3f} (<0.65) — verify torso compactness & limb projection against sheet Top (Trap #32, BAD_MG02)!",
        })

    report = {
        "passed": len(hard_fails) == 0,
        "hard_fail_count": len(hard_fails),
        "warning_count": len(warnings),
        "hard_fails": hard_fails,
        "warnings": warnings,
        "worst_gaps": (conn_rep["worst_gaps"] + layer_rep["layer_gaps"])[:6],
        "jaw_and_head": jaw_rep["metrics"],
        "back_layering": layer_rep["metrics"],
        "visual": vis_rep,
        "summary": {
            "primary_body": conn_rep["primary_body"],
            "meshes_audited": conn_rep["total_meshes_checked"],
            "left_silhouette_iou": vis_rep.get("left_silhouette_iou"),
            "top_silhouette_iou": vis_rep.get("top_silhouette_iou"),
        },
    }

    report_path = out_p / "connection_and_jaw_audit.json"
    report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    return report


def _parse_cli_args() -> argparse.Namespace:
    argv = sys.argv
    if "--" in argv:
        argv = argv[argv.index("--") + 1 :]
    else:
        argv = []
    p = argparse.ArgumentParser(description="Deep Clay Connection, Seam-Gap, Belly-Arch & Jaw/Mouth Audit Gate.")
    p.add_argument("--blend", type=pathlib.Path, help="Optional .blend file to open (omit when running inside live scene).")
    p.add_argument("--out-dir", type=pathlib.Path, required=True, help="Output folder for JSON + zoomed diagnostic sheet.")
    p.add_argument("--ref-sheet", type=pathlib.Path, default=None, help="Path to multi-view concept sheet PNG.")
    p.add_argument("--manifest", type=pathlib.Path, default=None, help="Path to reference_manifest.json with crop boxes.")
    p.add_argument("--jaw-spec", type=pathlib.Path, default=None, help="Optional jaw_spec.json with target sheet ratios.")
    p.add_argument("--no-render", action="store_true", help="Skip rendering Audit_Anomalies_ContactSheet.png.")
    return p.parse_args(argv)


if __name__ == "__main__":
    args = _parse_cli_args()
    if args.blend:
        bpy.ops.wm.open_mainfile(filepath=str(args.blend))
    res = run_live_audit(
        out_dir=args.out_dir,
        ref_sheet=args.ref_sheet,
        manifest_json=args.manifest,
        jaw_spec_json=args.jaw_spec,
        render_sheet=not args.no_render,
    )
    print(json.dumps({
        "passed": res["passed"],
        "hard_fail_count": res["hard_fail_count"],
        "warning_count": res["warning_count"],
        "hard_fails": res["hard_fails"][:8],
        "warnings": res["warnings"][:8],
        "jaw_and_head": res["jaw_and_head"],
        "visual": res["visual"],
    }, indent=2))
    sys.exit(0 if res["passed"] else 2)
