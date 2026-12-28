# Blender vs. Godot — Separation of Concerns (Working Document)

> **Status: LIVING / WORKING DOCUMENT.**
> Agents executing director annotations, chat requests, or plugin authoring MUST consult this document when deciding whether to use **Blender 5.2 LTS**, **Godot 4.7 Forward+**, or **both**—and SHOULD append verified field notes to the bottom section whenever a better division of labor is discovered in practice.
>
> **Guiding Principle:** Optimize for the **highest visual and workflow quality**, not architectural purity. Real production handoffs between a 3D DCC (Blender) and a real-time engine (Godot) can be messy; favor pragmatic combinations that produce the best shots reliably on a **GTX 1660 Ti (6 GB VRAM)**.

---

## 1. Current Role Split

| Domain | Primary Engine | Secondary / Handoff | Rationale |
| :--- | :--- | :--- | :--- |
| **3D Modeling & Sculpting** | **Blender 5.2** | Exports `.glb` for Godot & Model View | Procedural Python meshes, modifiers, bevels, cloth, UVs, and human `.blend` edits belong in Blender. |
| **Rigging, Armatures & Skinning** | **Blender 5.2** | Imported as `Skeleton3D` via `.glb` | Blender owns authoritative bone hierarchy, weights, and pose libraries. |
| **Character Keyframe Animation** | **Blender 5.2** | Baked / exported in `.glb` or driven per-shot | Complex bipedal/wing/cloth keyframing is deterministic in `render_shot_*.py`. |
| **Real-Time Staging, Volumetrics & Atmosphere** | **Godot 4.7** (optional per shot) | **Blender EEVEE / Cycles** | Godot Forward+ excels at fast volumetric fog, real-time practical lights, glowing lanterns, and particles on 6 GB VRAM without long Cycles sample times. |
| **Photoreal / Raytraced Mastering (`1080p`/`4K`)** | **Blender Cycles (CUDA + OIDN)** | Godot 4.7 Forward+ for stylized/real-time shots | Cycles gives physically accurate bounce lighting, shadows, and reflections for hero final masters. |
| **Color Grading & Compositing** | **Shared** (Blender AgX + Compositor / Godot ACES `WorldEnvironment`) | Keep look intent consistent in `shot.json` | Blender uses `AgX` + `apply_compositor_preset`; Godot uses ACES tonemap + `WorldEnvironment` glow/fog/adjustment. |
| **Timeline Editing, Transitions & Audio Muxing** | **CGIStudio (`ffmpeg`)** | — | Cuts, trims, shot reordering, crossfades/wipes (`xfade`), and multi-channel audio mixing happen deterministically in the NLE/export layer. |

---

## 2. How Agents Should Route Requests Automatically

The director should **never** have to manually flip a Blender vs. Godot toggle before leaving a note. Decide from context:

1. **Asset geometry, clothing, beak/hands, proportions, materials, textures, or rig bones changed?**
   → Always edit in **Blender** (`assets/<id>/build_<id>.py` or imported `.blend`), rebuild `.blend` + `.glb`, and let downstream shots (whether Blender or Godot) pick up the refreshed asset.
2. **Request asks for raytraced shadows, Cycles quality, Blender AgX compositor looks, or Blender-specific addons (`cgi_studio_cinematography`, `western_dust_motes`)?**
   → Keep/set shot backend to **`blender`**.
3. **Request explicitly calls for Godot lighting, real-time volumetric atmosphere, Godot particles/shaders, or fast Forward+ staging (`godot_western_stage` or `godot_plugins/*`)?**
   → Set `shot.backend = "godot"` in `project.json` and configure `shot.json` + Godot stage/plugin parameters.
4. **Hybrid / Messy Cases (Encouraged When Better!):**
   - Author/refine models & animations in **Blender** → export `.glb` → render lighting/volumetrics/grade in **Godot 4.7**.
   - Or keep hero closeups in **Blender Cycles** while wide atmospheric shots run in **Godot Forward+**—CGIStudio's NLE and `ffmpeg` exporter stitch mixed-backend shots seamlessly.
5. **Timeline / Editorial / Transition Notes:**
   - If the director says *"make this cut smoother"*, *"fade to black into the next scene"*, *"hold this shot half a second longer"*, or *"slow down the crossfade"*, treat it as an editorial/transition change in `project.json` (`transitions[]`, `trim_in_frames`/`trim_out_frames`, `duration_frames`)—even if no transition was explicitly selected!

---

## 3. Shared Godot 4.7 Expertise (`game-studio-kit`)
For engine-level Godot 4.7 rendering, shaders, procedural `ArrayMesh` winding/colors, DOF/glow quirks, and `Godot_console.exe` headless verification, consult the sibling reference docs (read-only — do not copy game-specific C# libraries into `cgi-studio-kit`):
- `C:\Users\Michael\Documents\00 - apps\game-studio-kit\reference\engines\godot\4.7-rendering-and-shaders.md`
- `C:\Users\Michael\Documents\00 - apps\game-studio-kit\reference\engines\godot\4.7-csharp-build-and-verification.md`

---

## 4. Field Notes & Evolving Rulings (Agents Append Here)

- **2026-12-27 (Initial Baseline):** Blender 5.2.3 LTS handles procedural modeling, rigging, and 5-shot `blocking`/`lookdev`/`final` renders cleanly; Godot 4.7.2 Forward+ Movie Maker (`--write-movie --fixed-fps 24`) verified for runtime `.glb` loading via `GLTFDocument` + `godot_western_stage` lighting.
