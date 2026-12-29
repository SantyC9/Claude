# Optimization without destroying quality

## Diagnose first
Measure real triangles (triangulated face count), vertex count, material/texture use, mesh/node count, actual render batches, collision complexity, transparent overdraw, effects and how many copies will be visible. Only a runtime profiler on a representative device establishes performance. A GLB node is not necessarily one Roblox MeshPart or draw call.

## Two different problems
- Too many static objects: merge compatible nearby parts by material only when they need no independent animation, selection, transform or collision. Preserve world positions, normals, UV islands and texture tiling. Maintain a source version. Batch within manageable spatial chunks; do not merge an entire map blindly, because culling and streaming can suffer.
- Too many triangles: remove redundant internal faces when known to be invisible; eliminate exact duplicates; dissolve coplanar unnecessary subdivisions if UV and material boundaries permit; rebuild simple cuboids rather than tessellating them. Keep intentional silhouette geometry, hard edges, normal/UV seams and moving parts. Do not apply blanket Decimate or perform indiscriminate unions.

## Included measured examples
**Woodland Waygate**: 184 mesh nodes -> 17 grouped mesh nodes, both exports contain 2,196 triangles. This is a material-compatible static grouping demo; it does not reduce polygon count or prove FPS improvement. The fully static merged version deliberately sacrifices independent editability. Use the original separate-object version when animating lanterns or other elements.

**Opaque tiled wall**: 24 adjacent closed cubes -> one identical outer cuboid. 288 -> 12 triangles (95.83% fewer) and 24 -> 1 mesh node. World-scale square-stud UVs are used on both. Only appropriate if this wall is intended to be continuous, opaque and static without separate moving tiles, seams, breakable parts or independent collisions. Do not apply this reduction to dissimilar forms.

## Quality review
Compare before/after at fixed camera and exposure: silhouette, texture density, UV seams, hard edges, z-fighting, material boundaries, emissive areas. Reimport to check export. Preserve collision proxies independent of high-detail visual meshes. Avoid many dynamic lights; reserve transparency for where it matters. Use a shared material library, spatially sensible mesh grouping, streaming and distance-based effects. Keep low quality settings readable.

Use exact budgets only after testing the target scene. Record the original counts, changed counts, observed visual differences and real Studio/mobile measurements if available. Never invent frame-rate or draw-call results.
