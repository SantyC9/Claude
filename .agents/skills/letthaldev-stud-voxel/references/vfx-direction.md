# Effects that complement real geometry

Split effects into three layers:
1. Passive: subtle localized emissive accents, occasional motes, tiny motion.
2. Movement: trails, short dust/leaf/snow bursts or relevant material reactions from real contacts.
3. Event: a short staged impact or transformation with anticipation, peak and fade.

Prefer coherent timing, directed motion, silhouette and contrast over excessive particle counts. Use real attachments on the source model, for example lantern_core, rotor_axle, crystal_tip, or hatch_origin. Combine ParticleEmitter for small particles, Beam/Trail for suitable light paths or motion traces, and animated geometry for larger recognizable forms. Use only supported engine features; an optical prism can be depicted with white input light and spectrum beams rather than promising physical ray-traced dispersion in Roblox.

Keep VFX detachable. Preserve an unlit or effects-off model for quality review. For a premium glowing prop, the base design should still read without the effect. Do not bake excessive glow into every texture, create one render loop per object, or rely on invisible-to-camera effects running forever.

For Roblox, use quality tiers, bounded emissions, pooling as appropriate, distance/visibility culling, controlled transparency and light counts, and cleanup when objects disappear. Do not connect cosmetic effects to game rewards or authoritative physics. Measure runtime costs with real copies in a representative scene.

The reference GLBs are static geometry with selected emissive materials. They are NOT finished animated VFX controllers. The waterwheel has named rotor components and an intended axle but no embedded animation. Author and test motion separately with pivot and collision checks.
