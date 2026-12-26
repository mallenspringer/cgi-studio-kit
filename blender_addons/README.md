# Blender Addons (`blender_addons/`)

Every folder inside `blender_addons/` is a **dual-mode Blender 5.2+ addon**:
1. **Headless callable by CGIStudio** (`ops.py` pure `bpy.data` functions taking explicit `scene` + `params` dict — zero reliance on `VIEW_3D` UI context).
2. **Manually usable inside Blender's UI** (`__init__.py` registers standard `bl_info`, `Panel`, and `Operator` classes calling the same headless functions).
3. **Self-describing for the UI & agents:** Each addon ships with `manifest.json` (conforming to `schemas/plugin-manifest.schema.json`) and `AGENT_API.md`.
