# One-Shot Master Playbook & Zero-Guesswork Templates (All 5 Shipped Gold Masters · v1.9)

> **Purpose:** Give **ANY** model (including fast/smaller models like Claude Sonnet, Sol, or Astra 6.2) exact numeric formulas, the **6-Point Architectural Head Blueprint**, copy-ready helper patterns, decision trees, and an **automated 6-Crop Self-Critique Visual Gate** so you catch and fix every head, jaw, brow, trim, ridge, and Step 4 color-drift defect **yourself** on Pass #1 — using **ONLY `$blast-monster-craft`** (zero 28-skill context bloat!).

---

## 1. The 5 Shipped Live Gold Masters (Inspect Before Building Similar Species!)

| Monster | Archetype & Layer Style | Tris / Meshes | Verified Highlights & Permanent Masters | Live Studio Open Cloud IDs |
|---|---|---|---|---|
| **`B01_02_Acorn_Boar`** *(Common · Biome 1 / Slot 2)* | **Archetype A** (Downward-Legged Quadruped) + **Heavy Rigid Armor Slabs (`22v/40t`)** | `2,226` tris · `50` meshes · `22` bones | Welded crystal body (`51°–71°` leg ridges, `55°–63°` belly steps, 2-row-quad hips), tucked V-jaw (`-0.628` studs), dark matte eye outlines + Neon eyes, `25` heavy draped armor slabs (`0/96` gaps), `0.166`-stud PBR.<br>Masters: `models/B01_02_Acorn_Boar/*_APPROVED.blend`<br>Anti-refs: `anti_ref_bad_boar/` (`BAD_01..04` vs `GOLD_TARGET`) | Model `105217055164223`<br>Swim `122094256308449`<br>Idle `102359305974835` |
| **`B05_07_Frost_Wendigo`** *(Legendary · Biome 5 / Slot 7)* | **Archetype B** (Streamlined Lunging Swimmer) + **Crystal-Fur Shingle Mane (`10v/16t` + `12v/20t`)** + Skull & Rib Core | `3,294` tris · `97` meshes · `19` bones | `26` wide plump crystal-fur tufts (`496` tris!) using exact taper (`0.25` core → `0.14` root → `0.075` shoulder → `0.045` tip) over recessed Ice-Blue `Mantle`, clean rump (`valence <= 6`), `3` Neon parts (`Eye_L`, `Eye_R`, `Rib_Core`).<br>Masters: `models/B05_07_Frost_Wendigo/*_APPROVED.blend`<br>Anti-refs: `anti_ref_wendigo/` (`BAD_W01..W10` vs `GOOD_W01..W03`) | Model `71023311941846`<br>Swim `75634039232635`<br>Idle `120530836882173` |
| **`B07_03_Hammerhead_Titan`** *(Epic · Biome 7 / Slot 3 — **1-SHOT 25m RUN!**)* | **Archetype D** (Finned Aquatic Shark) + **Segmented Spine Armor + Multi-Color Fin Inlays + Glowing Gills** | `3,732` tris · `58` meshes · `16` bones | Parametric `loft()` + `o['bind']`/`o['priority']` tagging, `sail()` geometric coral-lightning fin inlays, `6` articulated `hull(y)` dorsal chevrons, **verified velvety matte `0.86–0.88` Deep Cobalt Studio PBR (`GOOD_H01`)**, cubic Hermite S-wave skinning, `10` Neon parts (2 eyes + 8 gill slits).<br>Masters: `models/B07_03_Hammerhead_Titan/*_APPROVED.blend` + `clay.py`, `pbr_config.json`, `rig.py`, `install.luau`<br>Refs: `anti_ref_hammerhead/` (`GOOD_H01` vs `BAD_H01`) | Model `91499368975234`<br>Swim `95982684633596`<br>Idle `71530195437921` |
| **`B08_03_Stego_Fortress`** *(Legendary · Biome 8 / Slot 3)* | **Archetype B** (Sprawling Reptile) + **Castellated Battlements + Dorsal Crystal Core + Safe Eye Cap** | `3,894` tris · `81` parts (`76` studded + `5` Neon) · `21` bones | Verified Trap #17 matte Studio finish (`Roughness 184–224/255`, `Metalness 0`) + Trap #18 safe eye cap (`1.53°` Swim / `0.70°` Idle, `+0.0168` stud clearance!) + `crest_metrics.py` exposed-saddle stud density (`213 px/stud`).<br>Masters: `models/B08_03_Stego_Fortress/*_APPROVED.blend`<br>Anti-refs: `anti_ref_stego/` (`BAD_S01..S05`, `REF_S01..S02`, `GOOD_S01..S03`) | Model `121936685776730`<br>Swim `101901791666094`<br>Idle `100077517988050` |
| **`B08_06_Mosasaur_Reaper`** *(Mythic · Biome 8 / Slot 6)* | **Archetype D** (Apex Marine Reptile) + **Hero Color Proof (`delta_V=+0.42`) + Head-Architecture Case Study** | `4,000` tris · `71` meshes (`66` studded + `7` Neon) · `17` bones | **Proved Trap #23 Hero color match (`delta_V = +0.42, delta_S = -3.77`, `GOOD_M01`)**, Trap #19 clean flank lightning, Trap #18 `+0.020` eye clearance, `60.02 FPS` Studio playtest; exposed Traps #24–#28 head/jaw/brow/mouth-glow rules.<br>Masters: `models/B08_06_Mosasaur_Reaper/*_APPROVED.blend`<br>Anti-refs: `anti_ref_mosasaur/` (`BAD_M01..M03`, `REF_M01..M02`, `GOOD_M01..M03`) | Model `132554313041102`<br>Swim `82736882110715`<br>Idle `72972240071345` |

