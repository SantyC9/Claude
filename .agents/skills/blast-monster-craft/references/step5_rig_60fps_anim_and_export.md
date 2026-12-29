# Step 5 — Mixed Faceted Rigging, 60 FPS Waterline / Fly Loops & Rojo / GLB Export

> **Golden Rule:** Keep flat-faceted armor rigid (`1.0` weight to one parent bone) so crisp plates never rubber-stretch or flicker, cap flexible skin at `<= 2` weights/vertex (`<= 4` hard max), and animate **rotations-only** on every bone except `Root` (which translates in `Z` ONLY for buoyant bobbing). Use `scripts/export_monster_rbxm_glb.py` for bit-exact `.rbxm` + `.glb` export!

---

## 1. Grounded Archetype Armature (`Root` at `(0, 0, 0)`, Facing `-Y`, `Z` Up)

- `+X` = Left (`L`), `-X` = Right (`R`). Never let left-side weights cross `X = 0` onto right limbs.
- **Proven Quadruped Hierarchy (Boar Gold Master — 22 Bones):**
  ```
  Root
  └── Pelvis
      ├── Spine -> Chest
      │   ├── Neck -> Head
      │   │   ├── Jaw
      │   │   ├── EyeL, EyeR  (pivoted at exact eye mesh centers!)
      │   │   └── EarL, EarR
      │   ├── FrontLegL_Upper -> FrontLegL_Lower
      │   └── FrontLegR_Upper -> FrontLegR_Lower
      ├── BackLegL_Upper -> BackLegL_Lower
      ├── BackLegR_Upper -> BackLegR_Lower
      └── Tail1 -> Tail2 -> Tail3
  ```
- **Adapting to Other Archetypes:**
  - **Flyers (`Winged`):** Add `WingL_Inner -> WingL_Mid -> WingL_Tip` (mirrored `R`) off `Chest`, keep tucked flight legs/talons off `Pelvis`, keep `Neck -> Head` ready for counter-pitch stabilization (zero bobblehead!).
  - **Bipeds (`Biped_Heavy`):** `Pelvis -> Spine -> Chest -> Neck -> Head`, `Chest -> ShoulderL -> UpperArmL -> ForearmL -> HandL` (mirrored `R`), `Pelvis -> ThighL -> ShinL -> FootL` (mirrored `R`).
  - **Aquatic / Serpents (`Aquatic` / `Serpent_Tentacle`):** `Root -> Pelvis -> Spine1..SpineN` chain + paired `FinL/R` or multi-bone `Tentacle*` chains.

---

## 2. Mixed Rigid + Smooth Skinning (Zero Facet Flicker, Zero Vanished Eyes!)

1. **Flexible Skin Meshes Only (`<= 2` influences/vertex, normalized):**
   - Blend ONLY continuous deforming body skin (spine, belly, jaw hinge, shoulders, 2-row-quad hips) and continuous multi-segment tails/tentacles.
2. **Rigid `1.0` Attachment Meshes (Never Rubber-Stretch!):**
   - Weight every armor plate, dark under-crust lining, crown/shoulder leaf, horn/stem, crystal tusk, fang, hoof/claw, ear, and eye **1.0 to ONE parent bone**:
     * `Head`: front brow/keystone/temple plates, stem, crown leaves, tusks, upper fangs.
     * `Chest`: mid/rear draped back armor plates, dark under-crust (`Mantle`), shoulder chevrons.
     * `Jaw`: tongue, lower fangs.
     * `FrontLeg*_Lower` / `BackLeg*_Lower`: respective hooves/claws.
     * `EarL/R`, `EyeL/R`: respective ear & eye meshes.
