---
plugin: "godot_western_stage"
engine: "godot"
engine_version: "4.7.0+"
version: "0.1.0"
last_verified: "2026-12-26"
---

# `godot_western_stage` — Agent Integration Guide

## Purpose
Reusable Godot 4.7+ Forward Plus stage lighting, atmosphere, and camera helper used by CGIStudio's `GodotBackend` Movie Maker renderer (`--write-movie --fixed-fps 24`).

## GDScript Usage
```gdscript
const StageHelper = preload("res://addons/godot_western_stage/stage_helper.gd")
StageHelper.apply_saloon_atmosphere(self, {"exposure": 0.0, "rim_boost": 1.3, "fog_density": 0.015})
var cam := StageHelper.setup_stage_camera(self, Vector3(0.0, 1.6, 5.2), Vector3(0.0, 1.2, 0.0), {"focal_length_mm": 35.0})
```
