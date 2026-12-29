# Step 6 — Atomic Open Cloud Upload, Roblox Studio Wiring, VFX & 6-Mutation Playtest

> **Hard Safety Rules:** Save `AfterBackup.rbxl` strictly to the **LOCAL `.rbxl` file** (`save_place`, `location = LocalFile`) — **NEVER** publish to Roblox Cloud, **NEVER** touch `AfterBackup_pre_monsters96_backup.rbxl` or `.obsidian/`, and **NEVER** print `ROBLOX_OPEN_CLOUD_API_KEY`.

---

## 1. Atomic Open Cloud Upload (`scripts/upload_monster_cloud.py`)

Upload the 3 verified files from `export_ready/<code>/` to `https://apis.roblox.com/assets/v1` (`USER_ID = "9280503859"`), reusing `Fish a Brainrot/map_build_v3/upload_v3_assets.py` helpers:
- `<Id>.glb` -> `assetType = "Model"`, `mime = "model/gltf-binary"`
- `animations/Aquarium_Swim.rbxm` -> `assetType = "Animation"`, `mime = "model/x-rbxm"`
- `animations/Aquarium_Idle.rbxm` -> `assetType = "Animation"`, `mime = "model/x-rbxm"`

**Idempotent Receipt Law:** Write `{sha256, operation, state: "processing"}` atomically to `Fish a Brainrot/blast_v1/monsters_96_factory/cloud_receipts.json` **immediately after POST and BEFORE polling `/operations/<op>`**. If polling times out or is interrupted, re-running resumes polling the existing operation without ever double-uploading!

```powershell
python "<skill_dir>/scripts/upload_monster_cloud.py" B01_02_Acorn_Boar --submit
```

---

## 2. Studio Template Import & Critical `ModelSpaceRotations` Contract

