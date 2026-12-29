# Blast Monster Craft — Living Skill Evolution Log

Record every confirmed improvement, new archetype recipe, or new defect rule discovered while building Monsters #2 through #96. After updating this file and any `references/step*.md` or `scripts/*.py`, re-sync `.agents/skills/blast-monster-craft/` across all 5 Codex accounts + Antigravity.

---

## v1.0 (`2026-12-28`) — Baseline Distilled From `B01_02_Acorn_Boar` (Common · SurfaceSwim Quadruped)

- **Verified End-to-End Result:** `2,226` tris · `50` meshes · `0` open/non-manifold edges · `0` tan armor gaps across 96 sampled views · `2048²` world-scale `0.166`-stud PBR maps (`66.41%` UV fill, `0%` overlap, `206,366` verified flat stud-free texels) · `22`-bone mixed rig (`max 2` weights/vert, `0.000` rest drift) · `60.03 / 60.00 FPS` live Studio playtest · `101/101` normal maps preserved across all `6/6` mutations · `0` Client/Server console errors & warnings.
- **Open Cloud IDs:** Model `105217055164223`, Swim `122094256308449`, Idle `102359305974835`.
- **Key Breakthroughs Locked Into v1.0:**
  1. Single welded continuous body with `51°–71°` crystal limb ridges + `55°–63°` stepped belly folds + 2-row-quad rig-ready hip transitions (beats both parallel-ring tubes and crumpled origami).
  2. Permanent owner style signature: **bold dark matte recessed eye-socket outlines** framing glowing separate Neon eye inserts.
  3. Heavy `1.5×–2×` (`22`-vert) beveled armor plates draped/pitched downward over a closed dark under-crust (`Mantle`), verified with 96-view seam-gap audit.
  4. Deterministic `scripts/bake_world_studs_pbr.py` (4×-supersampled `0.166`-stud world-scale tangent-normal + `+10%/-12%` rim color + isolated Cycles AO + `+12%` convex ridge highlights + `16.5 px` EDT dilation).
  5. Model-space Rojo `.rbxm` exporter (`scripts/export_monster_rbxm_glb.py`) paired with `ModelSpaceRotations = true` in `BrainrotAnimator.luau` + stripping original eye `SurfaceAppearance` maps so `Neon` eyes glow cleanly under `TropicalBloom (1.48)`.

---

## v1.1 (`2026-12-28`) — First-Pass Critique From `B05_07_Frost_Wendigo` (Legendary · Beast Skull + Rib Core + Layered Fur Mane)

