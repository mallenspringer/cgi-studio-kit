---
plugin: "western_dust_motes"
engine: "blender"
engine_version: "5.2.0+"
version: "0.1.0"
last_verified: "2026-12-26"
---

# `western_dust_motes` — Agent Integration Guide

## Purpose
Spawns lightweight, shared-mesh sunlit floating dust motes with deterministic animated drift across interior saloon light shafts. Safe for 6 GB VRAM (shares one low-poly icosphere mesh across all motes).

## Headless Usage (Inside Any Shot Script)
```python
import sys
sys.path.insert(0, r"C:\Users\Michael\Documents\00 - apps\cgi-studio-kit\blender_addons")
from western_dust_motes import ops

ops.spawn_dust_motes(scene, {"count": 80, "size": 0.014, "drift_speed": 0.18, "emission_strength": 2.8, "seed": 42})
```

## Smoke Test
```powershell
& "J:\Blender\blender.exe" --background --python-exit-code 1 --python-expr "import sys, bpy; sys.path.insert(0, r'C:\Users\Michael\Documents\00 - apps\cgi-studio-kit\blender_addons'); from western_dust_motes import ops; print(ops.spawn_dust_motes(bpy.context.scene, {'count': 40})); print(ops.clear_dust_motes(bpy.context.scene))"
```
