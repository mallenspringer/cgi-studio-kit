---
name: cgi-direct
description: >-
  Execute a queued director annotation (annotated frame image, voice/text note,
  timecode/frame context, and selected plugins) by modifying Blender or Godot
  shot/asset scripts deterministically and triggering a proxy re-render. Use
  whenever CGIStudio dispatches an annotation or directing request.
---

# CGI Direct — Execute a Director Annotation

Translate multimodal director feedback (drawn lines/arrows on a paused frame + spoken/written direction + selected plugins) into clean, deterministic scene or asset modifications.

**CGI Studio Kit Root:** `C:\Users\Michael\Documents\00 - apps\cgi-studio-kit`

## Steps

1. **Read the Full Annotation Packet & Route Automatically**
   - Inspect `annotated_frame.png` (and clean reference frame if provided) carefully—note every drawn brush stroke, arrow, circle, sightline, or framing box.
   - Read `packet.json` (`scene_id`, `shot_id`, `frame_in_shot`, `timecode_in_shot_sec`, `audio_beat_context`, `selected_plugins[]`, `instruction_text`, `voice_transcript`).
   - Follow the `cgi-route-engine` skill and `reference/engines/blender-vs-godot-workflow.md` to decide automatically from context whether the note targets **Blender**, **Godot**, **both**, or an **NLE transition / editorial cut** (`project.json` `transitions[]`, `trim_in_frames`, `trim_out_frames`). The director does NOT need to select a transition or toggle an engine first.
   - Read the target shot's declarative spec (`shot.json`) and Python/Godot generator script (and `project.json` when transitions, audio channels, or shot backend are relevant).

2. **Consult Cinematography & Selected Plugins**
   - Read `C:\Users\Michael\Documents\00 - apps\cgi-studio-kit\reference\cinematography\filmmaking-vernacular.md` when translating lens, lighting, camera movement, blocking, or AgX grading terms.
   - For every plugin listed in `selected_plugins[]`, read its `AGENT_API.md` and `manifest.json` in `cgi-studio-kit/blender_addons/<id>/`.
   - If the director explicitly asked to **create or modify a plugin**, switch to the `cgi-author-plugin` skill first, verify the plugin headlessly, and then wire it into the shot.

3. **Apply Minimal, Deterministic Edits**
   - Edit the shot's spec (`shot.json`) and/or deterministic generator script (and shared asset script if the note targets a 3D model/rig).
   - Keep camera targets, focal lengths, keyframes, and plugin parameters explicit and reproducible—never rely on unscripted interactive viewport state.
   - If a 3D model or rig changed, re-export its `.glb` for the 3D Model View.

4. **Verify Headlessly**
   - Run Blender headlessly (`--background --python-exit-code 1`) to rebuild the shot and render the requested proxy tier (`blocking` or `lookdev`).
   - Return a crisp JSON/Markdown summary of what changed, which plugins/parameters were used, and the updated proxy artifact path.
