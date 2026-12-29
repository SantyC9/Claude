---
name: blast-monster-craft
description: >-
  End-to-end owner-proven 6-step production pipeline for building heroic flat-faceted,
  flush-micro-studded Roblox collectible monsters for Blast for Monsters directly from
  multi-view concept sheets in Live Blender 5.3 MCP and importing them into Roblox Studio
  (`AfterBackup.rbxl`). Use this skill whenever building, sculpting, texturing, micro-studding,
  rigging, animating at 60 fps, uploading via Open Cloud, or wiring VFX/mutations for ANY
  Blast for Monsters character (all 96 roster species, SurfaceSwim or Fly, Common through
  Eclipse), even if the user only names a monster code/sheet or asks to "build the next
  monster", "match the boar style", or "improve the monster pipeline". Do NOT use for map
  terrain, UI layouts, or legacy `facetkit.py` workflows.
---

# Blast Monster Craft — Owner-Proven 6-Step Monster Pipeline

Build crisp, flat-faceted, flush-micro-studded Roblox collectible monsters matching their
approved multi-view reference sheet 1:1 from empty live Blender scene to verified 60 fps
Roblox Studio playtest — distilled from the owner-approved **Acorn Boar (`B01_02_Acorn_Boar`)**
gold master (`2,226` tris · `0` open edges · `0` armor gaps across 96 views · `2048²` world-scale
`0.166`-stud PBR maps · `60.03 / 60.00 FPS` live Studio playtest · `6/6` mutations passed · `0`
console errors).

## Why This Pipeline Works (Core Design Philosophy)

Previous automated character builders failed for three concrete reasons that this skill eliminates:
1. **Parametric cylinder/metaball generators (`roblox-modeling` / `facetkit.py`)** produce soft
   rounded tubes, flat rectangular mouth boxes, and washed-out vertex colors. **Never use
   `facetkit.py`, `parts.py`, or `make.py`.**
2. **Rushing all stages in one blind script** hides silhouette, armor-gap, and jaw-shelf flaws
   under textures where they cannot be fixed. Building in **6 clean, verified stages** — locking
   pure clay silhouette and topology *before* UVs, locking micro-studs and palette *before*
   rigging, and verifying GLB/`.rbxm` round-trips *before* Studio upload — eliminates rework.
3. **Vague adjectives produce unpredictable meshes.** Every stage below uses measurable geometric
   rules (dihedral turns `51°–71°`, heavy `1.5×–2×` draped armor slabs over a dark under-crust,
   `0.166`-stud world-scale 4×-supersampled micro-studs, max `2` weights/vertex, `ModelSpaceRotations = true`).

## Hard Environment & Safety Rules

- **Live Blender 5.3 GUI MCP ONLY (`port 9876`, or assigned `9876..9879`):** Never run headless
  `blender -b` for sculpting, editing, or inspection. Never call `bpy.ops.wm.read_factory_settings()`
  inside live Blender (it unloads the BlenderMCP addon and kills the socket). Clear scenes via
  `bpy.data.*.remove()` or `live_blender_mcp.py --port <PORT> reset`. Keep idle viewports in
  `SOLID` shading (`--return-solid`).
- **Local Studio Save ONLY:** Save `AfterBackup.rbxl` strictly to the local file (`save_place`,
  `location = LocalFile`). **Never** publish to Roblox Cloud, never overwrite
  `AfterBackup_pre_monsters96_backup.rbxl`, never touch `.obsidian/`, and never print
  `ROBLOX_OPEN_CLOUD_API_KEY`.
