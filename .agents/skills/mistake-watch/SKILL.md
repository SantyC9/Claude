---
name: mistake-watch
description: Detect confirmed mistakes from your review or owner feedback. In Fish a Brainrot character modeling and animation, turn defects into reusable questions in Character Reference Review Questions. Use the map log for map work.
---

# Mistake Watch

Watch for defects during modeling, texturing, effects, animation, and final review. Act on your own checks and owner corrections. Confirm the defect from a matching view, frame, or other evidence. Fix it at its source within the task scope and repeat the affected checks.

## Character modeling and animation

Use Character Reference Review Questions.md in the Fish a Brainrot folder of the vault. Open it before work, before advancing each appearance stage, and at handoff. Use the approved sheet for appearance and the motion brief for animation.

1. For each confirmed defect, ask what the next modeler could check to catch it earlier. Phrase the check so it works across characters and identifies the stage, view, or pose that makes the issue visible.
2. Compare meaning with existing questions. Use a check that already covers the defect. Refine it in place if it missed a distinct condition. Add a new question for a genuinely new check. Keep any asset name or revision in the brief evidence.
3. For a new question, from the vault root run `python _tools/append_character_review_question.py --question "What check would have caught this?" --evidence "View or frame and what was visible"`. The writer prints added or already present. Write the question during the turn so the next turn can find it.
4. Fix and recheck earlier work whenever a later stage exposes an anatomy, fit, texture, or animation issue. Report any defects that remain open.

Examples

- Before texturing, do the roots of the fingers or toes join the palm or sole at the landmarks shown in the matched side and underside views?
- At rest and in the most compressed pose, does any attached part visibly penetrate the body where the design calls for contact or clearance?

## Map work and tool issues

Map, terrain, and world-building incidents go to the existing map note. Use `python scripts/log_mistake.py --domain map --title "Short title" --what "What happened" --rule "Prevention"` with the script path relative to this skill. Record meaningful map incidents once and fix what is in scope. Use --no-sync to defer graph maintenance when working outside Hoplite's graph workflow.

Use Project Tool Troubleshooting.md in the Fish a Brainrot folder for reusable setup and recovery procedures. For ordinary command errors and one-off failures, fix and verify the current task. Keep credentials and session tokens out of notes and reports.
