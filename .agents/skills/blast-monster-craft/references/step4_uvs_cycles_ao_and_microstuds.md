# Step 4 — Priority UVs, Isolated Cycles AO, Convex Highlights & World-Scale `0.166`-Stud Micro-Studs

> **Golden Rule:** Never move, smooth, or modify a single approved clay vertex during Step 4. Keep `use_smooth = False` (`Shade Flat`) on 100% of polygons. Use `scripts/bake_world_studs_pbr.py` to execute the exact proven math deterministically on every monster!

---

## 1. Priority-Weighted Single `2048²` UV Atlas (`[0.008, 0.992]`)

All non-emissive and solid meshes share **one active `UVMap`** packed into a single `2048 × 2048` atlas (`0%` overlap, `>= 65%` UV fill, `16 px` bleed per side -> `32.4 px` between islands and `16.48 px` outer border).

- **Seam Placement:** Cut seams strictly along natural hard facet edges and hidden undersides — **never** slice across concave folds (armpits, inner jaws, neck creases).
- **Harmonic + Area/Angle Relaxed Unwrap:** Parameterize each patch with a harmonic start and relax distortion without UV flips; verify UV area sum matches non-overlapping union (`0%` overlap).
- **Proven Texel Priority Multipliers (Area ∝ SurfaceArea × Priority²):**
  - **`2.20×`** — Face, snout, jaw, muzzle, cheeks (Boar measured: `182.09 px/stud`).
  - **`2.15×`** — Hero focal props & front armor: tusks, front brow/keystone plates, cheek/temple plates, leading wing/shoulder plates (Boar measured: `179.53 px/stud`).
  - **`1.36×`** — Ears, crests, signature secondary accents.
  - **`1.00×`** — Main torso, legs, hooves, rear armor, tail (Boar baseline: `83.26 px/stud`).
  - **`0.56×`** — **ONLY truly buried interior seam walls** (`Mantle` undersides never visible from outside). **CRITICAL (Trap #20 — `BAD_S04`):** NEVER assign `0.56×` UV priority or dark shadow tones to ANY visible saddle, spine ridge, or channel between armor walls or around crystal cores — visible channels MUST receive **`>= 1.00×` UV (`> 200` px/stud)**, full base color, and crisp `0.166`-stud micro-studs right up to crystal bases!
- **Post-UV Sculpt Check:** Render Hero + 6 Orthos and verify **zero silhouette pixel changes** against `Complete_Clay_<Monster>_APPROVED.blend`.

---

## 2. Hero-Calibrated Reference Palette Sampling (Accurate `sRGB -> Linear` & Zero Step 4 Over-Brightness! — Trap #23)

Never eyeball hex values, never apply double gamma, and **NEVER blindly bake raw over-bright `PALETTE` swatch boxes straight into `_color.png`!** (`anti_ref_stego/BAD_S05_overbright_oversaturated_after_studs_bake.jpg` vs `GOOD_S01_rich_grounded_colors_before_studs_drift.jpg` & `REF_S02`!)
1. **Why Raw Palette Swatches Over-Brighten & Over-Saturate Step 4 (Measured on `B08_03_Stego_Fortress`):**
   - Concept-sheet `PALETTE` boxes are printed as flat hot pure-hue icons (`Emerald (3, 154, 87)` = `98%` saturation, `V = 0.604`), whereas the **ACTUAL HERO CHARACTER** rendered on the sheet is noticeably deeper and calmer (`Emerald (7, 104, 70)` = `V = 0.408` — **32% darker!**; `Stone Gold` `S = 0.593` vs `0.695` swatch; `Deep Slate` `V = 0.314` vs `0.471` swatch!).
   - Baking hot swatch RGB directly with isolated AO (`~0.98` on open faces), `+12%` convex ridge boost, and `luma_floor = 0.06` pushed Step 4 Emerald to `V = 0.604` (`+48%` brighter than Hero!), jumped Deep Slate saturation from `0.622 -> 0.787`, and flattened facet contrast (`std_V` dropped `72.6 -> 60.5`) — and Roblox Studio `AfterBackup.rbxl` stacks **`TropicalColor.Saturation = +0.24` & `Brightness = 1.55`** on top!
2. **Exact Hero-Calibrated Sampling & `albedo_value_scale` / `albedo_sat_scale` Protocol:**
   - Sample each swatch from the `Palette (Exact)` chips using a `7 × 7` sRGB median for exact hue identity, **AND measure the actual Hero character's median `(S, V)` per color region** on the sheet!
   - Use **`albedo_value_scale`** (typically **`0.82–0.92`** on bright saturated midtones whose swatch box runs hotter than the Hero character) and **`albedo_sat_scale`** (typically **`0.84–0.93`** on hyper-saturated `> 0.85` hues so Studio's `+0.24` saturation never turns them radioactive/neon!) in `pbr_config.json` (supported globally AND per-material in `scripts/bake_world_studs_pbr.py` v1.8!).
   - Decode `sRGB -> linear` accurately:
     ```python
     s = byte / 255.0
     lin = np.where(s < 0.04045, s / 12.92, ((s + 0.055) / 1.055) ** 2.4)
     ```
   - Do **ALL** AO compositing, convex edge highlights, optional near-black luminance flooring, and micro-stud rim shading in **linear light**, then encode back to 8-bit `sRGB` **exactly once** at the end!
3. **Dark Matte Color Calibration for Roblox Studio (`luma_floor` ONLY for Near-Black Surfaces `<= 0.045` — Traps #17 & #23):**
   - `AfterBackup.rbxl` runs Vibrant Noon lighting (`Brightness = 1.55`, bright cyan sky reflections, **`TropicalColor.Saturation = +0.24`**).
   - Apply `luma_floor` (`0.050–0.060`) **ONLY** on genuinely near-black/ultra-dark matte studded surfaces (`linear luma <= 0.045`, e.g., deep obsidian/indigo/black scales) where micro-studs would otherwise vanish. Set **`luma_floor: 0`** on medium/bright materials (`Emerald`, `Stone Gold`, `Deep Slate`, `Honey`, `Chestnut`) so the baker NEVER artificially boosts their brightness or saturation! Keep recessed throats/mouths/nostrils (`lum < 0.06`) and dark eye outlines crisp and dark.
4. **Matte-First Roblox Studio Roughness Bands (8-bit Non-Color — NEVER Shiny Unless Explicitly Designed Shiny on the Sheet!):**
   - **HARD RULE (Trap #17):** `Roughness = 0.54` looks matte in Blender `studio.exr` but reflects bright white/cyan noon sky glare off micro-stud bevels in Roblox Studio (`BAD_W10`)! **Keep `Metallic = 0.0` on all organic/matte surfaces and use high matte roughness by default:**
     * **Matte body, skin, fur, mane, cloth, wood, bark, stone, non-metallic scales:** **`0.82 – 0.90`** (`209–230/255`, default `0.85` — velvety crisp matte in Studio, zero white plastic glare!)
     * **Dry bone, claws, hooves, tusks, fangs, matte shell/horn:** **`0.68 – 0.78`** (`173–199/255` — crisp collectible bone/ivory, never wet porcelain!)
     * **Soft satin organic accents (leaves, snout, inner ears, feathers):** **`0.62 – 0.74`** (`158–189/255`)
     * **Crystal / Ice / Glass / Wet Slime / Polished Metal (`0.18 – 0.48`):** **ONLY allowed on parts that are explicitly drawn shiny, icy, glassy, slimy, or metallic on the reference sheet!** Never put roughness `< 0.65` on a matte body or fur surface!
     * **Glowing Neon inserts (`Eye_L`, `Eye_R`, `Rib_Core`):** Handled by pure `Enum.Material.Neon` in Studio (`0.08` preview in Blender only).

---

## 3. Isolated / Exploded Cycles AO Baking (Zero Backface Black Bleed!)

Tightly overlapping armor plates, leaves, wings, or tentacles will project ugly muddy black backface shadows onto neighboring surfaces if baked in place.
1. Duplicate all meshes into **one temporary triangulated bake mesh**, preserving every loop UV.
2. Offset object `i` cleanly onto an exploded grid: `(24 × (i mod 8), 24 × floor(i / 8), 0)` studs so zero parts shadow each other unintentionally while self-crevices (nostrils, mouth cavity, belly steps, plate bevels) bake cleanly!
3. Hide originals from render; bake **`AO`** on the temporary mesh in Cycles (`CPU` or GPU with VRAM lock, `16` samples, `0.46` stud distance, `2048²` 32-bit float Non-Color, `16 px` `EXTEND` margin, `use_selected_to_active = False`).
4. Save float array (`ao.npy`), delete the temporary mesh, restore originals, and composite cool-tinted AO into linear base color:
   ```python
   a = np.maximum(0.45, ao)
   color_lin = base_lin * (0.50 + 0.50 * a * np.array([0.85, 0.82, 0.92]))
   ```
   *(Skip AO on glowing Neon eyes so eye color stays pure.)*

---

## 4. MANDATORY Baked Blender Solid-Mode Cavity Outlines (Convex Ridges + Concave Valleys — Owner Mandate `2026-12-28`, Trap #30!)

> **PERMANENT STYLE LAW (`anti_ref_bone_chief/REF_BC01_target_solid_cavity_outlines.jpg` vs `BAD_BC01` & `GOOD_BC03`):** Blender's Solid Viewport ("second circle") Cavity shading is **viewport-only** and does NOT export to GLB or Roblox Studio — leaving light armor plates washed together and limbs looking soft in bright Studio sunlight! From **v2.0 onward**, `scripts/bake_world_studs_pbr.py` **ALWAYS bakes Solid-Mode Cavity outlines permanently into `<Id>_color.png`** (applied in perceptual `sRGB` space right after micro-stud rim shading, preserving **0.00 median HSV drift**!).

1. **Exact Signed Dihedral Angle on Original Polygon Edges (Zero Triangulation Diagonal Noise):**
   - For each original shared mesh polygon edge (ignoring internal triangulation split diagonals), compute `bend = dot(cross(N_face, N_neighbor), edge)` and signed dihedral angle **`theta = atan2(bend, dot(N_face, N_neighbor))`**.
   - Reject flat/coplanar edges (`|theta| < 0.14 rad ≈ 8°`). Using `atan2` captures BOTH gentle `10°–20°` muscle facets AND sharp `90°–150°` claw/horn/blade knife edges at full strength!
2. **Convex Ridge Outlines (`theta > 0` — Crisp White / Pastel Facet Borders):**
   - Width: **`cavity_ridge_width = 0.026` studs** (`cavity_ridge_core = 0.008`, `power = 1.3`), angle ramp `smoothstep(0.14, 0.85, theta)`.
   - Blend in sRGB toward crisp white: `eff_ridge = 0.44 + 0.20 * clamp((lum_srgb - 0.55) / 0.35, 0, 1)`, `srgb = srgb + (1 - srgb) * (eff_ridge * hi)`.
   - Result: Deep saturated muscles (e.g., Crimson legs/knuckles) gain crisp pale rose-white outlines, and bright armor/horns/bone gain crisp pure-white facet borders (`GOOD_BC03`) that stay razor-sharp even in Roblox Studio Noon daylight!
3. **Concave Valley Crease Outlines (`theta < 0` — Crisp Dark Seam Framing):**
   - Width: **`cavity_valley_width = 0.032` studs** (`cavity_valley_core = 0.009`, `power = 1.2`), angle ramp `smoothstep(0.14, 0.90, -theta)`.
   - Darken concave crevices cleanly: `srgb = srgb * (1.0 - 0.38 * lo)` so overlapping plate steps, wrist grooves, horn sockets, and knuckle creases read clearly from every angle!
4. **Material Scope Rule (`skip_ridge`):**
   - Keep **`skip_ridge: false`** on **ALL visible body, limb, armor, horn, AND smooth claw/fang/tusk materials** (note: `Fang`/`Claw`/`Tusk` should stay `stud_free: true` AND `skip_ridge: false` so sharp smooth claws & tusks get crisp white Solid-Mode ridge outlines!).
   - Set **`skip_ridge: true`** ONLY on deep dark interior cavities (`Socket`, `Pit`, `Throat`, `Tongue`, recessed nostrils) and `emissive: true` Neon eyes.
   - Verify in `Texture_audit.json` that **`cavity_outlined_ratio > 0.04`** (typically `0.15–0.32`) and visually confirm the crisp ridge + valley outlines are clearly visible in **Material Preview (`3rd circle`), Cycles Hero render, AND Roblox Studio** — NOT only in Solid Viewport (`2nd circle`)!

---

## 5. Consistent World-Scale `0.166`-Stud Flush Square Micro-Studs (No UV Stretching!)

Use **`scripts/bake_world_studs_pbr.py`** — this exact math produced Acorn Boar's 1:1 studio micro-studs:
1. **Zero-Foreshortening World Frame Per Face:** Reconstruct each texel's 3D world position barycentrically. Choose the nearest signed box axis `d`, rotate `(refU, refV)` directly onto the face plane (`u = refU - (refU @ n) / (1 + n @ d) * (n + d)`, `w = cross(n, u)`) so studs stay **exact physical squares** on every angled crystal facet regardless of UV stretch!
2. **Exact Stud Geometry (Baked — Zero Extra Mesh Triangles!):**
   - **World pitch:** **`0.166` studs** (`~6–8` studs across a chestnut armor plate width).
   - **Pad width:** **`44%`** of tile cell (`0.07304` studs), crisp flat top, beveled square skirt.
   - Centered cell coords `(x, y) ∈ [-0.5, 0.5)`, `r = max(|x|, |y|)`:
     * `bevel = clamp(min((0.226 - r) / 0.019, (r - 0.118) / 0.019), 0, 1)`
     * Dominant axis corner blend: `vec = sign(z) * clamp(0.5 + (|z| - |z_swapped|) * 38, 0, 1)`
   - **4× Supersampling:** Average four sub-texel offsets `(±0.25, ±0.25)` using exact Jacobian derivatives `deriv = (inv(duv) @ dxyz) @ plane / pitch` so stud edges are razor-clean with zero aliasing!
3. **Dual Bake (Tangent Normal + Subtle Color Rim):**
   - **OpenGL `+Y` Tangent `NormalMap`:** Transform 3D bevel gradient `q = grad @ plane.T` into UV tangent/bitangent `(T, B)`, scale `xy *= 0.88`, normalize `(xy, 1)`, encode `uint8(127.5 + 127.5 * ts)`.
   - **ColorMap Luminance Rim (Survives Low Graphics & All 6 Mutations!):** Compute `light = vec_y - vec_x`; add **`+10%`** on top-left lit bevel edges (`light > 0`) and **`-12%`** on bottom-right shadow bevel edges (`light < 0`).
4. **Strict Stud-Free Mask (`Normal = (127, 127, 255)` Verified 100% Flat):**
   - **Exempt (stud-free):** Neon eyes (`Eye_L`, `Eye_R`), dark eye-socket outlines, deep inner mouth throat/cavity, tongue, recessed nostril walls & inner nostril bevels, inner fangs, razor claws/blades, and any `Secret+` pure Neon cores/glows.
   - **Studded:** Main body, legs, belly, snout exterior, outer ears, armor plates, hooves, leaves, stems, outer crystal tusks, and tail.
5. **16.5 px EDT Gutter Dilation:** Use `scipy.ndimage.distance_transform_edt(valid == 0, return_indices=True)` to dilate `_color.png`, `_normal.png`, and `_roughness.png` by `16.5 px` into empty gutter space so mipmaps never bleed black seams at distance!

---

## 6. Lookdev Verification & Step 4 Gate

- Wire `<Id>_color.png` (sRGB -> Base Color), `<Id>_normal.png` (Non-Color -> Tangent Normal Map on `UVMap`, strength `0.82`), `<Id>_roughness.png` (Non-Color -> Roughness), Principled `Specular IOR Level = 0.5`.
- Keep recessed dark eye outlines non-emissive (`IOR = 1.23`); emit ONLY on `Eye_L`/`Eye_R` (plus `Secret+` `EmissiveMask` zones) in Blender preview.
- Run `reference-look-calibration` (`look_fit_report.py`) on Hero & Front against the sheet AND run `live_blender_mcp.py --port 9876 run-mesh-qa` confirming `passed = True`, `0` floating islands, `0%` smooth solid polys, non-flat normals (`XY std > 0.08`), and `100%` flat exempt texels.
- **MANDATORY TRI-VIEW COLOR & SATURATION SELF-CRITIQUE GATE (Trap #23 — DO NOT TRUST EMPTY `diagnosis: []`!):**
  * Inspect raw `look_Hero.json` `mean_hsv_delta` AND `Texture_audit.json` `material_hsv_medians` (`med_S`, `med_V`): **FAIL and re-bake if `|delta_V| > 8.0` or `|delta_S| > 6.0`!** (On Stego Fortress, `look_Hero.json` printed `diagnosis: []` even though `delta_V = +18.79` and `delta_S = +10.73`!)
  * Visually compare **Sheet Hero**, **Step 3 No-Studs Hero (`GOOD_S01`)**, and **Step 4 Studded Hero (`BAD_S05`)** side-by-side in the exact same camera view — if Step 4 looks brighter, flatter, or more saturated/neon than Step 3 or Sheet Hero, lower `albedo_value_scale` (`0.82–0.92`) / `albedo_sat_scale` (`0.84–0.93`) in `pbr_config.json` and re-bake BEFORE Step 5!
  * Verify EVERY visible channel/saddle/ridge between armor walls achieves `> 200 px/stud` texel density and `> 10%` nonflat studs (Trap #20, `crest_metrics.py`).
- Lock untouched master `Step4_Studs_PBR_APPROVED.blend` before Step 5!