- **Permanent Visual Anchors & Anti-References:**
  - Authoritative Recipe Note: `Fish a Brainrot/37 - Approved Monster Modeling Recipe (Step-by-Step Taught Style).md`
  - 5-Sheet Style Pack: `Fish a Brainrot/blast_v1/monsters_96_factory/style_pack_5/`
  - Visual Anti-References & Approved Proofs:
    * Boar (`BAD_01..04` vs `GOLD_TARGET`): `Fish a Brainrot/blast_v1/monsters_96_factory/anti_ref_bad_boar/`
    * Frost Wendigo (`BAD_W01..W10` vs `GOOD_W01..W03`): `Fish a Brainrot/blast_v1/monsters_96_factory/anti_ref_wendigo/`
    * Hammerhead Titan (`GOOD_H01` velvety matte Studio 1-shot vs `BAD_H01` 10° eye clip): `Fish a Brainrot/blast_v1/monsters_96_factory/anti_ref_hammerhead/`
    * Stego Fortress (`BAD_S01..S05` saw-cut trim ends, dark un-studded center mantle, over-bright/saturated Step 4 drift + `REF_S01..S02` sharp center ridge & layered brow + `GOOD_S01..S03`): `Fish a Brainrot/blast_v1/monsters_96_factory/anti_ref_stego/`
    * Mosasaur Reaper (`BAD_M01..M03` flat `10.6°` horizontal shovel jaw, detached rabbit-ear brows, blunt brick nose, rear nostril decal, floating cyan banana throat sliver + `REF_M01..M02` owner red-line `90°` nose corner & `35°` jaw dive + `GOOD_M01..M03` proving `delta_V = +0.42` color calibration): `Fish a Brainrot/blast_v1/monsters_96_factory/anti_ref_mosasaur/`
    * Bone Chief (`BAD_BC01..BC03` missing Solid-Mode cavity outlines in Material Preview, broken contradictory sheet `Top` ortho boxy blinds/wing pauldrons, sunk chest ribs buried in torso + `REF_BC01` owner-mandated Solid-Mode cavity outlines target + `GOOD_BC01..BC03` shipped Bone Chief & baked v2.0 cavity outlines proof!): `Fish a Brainrot/blast_v1/monsters_96_factory/anti_ref_bone_chief/`
    * Sakura Empress Dragon (`BAD_SK01..SK03` floating hanging belly plates under S-arch, open shoulder-collar spine seam, long straight stick lower jaw + `GOOD_SK01..SK03` FIRST shipped `Divine` `Fly` Dragon proving v2.0 Baked Solid-Mode Cavity Outlines + twin golden `Beam` wisps live in Studio!): `Fish a Brainrot/blast_v1/monsters_96_factory/anti_ref_sakura_dragon/`
    * Meteor Golem (`BAD_MG01` bulky over-thick lifted diamond blocks casting black shadow caves + uncovered bare lower rump, `BAD_MG02` +44% stretched torso + bare flank wall hidden behind passing `Left IoU`, `BAD_MG03` over-corrected flat horizontal shutter bands, `REF_MG01` Frost Wendigo sleeker profile but zero subtle edge thickness + blue body gaps vs `REF_MG02..MG03` sheet slim-flush full-coverage targets + `GOOD_MG01..MG02` & `PROOF_AUDIT_MG01` v2.3 12-panel gate!): `Fish a Brainrot/blast_v1/monsters_96_factory/anti_ref_meteor_golem/`
  - Gold Master `.blend` Checkpoints (8 Distinct Shipped Live Archetypes!):
    * **Archetype A Heavy Armor (`B01_02_Acorn_Boar`):** `models/B01_02_Acorn_Boar/*_APPROVED.blend` (`2,226` tris)
    * **Archetype B Crystal Fur + Skull + Rib Core (`B05_07_Frost_Wendigo`):** `models/B05_07_Frost_Wendigo/*_APPROVED.blend` (`3,294` tris)
    * **Archetype D Finned Shark + Segmented Spine Armor + Matte Studio PBR (`B07_03_Hammerhead_Titan` — 1-Shot Blueprint!):** `models/B07_03_Hammerhead_Titan/*_APPROVED.blend` + `clay.py`, `pbr_config.json`, `rig.py`, `install.luau` (`3,732` tris)
    * **Archetype B Sprawling Reptile + Castellated Battlements + Dorsal Crystal Core + Safe Eye Cap (`B08_03_Stego_Fortress`):** `models/B08_03_Stego_Fortress/*_APPROVED.blend` + `crest_metrics.py`, `finish.py` (`3,894` tris)
    * **Archetype D Mythic Marine Reptile + `delta_V=+0.42` Hero Color Proof (`B08_06_Mosasaur_Reaper`):** `models/B08_06_Mosasaur_Reaper/*_APPROVED.blend` (`4,000` tris — study `anti_ref_mosasaur/` for the 6-Point Architectural Head Blueprint!)
    * **Archetype B Horned Skull + Chevron Back Carapace + Proud Layered Chest Ribs (`B08_04_Bone_Chief`):** `models/B08_04_Bone_Chief/*_APPROVED.blend` (`3,908` tris — study `anti_ref_bone_chief/` for Contradictory `Top`-Ortho Reconciliation, Proud Ribs & **Mandatory Baked Solid-Mode Cavity Outlines**!)
    * **Archetype D+E Divine `Fly` Eastern Dragon + Live Studio Baked Cavity Outlines + Twin Golden `Beam` Wisps (`B10_08_Sakura_Empress_Dragon`):** `models/B10_08_Sakura_Empress_Dragon/*_APPROVED.blend` (`3,992` tris — FIRST shipped `Divine` `Fly` blueprint, `36.4%` cavity-outlined texels, `7` Neon parts + `2` `Beam` wisps + `2` emitters!)
    * **Archetype B+F Floating Crater Armor + Articulated Roaring Golem (`B09_02_Meteor_Golem`):** `models/B09_02_Meteor_Golem/*_APPROVED.blend` (`3,988` tris — 10/10 front jaw/claws/craters/cavity outlines; study `anti_ref_meteor_golem/` for Trap #32 Goldilocks slim-flush subtle-thickness layering & `Top`-ortho torso compactness!)
  - **START HERE FOR 1-SHOT EXECUTION (Zero-Guesswork Formulas, 6-Point Architectural Head Blueprint, All 32 Traps & Mandatory Deep Clay Gate):** Read `references/one_shot_playbook_and_archetypes.md` FIRST before writing a single line of Blender or Luau code!
  - **MAXIMUM SCULPT ACCURACY & MANDATORY DEEP CLAY CODE GATE v2.3 (Owner Mandates `2026-12-29`):** **Accuracy beats speed/usage!** NEVER rush past Step 3 Clay with a questionable mouth, jaw, belly arch, shoulder seam, stretched `Top` torso, or bulky/paper-thin/gappy back layering! Before touching Step 4 UVs/PBR, **ALWAYS run `scripts/audit_connections_and_jaw.py` inside Live Blender** (must return **`passed = true` with `0` hard fails** — checking exact C++ BVH triangle overlap on every part, 8-station belly-arch seating, dorsal shoulder-collar seam cracks, fang/claw root seating, mandible thickness/slope/hinge, eye clearance, tongue-vs-fang clipping, **Goldilocks dorsal plate thickness / underside shadow-cave lift / rear-rump coverage**, **`Top` + `Left` silhouette overlays**, AND generating the **12-panel (`4×3`) unobstructed `Audit_Anomalies_ContactSheet.png`** including `Top` overlay, `Sheet Back + Top Target`, dedicated `3× Rear Back & Rump Layering` close-up, `Dorsal 3/4 Layering`, and auto-aimed unobstructed `3×` zooms onto the worst gaps!). Loop on clay until EVERY hard fail AND visual mismatch is 100% fixed!
  - **LEAN FOCUSED SKILL STACK LAW (Trap #28):** Run Codex/Astra prompts with **ONLY the focused ~8 core skills** (`$blast-monster-craft` #1 priority + `$post-stage-sculpt-review` + `$reference-analysis-validator` + `$landmark-fit-repair` + `$reference-look-calibration` + `$blender-character-rigging` + `$blender-motion-state-inspection` + `$roblox-studio` — NEVER stack 25+ generic Blender/Roblox skills!).
  - Waterline Buoyancy Sketch *(leg-posture ref ONLY for downward-legged quadrupeds like Boar/Bear/Toad — NEVER bend stretched/lunging sheet limbs downward to copy this sketch!)*: `Fish a Brainrot/blast_v1/character_style_refs/waterline_surface_swim_sketch.png`

---

## The 6-Step Production Pipeline (Read Each Reference Before Its Stage!)

| Step | Goal & Hard Pass Gate | Detailed Reference & Reusable Script |
|---|---|---|
| **Step 1** | **Continuous Welded Crystal Body, Legs & Feet:** Single closed manifold skin (`0` open edges, `0` non-manifold), tapered non-fat silhouette, `51°–71°` bold crystal limb diamonds, `55°–63°` stepped belly/rib folds, **clean architectural limb bends (zero invented elbow/knee spurs)**, **side-ortho-locked compact underside chest (zero hanging belly keel) & accurate low hind-leg segment ratios**, clean **2-row-quad hip/shoulder bend loops** for rigging, wide blocky feet/hooves/claws. `Shade Flat` (`use_smooth=False`) on 100% of faces. | Read `references/step1_3_geometry_and_armor.md` (Sections 0–2) |
| **Step 2** | **Carved Face, Deep Tucked Jaw, Crystal Features, Signature Dark Eye Outlines & Ears/Horns:** Real 3D recessed nostrils, deep dark mouth cavity (`>= 0.35` studs) with **tucked V-jaw strictly behind snout** (zero forward underbite tray), rooted 6-tri pyramid fangs + folded tongue, 4–5 plane crystal tusks/horns, proud silhouette-breaking ears/crests/antlers, **clean single-straight-edge brow/cheek silhouettes (no stacked facial micro-plate clutter!)**, **MANDATORY dark recessed matte eye-socket outlines framing separate Neon eye inserts**. | Read `references/step1_3_geometry_and_armor.md` (Section 3) |
| **Step 3** | **Material-Matched Zero-Gap Draped Armor / Fur / Feathers, Cross-View Consistency, Clean Rump & MANDATORY DEEP CLAY CODE GATE:** Deeply recessed **color-matched faceted under-core (`Mantle`)** + staggered overlapping beveled wedges draped cleanly (`0/96` bare rays, `0` backside poke-throughs, `valence <= 6`). **HARD BLOCKING GATE BEFORE STEP 4:** Run **`scripts/audit_connections_and_jaw.py`** inside Live Blender -> MUST pass **`0` hard fails** (BVH triangle-overlap seating on all parts, 8-station belly-arch seating, dorsal shoulder-collar crack check, fang/claw root seating, mandible thickness/slope/hinge, tongue-vs-fang & eye clearance) AND pass zoomed visual review of **`Audit_Anomalies_ContactSheet.png`** (Left silhouette overlay, Sheet Head/Jaw Callout vs Side Head, Mouth Interior, Underside Belly Arch, Shoulder Seam, and auto-aimed Gap Zooms)! Iterate clay as many passes as needed until 1:1 accurate (`1,800–4,000` tris target). | Read `references/step1_3_geometry_and_armor.md` (Sections 4–5)<br>Run `scripts/audit_connections_and_jaw.py` |
| **Step 4** | **Priority UVs, Isolated Cycles AO, Matte Studio Roughness, World-Scale `0.166`-Stud Micro-Studs & MANDATORY Baked Solid-Mode Cavity Outlines (Trap #30):** Single shared `2048²` `[0.008, 0.992]` `UVMap` (`0%` overlap, `>= 65%` fill, `16 px` bleed, `2.15–2.20×` face/front-plate priority), Hero-calibrated `sRGB -> linear` swatch sampling (`albedo_value_scale`/`albedo_sat_scale`), exploded-grid Cycles AO (`a = max(0.45, AO)`, cool tint `(0.85, 0.82, 0.92)`), **4×-supersampled `0.166`-stud (`44%` pad width) world-space micro-studs** into OpenGL `+Y` `_normal.png` + `+10% / -12%` rim inside `_color.png`, **MANDATORY Baked Blender Solid-Mode Cavity Outlines (`cavity_ridge_strength = 0.44` + bright-ivory boost `+0.20`, `cavity_ridge_width = 0.026`, `cavity_valley_strength = 0.38`, `cavity_valley_width = 0.032` — crisp light convex ridges + dark concave valleys baked permanently into `_color.png` across armor, body, horns, claws, and fangs so outlines appear in Material Preview, GLB, and Roblox Studio, NOT only Blender Solid Mode!)**, **Matte-First Roblox Studio Roughness (`0.82–0.90` on matte body/fur/skin/wood/stone, `0.68–0.78` bone/claws, `luma_floor: 0` on non-black midtones)**, strict flat `(127,127,255)` stud-free mask on eyes/eye-outlines/mouth/fangs/nostrils, `16.5 px` EDT gutter dilation. | Read `references/step4_uvs_cycles_ao_and_microstuds.md`<br>Run `scripts/bake_world_studs_pbr.py` |
| **Step 5** | **Mixed Faceted Rig, Pose-Adaptive 60 FPS Loops & Rojo/GLB Export:** Grounded `Root (0,0,0)` facing `-Y`, `<= 2` weights/vert default (`<= 4` hard cap), strict `X = 0` L/R split, rigid `1.0` weights on all armor plates/fur tufts/tusks/claws/hooves/ears/eyes, smooth bending on continuous skin & tail, rotations-only on all non-root bones (including `EyeL/EyeR`!). **Classify the sheet's own pose into Archetype A–F (Downward Quadruped / Streamlined Lunge / Upright Biped / Serpentine-Aquatic / Winged Fly / Levitating) and animate strictly around the sheet's natural rest posture** (`waterline_surface_swim_sketch.png` applies ONLY to Archetype A!). Author `60 fps` periodic Bézier **`Aquarium_Swim` (`240f`, `4.00 s`)** and **`Aquarium_Idle` (`480f`, `8.00 s`)** (`0.00°` seam, `still = 0%`). Verify `strict_mesh_and_views_qa.py` (`0/0`), `strict_motion_qa.py` (`0/0`), Rojo `.rbxm` XML readback (`< 1e-6`), and GLB round-trip (`< 1e-4` studs). | Read `references/step5_rig_60fps_anim_and_export.md`<br>Run `scripts/export_monster_rbxm_glb.py` |
| **Step 6** | **Atomic Open Cloud Upload, Studio Wiring, Neon VFX & 6-Mutation Playtest:** Upload `.glb` + both `.rbxm` files via `apis.roblox.com/assets/v1` (`USER_ID = 9280503859`), journaling `{sha256, operation}` in `cloud_receipts.json` before polling. Import to `ReplicatedStorage.BrainrotModels.<Id>` with **`ModelSpaceRotations = true`** and `WaterlineYOffset`. Strip/store original eye `SurfaceAppearance` maps separately so eyes stay pure `Neon` (`KeepGlow = true`, ~15% deeper color for `TropicalBloom.Threshold = 1.48`), scale extra VFX strictly by rarity, test live `60 fps` Playtest + all **6 mutations** (`Silver`, `Gold`, `Ruby`, `Diamond`, `Rainbow`, `Cosmic`) + `0` console errors/warnings, place on `Workspace.MonsterShowcasePlatform` at `WaterY - WaterlineYOffset`, capture `qa/studio_qa.png`, update `BOARD.json`, and save `AfterBackup.rbxl` locally ONLY. | Read `references/step6_open_cloud_and_studio_vfx.md`<br>Run `scripts/upload_monster_cloud.py` |

---

## Core Verification Commands (Run Live on Assigned Port)

```powershell
# Mesh & 6-Ortho + Texture QA (must pass: 0 hard fails, 0 smooth solid, 0 floating)
python "C:/Users/User/Downloads/GPT/CHAT GPT/Fish a Brainrot/blast_v1/monsters_96_factory/tools/live_blender_mcp.py" --port 9876 run-mesh-qa --out "<export_dir>/qa" --ref "<sheet_path>" --soft-tris 8000 --hard-tris 11000

# 60 FPS Motion State Inspection (must pass: 0 hard fails, 0% still, 0.00 deg seam)
python "C:/Users/User/Downloads/GPT/CHAT GPT/Fish a Brainrot/blast_v1/monsters_96_factory/tools/live_blender_mcp.py" --port 9876 run-motion-qa --out "<export_dir>/qa" --locomotion <SurfaceSwim|Fly> --render-strips
```

## Required Export Folder Contract (`export_ready/<code>/`)

Every completed monster MUST leave these verified files in `Fish a Brainrot/blast_v1/monsters_96_factory/export_ready/<code>/`:
- `<Id>.blend`, `<Id>.glb` (REST bind, Normals ON, `<= 4` weights/vert, round-trip verified)
- `<Id>_color.png`, `<Id>_normal.png` (OpenGL `+Y`, non-flat), `<Id>_roughness.png` (optional `<Id>_emissive.png` for `Secret+` glowing runes/suckers)
- `animations/Aquarium_Swim.rbxm` (`240f @ 60 fps`), `animations/Aquarium_Idle.rbxm` (`480f @ 60 fps`)
- `vfx_spec.json` (`id`, `code`, `rarity`, `locomotion`, `tris`, `footprint_studs`, `waterline_y_offset`, `glow_parts`, `emitters`, `beams`, `animations`)
- `qa/mesh_qa.json`, `qa/motion_state.json`, `qa/glb_roundtrip.json`, `qa/animation_export.json`, `qa/studio_qa.json`
- `qa/deep_6ortho_and_seams.png`, `qa/motion_contact_strips.png`, `qa/qa_sheet.png`, `qa/studio_qa.png`

---

## Living Skill Evolution Protocol (Improving After Every Character!)

This skill is designed to **get sharper after every new monster you build** (quadrupeds, flyers, heavy bipeds, serpents, aquatic/cosmic bosses):
1. Whenever a new monster reveals a **new geometry solution** (e.g., layered crystal wing blades on a `Fly` monster, coiled serpent segments, multi-headed rigs, `EmissiveMask` runes, curved `Beam` wisps) OR exposes a **new failure trap**, add a concise dated entry to `references/evolution_log.md` and update the relevant `references/step*.md` file + **Vault Note 37**.
2. Keep `SKILL.md` concise — push archetype-specific recipes and new parameters into `references/` and reusable math into `scripts/`.
3. After updating this skill inside `.agents/skills/blast-monster-craft/`, mirror the updated folder across all 5 Codex profiles (`~/.codex/skills/` + `CodexProfiles/*/.codex/skills/`) and Antigravity so every account stays in sync.
