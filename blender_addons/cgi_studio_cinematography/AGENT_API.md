---
plugin: "cgi_studio_cinematography"
engine: "blender"
engine_version: "5.2.0+"
version: "0.1.0"
last_verified: "2026-12-26"
---

# `cgi_studio_cinematography` — Agent Integration Guide

## Purpose
Reusable Blender 5.2+ cinematography toolkit providing full-frame lens/DOF setup, organic F-Curve handheld/steadicam camera motion, motivated lighting rigs (`western_saloon`, `noir_rim`, `three_point`), and AgX filmic color-grading defaults—callable headlessly in shot scripts or manually from Blender's `View3D > N > CGI Studio` panel.

## Headless Usage (Inside Any Shot Script)
```python
import sys
sys.path.insert(0, r"C:\Users\Michael\Documents\00 - apps\cgi-studio-kit\blender_addons")
from cgi_studio_cinematography import ops

ops.configure_camera(scene, scene.camera, {"focal_length_mm": 85.0, "fstop": 2.0, "focus_object_name": "Crow_HeadTarget"})
ops.add_handheld_shake(scene, scene.camera, {"style": "steadicam"})
ops.apply_lighting_rig(scene, {"preset": "western_saloon", "intensity_scale": 1.0, "rim_boost": 1.4})
ops.apply_agx_grade(scene, {"look": "AgX - Medium High Contrast", "exposure": 0.1})
ops.apply_compositor_preset(scene, {"preset": "western_master", "bloom_strength": 0.28, "warm_cool_factor": 0.42})
```

## Smoke Test
```powershell
& "J:\Blender\blender.exe" --background --python-exit-code 1 --python-expr "import sys, bpy; sys.path.insert(0, r'C:\Users\Michael\Documents\00 - apps\cgi-studio-kit\blender_addons'); from cgi_studio_cinematography import ops; print(ops.apply_lighting_rig(bpy.context.scene, {'preset':'western_saloon'})); print(ops.apply_agx_grade(bpy.context.scene))"
```