Insert the uploaded asset into `ReplicatedStorage.BrainrotModels.<Id>` inside live `AfterBackup.rbxl` (`Roblox_Studio` MCP):
2. **Deterministic Rig Wrapper & Attributes (Follow `models/B07_03_Hammerhead_Titan/install.luau`!):**
   - Rename imported GLB `RootPart` -> `SkinOrigin` (`Size = Vector3.one * 0.1`); create anchored invisible `Part("RootPart")` (`PrimaryPart`), reparent `SkinOrigin` under `RootPart`, and link with `Folder("Root") -> Motor6D("RootDriver")` (`Part0 = RootPart`, `Part1 = SkinOrigin`).
   - Set `CanCollide = false, CanTouch = false, CanQuery = false, CastShadow = false, Reflectance = 0` on all `BasePart`s (`Anchored = (o == root)`, `Massless = (o ~= root)`).
   - Stamp `o:SetAttribute("BaseColorMap", sa.ColorMap)` on EVERY studded `MeshPart` (required by `MutationVisuals.luau`!).
   - Set required attributes on the model:
     * `MonsterCode = "<code>"`, `Rarity`, `Biome`, `Slot`, `Rank`, `Locomotion = "<SurfaceSwim|Fly>"`, `WaterlineYOffset = <float>`, `Tris = <int>`, `ModelAssetId`
     * `FactoryMotorRig = true`, `FactoryRootMotion = true`, `FactoryRootMotionRestScale = m:GetScale()`, `SwimRootMotionSamples`, `IdleRootMotionSamples`
     * **`ModelSpaceRotations = true`** *(CRITICAL — tells `BrainrotAnimator.luau` to conjugate every non-Root bone's `Transform` via `axis * raw.Rotation * axis:Inverse()` where `axis = bone.WorldCFrame.Rotation:Inverse() * (RootPart.CFrame.Rotation * CFrame.Angles(0, math.pi, 0))`, and sets `Enum.AnimationPriority.Idle` on Idle clips! Without this attribute, Blender local bone rolls rotate limbs around wrong axes!)*
   - Wire `AnimationController` + `Animator` and an `Animations` `Folder` containing `Aquarium_Swim` and `Aquarium_Idle` `Animation` instances pointing to their uploaded `rbxassetid://` URIs, plus bone-parented `VFX_*` `Attachment`s on `Head`/`Chest`.

---

## 3. Preserving Crisp Micro-Studs, Signature Dark Eye Outlines & Rarity-Scaled VFX

`AfterBackup.rbxl` runs **`TropicalBloom.Threshold = 1.48`** — matte/studded surfaces stay crisp (`< 1.48`) while pure `Neon` parts trigger clean controlled bloom!

1. **Studded PBR Meshes & Matte Anti-Glare Check (`BAD_W10`):**
   - Preserve every imported `SurfaceAppearance` (`ColorMap`, `NormalMap`, `RoughnessMap`) — Acorn Boar preserved `101/101` and Frost Wendigo preserved `100/100` surface maps cleanly.
   - **Mandatory Studio Sheen Check (Trap #17):** Inspect the live `AfterBackup.rbxl` Noon viewport (`Brightness = 1.55`, `TropicalColor.Saturation = +0.24`) on dark body/limb parts right after import! Confirm matte bodies/fur/skin show **zero glossy wet-plastic sheen or white specular hotspots on micro-studs** (compare against `anti_ref_wendigo/BAD_W10_too_shiny_glossy_indigo_body_in_studio.jpg`). Only materials explicitly designed shiny/icy/metallic on the sheet should show specular sheen; if matte skin/body looks shiny in Studio, raise its roughness in `_roughness.png` to `0.82–0.90` and re-upload before locking!
2. **Signature Neon Eyes (`Eye_L`, `Eye_R`) + Dark Outlines (Applies to ALL Rarities!):**
   - **GOTCHA SOLVED ON ACORN BOAR:** Imported GLB eye `MeshPart`s come in with a `SurfaceAppearance` child that **overrides `Material = Enum.Material.Neon`** and kills the glow!
   - **Exact Fix:** Remove/store original eye `SurfaceAppearance` maps separately (outside the live eye `MeshPart`), set `Eye_L` & `Eye_R` to:
     * `Material = Enum.Material.Neon`
     * `CastShadow = false`
     * `Color = Color3.fromRGB(...)` tuned **~15% deeper/more saturated** than the reference target so `TropicalBloom` lifts the core cleanly without blowing out the dark espresso eye-socket outline (Boar: `(92, 246, 43)`).
     * Attributes: **`KeepGlow = true`** AND **`CharacterVFX = true`**!
   - Keep the sculpted dark espresso eye-socket surround matte (`SurfaceAppearance`, non-emissive) so the crisp dark border frames the glowing Neon eye from every angle!
3. **Rarity-Scaled Studio VFX Budget (Match the Sheet's `VFX ON` Panel!):**
   - **Common / Uncommon / Rare:** **Neon eyes ONLY** (`0–3%` Neon area, `0` continuous emitters, `0` beams — keep early tiers crisp so higher rarities visibly escalate!).
   - **Epic / Legendary / Mythic:** Glowing eyes + `1` signature Neon focal core/orb/mouth/claw tip (`4–7%` Neon area) + `1–2` subtle `ParticleEmitter`s (`Rate = 4–6/s`, `LockedToPart = true`, `CharacterVFX = true`, `KeepGlow = true`).
   - **Secret / Divine / Cosmic / Eclipse:** Glowing eyes + roaring mouth/chest `Neon` core + `SurfaceAppearance.EmissiveMaskContent` (`EmissiveStrength = 1.8–2.8`) for flat glowing runes/suckers + `2–4` emitters (`Rate = 6–10/s`) + `1–2` lightweight curved energy `Beam` wisps between bone-parented `VFX_Wisp_*` attachments (`CharacterVFX = true`, `CastShadow = false`).
   - Every intentional emitter/beam/light MUST carry **`CharacterVFX = true`** so `BrainrotAnimator.luau` keeps it enabled (and distance-culls > `160` studs for locked `60 FPS`).

---

## 4. Showcase Placement, Live 60 FPS Playtest & 6-Mutation Verification

1. **Place Display Clone on `Workspace.MonsterShowcasePlatform`:**
   - Place in the monster's matching Biome/Slot over the clear waterline inspection strip.
   - For `SurfaceSwim`: position rest root at **`RootY = WaterY - WaterlineYOffset`** (Boar: `26.42 - 0.92 = 25.50`) so hooves paddle cleanly below water and torso/tusks/eyes float above.
   - For `Fly`: position hover height cleanly above the clear water strip per the sheet's hover stance.
   - Add crisp showcase label (`<Display Name> · <Rarity> · <Tris> tris`).
2. **Live Studio Playtest (`start_stop_play` -> Measure Over Full Loop + 0.2 s):**
   - Verify **`Aquarium_Swim` (~60 FPS, 4.0 s loop)** and **`Aquarium_Idle` (~60 FPS, 8.0 s loop)** via `RenderStepped` bone/vertex telemetry (confirm hooves stay below waterline, tusks/head stay above, eyes stay socketed, zero flipped bones!).
   - Verify all **6 mutations** (`Silver`, `Gold`, `Ruby`, `Diamond`, `Rainbow`, `Cosmic`) via `MutationVisuals.luau`:
     * `100%` of studded `SurfaceAppearance` `NormalMap`s preserved (`changedMaps == 0`),
     * `2/2` Neon eyes preserved (`KeepGlow == true` never recolored dull metal!),
     * `Rainbow` & `Cosmic` color cycling active.
   - Restore normal appearance on the showcase clone and verify **Client `0` errors / `0` warnings** and **Server `0` errors / `0` warnings**.
3. **Final Captures & Local Save:**
   - Capture `export_ready/<code>/qa/studio_qa.png` (Hero 3/4 on waterline + zoomed Face/Mouth/Studs close-up in Studio) and write `qa/studio_qa.json`.
   - Update `Fish a Brainrot/blast_v1/monsters_96_factory/BOARD.json` (`status = "DONE"`, tris, verified Open Cloud Asset IDs).
   - Call `save_place` and confirm **`status = "Saved"`, `location = "LocalFile"`** (`AfterBackup.rbxl`).
