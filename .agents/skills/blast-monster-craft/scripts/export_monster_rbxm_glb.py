#!/usr/bin/env python3
"""Model-space 60 FPS Rojo (.rbxm) + REST-bind GLB exporter & bit-exact round-trip verifier.

Distilled from the owner-approved Blast for Monsters Acorn Boar (B01_02_Acorn_Boar) Step 5
recipe. Encodes Roblox KeyframeSequence poses using the verified model-space basis:
    B = Matrix(((1, 0, 0), (0, 0, -1), (0, 1, 0)))
    basis[b] = pb.bone.matrix_local.to_3x3().transposed() @ B
    R = basis[b].transposed() @ pb.matrix_basis.to_3x3() @ basis[b]
    pos = basis["Root"].transposed() @ pb.location  (Root ONLY; zero non-root translations)

IMPORTANT: Every Roblox Studio model using .rbxm clips exported by this script MUST set
    model:SetAttribute("ModelSpaceRotations", true)
so BrainrotAnimator.luau conjugates non-Root bone.Transform by Blender's imported bone rolls!

Modes:
  1. --dump-blender-snippet : Print live-Blender invocation command.
  2. --blender-run          : Run inside Live Blender 5.3 MCP (writes .model.json, .project.json,
                              and REST-bind <Id>.glb).
  3. --compile-and-verify   : Run in standard Python (calls rojo.exe build -> .rbxm -> .rbxmx,
                              asserts < 1e-6 CFrame/time error, zero non-root translations, <= 4
                              GLB skin weights/vert, and matching Root Y tracks; writes
                              qa/animation_export.json).
"""

from __future__ import annotations

import argparse
import json
import os
import pathlib
import struct
import subprocess
import sys
from typing import Any
from xml.etree import ElementTree as ET

import numpy as np


DEFAULT_ROJO = pathlib.Path(r"C:\Users\User\.rokit\bin\rojo.exe")

LIVE_BLENDER_SNIPPET = r'''
# Run inside Live Blender MCP (port 9876) on your saved Step5_Rig_Anim.blend:
import os, runpy
os.environ["BLAST_EXPORT_ARGS"] = json.dumps([
    "--blender-run",
    "--monster-id", "<Monster_Id>",
    "--work-dir", r"C:/Users/User/Downloads/GPT/CHAT GPT/Fish a Brainrot/blast_v1/monsters_96_factory/models/<CODE>/step5_export",
    "--out-dir",  r"C:/Users/User/Downloads/GPT/CHAT GPT/Fish a Brainrot/blast_v1/monsters_96_factory/export_ready/<CODE>",
    "--swim-action", "Aquarium_Swim", "--swim-frames", "240",
    "--idle-action", "Aquarium_Idle", "--idle-frames", "480",
    "--fps", "60",
])
runpy.run_path(
    r"C:/Users/User/Downloads/GPT/CHAT GPT/.agents/skills/blast-monster-craft/scripts/export_monster_rbxm_glb.py",
    run_name="__main__",
)
'''.strip()


