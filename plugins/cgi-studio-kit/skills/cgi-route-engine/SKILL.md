---
name: cgi-route-engine
description: >-
  Automatically decide whether a director annotation or chat request should be
  executed in Blender 5.2, Godot 4.7, both (hybrid handoff), or the CGIStudio
  NLE/editorial layer (cuts, trims, transitions, audio) without requiring the
  director to manually toggle engines.
---

# CGI Route Engine — Automatic Blender vs. Godot & Editorial Routing

Use this skill whenever executing a director annotation or chat instruction in **CGIStudio**.

## 1. Consult the Living Workflow Doc & Godot Reference
Read `C:\Users\Michael\Documents\00 - apps\cgi-studio-kit\reference\engines\blender-vs-godot-workflow.md` to stay aligned with the studio's current pragmatic split between Blender and Godot.

When working on Godot shaders, procedural meshes, lighting, glow/DOF, or `Godot_console.exe` headless verification, also consult:
- `C:\Users\Michael\Documents\00 - apps\game-studio-kit\reference\engines\godot\4.7-rendering-and-shaders.md`
- `C:\Users\Michael\Documents\00 - apps\game-studio-kit\reference\engines\godot\4.7-csharp-build-and-verification.md`

## 2. Routing Decision Checklist
Inspect the director's note, drawn strokes, selected plugins, and nearby timeline context (`shot.json`, `project.json`, adjacent `transitions`):

1. **Editorial / Transition Intent** (no transition selection required!):
   - Phrases like *"crossfade"*, *"fade to black"*, *"dissolve"*, *"smoother transition"*, *"cut earlier/later"*, *"trim the tail"*, *"swap these shots"* → update `transitions[]`, `trim_in_frames`/`trim_out_frames`, or shot `order` in `project.json`.
2. **Model / Rig / Material / Texture Intent**:
   - Always route to **Blender** (`assets/<id>/build_<id>.py` or imported `.blend`) and ensure both `.blend` and `.glb` are regenerated so Model View, Blender shots, and Godot shots stay synchronized.
3. **Shot Lighting / Camera / Atmosphere / Grading Intent**:
   - Default to the shot's current `backend` unless the instruction clearly benefits from switching:
     - **Blender** for Cycles raytracing, Blender compositor presets, procedural animation scripts, or Blender plugins (`blender_addons/*`).
     - **Godot 4.7** for real-time Forward+ volumetric lighting/fog, Godot particles/shaders, or Godot plugins (`godot_plugins/*`).
   - To switch a shot's engine, update `"backend": "blender"` or `"backend": "godot"` on that shot in `project.json`.
4. **Hybrid Workflows**:
   - If a request requires a model/rig edit AND a Godot lighting/grade adjustment, perform the Blender asset update first (re-exporting `.glb`) and then update the Godot stage/shot parameters.

## 3. Keep the Living Doc Current
If you discover a concrete engine strength, limitation, or better hybrid handoff while solving a real shot, append a dated 1–2 line bullet under **Field Notes & Evolving Rulings** in `reference/engines/blender-vs-godot-workflow.md`.