---

## 2. Fast Pre-Flight Decision Tree (Decide ALL 5 Parameters Before Writing Code!)

Open the target sheet (`Fish a Brainrot/blast_v1/monsters_96_sheets/<code>.png`) and lock these 5 decisions up front — NEVER improvise mid-build:

1. **Choose the Exact Layering Profile (Traps #1, #6, #11, #13):**
   - **Rigid Armor / Bark / Rock / Acorn Scales (Boar style):** `22v/40t` beveled thick slabs (`0.30–0.40` stud shoulder depth) over dark `Mantle`.
   - **Layered Crystal Fur / Manes / Feathers / Hair Tufts (Wendigo style):** `6×` `10v/16t` straight-edge collar blades + `~20×` `12v/20t` wide plump kite-diamonds (`dx = 1.0–1.3` studs, `0.25` core → `0.14` root → `0.075` shoulder → `0.045` tip) over deeply recessed **color-matched** `Mantle`.
   - **Curved Segmented Spine Carapace / Shark Dorsal Plates (Hammerhead style):** `5–6` overlapping chevron shells interpolated directly off `hull(y)` (`dep = 0.115–0.284` studs) with clean 4-quad end caps (`max valence <= 6`), each bound rigidly (`1.0`) to its nearest spine bone (`Chest`, `Spine1`, `Pelvis`, `Tail1`, `Tail2`).
2. **Choose Multi-Color Pattern Method (Lightning Bolts, Stripes, Runes, Fin Borders):**
   - **NEVER try to paint sharp zig-zag stripes onto arbitrary triangulated faces!** Use the `sail()` pattern from `models/B07_03_Hammerhead_Titan/clay.py`: put explicit cross-section edge stations (`u, v`) along the color boundary and assign the secondary material directly to those clean flat polygon strips!
3. **Choose the Exact Studio Roughness & Luma Settings (Trap #17 — `GOOD_H01` vs `BAD_W10`):**
   - `Metallic = 0.0` on ALL non-metallic parts; `default_luma_floor = 0.060` in `bake_world_studs_pbr.py`.
   - Matte body/skin/fur/armor/cloth/wood/stone = **`0.82–0.90`** (`Deep Cobalt 0.88`, `Cobalt Steel 0.86` verified velvety matte in `AfterBackup.rbxl`!).
   - Dry bone/teeth/claws/hooves = **`0.68–0.78`** (teeth & fangs stud-free!).
   - Soft satin leaves/snout/aqua/coral = **`0.72–0.84`** (never `< 0.62` unless genuinely wet/icy/glassy on the sheet!).
   - Glossy `< 0.50` = **ONLY** when the concept sheet explicitly depicts shiny glass, crystal ice, slime, or polished metal.
4. **Choose the Exact Animation Archetype (Trap #16 — `BAD_W09`):**
   - Match the sheet's own rest posture to **Archetype A–F** in `references/step5_rig_60fps_anim_and_export.md`!
   - `waterline_surface_swim_sketch.png` applies **ONLY** to **Archetype A** (downward-legged quadrupeds).
   - **FLAT EYE-PLATE CAP (Trap #18 — `BAD_H01`):** Cap `EyeL`/`EyeR` rotation strictly to **`0.6°–2.0°` max total arc** (`±0.3°..±1.0°`) so flat Neon eye plates NEVER swing behind the dark socket floor and "snap in"!
5. **Choose Exact `VFX ON` Glow Parts & Rarity Budget (Match Sheet `VFX OFF` vs `VFX ON`):**
   - List EVERY pure `Neon` part by exact mesh name (e.g., `Eye_L`, `Eye_R`, `Rib_Core`, `Gill_L_1..4`, `Gill_R_1..4`), tag all of them `stud_free: true, emissive: true, skip_ridge: true` in `pbr_config.json`, and strip/store their `SurfaceAppearance` into `ServerStorage.<Id>_GlowMaps` in Step 6!

---

## 3. Copy-Ready Zero-Bug Engineering Patterns (Mined From `Hammerhead_Titan`)

### Pattern A — Watertight `loft()` + Metadata Tagging + Instant Inline `stats()` Gate (Step 1–3)
Build every manifold sub-mesh with equal-length cross-section rings, **4-quad clean strip end caps** (no radial star-poles!), automatic outward volume check, and immediate `o['bind']` + `o['priority']` custom properties so Steps 4 & 5 never guess names or weights:

```python
def loft(name, rings, mat, bind, pri=1.0, cap=None):
    n, r = len(rings[0]), len(rings)
    assert all(len(sec) == n for sec in rings)
    pts = [tuple(v) for sec in rings for v in sec]
    faces, colors = [], []
    for i in range(r - 1):
        for j in range(n):
            a, b = i * n + j, i * n + (j + 1) % n
            faces.append((a, b, b + n, a + n))
            colors.append(mat(i, j) if callable(mat) else mat)
    # Use clean quad strip caps on even-ring shells (never 12-edge umbrella star poles!)
    for end in range(2):
        start = end * (r - 1) * n
        caps = [[(j + 2) % n, (j + 3) % n, (n - j) % n, (n + 1 - j) % n] for j in range(n // 2 - 1)] if n >= 8 else [list(range(n))]
        for face in caps:
            faces.append(tuple(start + v for v in (face if end else face[::-1])))
            colors.append(cap[end] if cap else colors[0])
    me = bpy.data.meshes.new(name)
    me.from_pydata(pts, [], faces); me.update()
    assert not me.validate(), name
    ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob)
    for k in dict.fromkeys(colors): me.materials.append(mats[k])
    for p, k in zip(me.polygons, colors):
        p.material_index = me.materials.find(k); p.use_smooth = False
    bm = bmesh.new(); bm.from_mesh(me)
    bmesh.ops.recalc_face_normals(bm, faces=list(bm.faces))
    if bm.calc_volume(signed=True) < 0:
        bmesh.ops.reverse_faces(bm, faces=list(bm.faces))
    bm.to_mesh(me); bm.free(); me.update()
    ob["bind"] = bind; ob["priority"] = float(pri)
    return ob

# Hard Clay Quality Gate — MUST print Defects [] before moving to Step 4!
# Assert: bad_edges == 0, smooth_faces == 0, signed_volume > 0, max_vertex_valence <= 6 on rump/caps!
```

### Pattern A2 — 6-Point Architectural 1:1 Head Blueprint (Why Predator/Reptile Heads Nail Pass #1! — Traps #24–#27)
**NEVER loft a predator/reptile head & jaw blindly along flat horizontal `Y`-slices!** Inspect `anti_ref_mosasaur/REF_M01_target_redline_90deg_snout_corner_35deg_jaw_dive.png` vs `BAD_M01`/`BAD_M02` and construct EVERY armored head using these 6 exact rules:
1. **Measure 4 Hard Profile Angles Directly From `Hero` + `JAW & EYE` + `Left` First:**
   - `upper_bridge_deg`: continuous straight armored ridge from nose tip to brow crown (**ZERO concave mid-snout dog-nose dip!**).
   - `upper_gumline_deg`: straight rising lip edge from the purple jaw hinge straight forward to the front prow corner (NEVER droop the nose lip tip down!).
   - `lower_jaw_dive_deg`: continuous diagonal downward slope from hinge straight to chin turn (e.g., **`~32°–38°`** on Mosasaur — build the lower jaw in its **own rotated beam coordinate frame** so top & bottom jaw walls run straight & parallel at that angle, turning ONLY at the front into a compact beveled trapezoidal chin box! **Assert measured slope along `20%..85%` of jaw length matches sheet within `±4°` — NEVER a `10°` flat horizontal Lego shovel!**).
   - `eye_aspect_ratio`: measure `Eye H / L` from `JAW & EYE` (`~0.28–0.38` for narrow fierce slits).
2. **Sharp `~80°–95°` Architectural Front Nose Corner + Corner-Recessed Nostrils (`REF_M01` Red Box):** Turn the long flat side snout wall cleanly around **ONE crisp vertical front corner** onto a bold beveled trapezoidal front nose plane (NEVER chamfer softly through 3 narrow slices into a rounded brick loaf!), and carve real 3D recessed nostrils **directly ON that upper-front corner bevel** (`within 0.10–0.20` studs of the nose corner — NEVER paste flat dark triangles back mid-snout!).
3. **Flush Integrated Low-Slung Skull Roof & Brow (`BAD_M02` Fix):** Keep `Brow_L/R` seamlessly integrated with the central forehead crown (**`brow_peak_Z - crown_Z <= 0.05` studs** unless tall vertical horns are explicitly drawn!). In `FRONT` and `TOP 3/4`, the skull roof MUST read as ONE sleek, ruthless, forward-tapering armored wedge — **ZERO detached tall rabbit-ear brow blocks sticking up above a sunken forehead valley!**
4. **Broad Pyramidal Fangs Angled With the Sloped Jaw (`REF_M02`):** Size main fangs with chunky wide bases (**`base_width / height = 0.55–0.70`**, front corner canines clearly dominant!), rooted solidly in dark gums, and **tilt lower teeth perpendicular to the sloped mandible** so they radiate naturally instead of standing like vertical picket fences.
5. **Deep Recessed Gullet Glow — NEVER a Floating Cyan Sliver Inside a Dark Mouth (`BAD_M02` Fix):** Sculpt a continuous shaded inner tongue/gullet slope curving deep into the throat; seat any Neon `Throat_Glow` as a **broad recessed rear-gullet wall behind the tongue/teeth** — NEVER float a thin neon crescent/ball mid-air across the mouth opening!
6. **Cohesive Backward-Sweeping Cheek Frills (`REF_M02`):** Fan multi-tier cheek blades together backward across the jaw hinge as ONE shingled shield (never jutting straight forward across the cheek or poking into the mouth).

### Pattern B — Smooth 2-Bone Hermite Skinning + Guaranteed `0.00°` Cyclic Bézier Loops (Step 5)
Never leave unnormalized weights, `> 4` influences, or manual seam discontinuities:

```python
# 1. Exact <= 2 weight cubic Hermite spine skinning (for continuous 'wave' body/tail):
u = float(np.interp(v.co.y, spine_y_stations, np.arange(len(chain))))
j = min(int(u), len(chain) - 2)
h = u - j
h = h * h * (3.0 - 2.0 * h)
weights = {chain[j]: 1.0 - h, chain[j + 1]: h}
# Rigid parts: weights = {ob["bind"]: 1.0}

# 2. Safe flat eye-plate micro-shimmer (Trap #18 — NEVER exceeds 2.0 deg total arc!):
# Example: ±0.7 deg Z + ±0.35 deg X = ~1.4 deg total arc -> passes >= 0.25 deg QA with ZERO socket clipping!
rot["Eye" + side] = [q * 0.35 * sin(phase * 2 + 0.38 * s), 0.0, q * 0.70 * sin(phase * 2 + 0.48)]

# 3. Closed-form cyclic periodic Bezier tangents (guaranteed 0.00 deg loop seam, 0% still!):
# Sample every step=6 frames for t in range(0, N+1, 6), then set exact periodic tangents:
for fc in bag.fcurves:
    pts = fc.keyframe_points
    m = len(pts) - 1
    for i, key in enumerate(pts):
        f, x = key.co
        slope = (pts[(i + 1) % m].co.y - pts[(i - 1) % m].co.y) / 6.0
        key.interpolation = "BEZIER"
        key.handle_left_type = key.handle_right_type = "FREE"
        key.handle_left = (f - step / 3.0, x - slope)
        key.handle_right = (f + step / 3.0, x + slope)
    fc.update()
```

### Pattern C — Deterministic Studio Wiring Contract (`install.luau`, Step 6)
Follow `models/B07_03_Hammerhead_Titan/install.luau` verbatim so every model animates, glows, and mutates cleanly on the first playtest:
1. Rename imported GLB `RootPart` → `SkinOrigin` (`Size = 0.1`); create new anchored invisible `Part("RootPart")` as `m.PrimaryPart`, reparent `SkinOrigin` under `RootPart`, and connect them via `Folder("Root") -> Motor6D("RootDriver")` (`Part0 = RootPart`, `Part1 = SkinOrigin`).
2. Set `CanCollide = false, CanTouch = false, CanQuery = false, CastShadow = false, Reflectance = 0` on all `BasePart`s (`Anchored = (o == root)`, `Massless = (o ~= root)`).
3. On every **studded `MeshPart`**: assert `ColorMap`, `NormalMap`, `RoughnessMap` are non-empty and stamp **`o:SetAttribute("BaseColorMap", sa.ColorMap)`** (required for `MutationVisuals.luau`!).
4. On every **glow `MeshPart`** (`Eye_L`, `Eye_R`, `Rib_Core`, `Gill_*`): move its `SurfaceAppearance` into `ServerStorage.<Id>_GlowMaps`, clear `o.TextureID = ""`, set `o.Material = Enum.Material.Neon`, set ~15% deeper saturated RGB for `TropicalBloom (1.48)`, and stamp **`KeepGlow = true`** + **`CharacterVFX = true`**.
5. Stamp required model attributes: `MonsterCode`, `Rarity`, `Biome`, `Slot`, `Rank`, `Locomotion`, `WaterlineYOffset`, `Tris`, **`ModelSpaceRotations = true`**, `ModelAssetId`, `FactoryMotorRig = true`, `FactoryRootMotion = true`, `FactoryRootMotionRestScale = m:GetScale()`, `SwimRootMotionSamples`, `IdleRootMotionSamples`, `SwimAnimationId`, `IdleAnimationId`.
6. Place display clone on `Workspace.MonsterShowcasePlatform` at `slot:GetAttribute("DisplayPosition") - Vector3.yAxis * WaterlineYOffset` rotated `CFrame.Angles(0, math.pi, 0)` with `BillboardGui("PilotLabel")` and updated `slot.SlotLabel.Typography.Inscription.Text`.

---

## 4. Mandatory Automated Self-Critique Visual Gate (CATCH EVERY DEFECT YOURSELF — ZERO OWNER BACK-AND-FORTH!)

Watertight checks (`0` open edges) and loose `look_fit_report.py` alerts (`diagnosis: []` even at `delta_V = +18.8`!) **WILL NOT** catch saw-cut trim ends, rounded ridges, dark exposed saddles, weak brow armor, or Step 4 brightness/saturation wash-out. Before leaving **Step 3** AND before leaving **Step 4**, YOU MUST automatically render and visually inspect these **6 zoomed crops side-by-side against the concept sheet**, log `PASS`/`FAIL` for each, and repair every `FAIL` at its source BEFORE advancing:

1. **Zoomed Hero Head, Multi-Tier Brow Armor, Jaw Slope & Front Structure (`REF_S02`, `REF_M01`, `BAD_M01`, `BAD_M02`):** Compare cheek depth, **continuous sloped lower jaw dive angle (`±4°` — ZERO flat horizontal shovel!)**, **sharp `90°` front nose corner with nostrils ON the corner**, **flush integrated low brow roof (ZERO detached rabbit-ear blocks in `FRONT` & `TOP 3/4`!)**, **broad angled fangs (`base/H = 0.55–0.70`)**, **recessed rear-gullet glow (ZERO floating cyan banana sliver!)**, and steep front walls directly against the **enlarged Hero + `JAW & EYE` callout + `FRONT` ortho**!
2. **Zoomed Trim & Border Terminations (`Front Shoulder` + `Rear Hip/Tail` — `BAD_S01..S03`):** Inspect EVERY accent/gold trim strip endpoint at `2–3×` zoom. Confirm **ZERO raw blunt square saw-cut ends, ZERO jagged half-cut triangles, ZERO hovering cut-offs** — every strip must turn around a closed mitered corner, taper to a flush wedge/spear-point, or bury `-0.04..-0.08` studs inside an enclosing wall!
3. **Zoomed Dorsal Spine Ridge & Visible Channels (`Top-Front 3/4` — `REF_S01`, `BAD_S04`, `GOOD_S02`):** Confirm any central crest/back breaks along a **sharp central roof ridge (`>= 45°–60°` break)** with steeper flat angular slopes dropping cleanly toward lower sides (NOT a soft rounded dome!), AND confirm EVERY visible saddle/channel between armor walls or around crystals gets **full matching base color + `>= 1.0×` UV density (`> 200` px/stud) + crisp `0.166`-stud micro-studs** (NEVER a dark un-studded `0.56×` hidden `Mantle`!).
4. **Zoomed `180°` Back, `TOP` Sweep & `Bottom` Belly Continuity (`BAD_W06..W08`, `pbr_crops.png` Panel 04):** Confirm `0` bare-body gaps across 96 views, `0` backside poke-throughs, `max vertex valence <= 6` on rumps/caps, **full chin-to-tail `BOTTOM` belly color/segment continuation**, and matching `TOP`/`BOTTOM` paddle/wing sweep angles (`±5°`).
5. **Tri-View Color & Saturation Audit: `Sheet Hero` vs. `Step 3 No-Studs` vs. `Step 4 Studded` (`GOOD_S01` vs. `BAD_S05` — CRITICAL!):** Render the **exact same Hero camera** before studs (Step 3) and after studs (Step 4), place both side-by-side with **Sheet Hero**, AND check raw `look_Hero.json` numbers + per-material `(med_S, med_V)` in `Texture_audit.json`. **FAIL & RE-BAKE IMMEDIATELY if Step 4 looks brighter, flatter, or more saturated/neon than Step 3 or Sheet Hero, OR if `|delta_V| > 8.0` or `|delta_S| > 6.0`!** Dial down `albedo_value_scale` (`0.82–0.92`) / `albedo_sat_scale` (`0.84–0.93`) in `pbr_config.json` and remove `luma_floor` from non-black midtones (`> 0.045` linear luma) until Step 4 matches Hero's rich, grounded depth!
6. **Animated Eye-Socket Clearance & Live Studio Noon Sheen (`GOOD_H01`, `BAD_H01`, `GOOD_S03`):** Verify `EyeL`/`EyeR` arc `0.6°–2.0°` with `minClearance > 0.005` studs (`maxTranslation = 0`) and velvety matte `0.82–0.90` Studio Noon finish (`Metalness = 0`, zero vinyl sheen).

---

## 5. Complete 31-Trap Pre-Export Audit Table & Mandatory Deep Clay Gate (Check Every Box Before Moving On!)

> **HARD STEP 3 CODE GATE (`Owner Mandate 2026-12-29`):** Accuracy comes BEFORE saving tokens/turns! Before touching Step 4 UVs/PBR, you MUST run **`scripts/audit_connections_and_jaw.py`** in Live Blender, get **`passed = True` (`0` hard fails)**, AND visually inspect all 8 zoomed panels of **`Audit_Anomalies_ContactSheet.png`** (Left silhouette overlay, Sheet Head/Jaw Callout vs Side Head, Mouth Interior, Underside Belly Arch, Shoulder Seam, and Auto-Aimed Gap Zooms)! Loop clay refinements until 100% clean.

| # | Trap | Exact Hard Pass Rule |
|---|---|---|
| 1–7 | Boar clay failures (`anti_ref_bad_boar/`) | Welded manifold body, `51°–71°` crystal ridges (no sausage rings), tucked V-jaw, bold feet/ears/tusks, staggered draped armor over `Mantle`. |
| 8 | Spiky invented limb joint spurs (`BAD_W01`) | Zero unreferenced elbow/knee crests; clean architectural bevel bends. |
| 9 | Oversized pointy hanging chest keel (`BAD_W02`) | Lock underside `Z_min(Y)` to `Left`/`Right` orthos; compact tucked waist. |
| 10 | Over-tall grasshopper hind-leg rise (`BAD_W03`) | Match every limb joint `(Y, Z)` & segment ratio directly to `Left`/`Right` orthos. |
| 11 | Over-thick brick walls on fur/mane (`BAD_W04`) | Match thickness to material: heavy armor `0.30–0.40`, fur/mane tapered `0.25 → 0.14 → 0.075 → 0.045`. |
| 12 | Over-complex bent cheeks/collar (`BAD_W05`) | One clean straight edge (`10v/16t`) beats three bent cheek plates. |
| 13 | Sparse narrow slats + dark-body seam leaks (`BAD_W06`, `BAD_W07`) | Fewer wider plump tufts (`~20–26`) interlocking over recessed color-matched `Mantle`; audit **all bare-body pixels** across 96 views. |
| 14 | Cross-view AI concept-sheet discrepancy | Outer silhouette/length follows `Hero`+`Left`/`Right`+`Top`+`Back`; tuft density follows `180°` + close-up. |
| 15 | Rump poke-through & radial star-pole (`BAD_W08`) | `0` backside penetrations; rear rump/cap `max vertex valence <= 6`. |
| 16 | Forcing stretched limbs down for standing sketch (`BAD_W09`) | Classify into **Archetypes A–F**; `waterline_surface_swim_sketch.png` applies ONLY to Archetype A. |
| 17 | Too-shiny wet-plastic matte body in Studio (`BAD_W10` vs `GOOD_H01`) | `Metallic = 0`, matte body roughness **`0.82–0.90`** (`0.85–0.88` for dark indigo/cobalt/slate!), `default_luma_floor = 0.060` ONLY on near-black; glossy `< 0.50` ONLY if shiny on sheet. |
| 18 | Flat Neon eye-plate clipping/"snapping in" (`BAD_H01` vs `GOOD_S03`) | Cap flat faceted `EyeL`/`EyeR` rotation strictly to **`0.6°–2.0°` max total arc** (`±0.3°..±1.0°`) AND verify every eye vertex stays `> 0.005` studs in front of the dark socket floor across all animated frames! |
| 19 | Sawed-off / unfinished trim & armor border ends (`BAD_S01..S03`) | Zero raw blunt square cut-caps or jagged cut triangles: every trim strip MUST turn in a closed mitered corner, taper smoothly to a flush point, or tuck `-0.04..-0.08` studs inside an enclosing wall. |
| 20 | Visible saddle/channel treated as dark un-studded hidden `Mantle` (`BAD_S04`) | `0.56×` dark mantle is ONLY for truly buried interior seams; EVERY visible channel/ridge gets full base color, `>= 1.0×` UV (`> 200` px/stud), and crisp `0.166`-stud micro-studs right up to crystal bases! |
| 21 | Softly rounded center-back hump missing crisp spine ridge (`REF_S01` vs `GOOD_S02`) | Carve **ONE sharp central roof/spine ridge edge (`>= 45°–60°` break)** with steeper flat angular slopes dropping down toward lower sides — never gently arch a faceted dorsal crest into a dome! |
| 22 | Weak head bulk, missing layered brow armor, & flat front wall (`REF_S02`) | Lock deeper cheeks, compact jaw, **multi-tier overhanging brow + crown armor above the eye**, and steep front wall angles directly to the **enlarged Hero + detail callouts** (never flatten to chase miniature orthos!). |
| 23 | Step 4 stud bake washes colors too bright & over-saturated (`BAD_S05` vs `GOOD_S01` & `GOOD_M01`) | Calibrate albedo to the **actual Hero character's median `(S, V)`** (NOT raw hot `PALETTE` boxes!) using `albedo_value_scale` / `albedo_sat_scale` (`0.82–0.92`), skip `luma_floor` on non-black midtones, enforce **`|delta_V| <= 8.0` & `|delta_S| <= 6.0`** on `look_Hero.json` (ignore empty `diagnosis: []`!), and verify Step 4 never shifts brighter/more saturated than Step 3 No-Studs! |
| 24 | Flat horizontal "shovel" lower jaw (`BAD_M01`, `BAD_M02` vs `REF_M01`) | Build the lower jaw as a **continuous sloped structural beam** matching the sheet's exact hinge-to-chin angle (`±4°`, e.g., `~32°–38°` on Mosasaur) with muscular `60–70%` depth — NEVER drop sharply at the hinge into a flat `10°` horizontal shelf! |
| 25 | Blunt rounded-brick front snout, concave dip, & mid-snout nostril decal (`BAD_M01..M03` vs `REF_M01`) | Build straight upper snout bridge (zero dog dip!), **sharp `~80°–95°` architectural vertical nose corner** turning onto a beveled trapezoidal front nose plane, rising straight upper gumline, and real 3D recessed nostrils anchored **right ON the front corner bevel**! |
| 26 | Detached tall "rabbit-ear" `Brow_L/R` blocks & oversized cartoon eyes (`BAD_M02`, `BAD_M03`) | Integrate `Brow_L/R` flush with the central skull roof (`brow_peak_Z - crown_Z <= 0.05` studs unless tall horns are drawn!) into ONE sleek forward-tapering armored wedge (`FRONT` & `TOP 3/4`), with tight narrow predator eye slits (`H/L ≈ 0.28–0.38`)! |
| 27 | Floating cyan "banana/smiley" throat sliver & skinny vertical picket teeth (`BAD_M02` vs `REF_M01`, `REF_M02`) | NEVER float a thin Neon strip mid-air in a dark mouth — sculpt a shaded tongue slope & recess `Throat_Glow` deep into the rear gullet wall! Build chunky wide-based pyramidal fangs (`base_W / H = 0.55–0.70`) tilted perpendicular to the sloped jaw + cohesive backward-sweeping cheek frills! |
| 28 | Short `BOTTOM` belly cutoff, stubby paddles, & 28-skill context overload | Verify full chin-to-tail `BOTTOM` belly continuation & `TOP` paddle/wing sweep (`±5°`). **Use ONLY the focused ~8 core skills** (`$blast-monster-craft` #1 priority + `$post-stage-sculpt-review`, `$reference-analysis-validator`, `$landmark-fit-repair`, `$reference-look-calibration`, `$blender-character-rigging`, `$blender-motion-state-inspection`, `$roblox-studio`) — never stack 25+ generic skills! |
| 29 | Contradictory sheet `Top` ortho, floating wing pauldrons & chest ribs sinking into torso (`BAD_BC02`, `BAD_BC03` vs `GOOD_BC01`) | Whenever a sheet's `Top` ortho contradicts `Back` + `135°/180°/225°` + `Left`/`Right` + `Hero`, **IGNORE the broken `Top` ortho** and build the back carapace from `Back` + rear turnaround + `Side`! Seal collar plate flush to the skull (zero exposed purple trench behind head/rump), build arm armor as snug wrap-around sleeves (zero hollow floating wing domes), keep chest ribs proud on the exterior (`0.02–0.03` stud seating ONLY — zero deep torso burial or sternum gaps!), and NEVER add unreferenced side-connector bars! |
| 30 | Missing Blender Solid-Mode Cavity outlines on final PBR model & Studio (`BAD_BC01` vs `REF_BC01` & `GOOD_BC03`) | **OWNER MANDATE (`2026-12-28`):** ALL future monsters MUST bake Blender Solid-Mode Cavity outlines (crisp light convex ridge highlights `cavity_ridge_strength=0.44, width=0.026` + crisp dark concave valley creases `cavity_valley_strength=0.38, width=0.032`) permanently into `<Id>_color.png` via `bake_world_studs_pbr.py` v2.0 (`skip_ridge: false` on body, armor, horns, AND claws/fangs; `cavity_outlined_ratio > 0.04`), so crisp chiseled outlines appear in **Material Preview, GLB, and Live Roblox Studio** — NOT only in Blender's Solid Viewport ("second circle")! |
| 31 | Floating belly plates under S-curved torsos, open shoulder-collar spine seams & straight stick mandibles (`BAD_SK01..SK03` vs `GOOD_SK03`) | Build ventral belly armor under S-curved/serpentine torsos as **ONE continuous faceted segmented strip seated flush onto the trunk underside and weighted to the exact same spine stations** (ZERO hanging air gaps beneath arches across all 722 frames!). Narrow and bury trailing shoulder/collar mantle ends seamlessly inside the spine torso (`0` open cracks!). On roaring Eastern dragons/beasts, sculpt a **compact pearl chin lip, curved angled jaw heel (`~32°` heel-to-hinge rise matching `Crown & jaw`), flared hinge, broad triangular fang roots seated solidly inside the rim, and deep dark gullet** (never a long straight thin ruler-jaw!). |
| 32 | Over-thick lifted back shingles with black shadow caves + bare rump (`BAD_MG01`), zero-thickness flat paper plates (`REF_MG01` Frost Wendigo), flat horizontal shutter slats (`BAD_MG03`), & `+44%` stretched torso hidden behind passing `Left IoU` (`BAD_MG02`) | **Goldilocks Layering Law (`anti_ref_meteor_golem/`):** Target **sleek, body-hugging overlapping layers with crisp, subtle physical edge thickness (`0.03–0.06` stud beveled rim step, `~0.10–0.18` core on shingles)** — NEVER thick lifted `0.30–0.50` stud wedges that create black hollow shadow caves (`> 0.135` studs) and leave bare rump boxes exposed (`BAD_MG01`), NEVER paper-flat zero-thickness sheets (`< 0.02` studs) with inner-body skin leaking through (`REF_MG01`), and NEVER flat straight horizontal shutter bands (`BAD_MG03`)! Wrap tiers **edge-to-edge across full flanks and down the lower rump right into the hip sockets**, and ALWAYS verify **`Top` silhouette overlay (`top_silhouette_iou`) + `Rear Back & Rump 3× Close-Up`** in `audit_connections_and_jaw.py` v2.3 (`12` panels) so stretched trunks never hide behind `Left IoU`! |