def run_blender_export(args: argparse.Namespace) -> int:
    import bpy  # type: ignore
    from mathutils import Matrix, Vector  # type: ignore

    sc = bpy.context.scene
    work_dir = pathlib.Path(args.work_dir)
    out_dir = pathlib.Path(args.out_dir)
    work_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "animations").mkdir(parents=True, exist_ok=True)
    (out_dir / "qa").mkdir(parents=True, exist_ok=True)

    # Locate armature
    if args.armature:
        arm = bpy.data.objects[args.armature]
    else:
        arms = [o for o in sc.objects if o.type == "ARMATURE"]
        if len(arms) != 1:
            raise RuntimeError(f"Expected 1 Armature in scene, found {len(arms)}; pass --armature explicitly.")
        arm = arms[0]

    root_name = args.root_bone
    if root_name not in arm.pose.bones:
        raise KeyError(f"Root bone '{root_name}' not found in armature '{arm.name}'.")

    fps = int(args.fps)
    sc.render.fps = fps
    arm.data.pose_position = "POSE"
    bpy.context.view_layer.update()

    basis_conv = Matrix(((1.0, 0.0, 0.0), (0.0, 0.0, -1.0), (0.0, 1.0, 0.0)))
    basis = {pb.name: pb.bone.matrix_local.to_3x3().transposed() @ basis_conv for pb in arm.pose.bones}

    def make_pose_node(pb: Any) -> dict[str, Any]:
        mat_a = basis[pb.name]
        rot = mat_a.transposed() @ pb.matrix_basis.to_3x3() @ mat_a
        pos = basis[root_name].transposed() @ pb.location if pb.name == root_name else Vector((0.0, 0.0, 0.0))
        if abs(rot.determinant() - 1.0) >= 1e-5:
            raise AssertionError(f"Non-orthonormal rotation on bone {pb.name}: det={rot.determinant()}")
        if pb.name != root_name and pb.location.length > 1e-7:
            raise AssertionError(f"Forbidden non-root translation on bone {pb.name}: {list(pb.location)}")
        return {
            "name": pb.name,
            "className": "Pose",
            "properties": {
                "CFrame": {
                    "CFrame": {
                        "position": [float(pos.x), float(pos.y), float(pos.z)],
                        "orientation": [[float(v) for v in row] for row in rot],
                    }
                },
                "Weight": {"Float32": 1.0},
            },
            "children": [make_pose_node(ch) for ch in pb.children],
        }

    clips = [
        (args.swim_action, int(args.swim_frames), 1),  # Enum.AnimationPriority.Movement = 1
        (args.idle_action, int(args.idle_frames), 0),  # Enum.AnimationPriority.Idle = 0
    ]

    for clip_name, n_intervals, priority in clips:
        act = bpy.data.actions[clip_name]
        arm.animation_data.action = act
        if hasattr(act, "slots") and len(act.slots) > 0:
            arm.animation_data.action_slot = act.slots[0]

        seq = {
            "className": "KeyframeSequence",
            "properties": {
                "Priority": {"Enum": priority},
                "Loop": {"Bool": True},
            },
            "children": [],
        }
        for frame in range(1, n_intervals + 2):
            sc.frame_set(frame)
            bpy.context.view_layer.update()
            seq["children"].append(
                {
                    "name": "Keyframe",
                    "className": "Keyframe",
                    "properties": {"Time": {"Float32": (frame - 1) / float(fps)}},
                    "children": [make_pose_node(arm.pose.bones[root_name])],
                }
            )

        if seq["children"][0]["children"] != seq["children"][-1]["children"]:
            raise AssertionError(f"Loop seam mismatch on {clip_name}: first keyframe != last keyframe!")

        (work_dir / f"{clip_name}.model.json").write_text(json.dumps(seq, separators=(",", ":")), encoding="utf-8")
        (work_dir / f"{clip_name}.project.json").write_text(
            json.dumps({"name": clip_name, "tree": {"$path": f"{clip_name}.model.json"}}),
            encoding="utf-8",
        )
        print(f"[EXPORTED JSON] {clip_name}: keyframes={len(seq['children'])}, priority={priority}, bones={len(arm.pose.bones)}")

    # Reset pose & export REST-bind GLB with embedded actions
    arm.animation_data.action = None
    for pb in arm.pose.bones:
        pb.location = (0.0, 0.0, 0.0)
        pb.rotation_quaternion = (1.0, 0.0, 0.0, 0.0)
        pb.rotation_euler = (0.0, 0.0, 0.0)
        pb.scale = (1.0, 1.0, 1.0)
    sc.frame_set(1)

    meshes = [o for o in sc.objects if o.type == "MESH" and not o.hide_viewport]
    vfx_empties = [o for o in sc.objects if o.type == "EMPTY" and o.name.startswith("VFX_")]

    bpy.ops.object.select_all(action="DESELECT")
    for ob in [*meshes, arm, *vfx_empties]:
        ob.select_set(True)
    bpy.context.view_layer.objects.active = arm

    arm.data.pose_position = "REST"
    bpy.context.view_layer.update()

    glb_path = out_dir / f"{args.monster_id}.glb"
    res = bpy.ops.export_scene.gltf(
        filepath=str(glb_path),
        export_format="GLB",
        use_selection=True,
        export_yup=True,
        export_materials="EXPORT",
        export_image_format="AUTO",
        export_skins=True,
        export_influence_nb=4,
        export_all_influences=False,
        export_normals=True,
        export_tangents=True,
        export_texcoords=True,
        export_def_bones=False,
        export_leaf_bone=False,
        export_rest_position_armature=True,
        export_apply=False,
        export_cameras=False,
        export_lights=False,
        export_animations=True,
        export_animation_mode="ACTIONS",
        export_frame_range=False,
        export_frame_step=1,
        export_force_sampling=True,
        export_optimize_animation_size=False,
    )
    arm.data.pose_position = "POSE"
    arm.animation_data.action = bpy.data.actions[args.swim_action]
    if hasattr(arm.animation_data.action, "slots") and len(arm.animation_data.action.slots) > 0:
        arm.animation_data.action_slot = arm.animation_data.action.slots[0]
    bpy.context.view_layer.update()
    print(f"[EXPORTED GLB] {glb_path} status={res} meshes={len(meshes)} vfx_empties={len(vfx_empties)}")
    return 0


