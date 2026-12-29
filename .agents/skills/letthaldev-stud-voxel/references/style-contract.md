# Stud + Voxel Visual Contract (v3.4 Map Standard + Original Asset Craft)

Canonical first reference **for map cliffs, walls, ledges, vines & rooted cliff trees**: `examples/00_Approved_Calm_Cliff_v3_4/` (`01_Hero_34.png`, `02_Front.png`, `03_Waterline_Detail.png`, `build_calm_cliff_v3_4.py`).

> **Scope Note (`2026-12-22`):** Sections 1–3 below govern **the map part** (canyon walls, cliff tiers, smooth color gradients, `0.90×` per-band stone accents, turf shelves, vines, and staggered rooted cliff trees). Do **NOT** change how standalone props, mechanisms, landmarks, creatures, or small natural biome dressing (e.g. small flowers, bushes, lanterns, crates, fences, shrines) are authored — v3.4 was a wall proof without small flowers/ground props added yet, so normal LetthalDev asset construction (`examples/01`–`05`) remains untouched!

## 1. Cliff Walls, Layering & Silhouette
- **Calm Wide 3-Tier Disjoint Structure:** Build canyon cliffs in 3 clean disjoint depth lanes (waterline base, calm wide middle slabs `16–32` studs wide, high broad skyline slabs) backed by a solid mountain core. Only 3–4 broad slabs per lane — NEVER noisy Tetris micro-blocks, skinny vertical pillar spam, Minecraft 2-stud caves, or noisy 1-stud pixelated bumpy skins.
- **Tight Side-to-Side Depth Steps (`0.7–1.2` Studs):** Neighboring slabs on the same lane differ gently in depth (`~0.7–1.2` studs) so vertical edges catch clean crisp shadows without huge empty gaps or jagged zigzags.
- **Aligned Waterline & Balanced Base Layering:** Align the waterline cliff base neatly (`±0.8–1.0` stud) with waterline arch gate piers (`X = ±52`), and add wide balanced low rock layers hugging the bottom down to the water so lower and upper cliffs feel unified.
- **Zero Z-Fighting (Non-Negotiable):** Enforce strictly disjoint depth lanes, inward-only horizontal band micro-offsets (`>= 0`), Python pairwise 3D AABB overlap assertions (`0` overlaps), AND `sculta-mcp inspect(lint=true)` = **`0` overlapping-solid warnings**.

## 2. Color Transitions, Per-Band Accent Stones & Palette
- **Smooth 5-Band Horizontal Rock Gradients:** Step each rock slab smoothly through 4–5 closely harmonized horizontal shades going upward (e.g., Forest/Hub `#4F2108 → #5F290A → #70320D → #803B10 → #6B2F0C`), adapted to rich, bright, appealing palettes across every biome. Avoid flat single-color walls AND avoid abrupt jarring contrast stripes.
- **Per-Band Auto-Tinted Accent Stones (`_shade_hex(band, 0.90)`):** Small tactile stone blocks (`~0.9–1.4` studs wide, `0.10` studs proud) MUST darken the **exact stripe color they sit on** by **`0.90×`** in sRGB (so lighter bands get slightly darker lighter-tone stones, and darker bands get slightly darker deep-tone stones). NEVER use one flat dark/black spot color across all stripes!
- **Lighting & Mobile Contrast:** Build depth into the multi-band albedos so Quality 1–3 shadowless phones look just as rich as desktop. Keep `Bloom.Threshold >= 1.25` (zero white blowout), NEVER script deprecated `Lighting.Technology`, and pair with 2-layer stylized Fake Part Water (buried seabed + translucent per-biome animated caustics + crisp shoreline/gate foam).

## 3. Clean Turf Shelves, Selective Vines & Staggered Rooted Trees
- **Crisp Overhanging Turf Shelves (No Drip Clutter):** Cap tiers with thick overhanging grass/snow/sand shelves (`2.2–2.7` studs thick, `1.4–1.6` overhang). **NEVER** hang clunky repeating green drip legs off every block; use only occasional tiny 2-step corner tufts.
- **Selective Finely-Detailed Slender Vines:** Place 3–5 crafted slender vines per ~88-stud cliff (`0.30–0.44` stud tapering stepped stem + delicate varied angled small leaves + optional short top side-runner). Keep low-tri and sharp.
- **Subtly Staggered Platform-Grounded Trees:** Every cliff tree MUST stand on a protruding stepped rock corbel with flared chunky roots gripping down over the shelf edge (never floating!). **Stagger tree heights subtly** (`~5–7` studs gentle variation — some slightly higher, some slightly lower — never aligned in a flat horizontal row). Keep corbels strictly within their slab width and clear of lower grass ledges.

## 4. UV & Uniform Square-Stud Materials
- Apply uniform world-space planar square-stud UVs (`0.25` UV per Roblox stud with `shared_stud_tile_512.png`, `4×4` studs per 512px tile) across rock, turf, bark, leaves, and arch masonry so stud density never stretches or restarts across adjacent blocks.
- Parse Sculta duplicated material names with `^m?(s)?([0-9A-Fa-f]{6})(?:_\d+)?$` before assigning stud shaders and baking linear→sRGB `COLOR_0`.
- Keep glass, neon/water surfaces, pitch-black tunnel voids, metal inlays, and emissive cores stud-free. Never build 1 mesh/Part per stud or flat 2×2 checkerboard walls.

## 5. Hard Exclusions & Species
- **Do NOT add** giant mushrooms, sunflowers, rim lighthouses, floating sky islands, glowing horizon sky rings, mirror-cloned symmetrical tree rows, or noisy 1-stud pixelated wall skins unless the owner explicitly reverses this ban.
- For animal/creature models, preserve recognizable anatomy, integrate plates/fur/wings cleanly into the silhouette, and separate moving pivots before animating.