3. **Zero Vanished-Eye & Zero Socket-Clipping Guarantee (Trap #18 — `anti_ref_hammerhead/BAD_H01_eye_clipping_from_10deg_rotation.png`):**
   - Pivot `EyeL` and `EyeR` at the exact vertex centroids of `Eye_L` / `Eye_R`.
   - **Never keyframe translation (`location`) on `EyeL`, `EyeR`, or ANY non-root bone!** Rotations only.
   - **HARD FLAT EYE-PLATE ROTATION CAP (`0.6°–2.0°` MAX TOTAL ARC!):** Flat angular Neon eye plates seated inside tight recessed dark sockets are **NOT round spherical eyeballs** — rotating them `5°–10°` (Hammerhead Titan rotated `9.74°` in Swim!) plunges their corners backward behind the dark socket floor so the eye visibly clips / "snaps in"! Keep flat faceted `EyeL`/`EyeR` rotation strictly within **`0.6°–2.0°` total arc (`±0.3°..±1.0°`)** (cleanly passing `strict_motion_qa.py`'s `>= 0.25°` active-eye check with **ZERO** clipping!), AND verify every eye vertex stays `> 0.005` studs proud of the dark socket floor across ALL animated peak frames!
4. **Bone-Parented `VFX_*` Empties:**
   - Parent lightweight empties (`VFX_Eye_L`, `VFX_Eye_R` to `Head`; plus `VFX_Mouth` to `Jaw`, `VFX_Core` to `Chest`, `VFX_Wisp_*` to shoulders/wings ONLY for `Epic+`/`Secret+` species whose sheet `VFX ON` shows extra effects).
5. **Post-Rigging Sculpt Audit (Checkpoint 3):**
   - Compare Frame 1 in `Rest Position` against `Step4_Studs_PBR_APPROVED.blend` (`0.000` stud drift!).
   - Stress-test extreme combined leg, jaw, wing, and tail bends: verify zero armor separation, zero new mesh intersections, and zero mouth-cavity poke-through.

---

## 3. Pose-Adaptive 60 FPS Locomotion & Idle Matrix (Respect the Sheet's Own Pose!)

Always set `scene.render.fps = 60`, use **periodic Bézier handles** (matching pose AND velocity at Frame 1 and closing frame), `0.00°` loop seam, and `still = 0%` (zero dead-quiet frozen spans!).

> **HARD LAW — Sheet-Posture Authority (Trap #16, `BAD_W09_wrong_downward_leg_pose_from_sketch.jpg`):**
> **The monster's OWN reference sheet pose ALWAYS defines its animated limb posture!** `waterline_surface_swim_sketch.png` applies **ONLY** to **Archetype A** creatures whose sheet already positions their legs hanging downward (Boar, Bear, Toad). **NEVER** bend a streamlined/lunging swimmer's stretched hind legs downward into hanging stilts, NEVER tip an upright biped flat on its belly, and NEVER add walking cycles to a levitating or serpentine silhouette!

Classify the monster's reference sheet pose into its exact archetype below BEFORE animating:

### Archetype A — Downward-Legged Quadruped (`SurfaceSwim`: Acorn Boar, Moss Toad, Bark Bear, Triceratops, Turtles)
- **Sheet Signal:** 4 stocky/vertical legs already extend downward below the belly in `Left`/`Right`/`Front`.
- **Waterline Seating (`waterline_surface_swim_sketch.png` APPLIES HERE):** Calibrate `waterline_y_offset` (`~0.75–1.05` studs; Boar verified `0.92`) so water slices across lower belly / upper legs — all hooves/paws paddle submerged below water while snout, tusks, torso, armor, and eyes ride dry above.
- **`Aquarium_Swim` (`240f`, `1..241`, `4.00 s` @ `60 fps`, Priority `Movement (1)`):** `2–3` strong diagonal alternating dog-paddle or webbed frog-kick strokes (`24°–32°` upper-limb arc, `<= 3.8°/f` propulsion, `<= 0.35°/f²` accel), `0.10–0.14` stud `Root Z` buoyant bob + subtle pitch/roll counter-wave, smooth `Head/Neck` (`<= 0.45°/f`), active `EyeL/EyeR` rotations, gentle `Jaw` breath, **`10–14f` secondary lag** down tail/ears.
- **`Aquarium_Idle` (`480f`, `1..481`, `8.00 s` @ `60 fps`, Priority `Idle (0)`):** Calm in-tank float (`0.08–0.11` stud `Root Z` bob) + slow underwater treading + species habits (snout sniff, throat-puff, ear twitch, calm jaw breath, soft tail flick).

### Archetype B — Streamlined / Lunging Horizontal Swimmer (`SurfaceSwim`: Frost Wendigo, Gator Brute, Kitsune, Predators)
- **Sheet Signal:** Sleek horizontal torso with forward-reaching front arms/paws and **hind legs trailing sleekly BACKWARD** inline with the spine (`Left`/`Right`), NOT hanging straight down!
- **Hard Posture Lock:** Keep every limb's mean animated angle within `±15°–25°` of the sheet's stretched rest pose (**ZERO downward stilt bending** — see `anti_ref_wendigo/BAD_W09_wrong_downward_leg_pose_from_sketch.jpg`!).
- **Waterline Seating:** Calibrate `waterline_y_offset` along the **lower sternum / underside belly** so sweeping front claws cut through water and trailing hind feet kick just below surface while skull, glowing chest core, mane, and antlers stay proudly dry above.
- **`Aquarium_Swim` (`240f @ 60 fps`):** Predatory horizontal breaststroke / stalking crawl — wide forward-sweeping arm pulls (`25°–38°` reach-and-sweep around the sheet's forward lunge!) paired with **horizontal trailing flutter or streamlined frog-extension hind kicks** (flexing BACKWARD/OUTWARD inline with body!), subtle lateral spine S-yaw (`±5°–8°`), `0.10–0.14` stud `Root Z` bob, locked stalking head (`<= 0.45°/f`), active `EyeL/EyeR`, breathing `Jaw`.
- **`Aquarium_Idle` (`480f @ 60 fps`):** Menacing gliding float (`0.08–0.11` stud bob), slow forward-poised arm balance sweeps, gentle horizontal trailing hind-leg drift behind pelvis, ominous jaw/chest breathing heave, slow predatory eye scan.

### Archetype C — Upright / Heavy Biped (`SurfaceSwim`: Elder Forest Treant, Golems, Yetis, Trolls, Knights)
- **Sheet Signal:** Vertical or hunched upright torso with massive upper arms/shoulders and stout legs or trunk-base.
- **Waterline Seating:** Seat waterline around **mid-waist / lower hips** so lower legs/trunk tread underwater while heroic upper chest, glowing core, roaring head, and shoulders tower cleanly above water (NEVER tip upright bipeds flat on their face!).
- **`Aquarium_Swim` (`240f @ 60 fps`):** Heavy wading breaststroke / power-strokes (`28°–42°` arm sweep forward → outward → back), strong counter-torqued chest/spine twist (`±8°–12°`), weighty underwater leg kicks, `0.10–0.15` stud `Root Z` heave, steady head (`<= 0.45°/f`).
- **`Aquarium_Idle` (`480f @ 60 fps`):** Towering buoyant float, slow heavyweight arm buoying, deep chest/jaw breathing, subtle shoulder weight shifts, active eye tracking.

### Archetype D — Serpentine / Tentacled / Finned Aquatic (`SurfaceSwim`: Eels, Sea Serpents, Krakens, Sharks, Leviathans)
- **Sheet Signal:** Elongated sinuous spine/tail or radial tentacles/fins, zero walking legs.
- **Waterline Seating:** Waterline slices across mid-flank / under-mantle so dorsal crests, head, eyes, and undulating arches break surface cleanly while fins/tentacles drive beneath.
- **`Aquarium_Swim` (`240f @ 60 fps`):** Traveling sinusoidal wave propagating head → spine → tail (lateral S-wave for serpents/sharks, vertical thrust wave for cephalopods) with **`8–14f` progressive lag per segment**, paired fin rowing, `0.10–0.15` stud buoyant rise, gyro-steady head (`<= 0.45°/f`).
- **`Aquarium_Idle` (`480f @ 60 fps`):** Slow hypnotic S-wave tail drift / gentle rhythmic tentacle curl (`10–14f` tip lag), calm gill/jaw breathing, eye scanning (`still = 0%`).

### Archetype E — Winged Aerial / Hovering (`Fly`: Snow Owl Knight, Dragons, Griffins, Phoenixes, Moths)
- **Sheet Signal:** `locomotion = "Fly"` — prominent wings spanning wide left/right, tucked talons or trailing tail.
- **Hover Seating:** Hover cleanly **ABOVE** water surface (`waterline_y_offset = 0` or positive hover clearance matching sheet stance; never swim-paddle wings or drop flight talons into stiff downward legs!).
- **`Aquarium_Swim` (`240f @ 60 fps` — Active Flight Loop):** `3–4` full `60°–70°` wingbeats (`Wing_Inner` leads → `Wing_Mid` lags `5–7f` → `Wing_Tip` lags `10–14f` aerodynamic whip), `0.25–0.38` stud `Root Z` lift synced slightly behind downstroke, tucked talons shifting softly with lift, **counter-pitched gyro-steady head** (`<= 0.45°/f` — zero bobblehead!), active `EyeL/EyeR`.
- **`Aquarium_Idle` (`480f @ 60 fps` — Calm Aerial Hover):** `4–5` gentle hover wingbeats (`35°–48°`), `0.16–0.24` stud vertical hover drift, alert head tilts & tail-fan balance micro-adjustments (`still = 0%`).

### Archetype F — Levitating / Elemental / Floating (`Fly` or `SurfaceSwim`: Wisps, Cosmic Orbs, Floating Bosses)
- **Sheet Signal:** Suspended elemental mass, orbiting crystal satellites, or floating legless lower body.
- **Hover Seating:** Preserve exact sheet levitation hover height above or skimming the water.
- **`Aquarium_Swim` (`240f @ 60 fps`):** Smooth figure-8 / vertical levitation surge (`0.18–0.30` stud `Root Z`), coordinated forward tilt + opposite-phase orbiting/trailing lag (`10–14f`) on crystal satellites or limbs, focused core/head, active eyes.
- **`Aquarium_Idle` (`480f @ 60 fps`):** Calm floating pulse (`0.12–0.18` stud bob), slow orbital sway, ambient breathing cadence (`still = 0%`).

### Universal Pose-Fidelity Envelope Rule (Mandatory Check Before Exporting!)
1. **Sheet-Centered Mean Pose:** Compare Frame 1, mid-stroke, and peak-recovery renders directly against the sheet's `Left`/`Right`/`Front`/`Hero` — every limb's average animated orientation MUST stay centered on the sheet's natural rest posture!
2. **Waterline AFTER Pose Lock:** Lock pose-faithful Swim & Idle animations FIRST, then measure `waterline_y_offset` from the real animated hull/limb bounds — never warp the creature's pose to fit an arbitrary waterline height.
3. **Hero-Silhouette Idle:** Keep `Aquarium_Idle` motion amplitude around `35–50%` of `Aquarium_Swim` so the monster stays instantly recognizable as its sheet Hero pose in Aquariums while keeping `still = 0%`.

---

## 4. Exact Model-Space Rojo `.rbxm` + REST-Bind GLB Export & Verification

Use **`scripts/export_monster_rbxm_glb.py`** (which automates all of the following):
1. **Model-Space Coordinate Basis (Proven on Acorn Boar — Zero Flipped Axes!):**
   ```python
   B = Matrix(((1.0, 0.0, 0.0), (0.0, 0.0, -1.0), (0.0, 1.0, 0.0)))
   basis = {pb.name: pb.bone.matrix_local.to_3x3().transposed() @ B for pb in arm.pose.bones}
   R = basis[bn].transposed() @ pb.matrix_basis.to_3x3() @ basis[bn]
   pos = basis["Root"].transposed() @ pb.location if bn == "Root" else Vector((0, 0, 0))
   ```
2. Sample every frame `1..N+1` (`Time = (f - 1) / 60.0`), assert closing pose == opening pose and `non_root_translation_keys == 0`, build binary `.rbxm` via `C:/Users/User/.rokit/bin/rojo.exe build`, and verify `.rbxmx` readback (`max_cframe_component_error < 1e-6`).
   - **CRITICAL STUDIO PAIRING:** Because these `.rbxm` files encode model-space rotations while imported GLBs retain Blender local bone rolls, **Step 6 MUST set attribute `ModelSpaceRotations = true`** on the Studio model so `BrainrotAnimator.luau` applies `axis * raw.Rotation * axis:Inverse()`!
3. **REST-Bind GLB Export:** Clear active action, zero pose, keep `export_rest_position_armature = True`, `export_normals = True`, `export_tangents = True`, `export_influence_nb = 4`, `export_animations = True`, `export_force_sampling = True` (keep `pose_position = 'POSE'` during action sampling, `REST` for bind geometry — avoid frozen tracks!).
4. **Mandatory Step 5 QA Gates (Must ALL Pass with `0` Fails & `0` Warnings):**
   - `live_blender_mcp.py --port 9876 run-motion-qa --out "<export_dir>/qa" --locomotion <SurfaceSwim|Fly> --render-strips`
   - `live_blender_mcp.py --port 9876 run-mesh-qa --out "<export_dir>/qa" --ref "<sheet_path>" --soft-tris 8000 --hard-tris 11000`
   - Clean-scene GLB round-trip check (`max_rest_error_studs < 1e-4`, bone count & mesh count exact, texture SHA-256 exact).
   - Lock `Step5_Rig_Anim_APPROVED.blend` before Step 6!