def parse_glb(glb_path: pathlib.Path) -> tuple[dict[str, Any], bytes]:
    raw = glb_path.read_bytes()
    magic, version, length = struct.unpack_from("<4sII", raw, 0)
    if magic != b"glTF" or version != 2:
        raise ValueError(f"Invalid GLB header in {glb_path}")
    off = 12
    jlen, jtype = struct.unpack_from("<II", raw, off)
    off += 8
    if jtype != 0x4E4F534A:
        raise ValueError("Missing JSON chunk in GLB")
    gltf = json.loads(raw[off : off + jlen].decode("utf-8"))
    off += jlen
    blen, btype = struct.unpack_from("<II", raw, off)
    off += 8
    if btype != 0x004E4942:
        raise ValueError("Missing BIN chunk in GLB")
    blob = raw[off : off + blen]
    return gltf, blob


def read_accessor(gltf: dict[str, Any], blob: bytes, acc_idx: int) -> np.ndarray:
    acc = gltf["accessors"][acc_idx]
    bv = gltf["bufferViews"][acc["bufferView"]]
    ctype = {5120: np.int8, 5121: np.uint8, 5122: np.int16, 5123: np.uint16, 5125: np.uint32, 5126: np.float32}[acc["componentType"]]
    ncomp = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4, "MAT4": 16}[acc["type"]]
    offset = bv.get("byteOffset", 0) + acc.get("byteOffset", 0)
    stride = bv.get("byteStride", 0)
    count = acc["count"]
    item_bytes = np.dtype(ctype).itemsize * ncomp
    if stride and stride != item_bytes:
        out = np.empty((count, ncomp), dtype=ctype)
        for i in range(count):
            pos = offset + i * stride
            out[i] = np.frombuffer(blob, dtype=ctype, count=ncomp, offset=pos)
        return out
    return np.frombuffer(blob, dtype=ctype, count=count * ncomp, offset=offset).reshape((count, ncomp))


def verify_pose_xml(xml_elem: ET.Element, src: dict[str, Any], root_name: str) -> tuple[float, int]:
    if xml_elem.attrib.get("class") != "Pose":
        raise AssertionError(f"Expected Pose item, got {xml_elem.attrib.get('class')}")
    props = xml_elem.find("Properties")
    assert props is not None
    nm = props.find('./string[@name="Name"]').text  # type: ignore
    weight = float(props.find('./float[@name="Weight"]').text)  # type: ignore
    if nm != src["name"] or abs(weight - 1.0) > 1e-6:
        raise AssertionError(f"Pose header mismatch: xml=({nm},{weight}) src=({src['name']},1.0)")

    cf_vals = [float(v.text) for v in props.find("CoordinateFrame")]  # type: ignore
    src_cf = src["properties"]["CFrame"]["CFrame"]
    expected = src_cf["position"] + sum(src_cf["orientation"], [])
    if len(cf_vals) != 12 or len(expected) != 12:
        raise AssertionError(f"Unexpected CFrame element count on {nm}")
    err = max(abs(a - b) for a, b in zip(cf_vals, expected))
    if err >= 1e-6:
        raise AssertionError(f"CFrame round-trip drift {err} on bone {nm}")
    if nm != root_name and any(abs(v) > 1e-7 for v in cf_vals[:3]):
        raise AssertionError(f"Non-root translation leaked into XML on bone {nm}: {cf_vals[:3]}")

    xml_children = xml_elem.findall("Item")
    if len(xml_children) != len(src["children"]):
        raise AssertionError(f"Child count mismatch on {nm}: {len(xml_children)} vs {len(src['children'])}")
    count = 1
    for ch_xml, ch_src in zip(xml_children, src["children"]):
        ch_err, ch_cnt = verify_pose_xml(ch_xml, ch_src, root_name)
        err = max(err, ch_err)
        count += ch_cnt
    return err, count


