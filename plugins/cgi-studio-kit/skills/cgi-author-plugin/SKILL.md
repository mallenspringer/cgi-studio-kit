---
name: cgi-author-plugin
description: >-
  Author or revise a reusable Blender 5.2+ addon or Godot 4.7+ cinematic plugin
  inside cgi-studio-kit so it is automatically discoverable by CGIStudio's
  annotation plugin picker and usable manually inside Blender/Godot. Use when
  the user asks to build, homebrew, or update a lighting, physics, camera,
  rigging, animation, or grading plugin.
---

# CGI Author Plugin

Create or revise a dual-mode (headless + manual UI) plugin in `C:\Users\Michael\Documents\00 - apps\cgi-studio-kit`.

## Steps

1. **Check Existing Plugins & Schema**
   - Read `C:\Users\Michael\Documents\00 - apps\cgi-studio-kit\CATALOG.md` to avoid duplicating an existing plugin.
   - Read `C:\Users\Michael\Documents\00 - apps\cgi-studio-kit\schemas\plugin-manifest.schema.json`.

2. **Implement Dual-Mode Structure (`blender_addons/<plugin_id>/`)**
   - `manifest.json` — Must strictly conform to `plugin-manifest.schema.json` (ID matches folder name, `snake_case`, typed params with defaults/bounds).
   - `ops.py` — Pure headless functions taking explicit `(scene, ..., params: dict)` using `bpy.data` (zero reliance on `VIEW_3D` UI context).
   - `__init__.py` — Valid Blender `bl_info` (`"blender": (5, 2, 0)`), `Operator`s, and a `VIEW_3D > UI > CGI Studio` panel calling `ops.py` so the user can also run it manually in Blender.
   - `AGENT_API.md` — Concise integration contract with copy-paste headless usage and smoke test command.

3. **Headless Smoke Test (Mandatory)**
   - Run `J:\Blender\blender.exe --background --python-exit-code 1 --python-expr "..."` importing `ops`, executing each advertised operation on a default scene, and verifying zero exceptions.
   - Confirm `manifest.json` parses cleanly and every `operation.callable` exists on `ops.py`.

4. **Update `CATALOG.md` & Report**
   - Register/update the one-line row in `C:\Users\Michael\Documents\00 - apps\cgi-studio-kit\CATALOG.md`.
   - Summarize the plugin ID, operations added/changed, and smoke-test result.
