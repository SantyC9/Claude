# Actual 3D references — study Reference #1 first before modeling

## Primary Reference (Owner-Approved Canonical Map & Wall Look — 2026-12-22)

- **`examples/00_Approved_Calm_Cliff_v3_4/` (FIRST REFERENCE — READ & INSPECT FIRST!):** Owner-approved **v3.4 Calm & Balanced Striped LetthalDev Cliff** (`421` solids, `5,052` tris, `WT=ok NM=0`, `0` structural AABB overlaps, `0` Sculta lint overlaps, 100% uniform `shared_stud_tile_512.png` studs). Study all three renders (`01_Hero_34.png`, `02_Front.png`, `03_Waterline_Detail.png`), `shape_b_v3_calm_cliff.glb`, `README.md`, and the exact generator `build_calm_cliff_v3_4.py`. Demonstrates:
  - Calm wide 3-tier disjoint cliff slabs (`16–32` studs wide, zero crowded Tetris middle),
  - Tight `~0.7–1.2` stud side-to-side depth steps cleanly aligned with the waterline arch gate + balanced wide low base rocks,
  - Smooth 5-step horizontal color transitions up each column (`#4F2108 → #5F290A → #70320D → #803B10 → #6B2F0C`, adapted per biome),
  - Per-band auto-tinted `0.90×` accent stones (`0.10` studs proud — slightly darker tone of the exact stripe they sit on, never black dots),
  - Crisp overhanging grass ledges (no clunky repeating green drips on every block) + 4 selective finely-detailed slender tapering vines,
  - Subtly staggered rooted cliff-ledge trees (`Z = 38.5` vs `32.0`, `~6.5`-stud gentle height offset) with flared roots gripping stepped rock corbels.

## Secondary Landmark, Mechanism & Optimization References

- `examples/01_Woodland_Waygate/`: forest gateway; layered stone piers, segmented arch, timber braces, lanterns and attached foliage. Study the unmerged GLB, four views, generator and square tile textures.
- `examples/02_Sunroot_Relic_Gate/`: independent shrine/relic, broad layers, framed circular mechanism and restrained accent palette. Study its grouped mesh structure and all three views.
- `examples/03_Canopy_Tree/`: natural prop silhouette; broad stepped crown masses supported by tapered trunk, branching limbs, distinct roots and attached vine. Use alongside `00_Approved_Calm_Cliff_v3_4` rooted cliff-ledge trees.
- `examples/04_Waterwheel/`: animated mechanism benchmark; segmented rim, paddles, spokes, support braces, named `rotor_axle` group and trough. Set proper rotor pivot before animation.
- `examples/05_Optimization/`: merged static Waygate and before/after opaque wall (`288 -> 12` tris, `-95.83%`). Keep moving parts separated from merged static geometry.

All included GLBs were verified with geometry checks; `00_Approved_Calm_Cliff_v3_4` renders are actual Blender `5.3` Cycles stud-textured captures matching Roblox lighting and `shared_stud_tile_512.png` stud scale.
