# CGI Studio Kit — Master Catalog

> **For Agents:** Read this file before writing custom Blender/Godot cinematography code, creating a new plugin, or troubleshooting headless rendering issues. Keep entries concise (1 line each).

---

## Blender Addons (`blender_addons/`)

| Plugin ID | Engine / Version | Category | Path | Summary |
| :--- | :--- | :--- | :--- | :--- |
| `cgi_studio_cinematography` | Blender `5.2+` | `camera`, `lighting`, `grading` | `blender_addons/cgi_studio_cinematography/AGENT_API.md` | Lens/DOF presets, handheld micro-shake camera noise, 3-point/Western practical lighting rigs, and AgX filmic look presets. |
| `western_dust_motes` | Blender `5.2+` | `vfx`, `lighting` | `blender_addons/western_dust_motes/AGENT_API.md` | Deterministic shared-mesh floating sunlit dust motes with animated drift for dusty interiors & light shafts. |

---

## Godot Cinematic Plugins (`godot_plugins/`)

| Plugin ID | Engine / Version | Category | Path | Summary |
| :--- | :--- | :--- | :--- | :--- |
| `godot_western_stage` | Godot `4.7+` | `lighting`, `camera` | `godot_plugins/godot_western_stage/AGENT_API.md` | Forward+ ACES atmosphere, Western doorway/lantern lighting rig, and 35mm-equivalent Camera3D Movie Maker helper. |

---

## Filmmaking & Engine Reference (`reference/`)

| Topic | Scope | Path | Summary |
| :--- | :--- | :--- | :--- |
| Filmmaking Vernacular to 3D Math | Blender `5.2+` / Godot | `reference/cinematography/filmmaking-vernacular.md` | Translates director terms (lenses, blocking, camera rigs, Rembrandt/rim/motivated lighting, AgX color grading) into exact scene parameters. |
| Blender 5.2 Headless & 6 GB VRAM Gotchas | Blender `5.2.3 LTS` | `reference/engines/blender-5.2-headless-gotchas.md` | Headless CLI flags, EEVEE Next vs Cycles CUDA/OIDN tiers for GTX 1660 Ti 6 GB, AgX color management, glTF 2.0 export, and memory hygiene. |
| Blender vs. Godot Workflow (Working Doc) | Blender `5.2+` & Godot `4.7+` | `reference/engines/blender-vs-godot-workflow.md` | Living separation-of-concerns guide for automatic engine routing and hybrid workflows; agents update field notes as the pipeline evolves. |

---

## Active Studio Skills (`plugins/cgi-studio-kit/skills/`)

| Skill | Purpose |
| :--- | :--- |
| `cgi-direct` | Interpret queued director annotations (annotated frame + voice/text + selected plugins) and apply clean, deterministic edits to shot/asset scripts or transitions. |
| `cgi-route-engine` | Automatically route director requests between Blender 5.2, Godot 4.7, hybrid handoffs, and NLE transitions/edits based on context. |
| `cgi-author-plugin` | Author or revise a reusable Blender/Godot plugin in `cgi-studio-kit` with valid `manifest.json`, `AGENT_API.md`, UI panel, and headless smoke test. |