- **First-Pass Milestone:** `$blast-monster-craft` produced a clean, readable Frost Wendigo on **Attempt #1** in 20 minutes (`4,354` tris · `0` non-manifold edges · `0/96` mane gaps · `0.714` stud deep articulated skull jaw · `82.8%` front silhouette overlap).
- **5 New Universal Geometry Laws Locked Into v1.1 (Traps #8–#12 in `references/step1_3_geometry_and_armor.md` & Vault Note 37 Section `0B`):**
  1. **No Invented Joint Spurs (Trap #8):** Never bolt unreferenced elbow/knee spikes (`Cubital crest`) or pinch outer arm bends into jagged spurs — use clean architectural bevels matching Hero/Side/Top/Bottom orthos.
  2. **Locked Compact Underside Chest Profile (Trap #9):** Lock the lowest `Z_min(Y)` belly/sternum curve to `Left`/`Right` orthos so the lower chest never bloats downward into a hanging triangular V-keel below the ribs.
  3. **Accurate Side-View Limb Segment Ratios & Hock Height (Trap #10):** Measure hip/knee/hock/ankle `(Y, Z)` heights directly against `Left`/`Right` orthos so trailing swimmer hind legs stay sleek and streamlined (shorter upward thigh/hock rise, no tall grasshopper peaks).
  4. **Material-Matched Layer Thickness Law (Trap #11):** Do **not** blindly apply Acorn Boar's heavy armor-slab thickness (`0.33–0.40` studs) to crystal fur manes, hair tufts, or feathers. Make layered fur/mane wedges **`~30–40%` slimmer (`0.16–0.24` stud root tapering cleanly to `0.03–0.05` stud beveled wedge edge)** — still closed, draped, and `0/96` gap-free without chunky stair-stepped vertical walls.
  5. **Single-Straight-Edge Cleanliness Around Head/Cheeks/Collar (Trap #12):** One clean straight sweeping edge beats three bent facets! Build cheek/collar tufts and brow contours as crisp straight-edged triangular wedges (`8–16` faces) instead of `28`-face bulging diamond pillows or cluttered stacks of micro-plates (`Zygoma` + `Temple` + `Ramus` + `Whisker`).
- **Script Upgrade:** `scripts/bake_world_studs_pbr.py` now checks `non_flat_studded_ratio > 0.10` strictly over **studded** occupied texels so glow-heavy Legendary/Secret/Cosmic monsters (like Wendigo's Neon eyes + rib core) never trip false fails.

---

## v1.2 (`2026-12-28`) — Frost Wendigo Clay v2 Interview & 3 New Layer-Density / Rump Laws (Traps #13–#15)

- **Owner Interview Findings on `Complete_Clay_Wendigo_v2.blend` (`3,802` tris):**
  - Elbows, tucked chest/ribs, shorter hind legs, and cleaner skull/cheek lines were **confirmed right** and frozen.
  - Exposed 3 critical remaining traps now locked into Vault Note 37 Section `0B` & `references/step1_3_geometry_and_armor.md` (Traps #13–#15):
    1. **Trap #13 — Over-Slimmed Sparse Slats + Dark-Body Gap Blindspot:** Slimming all `37` mane pieces turned side tufts into skinny separated blades (`dx = 0.42–0.58`) with open dark body lanes between them (missed by bright-gap checks!). Fix: **fewer, noticeably wider, plump medium-thick diamond tufts (`~20–26` in `4–5` symmetrical rows)** with real solid bevel thickness (slightly less tall on the vertical step cliff than heavy armor, NEVER thin sticks!), overlapping edge-to-edge over a **deeply recessed matching-color faceted fur under-core** (zero puffy dome!). Audit ANY bare body material peeking inside the layered zone across all 96 views.
    2. **Trap #14 — Cross-View AI Concept Sheet Reconciliation:** When `180°` exaggerates rear drape length vs. `Hero`/`Left`/`Right`/`Top`/`Back`, lock outer drape length & hip exits to **`Hero` + `Left`/`Right` + `Top` + `Back`**, while taking **wide, plush, zero-gap tuft interlock from `180°` + layering close-up**.
    3. **Trap #15 — Zero Backside Poke-Through & No Pinched Rump Radial Poles:** Caught `Mane / 13 Inner train_L/R` poking out through the rear butt (`Z = 0.81`) beside a 12-edge pinched star-pole (`v77` at `(0, 1.895, 1.122)`). Always verify zero backside poke-throughs in zoomed `Back` & `Bottom` views and keep pelvis/rump vertex valence `<= 6` using clean flat-faceted planes.

---

## v1.3 (`2026-12-28`) — Owner-Approved Crystal-Fur Layering Master (`B05_07_Frost_Wendigo` Clay v3) & Permanent Visual Reference Library

- **Approved Clay v3 Master:** `Complete_Clay_Wendigo_APPROVED.blend` (`97` meshes · **`3,294` tris** · bounds `6.728 × 6.807 × 3.363` · `rump_max_valence = 6` · `0` backside poke-throughs · `0` bare-body mane leaks · SHA-256 `718B62D4BD9DDAA935E4F1436DDBF00D16574A9324637C0AFE3A6FCA2E8DB41C`).
- **Permanent Good vs. Bad Visual Reference Library Staged (`Fish a Brainrot/blast_v1/monsters_96_factory/anti_ref_wendigo/`):** `8` annotated anti-references (`BAD_W01..W08`: spiky elbow crest, hanging chest keel, tall hind leg, red-line brick mane, cluttered cheeks, sparse v2 slats, dark body seam gap, rump poke-through/star-pole) paired directly with `3` approved v3 proofs (`GOOD_W01..W03`).
- **Exact Verified Crystal-Fur Shingle Recipe Locked Into Note 37 & `references/step1_3_geometry_and_armor.md`:**
  - `26` bold tufts total (`496` tris!): `6 ×` `10v/16t` straight-edged front collar/ruff/whisker blades + `20 ×` `12v/20t` wide plump shingled back/shoulder kite-diamonds (`dx = 1.00–1.30 × dy = 1.35–1.94`) over a `100v/196t` deeply recessed matching-color faceted `Mantle` (`Clay / edge`).
  - **Proven Tapered Thickness Law:** `~0.25`-stud plump center ridge core tapering cleanly to `~0.14` buried root → `~0.075` shoulder bevel wall → `~0.045` sharp V-tip — solid 3D collectible depth with zero brick cliffs and zero sparse slat gaps!

---

## v1.4 (`2026-12-28`) — Step 5 Animation Posture Law (Waterline Sketch Scope — Trap #16)

- **Caught on `B05_07_Frost_Wendigo` Step 5 (`anti_ref_wendigo/BAD_W09_wrong_downward_leg_pose_from_sketch.jpg`):** Astra forced Wendigo's sleek stretched trailing hind legs straight downward into hanging stilts to copy `waterline_surface_swim_sketch.png`, ignoring the streamlined horizontal lunge on `B05_07_Frost_Wendigo.png`.
- **Permanent Rule Locked Into `SKILL.md`, `references/step5_rig_60fps_anim_and_export.md` & Vault Note 37:**
  - `waterline_surface_swim_sketch.png` is ONLY a leg-posture reference for creatures whose reference sheet ALREADY positions their legs hanging downward (Boar, Bear, Toad).
  - For streamlined/lunging swimmers (Wendigo, Gator, Kitsune, Predators), ALWAYS animate directly around the sheet's own natural posture (forward-sweeping arm crawl/breaststroke + horizontal trailing hind kicks — never force downward hanging legs!).

---

## v1.5 (`2026-12-28`) — Detailed 6-Archetype Pose-Adaptive Animation Matrix & Pose-Fidelity Envelope Law

- **Expanded Step 5 in Vault Note 37, `SKILL.md` & `references/step5_rig_60fps_anim_and_export.md`:** Replaced generic `SurfaceSwim` vs `Fly` notes with a full **6-Archetype Pose-Adaptive Animation Matrix** covering every silhouette class across the 96-monster roster:
  - **Archetype A** (Downward-Legged Quadruped — *sole scope of `waterline_surface_swim_sketch.png`*)
  - **Archetype B** (Streamlined / Lunging Horizontal Swimmer — forward breaststroke/crawl arms + trailing horizontal kicks, NEVER downward stilts `BAD_W09`)
  - **Archetype C** (Upright / Heavy Biped — waist-deep wading power-strokes + counter-torqued shoulders, never tipped flat)
  - **Archetype D** (Serpentine / Tentacled / Finned Aquatic — `8–14f` progressive traveling S-wave/thrust wave)
  - **Archetype E** (Winged Aerial `Fly` — `60°–70°` whipped wingbeats + gyro-steady counter-pitched head)
  - **Archetype F** (Levitating / Elemental / Floating — buoyant figure-8 surge + opposite-phase orbital satellite lag)
- **Added Universal Pose-Fidelity Envelope Rule:** Mean animated joint angles must stay centered on the sheet's own rest pose, `waterline_y_offset` is always calibrated AFTER pose lock, and `Aquarium_Idle` holds `35–50%` of Swim amplitude to keep the sheet Hero silhouette recognizable with `0%` still frames.

---

## v1.6 (`2026-12-28`) — `B05_07_Frost_Wendigo` Shipped Live + Trap #17 Matte Roblox Studio Roughness Law

- **Shipped Live in `AfterBackup.rbxl` (Monster #2 of 95):** Biome 5 / Slot 7 · Open Cloud IDs `Model 71023311941846`, `Swim 75634039232635`, `Idle 120530836882173` · `3,294` tris · `59.96 / 59.88 FPS` · `100/100` maps preserved across `6/6` mutations · `3/3` Neon glow parts (`Eye_L`, `Eye_R`, `Rib_Core`) · `0` Client/Server errors & warnings.
- **Studio Visual Critique Logged (`anti_ref_wendigo/BAD_W10_too_shiny_glossy_indigo_body_in_studio.jpg` — Trap #17):**
  - Dark indigo body/arms looked too shiny/glossy vinyl plastic and overly electric blue-purple in `AfterBackup.rbxl` because `roughness = 0.54` reflected Roblox's `Brightness = 1.55` noon sky specular glare across micro-stud bevels while `0.087` luma lift + `TropicalColor.Saturation = +0.24` over-boosted dark indigo!
- **Permanent Fix Applied to Vault Note 37, `references/step4_*.md`, `references/step6_*.md`, `SKILL.md` & `scripts/bake_world_studs_pbr.py`:**
  - Upgraded Studio matte roughness defaults: **body/skin/fur/mane/wood/stone = `0.82–0.90`** (`bake_world_studs_pbr.py` default roughness `0.54 -> 0.85`, rough fill `138 -> 217`), **bone/claws/hooves/tusks = `0.68–0.78`**, **soft satin leaves/snout = `0.62–0.74`**, restricting glossy `< 0.50` STRICTLY to crystal/ice/slime/metal/glass explicitly designed shiny on the reference sheet!
  - Lowered `bake_world_studs_pbr.py` `default_luma_floor` from `0.087 -> 0.060` so deep dark matte colors stay deep and velvety instead of turning electric under Studio's `+0.24` saturation.

---

## v1.7 (`2026-12-28`) — First 1-Shot All-6-Steps Master (`B07_03_Hammerhead_Titan`), Trap #18 Eye-Clip Cap & Zero-Guesswork Playbook

- **Shipped Live in `AfterBackup.rbxl` (Monster #3 of 95 — 1-Shot ~25m End-to-End!):** Biome 7 / Slot 3 · `3,732` tris · `58` meshes · `16` bones · Open Cloud IDs `Model 91499368975234`, `Swim 95982684633596`, `Idle 71530195437921` · `60.01 FPS` · `48/48` maps + `10/10` Neon parts (2 eyes + 8 gill slits) preserved across `6/6` mutations · `0` console errors.
- **Verified Trap #17 Matte Roughness Fix Live (`anti_ref_hammerhead/GOOD_H01_hammerhead_matte_cobalt_studio_oneshot.jpg`):** `Deep Cobalt 0.88`, `Cobalt Steel 0.86`, `Electric Aqua 0.82`, `Bright Coral 0.808`, `default_luma_floor = 0.06` delivered rich velvety matte studded armor in `AfterBackup.rbxl` Noon lighting with **ZERO** glossy vinyl hotspots!
- **Trap #18 Caught & Solved (`anti_ref_hammerhead/BAD_H01_eye_clipping_from_10deg_rotation.png`):** `EyeL`/`EyeR` rotated `9.74°` in `Aquarium_Swim`, swinging flat faceted Neon eye corners behind the recessed dark socket floor ("snapping in"). Locked permanent hard cap: **`0.6°–2.0°` max total arc (`±0.3°..±1.0°`)** on flat faceted eye plates + animated socket-clearance check `> 0.005` studs!
- **Added `references/one_shot_playbook_and_archetypes.md` (Designed for Smaller Models — Sonnet / Sol / Astra 6.2):** Consolidated all 3 shipped Gold Masters (`Acorn Boar`, `Frost Wendigo`, `Hammerhead Titan`), the 5-step Pre-Flight Decision Tree, copy-ready `loft()` + 4-quad-cap + `o['bind']`/`o['priority']` tagging, `sail()` geometric multi-color fin inlays, `hull(y)` curved dorsal spine plates, 2-bone cubic Hermite `'wave'` skinning, closed-form cyclic periodic Bézier tangents, complete `install.luau` Studio rig wrapper, and the full 18-Trap Audit Table!

---

## v1.8 (`2026-12-28`) — `B08_03_Stego_Fortress` Shipped Master #4, Traps #19–#23, Hero-Calibrated Baker & Mandatory 6-Crop Automated Self-Critique Gate

- **Shipped Live in `AfterBackup.rbxl` (Monster #4 of 95 — Biome 8 / Slot 3):** `3,894` tris · `21` bones · `76` studded + `5` Neon parts (`Eye_L/R` + `CrystalCore_1..3`) · Open Cloud IDs `Model 121936685776730`, `Swim 101901791666094`, `Idle 100077517988050` · `60.05 / 59.99 FPS` · `6/6` mutations · `0` Client/Server errors.
- **Verified v1.7 Fixes 1st Try Live (`anti_ref_stego/GOOD_S03`):**
  * **Trap #17 Matte Roughness:** `Metalness = 0`, `Roughness = 184–224/255` -> zero plastic glare in Studio Noon lighting!
  * **Trap #18 Eye-Clip Cap:** `EyeL/R` arc `1.53°` Swim / `0.70°` Idle, `+0.0168` stud minimum socket clearance -> zero eye snapping!
- **Owner Interview & 5 New Visual Traps Locked Into Vault Note 37 + Skill v1.8 (`anti_ref_stego/`: `BAD_S01..S05`, `REF_S01..S02`, `GOOD_S01..S03`):**
  1. **Trap #19 — Sawed-Off / Unfinished Trim & Border Strips (`BAD_S01..S03`):** Zero raw blunt rectangular saw-cut caps or jagged cut triangles; every border must end in a closed mitered bend, flush tapered wedge/point, or buried `-0.04..-0.08` wall tuck.
  2. **Trap #20 — Visible Center/Channel Treated Like a Buried Hidden `Mantle` (`BAD_S04`):** `0.56×` dark mantle is ONLY for hidden interior seams; every visible saddle/channel gets full base color, `>= 1.0×` UV (`> 200` px/stud), and crisp `0.166`-stud micro-studs right up to crystal bases (`crest_metrics.py`: `213 px/stud`, `15.18%` studs).
  3. **Trap #21 — Softly Rounded Center-Back Hump Missing Sharp Roof/Spine Ridge (`REF_S01` vs `GOOD_S02`):** Carve ONE bold central ridge edge (`>= 45°–60°` break) with steeper flat angular slopes dropping down toward lower sides rather than gently arching a dorsal crest.
  4. **Trap #22 — Weak Head Bulk, Missing 2-Tier Layered Brow Armor & Flat Front Wall (`REF_S02`):** Enlarged Hero + zoomed detail callouts override miniature orthos for cheek fullness, compact jaw, multi-tier overhanging brow/crown armor above the eyes, and steep front wall angles.
  5. **Trap #23 — Step 4 Stud Bake Washes Colors Way Too Bright & Over-Saturated vs Step 3 No-Studs & Sheet Hero (`BAD_S05` vs `GOOD_S01` & `REF_S02`):** Measured exact pixel shift (`Emerald V: 0.408 Hero -> 0.502 No-Studs -> 0.604 With-Studs` `+48%` brighter; `look_Hero.json` `delta_V = +18.79`, `delta_S = +10.73` while returning empty `diagnosis: []`!). Fixed by calibrating base albedo to **Hero character median `(S, V)`** instead of raw bright `PALETTE` chips, adding `albedo_value_scale` & `albedo_sat_scale` + per-material HSV audit to `scripts/bake_world_studs_pbr.py`, disabling `luma_floor` on non-black midtones, and enforcing strict `|delta_V| <= 8.0`, `|delta_S| <= 6.0` + Tri-View Hero/No-Studs/Studded check!
- **Added Mandatory 6-Crop Automated Self-Critique Visual Gate** across `SKILL.md`, `references/one_shot_playbook_and_archetypes.md`, `references/step1_3_*.md`, `references/step4_*.md`, and Vault Note 37 so future models automatically inspect zoomed danger zones and self-repair defects WITHOUT waiting for the owner to point them out!

---

## v1.9 (`2026-12-28`) — `B08_06_Mosasaur_Reaper` Forensic Head Audit, 6-Point Architectural Head Blueprint (Traps #24–#28) & Lean 1-Skill Execution Law

- **Shipped Live in `AfterBackup.rbxl` (Monster #5 of 95 — First Mythic Rank 6 · Biome 8 / Slot 6):** `4,000` tris · `71` meshes (`66` studded + `7` Neon) · `17` bones · Open Cloud IDs `Model 132554313041102`, `Swim 82736882110715`, `Idle 72972240071345` · `60.02 / 60.02 FPS` · `6/6` mutations · `0` Client/Server errors.
- **Verified v1.8 Upgrades Live (`anti_ref_mosasaur/GOOD_M01`, `GOOD_M02`):**
  * **Trap #23 Hero Color Calibration Nailed:** `look_Hero.json` `mean_hsv_delta = [+2.87 H, -3.77 S, +0.42 V]` — zero Step 4 brightness/saturation wash-out!
  * **Trap #17 Matte PBR, Trap #18 Eye Clearance (`+0.0198` studs, `1.54°` arc), & Trap #19 Clean Tapered Flank Lightning:** All passed cleanly!
- **Deep Forensic Head Audit (`anti_ref_mosasaur/`: `BAD_M01..M03` vs `REF_M01..M02`) Locked Traps #24–#28 + 6-Point Architectural Head Blueprint Into Note 37 & Skill v1.9:**
  1. **Trap #24 — Flat Horizontal "Shovel" Lower Jaw (`BAD_M01`, `BAD_M02`):** Lower jaw dropped at the hinge then ran `10.6°` (`2°–3°` dead flat at front) instead of diving continuously `~32°–38°` (`REF_M01`). Fix: construct sloped mandibles in their own rotated structural beam frame matching the sheet's hinge-to-chin angle within `±4°`!
  2. **Trap #25 — Blunt Rounded-Brick Snout, Concave Dip & Mid-Snout Nostril Decal (`BAD_M01..M03`):** Soft 3-slice nose taper created a rounded brick front (`FRONT`/`TOP 3/4`) and misplaced the nostril mid-snout. Fix: straight upper bridge + crisp `~80°–95°` architectural vertical nose corner turning onto a beveled trapezoidal front nose plane + real 3D recessed nostrils anchored right ON the upper-front corner bevel (`<= 0.20` studs from corner)!
  3. **Trap #26 — Detached Tall "Rabbit-Ear" `Brow_L/R` Blocks & Oversized Eyes (`BAD_M02`, `BAD_M03`):** `Brow_L/R` rose `+0.15` studs above a sunken central forehead valley. Fix: flush integrated low-slung armored skull roof (`brow_peak_Z - crown_Z <= 0.05` studs unless tall horns are drawn!) + sleek predator eye slit ratio (`H/L ≈ 0.28–0.38`).
  4. **Trap #27 — Floating Cyan "Banana/Smiley" Throat Sliver & Skinny Vertical Picket Teeth (`BAD_M02`):** Suspended thin Neon crescent read like a glowing cartoon smile inside the dark throat. Fix: sculpt a shaded tongue slope & recess `Throat_Glow` deep into the rear gullet back wall; build chunky wide-based pyramidal fangs (`base_W / H = 0.55–0.70`) tilted perpendicular to the sloped jaw + cohesive backward-sweeping cheek frills!
  5. **Trap #28 — `BOTTOM` Belly Cutoff, Stubby Paddles & Lean 1-Skill Execution Law:** Verify full `BOTTOM` chin-to-tail belly continuity & `TOP` paddle/wing sweep (`±5°`), and **invoke ONLY `$blast-monster-craft` in Codex prompts** (drop all 25+ generic Blender/Roblox skills to prevent 30K–60K token context overload and ~3× credit burn!).

---

## v2.0 (`2026-12-28`) — `B08_04_Bone_Chief` Shipped Master #6, Trap #29 (`Top`-Ortho Override / Proud Ribs) & Trap #30 **Mandatory Baked Solid-Mode Cavity Outlines**

- **Shipped Live in `AfterBackup.rbxl` (Monster #6 of 95 — Legendary Rank 5 · Biome 8 / Slot 4):** `3,908` tris · `64` PBR surfaces + `2` Neon eyes · `19` bones · Open Cloud IDs `Model 97472709967774`, `Swim 124594722151393`, `Idle 125631525044187` · `59.98 / 60.01 FPS` · `6/6` mutations · `0` Client/Server errors (`Hero ΔV = +0.75, ΔS = -2.38`, `minEyeClearance = 0.02282` studs, `0/448,643` dorsal seam rays!).
- **Permanent Proof & Anti-Ref Library Staged (`anti_ref_bone_chief/`):** `GOOD_BC01..BC03`, `REF_BC01`, `BAD_BC01..BC03`.
- **Trap #29 Locked (Contradictory Sheet `Top` Ortho, Floating Wing Pauldrons & Sunk Chest Ribs):**
  * When a sheet's AI-generated `Top` ortho contradicts `Back` + `135°/180°/225°` + `Left`/`Right` + `Hero` (`BAD_BC02`), **IGNORE the contradictory `Top` ortho** and build the back carapace strictly from `Back` + rear turnaround + `Side`!
  * Seal Plate 1 tightly against the skull (zero exposed purple mantle trench behind the head or rump), replace hollow floating cone-wing pauldrons with flush beveled carapace shoulder eaves + snug wrap-around upper-arm chevron sleeves (`validation/arms.png`), lift chest ribs cleanly proud (`0.02–0.03` stud seating ONLY — fixing `BAD_BC03` sunk ribs & broken sternum contact) against 3 tall overlapping 3D kite-shaped sternum diamonds, and NEVER force-connect upper back plates to lower ribs with unreferenced vertical side bars!
- **Trap #30 / Permanent Owner Art-Direction Mandate (`2026-12-28`) — Baked Blender Solid-Mode Cavity Outlines (`REF_BC01` -> `GOOD_BC03`):**
  * Owner loved Blender Solid-Mode ("second circle") Cavity outlines (`REF_BC01`) and mandated that **ALL future models bake those outlines permanently into `<Id>_color.png`** so they appear in Blender Material Preview, GLB, AND Live Roblox Studio (fixing `BAD_BC01` flat Material Preview / washed bright daylight ivory plates!).
  * **Upgraded `scripts/bake_world_studs_pbr.py` to v2.0:** Replaced old weak linear `+12%` convex-only ridge bump with signed dihedral `atan2(bend, dot)` perceptual sRGB **Solid-Mode Cavity Outlines** (`cavity_ridge_strength = 0.44` + `+0.20` bright-surface ivory boost, `cavity_ridge_width = 0.026`; `cavity_valley_strength = 0.38`, `cavity_valley_width = 0.032`; `cavity_outlined_ratio > 0.04` audited in `Texture_audit.json`).
  * **Verified live on Bone Chief (`GOOD_BC03`):** Baked crisp white/pastel convex ridge outlines + dark concave valley creases onto `746,217` texels (`26.23%` occupied area) with **0.0000 median HSV drift** across `Ivory`, `Crimson`, and `Horn`, preserving crisp flush world-scale micro-studs! Keep `skip_ridge: false` on smooth claws/fangs/tusks too (`stud_free: true, skip_ridge: false`) so claws & tusks get crisp outlines.
- **Updated Lean Focused Skill Stack (`Trap #28`):** Standardized on the owner's preferred **focused ~8 core skills** (`$blast-monster-craft` #1 priority + `$post-stage-sculpt-review`, `$reference-analysis-validator`, `$landmark-fit-repair`, `$reference-look-calibration`, `$blender-character-rigging`, `$blender-motion-state-inspection`, `$roblox-studio`).

---

## v2.1 (`2026-12-29`) — `B10_08_Sakura_Empress_Dragon` FIRST `Divine` `Fly` Master #7, Live Studio Cavity Proof & Trap #31 (Flush S-Arch Belly, Sealed Collar Seam & Curved Dragon Mandible)

- **Shipped Live in `AfterBackup.rbxl` (Monster #7 of 95 — FIRST `Divine` Rank 8 · FIRST `Fly` Dragon · Biome 10 / Slot 8):** `3,992` tris · `123` normal maps · `7` Neon parts (`Eye_L`, `Eye_R`, `Forehead_Crest_Glow`, `Pearl_Core`, `Petal_Rune_L`, `Petal_Rune_R`, `Tail_Core_Glow` — `10.91%` front projection) · `2` curved golden `Beam` wisps (`Wisp_Upper` Chest→LotusFanTip, `Wisp_Lower` Chest→Tail2) + `2` particle emitters (`GoldMotes`, `BlossomMotes`) · Open Cloud IDs `Model 111619895959695`, `Swim 133465794111253`, `Idle 139609054295022` · `60 FPS` · `6/6` mutations · `0` Client/Server errors/warnings!
- **FIRST Live Studio Proof of v2.0 Baked Solid-Mode Cavity Outlines (`anti_ref_sakura_dragon/GOOD_SK02`):** `cavity_outlined_ratio = 0.36405` (`1,016,319` outlined texels!), **`Hero ΔV = -3.71, ΔS = -3.61`** — crisp white/rose outlines popped unmistakably across every crimson leg facet, petal plate, cherry blossom, and antler in bright Roblox Studio Noon daylight!
- **Trap #31 Locked From Owner's Single Quick Repair Pass (`anti_ref_sakura_dragon/`: `BAD_SK01..SK03` -> `GOOD_SK03` `repairs.png`):**
  1. **Flush Continuous Ventral Belly Strip Under S-Curved Torsos (`BAD_SK01`):** Separate hanging belly plates left an air gap beneath the serpentine arch. Fix: build ventral armor as ONE continuous faceted segmented strip flush-seated onto the trunk underside and weighted to the exact same spine stations (zero separation across all `722` animated frames!).
  2. **Sealed Shoulder-Collar / Spine Join (`BAD_SK02`):** Narrow and bury the trailing edge of shoulder/collar mantle armor seamlessly inside the dorsal torso (`0 / 208,346` bare rays across 96 views, zero split cracks!).
  3. **Curved Compact Dragon Mandible & Broad Fang Roots (`BAD_SK03`):** Replace thin straight stick-like lower jaws with a short pearl chin lip, curved angled heel (`32.4°` heel-to-hinge rise matching `Crown & jaw`), flared jaw hinge, broad triangular fang roots seated solidly inside the jaw rim, and deep dark gullet + tongue!

---

## v2.2 (`2026-12-29`) — Owner Accuracy Mandate & Mandatory Deep Clay Connection / Mouth / Jaw Code Gate (`scripts/audit_connections_and_jaw.py`)

- **Owner Priority Lock (`2026-12-29`):** *"Make sure the AI checks way more for these anomalies and mistakes so it is as accurate as possible — don't worry about extra usage, sculpt/clay accuracy (especially mouth and body connections) is #1!"*
- **New Reusable Native Blender 5.3 Script (`scripts/audit_connections_and_jaw.py` — 100% pure `bpy` + `BVHTree` + `numpy`, zero external dependencies):**
  - Runs automatically inside Live Blender MCP at the end of Step 3 Clay BEFORE Step 4 UVs/PBR.
  - Enforces **7 hard geometric/BVH gates**: (1) C++ `BVHTree.overlap()` part seating (exempting `Eye_L`/`Eye_R` `<= 0.05` studs in front of socket), (2) 8-station belly-arch seating directly against `GEO-01`, (3) dorsal shoulder-collar/mantle trailing-edge crack detection, (4) chest-rib seating & over-burial check, (5) fang/claw root triangle-overlap & needle aspect check, (6) mandible thickness (`THIN_STICK_MANDIBLE` `< 0.095`), hinge seating, flat horizontal shovel risk, tongue-vs-fang clipping, eye socket clearance, and optional sheet-measured `jaw_spec.json` ratio/slope check, and (7) **8-panel zoomed `Audit_Anomalies_ContactSheet.png`** (`Left` silhouette red/green overlay, `Sheet Head/Jaw Callout`, left-facing `Side Head` ortho, `Mouth Interior & Fang Roots`, `Underside Belly Arch (el -28°)`, `Shoulder/Collar Seam`, plus auto-aimed `3×` close-ups straight onto the #1 and #2 worst BVH gaps!).
- **4-Model Production Benchmark Verified (`anti_ref_sakura_dragon/PROOF_AUDIT_01..02`):**
  - **Broken `SAKURA_INIT`:** **`passed = false` (`20` hard fails!)** — automatically caught ALL 3 owner-reported defects (`18` hanging belly gaps up to `0.1452` studs + `OPEN_SHOULDER_COLLAR_SEAM` on `Mantle` at `0.0805` studs + `THIN_STICK_MANDIBLE` at `0.050 < 0.095`!).
  - **Fixed `SAKURA_FIXED`:** **`passed = true` (`0` hard fails!)** — all 20 hard fails cleared, jaw thickened 3× (`0.143` studs, `43.25°` curve).
  - **Approved `BONE_CHIEF`:** **`passed = true` (`0` hard fails!)** — zero false positives!
  - **Broken-jaw `MOSASAUR`:** Automatically flagged `FLAT_HORIZONTAL_SHOVEL_JAW_RISK` (`overall = -3.1°`, `front = 7.6°`) + `OPEN_SHOULDER_COLLAR_SEAM`!

---

## v2.3 (`2026-12-29`) — `B09_02_Meteor_Golem` Shipped Master #8, Trap #32 Goldilocks Layering Law & 12-Panel `Top` + Shadow-Cave Audit Upgrade

- **Shipped Live in `AfterBackup.rbxl` (Monster #8 of 96 — Legendary Rank 5 · Biome 9 / Slot 2):** `3,988` tris · `84` PBR surfaces + `7` Neon parts + `2` ember emitters · `21` bones · Open Cloud IDs `Model 99195525125735`, `Swim 114638149329407`, `Idle 110236171792652` · `60.00 / 60.01 FPS` · `6/6` mutations · `0` Client/Server errors (`22.20%` baked Solid-Mode cavity outlines, `0.87–0.89` matte stone roughness, `0` jaw/mouth audit fails!).
- **Permanent Visual Reference Pack Staged (`anti_ref_meteor_golem/` — 9 files):** `BAD_MG01..MG03`, `REF_MG01..MG03`, `GOOD_MG01..MG02`, `PROOF_AUDIT_MG01`.
- **Trap #32 Locked (3-Point Goldilocks Layering Law + `Top`-View Torso Compactness):**
  1. **Too Thick & Gappy (`BAD_MG01`):** Stacking bulky `0.30–0.50` stud lifted wedges creates **dark hollow black shadow caves** under overhanging plate lips AND leaves bare dark lower rump exposed between the hind legs — even when ray-casts pass (`0` exposed trunk rays fooled by hidden dark under-bands!).
  2. **Sleeker Profile But Zero Thickness & Still Gappy (`REF_MG01` Frost Wendigo):** Sleeker body-hugging slope reads much better than thick lifted wedges, **yet** paper-flat zero-thickness plates lack the crisp subtle edge thickness needed for sculptural readability AND still leak exposed body skin through side gaps.
  3. **Exact Goldilocks Target (`REF_MG02`, `REF_MG03`):** Sculpt **sleek, body-hugging overlapping layers** with a **crisp, subtle physical edge thickness (`0.03–0.06` stud beveled rim step, `~0.10–0.18` core on shingles)**, nesting edge-to-edge with **zero black hollow caves under lips**, **zero flat straight horizontal shutter slats (`BAD_MG03`)**, and **100% wrap-around coverage across flanks and lower rump right into the hip sockets**.
  4. **`Top`-Ortho Compactness (`BAD_MG02`):** Never let a passing claw-to-claw `Left` silhouette IoU (`0.829–0.866`) mask a `+44%` stretched torso or mismatched `Top` hind-leg projection (`top_iou = 0.424`).
- **Upgraded `scripts/audit_connections_and_jaw.py` to v2.3 (`PROOF_AUDIT_MG01`):**
  - Added **`audit_back_layering()`** (`ZERO_THICKNESS_PAPER_PLATE` hard fail `< 0.006`, `PAPER_THIN_LAYER_PLATE` `< 0.024`, `OVER_THICK_SHINGLE_PLATE` `span < 1.85` & `thick > 0.27`, `PLATE_SHADOW_CAVE_LIFT` `p90 > 0.135`, `EXPOSED_REAR_RUMP_RISK`) + **`Top` silhouette overlay (`top_silhouette_iou` auto-rotated `0/90/180/270°`)** + **BVH clear-line-of-sight camera picker** (eliminates crater/wing occlusion in close-ups!).
  - Expanded **`Audit_Anomalies_ContactSheet.png`** from `8` -> **`12` unobstructed panels (`4×3`)**, adding `TOP SILHOUETTE OVERLAY`, `REAR BACK & RUMP LAYERING (3× REAR-HIGH)` (exact `BAD_MG01` angle!), `SHEET BACK + TOP TARGET`, and `DORSAL 3/4 LAYERING CHECK`.
  - **4-Blend Benchmark Verified:** Caught **`11 × OVER_THICK_SHINGLE_PLATE` + `LOW_TOP_SILHOUETTE_IOU (0.424)`** on `METEOR_SHIPPED` and **`3 × PLATE_SHADOW_CAVE_LIFT` + `3 × OVER_THICK_SHINGLE_PLATE` + `LOW_TOP_SILHOUETTE_IOU (0.422)`** on `METEOR_BEFORE`, while keeping **`BONE_CHIEF`** (`0` hard fails, `0` plate/cave warnings) and **`SAKURA_FIXED`** (`0` hard fails) clean!

---

## Next Planned Skill Upgrades (Fill In As You Build Monsters #2–#96)

- [x] **First `Divine` `Fly` / Serpentine Dragon & Twin `Beam` Wisps (`B10_08_Sakura_Empress_Dragon`):** Shipped & documented in v2.1 (`Model 111619895959695`, `Wisp_Upper`/`Wisp_Lower` Beams + `GoldMotes`/`BlossomMotes`, Trap #31 continuous S-arch belly strip!).
- [ ] **First Winged-Bird / Flapping `Fly` Archetype (e.g., `B05_02_Snow_Owl_Knight`):** Document layered stepped crystalline wing covert tiers (front + back), wingbone chain (`WingL/R_Inner/Mid/Tip`), `60°–70°` wingbeat curves, and gyro-steady head counter-pitch in `references/step1_3_geometry_and_armor.md` & `references/step5_rig_60fps_anim_and_export.md`.
- [ ] **First `Secret+` `EmissiveMask` Monster (e.g., Kraken/Cosmic):** Document 8-bit linear `_emissive.png` baking and `SurfaceAppearance.EmissiveMaskContent` preservation across all 6 mutations.