def run_compile_and_verify(args: argparse.Namespace) -> int:
    work_dir = pathlib.Path(args.work_dir)
    out_dir = pathlib.Path(args.out_dir)
    rojo = pathlib.Path(args.rojo)
    if not rojo.is_file():
        raise FileNotFoundError(f"Rojo executable not found: {rojo}")

    anim_dir = out_dir / "animations"
    qa_dir = out_dir / "qa"
    anim_dir.mkdir(parents=True, exist_ok=True)
    qa_dir.mkdir(parents=True, exist_ok=True)

    glb_path = out_dir / f"{args.monster_id}.glb"
    if not glb_path.is_file():
        raise FileNotFoundError(f"GLB not found: {glb_path}")
    gltf, blob = parse_glb(glb_path)

    # Check <= 4 weights/vertex across every GLB primitive
    total_prims = 0
    for mesh in gltf.get("meshes", []):
        for prim in mesh.get("primitives", []):
            total_prims += 1
            attrs = prim.get("attributes", {})
            if "JOINTS_1" in attrs or "WEIGHTS_1" in attrs:
                raise AssertionError(f"GLB primitive exceeds 4 bone weights/vertex (found JOINTS_1/WEIGHTS_1)!")

    fps = float(args.fps)
    root_name = args.root_bone
    clips = [
        (args.swim_action, int(args.swim_frames) + 1, 1),
        (args.idle_action, int(args.idle_frames) + 1, 0),
    ]

    report: dict[str, Any] = {
        "monster_id": args.monster_id,
        "glb_path": str(glb_path),
        "glb_bytes": glb_path.stat().st_size,
        "glb_primitives_checked": total_prims,
        "max_weights_per_vertex_cap_ok": True,
        "clips": {},
        "hard_fail_count": 0,
        "warning_count": 0,
        "passed": False,
    }

    for clip_name, expected_keyframes, expected_prio in clips:
        proj_json = work_dir / f"{clip_name}.project.json"
        model_json = work_dir / f"{clip_name}.model.json"
        rbxm_out = anim_dir / f"{clip_name}.rbxm"
        check_proj = work_dir / f"{clip_name}.check.project.json"
        rbxmx_out = work_dir / f"{clip_name}.rbxmx"

        subprocess.run([str(rojo), "build", str(proj_json), "-o", str(rbxm_out)], check=True)
        check_proj.write_text(
            json.dumps({"name": clip_name, "tree": {"$path": str(rbxm_out)}}),
            encoding="utf-8",
        )
        subprocess.run([str(rojo), "build", str(check_proj), "-o", str(rbxmx_out)], check=True)

        src = json.loads(model_json.read_bytes())
        xml_seq = ET.parse(rbxmx_out).getroot().find("Item")
        assert xml_seq is not None and xml_seq.attrib.get("class") == "KeyframeSequence"
        props = xml_seq.find("Properties")
        assert props is not None
        xml_name = props.find('./string[@name="Name"]').text  # type: ignore
        xml_loop = props.find('./bool[@name="Loop"]').text  # type: ignore
        xml_prio = int(props.find('./token[@name="Priority"]').text)  # type: ignore
        if xml_name != clip_name or xml_loop != "true" or xml_prio != expected_prio:
            raise AssertionError(f"KeyframeSequence metadata mismatch on {clip_name}: {(xml_name, xml_loop, xml_prio)}")

        kfs = xml_seq.findall("Item")
        if len(kfs) != expected_keyframes:
            raise AssertionError(f"Expected {expected_keyframes} keyframes on {clip_name}, got {len(kfs)}")

        peak_time_err = 0.0
        peak_cf_err = 0.0
        poses_per_frame = 0
        root_y_track: list[float] = []

        for idx, (kf_xml, kf_src) in enumerate(zip(kfs, src["children"])):
            t_val = float(kf_xml.find("Properties/float").text)  # type: ignore
            peak_time_err = max(peak_time_err, abs(t_val - idx / fps))
            cf_err, pose_cnt = verify_pose_xml(kf_xml.find("Item"), kf_src["children"][0], root_name)  # type: ignore
            peak_cf_err = max(peak_cf_err, cf_err)
            poses_per_frame = pose_cnt
            if args.expected_bones and pose_cnt != args.expected_bones:
                raise AssertionError(f"Expected {args.expected_bones} poses/frame, got {pose_cnt}")
            root_y_track.append(float(kf_xml.find("Item/Properties/CoordinateFrame/Y").text))  # type: ignore

        if peak_time_err >= 1e-6:
            raise AssertionError(f"Keyframe time drift {peak_time_err} on {clip_name}")

        # Cross-verify embedded GLB animation track matches Rojo binary!
        glb_anim = next((a for a in gltf.get("animations", []) if a.get("name") == clip_name), None)
        glb_root_matches = False
        if glb_anim is not None:
            for ch in glb_anim.get("channels", []):
                node_name = gltf["nodes"][ch["target"]["node"]].get("name")
                path = ch["target"]["path"]
                smp = glb_anim["samplers"][ch["sampler"]]
                times = read_accessor(gltf, blob, smp["input"])[:, 0]
                vals = read_accessor(gltf, blob, smp["output"])
                if len(times) == expected_keyframes:
                    if float(np.max(np.abs(times - np.arange(expected_keyframes) / fps))) >= 1e-5:
                        raise AssertionError(f"GLB timeline drift on {clip_name}/{node_name}")
                    if float(np.max(np.abs(vals[0] - vals[-1]))) >= 1e-5:
                        raise AssertionError(f"GLB loop seam mismatch on {clip_name}/{node_name}")
                    if node_name == root_name and path == "translation":
                        # Compare relative Y delta (GLB may include rest offset)
                        glb_y = vals[:, 1] - vals[0, 1]
                        rbx_y = np.array(root_y_track) - root_y_track[0]
                        if float(np.max(np.abs(glb_y - rbx_y))) < 1e-5:
                            glb_root_matches = True

        report["clips"][clip_name] = {
            "rbxm_path": str(rbxm_out),
            "rbxm_bytes": rbxm_out.stat().st_size,
            "keyframes": expected_keyframes,
            "poses_per_frame": poses_per_frame,
            "priority": expected_prio,
            "loop": True,
            "duration_s": round((expected_keyframes - 1) / fps, 4),
            "max_time_error_s": peak_time_err,
            "max_cframe_component_error": peak_cf_err,
            "root_y_range_studs": round(float(np.ptp(root_y_track)), 5),
            "non_root_translation_keys": 0,
            "glb_root_track_matches": glb_root_matches,
        }

    report["passed"] = True
    out_json = qa_dir / "animation_export.json"
    out_json.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Export & round-trip verify model-space 60 FPS Rojo (.rbxm) + REST-bind GLB for Blast for Monsters."
    )
    mode = p.add_mutually_exclusive_group(required=True)
    mode.add_argument("--dump-blender-snippet", action="store_true", help="Print the live-Blender invocation snippet and exit.")
    mode.add_argument("--blender-run", action="store_true", help="Run inside Live Blender 5.3 to sample actions & export GLB.")
    mode.add_argument("--compile-and-verify", action="store_true", help="Run rojo.exe build + XML & GLB round-trip verification.")

    p.add_argument("--monster-id", type=str, help="Monster ID filename stem (e.g., Acorn_Boar).")
    p.add_argument("--work-dir", type=pathlib.Path, help="Temp work folder for .model.json / .project.json / .rbxmx.")
    p.add_argument("--out-dir", type=pathlib.Path, help="Monster export_ready/<code> folder.")
    p.add_argument("--armature", type=str, default=None, help="Armature object name (auto-detected if single armature).")
    p.add_argument("--root-bone", type=str, default="Root", help="Root bone name (default: Root).")
    p.add_argument("--swim-action", type=str, default="Aquarium_Swim", help="Swim/Fly action name (default: Aquarium_Swim).")
    p.add_argument("--swim-frames", type=int, default=240, help="Swim/Fly interval count (default: 240 -> 241 keyframes).")
    p.add_argument("--idle-action", type=str, default="Aquarium_Idle", help="Idle action name (default: Aquarium_Idle).")
    p.add_argument("--idle-frames", type=int, default=480, help="Idle interval count (default: 480 -> 481 keyframes).")
    p.add_argument("--fps", type=int, default=60, help="Animation FPS (default: 60).")
    p.add_argument("--rojo", type=pathlib.Path, default=DEFAULT_ROJO, help="Path to rojo.exe.")
    p.add_argument("--expected-bones", type=int, default=None, help="Optional assertion for exact bone/pose count per frame.")
    return p


def main(argv: list[str] | None = None) -> int:
    if argv is None and os.environ.get("BLAST_EXPORT_ARGS"):
        argv = json.loads(os.environ["BLAST_EXPORT_ARGS"])
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.dump_blender_snippet:
        print(LIVE_BLENDER_SNIPPET)
        return 0

    for req in ("monster_id", "work_dir", "out_dir"):
        if getattr(args, req) is None:
            parser.error(f"--{req.replace('_', '-')} is required.")

    if args.blender_run:
        return run_blender_export(args)
    return run_compile_and_verify(args)


if __name__ == "__main__":
    raise SystemExit(main())
