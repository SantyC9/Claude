---
name: post-stage-sculpt-review
description: Additive sculpt and silhouette fidelity audit for ANY Blender asset (characters, creatures, props, vehicles, weapons, and environment/map objects). Enforces direct reference comparison when references are supplied, maximum form/silhouette craft when no reference is supplied, and a dedicated post-stage sculpt/silhouette drift review after Retopo/UV, Texturing/PBR, Rigging, and Animation without cutting short any production stage.
license: MIT
metadata:
  author: Fish a Brainrot Pipeline
  version: "1.1.0"
  domain: blender
  role: qa-specialist
  triggers: post-stage sculpt review, sculpt drift audit, silhouette check, sculpt vs reference, retopo volume check, post-texture sculpt check, prop sculpt review, environment sculpt review
  related-skills: blender-sculpting, blender-hardsurface-modeling, blender-retopology-uv, blender-texturing, lookdev, blender-character-rigging, blender-asset-qa
---

# Post-Stage Sculpt & Silhouette Review (Characters, Props & Objects)

Enforce **continuous sculpt and form fidelity** on **any** Blender asset — characters, creatures, props, vehicles, weapons, foliage, terrain, or environment pieces — without ever cutting short or stealing effort from Retopo/UV, Texturing/PBR, Rigging, or Animation. Every review is an **additive checkpoint** run *after* a stage completes.

## Core Rules

1. **Additive Only — Never Rush Production Stages**: Complete each applicable stage (Sculpt/Blockout, Retopo/UV, Baking/Texturing/PBR, and Rigging/Animation if the asset is animated) to full quality first. Run this sculpt review *after* the stage finishes, never as a substitute for the stage itself.
2. **Visual Target Mode (Reference vs. No Reference)**:
   - **When a reference image/sheet is supplied**: Never evaluate from memory. On every sculpt pass and every post-stage checkpoint, render from locked `Cam_Hero` plus relevant orthos (`Front`, `Back`, `Left`, `Right`, `Top`, `Bottom`) and inspect them **directly side-by-side against the supplied reference** (`read_file` on the permanent reference path) AND, after Gate 1, against the locked **Gate 1 Clay render**.
   - **When NO reference is supplied (original / prompt-only asset)**: Still push the sculpt to maximum craft and appeal — never settle for primitive blockouts or soft blobby forms. Enforce: (a) an unmistakable, readable silhouette from every angle (hero + 6 orthos), (b) clear primary -> secondary -> tertiary form hierarchy (strong chunky silhouette mass -> deliberate bevels, panels, folds, seams, or anatomical landmarks -> crisp controlled micro-detail), (c) clean proportions, intentional weight/grounding (`Z = 0`), and smooth organic transitions paired with crisp un-melted hard-surface chamfers, (d) zero pinched/lumpy poles, accidental dents, or floating/interpenetrating parts. Once the sculpt reads cleanly from all angles, save **Gate 1 Clay** (`Gate1.png` / `locked_Cam_Hero.png` + orthos) as the strict baseline that all downstream stages must preserve.
3. **Fix at the True Source**: When a checkpoint exposes real sculpt, silhouette, or form drift, fix the underlying geometry, retopo cage, bake/texture map, or rig weights at its source and re-verify before advancing.
4. **No Phantom Rework (Stop Rule) & Static-Asset Handling**: If a checkpoint matches the reference (when supplied) and Gate 1 Clay cleanly, log a concise 2-line pass in `PROGRESS.md` and proceed immediately. For static props/environment objects without a rig or animation, run Checkpoints 0, 1, and 2 and skip Checkpoints 3–4 cleanly. On surgical-fix jobs (`All character changes.txt`), audit edited regions and overall visual parity without re-sculpting untouched approved parts.

## Mandatory Checkpoints

