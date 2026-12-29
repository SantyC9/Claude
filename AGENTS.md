# Repository skills in Hoplite (Blast for Monsters)

When the user's message starts with `/skill-name`, treat it as an explicit request
to load `.agents/skills/skill-name/SKILL.md`. Use an exact directory name and
allow only lowercase letters, digits, and hyphens in the command name. Read the
skill before answering, then apply it to the rest of the message. Resolve its
relative references from its own directory. Keep the usual permissions and
approval requirements. Mention a missing tool or file if it blocks the workflow.

For a message containing only `/skills`, list available skill names from
`.agents/skills/`. Accept a search term after `/skills` to narrow the list.

## Included Core Skills (11)

- `blast-monster-craft` — Owner-proven 6-step monster pipeline (Steps 1-6, Trap #32, slim-flush layering, audit, micro-studs PBR, 60 FPS anim & export).
- `blender-motion-state-inspection` — 60 FPS animation continuity & eye-snap QA.
- `letthaldev-stud-voxel` — Heroic stud-voxel silhouette & style rules.
- `post-stage-sculpt-review` — Clay & visual gate QA review.
- `image-to-sculpt` — 1:1 reference-sheet comparison and fit checks.
- `roblox-studio` — Roblox Studio inspection & Luau wiring.
- `roblox-animation` — 60 FPS pose-adaptive animation rules.
- `roblox-vfx` — Species VFX & 6 additive mutations.
- `sculta` — Sculta-first Steps 1-2 to One-Way Live Blender lock-in workflow.
- `mistake-watch` — Mistake logging protocol.
- `graphify` — Obsidian knowledge-graph query workflow.

## Hard Rules

- NEVER use legacy `roblox-modeling` / `facetkit.py`.
- For Steps 1-2 Sculta work: once a monster is imported into Live Blender, stay strictly in Live Blender for all edits and fixes (never go back to Sculta).
- Never publish live Roblox games or modify the 8 protected shipped monsters without explicit owner approval.
