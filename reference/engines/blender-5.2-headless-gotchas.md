---
title: "Blender 5.2 LTS Headless Rendering & GTX 1660 Ti (6 GB VRAM) Gotchas"
engine: "blender"
engine_version: "5.2.3 LTS"
status: "verified"
last_verified: "2026-12-26"
tags: ["blender", "headless", "vram", "eevee", "cycles", "gltf", "windows"]
sources: ["CGIStudio", "hex-map"]
---

# Blender 5.2 LTS Headless Rendering & 6 GB VRAM Gotchas

## 1. Local Executable & Clean Headless Invocation
- **Local path:** `J:\Blender\blender.exe` (not on Windows `PATH`; read from `CGIStudio/config/studio.defaults.json`).
- **Always invoke with `--factory-startup` or controlled addon paths + `--python-exit-code 1`:**
  ```powershell
  & "J:\Blender\blender.exe" --background --python-exit-code 1 --python shot_runner.py -- --shot shot_01.json --tier blocking
  ```
  Without `--python-exit-code 1`, Blender exits `0` even when the Python script throws an uncaught exception!

## 2. Three Render Tiers Tuned for GTX 1660 Ti (6 GB VRAM)
| Tier | Resolution | Engine | Samples / Key Settings | Target Speed |
| :--- | :--- | :--- | :--- | :--- |
| `blocking` | `960x540` (540p) | `BLENDER_EEVEE` | `16` samples, no heavy volumetrics/glare, `24 fps` | Seconds/shot |
| `lookdev` | `1280x720` (720p) | `BLENDER_EEVEE` (or `CYCLES` CUDA `32` samples + OIDN) | Full lighting, AgX look, volumetrics, DOF | Fast iteration |
| `final` | `1920x1080` or `3840x2160` | `CYCLES` (`CUDA`, `use_denoising = True`, `OpenImageDenoise`) | `128–256` adaptive samples, persistent data off between shots to free VRAM | Overnight / queued |

- **VRAM Hygiene (6 GB Cap):**
  - Keep procedural textures or image textures ≤ `2K` (`2048px`) during blocking/lookdev; avoid 8K displacement maps.
  - Enable `cycles.use_adaptive_sampling = True` (`adaptive_threshold = 0.02` for lookdev, `0.01` for final).
  - Use **CUDA** on GTX 1660 Ti (Turing without RT cores; `CUDA` + CPU/GPU `OpenImageDenoise` is rock-solid and avoids OptiX shader compile overhead).
  - Render to **PNG image sequence** (`shot_01/frames/blocking/frame_0001.png`) and encode proxy/final `.mp4` via `ffmpeg` (`libx264 -pix_fmt yuv420p -movflags +faststart`). Why? If a long render crashes or is canceled at frame 60/120, completed frames are preserved and resumable, and browser `<video>` scrubbing works reliably with `-g 12` (short GOP keyframes) for frame-accurate NLE scrubbing!

## 3. Frame-Accurate Browser NLE Scrubbing (`ffmpeg` Proxy Flag)
- **Gotcha:** Standard H.264 MP4s use 250-frame GOPs, making pause/scrub in HTML5 `<video>` sluggish or off-by-several-frames.
- **Verified Fix:** Encode NLE proxy MP4s with short GOPs (`-g 6 -keyint_min 6 -sc_threshold 0 -pix_fmt yuv420p -movflags +faststart`) or all-intra (`-g 1` for short shots) so frame stepping (`±1 frame` at 24fps) is instantaneous and exact.

## 4. Blender 5.x API & Addon Portability Rules
- Keep every reusable plugin in `cgi-studio-kit/blender_addons/<plugin_id>/` with **two clean entry layers**:
  1. Pure headless Python API (`ops.py` / functions taking explicit `scene`, `object`, `params` dict — zero reliance on `bpy.context.active_object` or `VIEW_3D` area overrides!).
  2. Optional manual Blender UI `Panel`/`Operator` wrapper in `__init__.py` that calls the exact same headless functions.
- Never assume `bpy.ops.*` works cleanly in `--background` mode without context overrides—prefer direct `bpy.data.*` API manipulation whenever possible!

## 5. Exporting Models for CGIStudio's Three.js 3D Model View
- Export every generated/updated asset to `.glb` (`bpy.ops.export_scene.gltf(..., export_format='GLB', export_apply=False, export_skins=True, export_animations=True, export_yup=True)`) alongside its `.blend` file so CGIStudio's 3D Model View can inspect geometry, materials, and armature skeleton instantly in Three.js.