### 0. During Sculpting / High-Poly Modeling (Every Pass + Gate 1 Lock)
- After initial blockout and after **every** sculpt refinement pass (minimum 2 passes before Gate 1):
  - Render `Cam_Hero` + orthos (`Front`, `Side`, `Back`, `Top`, `Bottom`) in neutral clay/matcap.
  - **With reference**: Compare side-by-side with the supplied reference (`VFX OFF`, Orthos, `DETAILS`, or concept photo).
  - **Without reference**: Critique all 6 angles against high-craft standards (silhouette readability, form hierarchy, proportion harmony, grounding, clean seams/joins, crisp bevels vs. smooth organic fullness, zero pinched poles or blobby wobble).
  - Verify (as applicable to the asset): meter scale & `Z = 0` grounding, posture/pitch, silhouette fullness and chunkiness, facial/focal landmark accuracy (or prop structural readability), snug socket/part seating (zero unintended gaps or floating seams), clean top/crown/end-cap topology, and un-melted hard-surface bevels.
  - Lock and save the approved **Gate 1 Clay render** (`Gate1.png` / `locked_Cam_Hero.png`) as the permanent silhouette baseline for all downstream stages.

### 1. Post-Retopo & UV Checkpoint (Full Silhouette & Volume Review)
Run immediately after retopology + UV unwrapping finish, **before** texture baking:
- Render the retopologized game mesh in clay from locked `Cam_Hero` + `Front`/`Side`/`Back`/`Top`.
- Compare directly against the reference (if supplied) **and** Gate 1 Clay:
  - Did QuadriFlow or decimation shrink, deflate, or flatten key volumes (limbs, snouts, rims, edges, rock planes, prop frames)?
  - Did crisp hard-surface chamfers, moldings, trims, soles, collars, or vents melt or round off?
  - Did tight seams, joints, or sockets pull open or expose gaps?
  - Did top poles, curves, or radial details pinch or lose symmetry?
- If any visible volume or silhouette loss occurred -> repair the retopo mesh / shrinkwrap / edge loops and re-check before baking.

### 2. Post-Texturing & PBR Checkpoint (Full Lit Form Review)
Run immediately after baking, painting, and PBR lookdev finish (Gate 2), **before** rigging or final static export:
- Render the lit textured asset (`Specular IOR Level = 0.5`) under both neutral studio light (`Khronos PBR Neutral`) and Material Preview HDRI from locked `Cam_Hero` + key close-ups/orthos.
- Compare directly against the reference (if supplied) **and** Gate 1 Clay:
  - Do dark shadows, muddy gray AO, or overly dark/glossy roughness visually shrink, flatten, or hide the sculpted forms?
  - Do painted markings, edge highlights, or normal bakes clash with or distort the underlying 3D silhouette (e.g., protruding glossy badges, noisy grain on clean stylized surfaces, or baked seams)?
  - Do focal areas (faces/eyes on characters, key focal details/trim/wear on props and environment pieces) read with crisp depth and form?
- If shading/textures undermine the sculpt -> refine the maps (or local geometry if lighting exposed a real mesh flaw) and re-verify before advancing.

### 3. Post-Rigging Checkpoint *(Rigged / Animated Assets Only)*
Run immediately after skinning/weight-painting finishes, **before** animation:
- Compare the rigged rest pose (`Frame 1` / bind pose) against Gate 1 Clay (+ reference if supplied) to confirm zero unintended scale, pitch, or part shift.
- Test extreme poses/hinges: verify organic joints bend smoothly without collapsing volume or pinching junctions, and rigid `1.0`-weighted parts/props/hardware stay solid without drifting.

### 4. Post-Animation Checkpoint *(Animated Assets Only)*
Run after animations are authored, **before** final export:
- Inspect `look(mode="frames")` contact sheets against Gate 1 Clay (+ reference if supplied):
  - Confirm Frame 1 rest silhouette matches Gate 1 Clay.
  - Confirm key motion poses preserve chunky volume, clean separation between moving parts, and zero self-clipping or distortion.

## `PROGRESS.md` Log Format
After each checkpoint, append a concise entry to `PROGRESS.md`:
```markdown
- **Post-<Stage> Sculpt Review**: Compared locked `Cam_Hero` + orthos vs <Approved Reference & Gate 1 Clay | Gate 1 Clay (no-ref mode)> -> <PASS (no drift) | FIXED: exact defect repaired and re-verified>.
```
